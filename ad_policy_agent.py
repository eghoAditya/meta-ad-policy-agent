"""
Meta Ad Policy Compliance Agent  (Custom-code prototype)
--------------------------------------------------------
Stack (same as the class setup):
  - LLM:        Google Gemini            (langchain-google-genai)
  - Tools:      @tool decorator          (LangChain)
  - Agent loop: create_react_agent       (LangGraph)  -> Reason -> Act -> Observe

Goal: For a submitted ad, retrieve Meta's Advertising Standards, decide
APPROVED/REJECTED, name the exact policy violated, suggest fixes, and draft the
advertiser-facing email.

Usage:
    python ad_policy_agent.py            # reviews a default ad
    python ad_policy_agent.py AD-006     # reviews a specific ad from sample_ads.csv
"""

import os
import sys
import csv
from pathlib import Path

from dotenv import load_dotenv
from langchain_core.tools import tool
from langchain_google_genai import ChatGoogleGenerativeAI
from langgraph.prebuilt import create_react_agent

# .env sits one folder up (in AIAgent/), so load it from there too
BASE = Path(__file__).resolve().parent
load_dotenv(BASE.parent / ".env")
load_dotenv(BASE / ".env")

DATA = BASE / "data"
STANDARDS_TEXT = (DATA / "meta_advertising_standards.md").read_text()

# ---------------------------------------------------------------------------
# 2. TOOLS  (the agent's capabilities)
# ---------------------------------------------------------------------------

@tool
def search_advertising_standards(query: str) -> str:
    """Search Meta's Advertising Standards knowledge base for policies relevant to
    the given query (e.g. 'alcohol targeting', 'weight loss claims', 'scam').
    Returns the matching policy sections. Use this to GROUND every verdict in a
    real policy instead of guessing."""
    q_words = {w.lower().strip(".,!") for w in query.split() if len(w) > 3}
    hits = []
    # split standards into policy blocks that start with "## POL-"
    blocks = STANDARDS_TEXT.split("## POL-")
    for b in blocks[1:]:
        block = "## POL-" + b
        text = block.lower()
        score = sum(1 for w in q_words if w in text)
        if score:
            hits.append((score, block.strip()))
    hits.sort(reverse=True)
    if not hits:
        return "No specific policy matched. Review against general standards."
    return "\n\n".join(b for _, b in hits[:3])


@tool
def draft_advertiser_email(advertiser: str, ad_headline: str, verdict: str,
                           violated_policy: str, reason: str, fixes: str) -> str:
    """Draft the advertiser-facing email explaining the review outcome.
    verdict is 'APPROVED' or 'REJECTED'. For approvals, violated_policy/reason/fixes
    may be 'N/A'."""
    if verdict.upper() == "APPROVED":
        return f"""Subject: Your ad "{ad_headline}" is approved

Dear {advertiser} team,

Good news — your ad "{ad_headline}" has been reviewed and APPROVED. It complies
with Meta's Advertising Standards and is now eligible to run.

Thank you for advertising with Meta.

Meta Ads Review"""
    return f"""Subject: Action needed on your ad "{ad_headline}"

Dear {advertiser} team,

Your ad "{ad_headline}" was reviewed and could NOT be approved in its current form.

Policy violated: {violated_policy}
Why: {reason}

How to fix it:
{fixes}

Once updated, please resubmit — we're happy to re-review. Full policy details are in
Meta's Advertising Standards.

Meta Ads Review"""


tools = [search_advertising_standards, draft_advertiser_email]

# ---------------------------------------------------------------------------
# 3. AGENT  (LLM + tools + ReAct loop)
# ---------------------------------------------------------------------------
SYSTEM = (
    "You are Meta's Ad Policy Compliance Agent. For the ad given by the user:\n"
    "1. Use search_advertising_standards to find the relevant policy/policies.\n"
    "2. Decide a verdict: APPROVED or REJECTED, grounded in a specific policy ID.\n"
    "3. If REJECTED, explain which policy (e.g. POL-08) and why, and give concrete fixes.\n"
    "4. Call draft_advertiser_email to produce the advertiser message.\n"
    "Always ground your verdict in a retrieved policy. Be precise and cite the POL id."
)


def build_agent(api_key: str | None = None, model: str = "gemini-2.5-flash"):
    """Create the compliance agent. Pass api_key to override the env var
    (used by the Streamlit app where the key is entered at runtime)."""
    if api_key:
        os.environ["GOOGLE_API_KEY"] = api_key
    llm = ChatGoogleGenerativeAI(model=model, temperature=0)
    return create_react_agent(llm, tools, prompt=SYSTEM)


def ad_to_query(ad: dict) -> str:
    """Turn an ad record into the natural-language review request."""
    return (
        f"Review this ad for policy compliance.\n"
        f"Advertiser: {ad['advertiser']}\n"
        f"Category: {ad.get('category', 'N/A')}\n"
        f"Headline: {ad['ad_headline']}\n"
        f"Primary text: {ad['ad_primary_text']}\n"
        f"Image: {ad['image_description']}\n"
        f"Landing URL: {ad.get('landing_url', 'N/A')}\n"
        f"Target audience: {ad['target_audience']}\n"
    )


# ---------------------------------------------------------------------------
# 4. HELPERS + INVOCATION
# ---------------------------------------------------------------------------
def load_ad(ad_id: str | None):
    with open(DATA / "sample_ads.csv", newline="") as f:
        rows = list(csv.DictReader(f))
    if ad_id:
        for r in rows:
            if r["ad_id"].upper() == ad_id.upper():
                return r
        raise SystemExit(f"Ad {ad_id} not found. Try AD-001 .. AD-018")
    return rows[5]  # default: AD-006 (a clear violation, good for a demo)


def review(ad: dict):
    agent = build_agent()  # uses GOOGLE_API_KEY from .env
    query = ad_to_query(ad)
    print("=" * 74)
    print(f"REVIEWING {ad['ad_id']} — {ad['advertiser']}: \"{ad['ad_headline']}\"")
    print(f"(expected: {ad['expected_verdict']} / {ad['expected_policy']})")
    print("=" * 74)
    for step in agent.stream({"messages": [("user", query)]}, stream_mode="values"):
        step["messages"][-1].pretty_print()


if __name__ == "__main__":
    ad_id = sys.argv[1] if len(sys.argv) > 1 else None
    review(load_ad(ad_id))
