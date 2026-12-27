# AI Research Agent

A single CrewAI agent that searches the web with DuckDuckGo, writes a research report
with Google Gemini, and shows it in a Streamlit app.

## Files

```
ai-research-agent/
├── app.py                      # the web page
├── research_agent.py           # agent, search tool, model fallback
├── styles.py                   # design
├── requirements.txt            # libraries
├── .gitignore                  # keeps secrets off GitHub
├── README.md
└── .streamlit/
    ├── config.toml             # theme
    └── secrets.toml.example    # template for your key
```

## Step 1: Get a free Gemini key
Open https://aistudio.google.com/apikey, sign in and create a key. Do not share it.

## Step 2: Run on your computer
Install Python 3.12 from https://www.python.org/downloads/ (on Windows, tick "Add python.exe to PATH").
Unzip the project, open a terminal inside the folder, then run:

Windows:
```
py -3.12 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
copy .streamlit\secrets.toml.example .streamlit\secrets.toml
notepad .streamlit\secrets.toml
streamlit run app.py
```

Mac / Linux:
```
python3.12 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
nano .streamlit/secrets.toml
streamlit run app.py
```

In the secrets file, replace `paste-your-key-here` with your key and save.

## Step 3: Upload to GitHub
1. Sign in at https://github.com and click **New repository**. Name it `ai-research-agent`, then **Create**.
2. Click **uploading an existing file**.
3. Drag in `app.py`, `research_agent.py`, `styles.py`, `requirements.txt`, `README.md`.
4. Click **Commit changes**.
5. Click **Add file > Create new file**, type `.streamlit/config.toml` as the name, paste its content, commit.
6. Do the same for `.gitignore`.

Never upload `secrets.toml` or the `venv` folder.

## Step 4: Deploy on Streamlit Community Cloud
1. Open https://share.streamlit.io and sign in with GitHub.
2. Click **Create app** and choose to deploy from GitHub.
3. Repository: yours. Branch: `main`. Main file path: `app.py`.
4. Open **Advanced settings**. Choose **Python 3.12**. In **Secrets** paste:
   `GEMINI_API_KEY = "your-real-key"`
5. Click **Deploy**. The first build takes a few minutes.

## About free limits
Limits belong to your Google project, not to each visitor. All visitors share your limit,
and making more keys in the same project does not add to it. The app switches to other
models, reuses recent reports, and lets visitors paste their own key. See your real limits
in Google AI Studio. For heavy traffic, turn on billing.

## Troubleshooting
| Problem | Fix |
|---|---|
| `ModuleNotFoundError` | Activate the venv and run `pip install -r requirements.txt` again |
| Install fails | Use Python 3.12 |
| Error 400 or 403 | Check the key; no extra spaces |
| All models reached their limit | Wait, or use another person's own key in the sidebar |
| Web search returned nothing | DuckDuckGo is limiting requests; wait a minute |
| Cloud app fails | Click **Manage app** and read the last lines of the log |
