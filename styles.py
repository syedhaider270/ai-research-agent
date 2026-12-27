"""All the visual design lives here, so app.py stays short."""

CSS = """
<style>
.stApp {
    background:
        radial-gradient(900px 500px at 10% -10%, rgba(124,92,255,.28), transparent 60%),
        radial-gradient(800px 450px at 100% 0%, rgba(34,211,238,.18), transparent 60%),
        #0b0f1e;
}
.block-container { max-width: 880px; padding-top: 3.5rem; }
.hero { text-align: center; margin-bottom: 1.6rem; }
.hero .badge {
    display: inline-block; padding: 5px 14px; border-radius: 999px;
    border: 1px solid rgba(255,255,255,.16); background: rgba(255,255,255,.05);
    font-size: .8rem; color: #c7c9e8;
}
.hero h1 {
    font-size: clamp(2.1rem, 6vw, 3.4rem); font-weight: 800; margin: .7rem 0 .3rem;
    background: linear-gradient(90deg, #a78bfa, #22d3ee);
    -webkit-background-clip: text; background-clip: text; color: transparent;
}
.hero p { color: #a5a9c9; font-size: 1.05rem; }
[data-testid="stForm"] {
    background: rgba(255,255,255,.04); border: 1px solid rgba(255,255,255,.1);
    border-radius: 20px; padding: 1.4rem;
}
.stButton button, .stDownloadButton button, [data-testid="stFormSubmitButton"] button {
    border-radius: 12px; transition: transform .15s, box-shadow .15s;
}
.stButton button:hover, .stDownloadButton button:hover,
[data-testid="stFormSubmitButton"] button:hover {
    transform: translateY(-2px); box-shadow: 0 8px 22px rgba(124,92,255,.35);
}
[data-testid="stFormSubmitButton"] button {
    background: linear-gradient(90deg, #7c5cff, #0ea5c6); border: 0; color: #fff; font-weight: 700;
}
</style>
"""

HERO = """
<div class="hero">
  <span class="badge">CrewAI · Gemini · DuckDuckGo</span>
  <h1>AI Research Agent</h1>
  <p>Type a topic. Get a clear, sourced report in a few minutes.</p>
</div>
"""
