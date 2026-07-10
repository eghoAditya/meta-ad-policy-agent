# 10-Minute Presentation Script — 5 Speakers

**Deck:** `Meta_Ad_Policy_Agent.pptx` (11 slides)
**Rule met:** all 5 members speak; each part ≈ 2 minutes; total ≈ 10 minutes.
**Tip:** turn faces on, speak (don't read robotically), and keep to your time.

> Timing guide: ~150 words/minute. Each part below is ~2 minutes.

---

## 🎙️ SPEAKER 1 — Intro, Company & Problem  (Slides 1–3) · ~2:00

> **(Slide 1 — Title)**
"Hello everyone, we're Group [X]. I'm [Name], and along with my teammates I'll be
presenting our project: the **Meta Ad Policy Compliance Agent** — an agentic-AI solution
for Meta's advertising business.

> **(Slide 2 — Company)**
Our chosen company is **Meta Platforms** — the company behind Facebook, Instagram, and
WhatsApp. What's important to know is that **around 98% of Meta's revenue comes from
advertising** — that was roughly 135 billion dollars in 2023. And every single ad that
runs on Meta has to pass through one gate first: **policy review**. That review step, in
Meta's marketing and advertiser-support value chain, is exactly where we focused.

> **(Slide 3 — Problem)**
So what's the problem? Meta receives **millions of new ads every day** from about **10
million advertisers**, and most of them are small businesses with no legal or compliance
team. Today, when an ad gets rejected, the advertiser just receives a **vague message** —
'your ad doesn't comply with our policies.' They're not told **which** policy they broke,
or **how** to fix it. So they resubmit blindly, support gets flooded, campaigns get
delayed, and both the advertiser and Meta lose ad revenue. The need is clear: review each
ad, give a **policy-specific verdict**, and **guide the fix** — instantly and at scale.
I'll hand over to [Speaker 2] to explain our approach."

---

## 🎙️ SPEAKER 2 — Why Agentic AI & Architecture  (Slides 4–5) · ~2:00

> **(Slide 4 — Why Agentic AI)**
"Thanks [Speaker 1]. The natural question is: why does this need an **AI agent** — why not
a simple solution? Well, a **rules engine** can't handle brand-new, natural-language ad
copy it has never seen. And a **plain LLM** on its own will confidently **hallucinate
policies** and can't actually take any action. What this problem really needs is an
**agent** — something that can **reason** about a new ad, **ground** its judgment in the
real policy book, and then **act** on it. That's the combination of goal-orientation,
planning, tool-use, and the reasoning loop we studied.

> **(Slide 5 — Architecture)**
Here's how our solution works. An ad comes in. First, a **Knowledge Retrieval** step pulls
the relevant policies from Meta's Advertising Standards. Then the **Agent**, powered by
Google Gemini, reasons about whether the ad complies. It uses two tools: one to
**search the advertising standards**, so every verdict is grounded in a real policy, and
one to **draft the advertiser email**. The output is a complete package — a verdict, the
exact policy, concrete fixes, and a ready-to-send email. And crucially, the agent
**loops** — Reason, Act, Observe, repeat — until it reaches a grounded decision. That
'ReAct' loop is what makes it a true agent and not just a chatbot. Over to [Speaker 3] for
our data and tech."

---

## 🎙️ SPEAKER 3 — Data & Tech Stack  (Slides 6–7) · ~2:00

> **(Slide 6 — Data)**
"Thank you. Since real Meta advertising data is private, we **generated synthetic data**
for this project. Two pieces. First, a **knowledge base of 13 Advertising Standards
policies** — covering prohibited categories like scams, illegal products, and personal-
attribute targeting, and restricted categories like alcohol, gambling, and weight-loss
claims. Second, a **test set of 18 sample ads** — a balanced mix of compliant and
violating ads, and each one **labeled with the correct verdict and policy**. We used this
data both to **build** the agent and, importantly, to **measure how accurate** it is.

> **(Slide 7 — Tech Stack)**
On the technology side, we kept it clean and modern. **Google Gemini** is the LLM — the
brain that reasons about each ad. **LangChain** is where we define the agent's **tools**
using the '@tool' decorator. **LangGraph** — specifically its 'create_react_agent'
function — runs the **ReAct loop** that manages the reasoning and memory. And finally,
**Streamlit** gives us a clean web interface and a public link for the demo. So it's
Gemini plus LangChain plus LangGraph plus Streamlit — a lightweight but production-style
agent stack. Now [Speaker 4] will show it running live."

---

## 🎙️ SPEAKER 4 — Live Demo  (Slide 8) · ~2:00

> **(Slide 8 — Demo. App already open, key already entered.)**
"Thanks [Speaker 3]. Let me show you the agent in action. This is our live app.

**(Run AD-001)** First, a clean home-decor ad. I'll click Review… and the agent retrieves
the policies, reasons, and returns **APPROVED** — it complies with the standards.

**(Run AD-005)** Now something subtle: the exact same wine ad, but targeting **all ages**
instead of 21-plus. Watch — the agent catches it and returns **REJECTED under POL-08**,
the alcohol targeting rule. Same product, wrong targeting — and it knows the difference.

**(Run AD-006)** Here's a classic bad ad: 'Lose 10 kilos in 3 days, clinically proven.'
The agent flags it as **REJECTED under POL-10**, the health and weight-loss policy, and —
this is the key part — it **drafts a professional email** to the advertiser explaining
exactly what's wrong and how to fix it.

**(Optional AD-002)** And a scam ad — 'earn 5000 dollars a day, guaranteed' — **REJECTED
under POL-04**.

So in seconds, the agent does what used to take a human reviewer plus a back-and-forth
support thread. [Speaker 5] will walk through our results and impact."

---

## 🎙️ SPEAKER 5 — Results, Impact & Close  (Slides 9–11) · ~2:00

> **(Slide 9 — Results)**
"Thank you. So how well does it actually work? We ran the agent against our labeled test
set. It got **6 out of 6 verdicts correct** — every approve-versus-reject decision was
right — and **5 out of 6 exact policy matches**. The one variance was actually an ad that
broke **two** policies at once, and the agent still cited a valid one. And every single
decision is **grounded in a retrieved policy**, so it's fully **explainable** — not a
black box.

> **(Slide 10 — Impact)**
What's the impact for Meta? For **advertisers**, instant, specific feedback means a much
faster path to a live, compliant ad. For **Meta's operations**, it means fewer manual
reviews, fewer blind resubmissions, and lower support volume. It brings **consistency** —
the same policy applied the same way every time. And ultimately it protects **revenue**,
because ads go live faster and advertisers don't abandon their campaigns.

> **(Slide 11 — Summary)**
To wrap up: we identified a real bottleneck in Meta's advertising value chain, justified
why it needs an **agentic** solution, generated the data, and built a **working, validated
prototype**. You can try it yourself at our demo link on screen. Thank you all for
watching — we're happy to take any questions."

---

## ⏱️ Quick timing check
| Speaker | Slides | Time |
|---|---|---|
| 1 | 1–3 | 2:00 |
| 2 | 4–5 | 2:00 |
| 3 | 6–7 | 2:00 |
| 4 | 8 (demo) | 2:00 |
| 5 | 9–11 | 2:00 |
| **Total** | 11 | **~10:00** |

**If running long:** trim Speaker 4's optional AD-002 and shorten Speaker 5's impact bullets.
