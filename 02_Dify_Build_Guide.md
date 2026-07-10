# Building the Ad Policy Compliance Agent on Dify

This is the **primary prototype** for submission (the Dify link is what you demo).
The Python version (`ad_policy_agent.py`) is your backup / "custom develop" option.

---

## Prerequisites (do once)
1. Sign in at **https://dify.ai** (Google/GitHub).
2. **Settings → Model Provider → Google (Gemini)** → paste your Google API key → Save.
   (Same key you'd put in `.env`.)

---

## STEP 1 — Create the Knowledge Base (the policy "context")
1. Left sidebar → **Knowledge → Create Knowledge**.
2. Upload **`data/meta_advertising_standards.md`**.
3. Chunk settings: default (or "Parent-child" is fine). **Embedding model:** Google.
4. **Save & Process.** This is what grounds every verdict in a real policy.

---

## STEP 2 — Create the App
- **Studio → Create App → Chatflow** (a chat box + a visual workflow — best for a live demo).
  - *Alternative: "Agent" app type also works; Chatflow gives you a cleaner node diagram for the PPT.*

---

## STEP 3 — Build the flow (drag nodes, connect left→right)

```
[Start] → [Knowledge Retrieval] → [Agent] → [End]
```

### Node A — Start
Add input variables the reviewer fills in:
| Variable | Type |
|---|---|
| `ad_headline` | Short text |
| `ad_text` | Paragraph |
| `image_description` | Short text |
| `target_audience` | Short text |
| `advertiser` | Short text |

### Node B — Knowledge Retrieval
- **Query variable:** map to `ad_text` (+ you can concatenate `ad_headline`).
- **Knowledge:** select the *Meta Advertising Standards* KB from Step 1.
- Top K: 3. This pulls the most relevant policies for the ad.

### Node C — Agent (the brain)
- **Model:** Gemini (e.g. `gemini-2.0-flash`).
- **Strategy / Reasoning mode:** **Function Calling**.
- **Max Iterations:** 5.
- **Tools:** enable **Math** (optional, for age/number checks) and, if you want to send
  the email, the **SMTP / Email** tool. For a demo, drafting the email as text is enough.
- **Context:** insert the **Knowledge Retrieval** output (the retrieved policies).
- **Prompt / Instructions:** paste this 👇

```
You are Meta's Ad Policy Compliance Agent.

Using ONLY the retrieved Advertising Standards in the context, review the ad below.

Ad:
- Advertiser: {{advertiser}}
- Headline: {{ad_headline}}
- Text: {{ad_text}}
- Image: {{image_description}}
- Target audience: {{target_audience}}

Retrieved policies:
{{context}}

Do the following and return it clearly:
1. VERDICT: APPROVED or REJECTED
2. POLICY: the exact policy ID that applies (e.g. POL-08). If approved, write NONE.
3. REASON: one or two sentences citing the policy.
4. FIXES: 2-3 concrete, specific changes the advertiser can make (skip if approved).
5. EMAIL: a short professional email to the advertiser explaining the outcome.

Ground every decision in a retrieved policy. Do not invent policies.
```

### Node D — End
- **Output variables:** map the Agent node's output (the full verdict + email).

---

## STEP 4 — Test it live (this is your demo)
Click **Preview / Run** and paste ads from `sample_ads.csv`. Good demo sequence:

| Try | Ad | What to show |
|---|---|---|
| 1 | **AD-001** (BrightHome) | APPROVED — clean ad passes |
| 2 | **AD-005** (wine, all-ages) | REJECTED → **POL-08** (alcohol targeting) — shows nuance: same product, wrong targeting |
| 3 | **AD-006** (SlimMiracle) | REJECTED → **POL-10** — unrealistic weight-loss claims, drafts fix email |
| 4 | **AD-002** (QuickCash) | REJECTED → **POL-04** — scam / "guaranteed" claims |

Watch the flow: Knowledge Retrieval lights up → Agent reasons + calls tools → End
shows verdict + email. That step-by-step is the **ReAct loop** in action.

---

## STEP 5 — Publish & get the link
- Top-right **Publish** → **Publish as Web App** (or "Update").
- Copy the **public app URL** — this is the **Demonstration link** you submit.

---

## Mapping to the notes (say this if asked)
- **Knowledge Retrieval node** = the agent's *memory/context* (reads the contract/policy).
- **Agent node + Function Calling** = *tool use* + *reasoning*.
- **Max Iterations** = bounds the *ReAct loop*.
- **Output Variables** = the structured result (notes §5 workflow, steps 1–9).
