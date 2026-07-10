# Problem Statement — Agentic AI for Meta Platforms

## Company & Value-Chain Area
**Company:** Meta Platforms, Inc. (Facebook, Instagram, WhatsApp, Messenger)
**Value-chain stage:** **Marketing / Advertising Operations + Advertiser Customer Support**

> Advertising is Meta's core business — it generated **~98% of Meta's total revenue** (≈ $135B in 2023). Every dollar flows through one gate: the **ad review pipeline**.

## Background / Context
Before any ad goes live on Facebook or Instagram, it must be reviewed against **Meta's Advertising Standards** (prohibited content, restricted categories like alcohol/gambling/health, misleading claims, personal-attribute targeting, etc.).

Meta processes **millions of new ads every day** from ~10 million active advertisers, most of them small and medium businesses (SMBs) with **no legal or compliance team**. Today this creates two chronic pain points:

1. **For Meta (Operations):** Reviewing at this scale is expensive. A mix of automated filters + human moderators still produces **inconsistent decisions, slow turnaround, and costly appeals**.
2. **For the advertiser (Support):** When an ad is rejected, the advertiser usually gets a **vague, generic reason** ("your ad doesn't comply with our policies"). They don't know *which* rule, *why*, or *how to fix it* — so they resubmit blindly, flooding support, and often abandon the campaign (lost revenue for both sides).

## Problem Statement (clear)
> **"SMB advertisers on Meta face slow, opaque, and inconsistent ad-review outcomes. When an ad is rejected they are not told which specific policy was violated or how to fix it, leading to repeated resubmissions, high support volume, delayed campaigns, and lost ad revenue. Meta needs a way to review each ad against its Advertising Standards, deliver a clear violation-specific verdict, and automatically guide the advertiser to a compliant version — instantly and at scale."**

## Proposed Solution (one line)
An **Ad Policy Compliance Agent** that, for any submitted ad, (a) retrieves the relevant Advertising Standards, (b) reasons about whether the ad complies, (c) identifies the exact policy violated, (d) suggests concrete fixes, and (e) drafts the advertiser-facing explanation email — autonomously.

## Why Agentic AI? (justification — not just an LLM, not just automation)
A plain LLM or a rules engine is **not enough**. This problem needs an agent because it requires the four agentic capabilities from our notes working together:

| Capability | Why this problem needs it |
|---|---|
| **Goal-oriented** | The goal ("decide compliance + guide the advertiser to a fix") is fixed, but the path changes per ad. |
| **Planning / Reasoning** | It must break the task into steps: *understand ad → find applicable policy → judge → suggest fix → draft reply*. A static classifier can't reason about **novel** ad copy it has never seen. |
| **Tool use** | It must **retrieve** the live policy knowledge base (not hallucinate rules), run checks, and **draft/send** the response email — actions an LLM cannot do on its own. |
| **Memory + ReAct loop** | It observes each step's result (e.g. "found the Health policy"), then decides the next action — Reason → Act → Observe → repeat — until a grounded, defensible verdict is produced. |

**Bottom line:** A rules engine can't handle unseen, natural-language ads; a bare LLM will hallucinate policies and can't take action. An **agent** grounds its judgment in the real Advertising Standards (tool retrieval) *and* reasons + acts across multiple steps — which is exactly what turns a slow, opaque review into an instant, explainable, self-service one.

## Expected Impact
- **Advertisers:** Instant, specific, actionable feedback → faster path to a compliant, live ad.
- **Meta Operations:** Fewer human reviews, fewer blind resubmissions, lower support volume, more consistent decisions.
- **Revenue:** Ads reach "live" faster → less abandoned spend → higher advertiser retention.
