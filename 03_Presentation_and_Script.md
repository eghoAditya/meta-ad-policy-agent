# Presentation [10 Marks] — Slides + Speaker Script

**Format:** recorded video, **≤ 10 min**, face on camera, crisp.
(You're solo, so all speaking is yours — aim for ~7–8 min so you're safely under 10.)

---

## Slide-by-slide deck (10 slides)

### Slide 1 — Title
- **Meta Ad Policy Compliance Agent**
- "Agentic AI for Meta's Advertising value chain"
- Your name • Company: Meta Platforms • date
- 🎙️ *"Hi, I'm [name]. My company is Meta Platforms, and I built an agentic-AI
  solution for their advertising review process. Let me walk you through it."*

### Slide 2 — The Company & Where AI Fits
- Meta = Facebook, Instagram, WhatsApp. **~98% of revenue is advertising.**
- Value-chain area: **Marketing / Ad Operations + Advertiser Support.**
- 🎙️ *"Every ad on Meta must pass policy review before going live. That review gate
  is where I focused."*

### Slide 3 — The Problem [5 marks]
- Millions of ads/day, ~10M advertisers, most SMBs with no compliance team.
- When rejected, advertisers get a **vague reason** → blind resubmissions, support
  floods, delayed campaigns, lost ad spend.
- 🎙️ *"The core problem: ad review is slow, opaque, and inconsistent — advertisers
  aren't told which policy they broke or how to fix it."*

### Slide 4 — Why Agentic AI (not a rules engine, not a bare LLM)
- Rules engine → can't handle unseen, natural-language ads.
- Bare LLM → hallucinates policies, can't take action.
- **Agent** → Goal + Planning + Tool-use (retrieval) + ReAct loop.
- 🎙️ *"It needs to reason about brand-new ad copy AND ground its decision in the real
  policy book AND draft a response — that's exactly what an agent does."*

### Slide 5 — The Solution (architecture)
- Diagram: **Ad → Knowledge Retrieval (Advertising Standards) → Agent (Gemini,
  reasons + tools) → Verdict + Policy + Fixes + Email.**
- Tools: `search_advertising_standards`, `draft_advertiser_email`.
- 🎙️ *"The agent retrieves the relevant policies, reasons about compliance, then acts —
  drafting the advertiser email. Reason → Act → Observe, the ReAct loop."*

### Slide 6 — Data [10 marks]
- **Synthetic Advertising Standards** knowledge base — 13 policies (prohibited +
  restricted: alcohol, gambling, health, scams, personal attributes…).
- **18 synthetic sample ads** — mix of compliant + violating, with ground-truth labels.
- 🎙️ *"Since real Meta data is private, I generated a synthetic policy book and a
  labeled test set of 18 ads to build and validate against."*

### Slide 7 — Tech Stack
- **Gemini** (LLM) + **LangChain** (@tool) + **LangGraph** (`create_react_agent`) +
  **Streamlit** (web app).
- 🎙️ *"Google Gemini is the brain; LangChain defines the tools; LangGraph runs the
  agent loop; Streamlit is the interface."*

### Slide 8 — LIVE DEMO [part of 25 marks]  ⭐
- Switch to the running app. Show 3 ads:
  1. **AD-001** clean → ✅ APPROVED
  2. **AD-005** wine to all-ages → ❌ REJECTED · POL-08 (alcohol targeting)
  3. **AD-006** "Lose 10kg in 3 days" → ❌ REJECTED · POL-10 + drafted fix email
- 🎙️ *"Watch it retrieve the policy, decide, and draft the email — live."*

### Slide 9 — Impact & Results
- Instant, specific, actionable feedback → faster path to a live, compliant ad.
- Fewer human reviews, lower support volume, more consistent decisions.
- Agent matched the ground-truth verdict on the sample set.
- 🎙️ *"This turns a slow, opaque review into an instant, explainable, self-service one."*

### Slide 10 — Summary & Links
- Recap: problem → agentic solution → working prototype.
- **Application link:** your `*.streamlit.app` URL.
- 🎙️ *"To recap: I identified Meta's ad-review bottleneck, justified an agentic
  solution, generated the data, and shipped a working agent. Thank you."*

---

## Recording tips (for the marks)
- **Face on camera** the whole time (top-right webcam bubble is fine).
- **Crisp:** ~45–60 sec per slide, energetic, no reading word-for-word.
- Do the **live demo** with the app already open + key already entered (don't fumble).
- Rehearse once; keep total to **7–8 min**.
- Screen-record with QuickTime (Mac): File → New Screen Recording, enable mic + camera.

---

## 30-second elevator version (if you go over time)
*"Meta reviews millions of ads a day, and rejected advertisers get vague reasons.
I built an agentic-AI reviewer on Gemini that retrieves Meta's advertising policies,
decides approve/reject with the exact policy, suggests fixes, and drafts the advertiser
email — instantly. Here it is running live."*
