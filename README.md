# Meta Ad Policy Compliance Agent — Project Package

Solo project • Company: **Meta Platforms** • Agentic AI across the advertising value chain.

## Deliverables map (to the grading rubric)
| Marks | Deliverable | File(s) |
|---|---|---|
| **5** Problem Statement | Problem + justification for agentic AI | `01_Problem_Statement.md` |
| **10** Data Collation | Synthetic policy KB + labeled sample ads | `data/meta_advertising_standards.md`, `data/sample_ads.csv` |
| **25** Solution (prototype) | Working web-app agent + build/deploy | `app.py`, `ad_policy_agent.py`, `02_Build_and_Deploy_Guide.md` |
| **10** Presentation | Slide deck + speaker script | `03_Presentation_and_Script.md` |
| — Submission | Public app link + video + PPT | see `02_Build_and_Deploy_Guide.md` §C |

## What it does
For any submitted ad it: retrieves the relevant Meta Advertising Standards →
reasons about compliance → returns **APPROVED / REJECTED + exact policy (POL-xx) +
concrete fixes + a drafted advertiser email**. Agentic ReAct loop: retrieve → reason → act.

## Tech stack
Google **Gemini** (LLM) · **LangChain** (`@tool`) · **LangGraph** (`create_react_agent`) · **Streamlit** (UI).

## Quick start
```bash
cd ~/Desktop/AIAgent && source venv/bin/activate && cd MetaProject
streamlit run app.py           # then paste your Gemini key in the sidebar
# or CLI:  python ad_policy_agent.py AD-006
```
Get a free Gemini key: https://aistudio.google.com/apikey

## Optional: no-code build
`02_Dify_Build_Guide.md` recreates the same agent on Dify if you prefer a visual platform.
