# Build, Run & Deploy — Ad Policy Compliance Agent (Streamlit)

Platform: **custom-developed web app** (Streamlit) wrapping a LangGraph + Gemini agent.
This gives you a clean demo UI **and** a public **Application link** for submission.

---

## A. Run it locally (for the demo video)

```bash
cd ~/Desktop/AIAgent
source venv/bin/activate            # the environment we already built
cd MetaProject
streamlit run app.py
```
- A browser tab opens at `http://localhost:8501` (or similar).
- In the **sidebar**, paste your **Gemini API key** (from aistudio.google.com/apikey).
- Pick a sample ad → **Review this ad** → watch the agent retrieve policies, reason,
  and produce the verdict + email.

> The CLI version also works for a quick check:
> `python ad_policy_agent.py AD-006`

---

## B. Deploy for a PUBLIC LINK (Streamlit Community Cloud — free)

You need a **GitHub account** (free). Steps:

### 1. Put the project on GitHub
```bash
cd ~/Desktop/AIAgent/MetaProject
git init
echo -e "venv/\n.env\n__pycache__/" > .gitignore
git add .
git commit -m "Meta Ad Policy Compliance Agent"
```
- Create a new repo on github.com → follow its "push existing repo" commands.
- **Do NOT commit your API key** (`.gitignore` above excludes `.env`).

### 2. Deploy
- Go to **https://share.streamlit.io** → sign in with GitHub.
- **New app** → pick your repo → main file = `app.py` → **Deploy**.

### 3. Add your API key as a secret
- In the app's **Settings → Secrets**, add:
  ```
  GOOGLE_API_KEY = "your_key_here"
  ```
- The app reads it automatically (the sidebar field pre-fills from the env/secret).

### 4. Copy the public URL
- Streamlit gives you `https://<your-app>.streamlit.app` — **this is the Application
  link you submit.**

---

## C. What to submit
| Requirement | What you give |
|---|---|
| Demonstration link | The `*.streamlit.app` public URL (Section B) |
| Video presentation | Your ≤10-min screen + face recording (see `03_Presentation...`) |
| PPT | The deck built from `03_Presentation_and_Script.md` |

---

## Alternative platforms (if you prefer)
- **Dify** (no-code): see `02_Dify_Build_Guide.md` — same agent, visual nodes,
  gives a Dify web-app link.
- **Hugging Face Spaces**: same `app.py`, deploy as a Streamlit Space for a public link.

Either is accepted by the brief ("Dify or Custom develop … any tool"). We chose the
custom Streamlit route because the agent is guaranteed-working and you fully control the UI.
