"""The web page. Run locally with:  streamlit run app.py"""

import re
import time

import streamlit as st

from research_agent import DEPTHS, ResearchError, research
from styles import CSS, HERO

st.set_page_config(page_title="AI Research Agent", page_icon="🔎", layout="centered")
st.markdown(CSS, unsafe_allow_html=True)
st.markdown(HERO, unsafe_allow_html=True)

CACHE_SECONDS = 6 * 60 * 60
EXAMPLES = [
    "Future of green hydrogen in Pakistan",
    "How AI is changing manufacturing",
    "Latest advances in robotic welding",
]


@st.cache_resource
def shared_cache() -> dict:
    """Recent reports shared by all visitors, to save free API quota."""
    return {}


def get_server_key() -> str:
    try:
        return st.secrets["GEMINI_API_KEY"]
    except (KeyError, FileNotFoundError):
        return ""


def use_example(text: str):
    st.session_state.topic = text


with st.sidebar:
    st.header("⚙️ Settings")
    user_key = st.text_input(
        "Your Gemini API key (optional)",
        type="password",
        help="Use your own free limit. The app does not save it.",
    )
    st.link_button("Get a free key", "https://aistudio.google.com/apikey", width="stretch")
    st.caption("On Google's free tier your text may be used to improve their products. "
               "Do not enter private or company information.")

st.caption("Try an example")
for column, example in zip(st.columns(3), EXAMPLES):
    column.button(example, on_click=use_example, args=(example,), width="stretch")

with st.form("research_form"):
    topic = st.text_area(
        "What should I research?",
        key="topic",
        max_chars=300,
        placeholder="e.g. Electric vehicle battery recycling",
    )
    depth = st.radio("Report depth", list(DEPTHS), index=1, horizontal=True)
    submitted = st.form_submit_button("🚀 Start research", width="stretch")

if submitted:
    topic = topic.strip()
    api_key = user_key.strip() or get_server_key()
    cache = shared_cache()
    cache_key = (topic.lower(), depth)
    saved = cache.get(cache_key)

    if len(topic) < 5:
        st.warning("Please enter a topic of at least 5 characters.")
    elif saved and time.time() - saved["time"] < CACHE_SECONDS:
        st.session_state.result = saved
        st.toast("Loaded a recent report on this topic ⚡")
    elif not api_key:
        st.error("No API key found. Paste your Gemini key in the sidebar.")
    elif time.time() - st.session_state.get("last_run", 0) < 30:
        st.warning("Please wait 30 seconds between new research requests.")
    else:
        st.session_state.last_run = time.time()
        with st.status("Starting your research agent...", expanded=True) as status:
            try:
                result = research(topic, depth, api_key, on_status=st.write)
            except ResearchError as error:
                status.update(label="Research stopped", state="error")
                st.error(str(error))
            else:
                result.update(topic=topic, time=time.time())
                cache[cache_key] = result
                while len(cache) > 100:  # keep memory use small
                    cache.pop(next(iter(cache)))
                st.session_state.result = result
                status.update(label="Report ready!", state="complete", expanded=False)

# The report is kept in session_state, so it stays after clicking download
result = st.session_state.get("result")
if result:
    # Remove images so that web content cannot load outside files in the page
    report = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", result["report"])
    source_lines = "\n".join(
        f"- [{(title or url).replace('[', '(').replace(']', ')')}](<{url}>)"
        for url, title in result["sources"].items()
    )

    st.divider()
    left, middle, right = st.columns(3)
    left.metric("Words", len(report.split()))
    middle.metric("Links found", len(result["sources"]))
    right.metric("Model", result["model"].replace("gemini-", "").title())

    report_tab, sources_tab = st.tabs(["📄 Report", "🔗 Sources"])
    with report_tab:
        with st.container(border=True):
            st.markdown(report)
    with sources_tab:
        st.markdown(source_lines)

    file_name = re.sub(r"[^a-z0-9]+", "_", result["topic"].lower()).strip("_")[:50] or "report"
    st.download_button(
        "⬇️ Download report",
        data=f"{report}\n\n## Sources\n{source_lines}\n",
        file_name=f"{file_name}.md",
        mime="text/markdown",
        width="stretch",
    )
    st.caption("AI can make mistakes. Check important facts in the sources.")
