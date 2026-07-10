"""
Meta Ad Policy Compliance Agent — Web App (Streamlit)
-----------------------------------------------------
A UI wrapper around the LangGraph + Gemini agent. Gives you:
  - a clean demo screen for the presentation video, and
  - a public link when deployed to Streamlit Community Cloud.

Run locally:  streamlit run app.py
"""
import os
import csv
import re
from pathlib import Path

import streamlit as st


def as_text(content) -> str:
    """Gemini can return content as a plain string OR a list of parts
    (e.g. [{'type':'text','text':...}]). Normalize to a string."""
    if isinstance(content, list):
        return " ".join(
            part.get("text", "") if isinstance(part, dict) else str(part)
            for part in content
        )
    return content or ""

from ad_policy_agent import (
    build_agent, ad_to_query, STANDARDS_TEXT,
    search_advertising_standards, draft_advertiser_email,  # noqa: F401 (registered tools)
)

BASE = Path(__file__).resolve().parent
SAMPLES = list(csv.DictReader(open(BASE / "data" / "sample_ads.csv")))

st.set_page_config(page_title="Meta Ad Policy Compliance Agent", page_icon="🛡️", layout="wide")

# ---------------- Sidebar: config ----------------
# On Streamlit Cloud the key comes from st.secrets; locally from the .env / env var.
default_key = os.getenv("GOOGLE_API_KEY", "")
try:
    default_key = st.secrets.get("GOOGLE_API_KEY", default_key)
except Exception:
    pass  # no secrets file locally — fine

st.sidebar.title("⚙️ Setup")
key = st.sidebar.text_input(
    "Google Gemini API key",
    type="password",
    value=default_key,
    help="Get a free key at aistudio.google.com/apikey",
)
st.sidebar.caption("Stack: Gemini + LangChain + LangGraph (ReAct agent)")
with st.sidebar.expander("📚 Policy knowledge base"):
    st.markdown(STANDARDS_TEXT)

# ---------------- Header ----------------
st.title("🛡️ Meta Ad Policy Compliance Agent")
st.caption(
    "Reviews an ad against Meta's Advertising Standards → returns a verdict, the exact "
    "policy violated, concrete fixes, and a drafted advertiser email. Agentic AI: "
    "**retrieves → reasons → acts** (ReAct loop)."
)

# ---------------- Ad input ----------------
col1, col2 = st.columns([1, 1])
with col1:
    labels = [f"{r['ad_id']} — {r['advertiser']}: {r['ad_headline']}" for r in SAMPLES]
    choice = st.selectbox("Pick a sample ad (or edit below for a custom one)", ["✍️ Custom ad"] + labels)

sample = None if choice == "✍️ Custom ad" else SAMPLES[labels.index(choice)]

with st.form("ad"):
    c1, c2 = st.columns(2)
    advertiser = c1.text_input("Advertiser", (sample or {}).get("advertiser", ""))
    headline = c2.text_input("Ad headline", (sample or {}).get("ad_headline", ""))
    text = st.text_area("Ad primary text", (sample or {}).get("ad_primary_text", ""), height=80)
    c3, c4 = st.columns(2)
    image = c3.text_input("Image description", (sample or {}).get("image_description", ""))
    audience = c4.text_input("Target audience", (sample or {}).get("target_audience", ""))
    submitted = st.form_submit_button("🔍 Review this ad", use_container_width=True)

# ---------------- Run the agent ----------------
if submitted:
    if not key:
        st.error("Please add your Gemini API key in the sidebar first.")
        st.stop()
    ad = {
        "advertiser": advertiser, "ad_headline": headline, "ad_primary_text": text,
        "image_description": image, "target_audience": audience,
    }
    agent = build_agent(api_key=key)

    st.subheader("🧠 Agent reasoning (live)")
    trace = st.container()
    final_text = ""
    with st.spinner("Agent is retrieving policies and reasoning…"):
        for step in agent.stream({"messages": [("user", ad_to_query(ad))]}, stream_mode="values"):
            msg = step["messages"][-1]
            # show tool calls as they happen
            for tc in getattr(msg, "tool_calls", []) or []:
                trace.info(f"🔧 Tool → **{tc['name']}**  `{tc.get('args', {})}`")
            content = as_text(getattr(msg, "content", ""))
            if content and getattr(msg, "type", "") == "ai":
                final_text = content

    # ---------------- Verdict card ----------------
    st.subheader("📋 Result")
    verdict = "REJECTED" if re.search(r"\bREJECT", final_text, re.I) else \
              ("APPROVED" if re.search(r"\bAPPROV", final_text, re.I) else "REVIEW")
    pol = re.search(r"POL-\d+", final_text)
    if verdict == "APPROVED":
        st.success(f"✅ VERDICT: APPROVED")
    elif verdict == "REJECTED":
        st.error(f"❌ VERDICT: REJECTED" + (f"  —  Policy **{pol.group()}**" if pol else ""))
    else:
        st.warning("⚠️ Needs manual review")
    st.markdown(final_text)

    if sample is not None:
        st.caption(f"(Ground-truth label for this sample: **{sample['expected_verdict']} / "
                   f"{sample['expected_policy']}**)")
