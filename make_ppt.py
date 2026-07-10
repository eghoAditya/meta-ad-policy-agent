"""Generate the project PowerPoint deck (Meta-branded)."""
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR

META_BLUE = RGBColor(0x00, 0x64, 0xE0)
DARK = RGBColor(0x1C, 0x2B, 0x33)
GREY = RGBColor(0x60, 0x6A, 0x70)
LIGHT = RGBColor(0xF0, 0xF4, 0xF9)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
GREEN = RGBColor(0x1B, 0x9E, 0x4B)
RED = RGBColor(0xD1, 0x33, 0x38)

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
SW, SH = prs.slide_width, prs.slide_height
BLANK = prs.slide_layouts[6]


def add_slide():
    return prs.slides.add_slide(BLANK)


def rect(slide, x, y, w, h, color):
    from pptx.enum.shapes import MSO_SHAPE
    s = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, x, y, w, h)
    s.fill.solid(); s.fill.fore_color.rgb = color
    s.line.fill.background()
    s.shadow.inherit = False
    return s


def textbox(slide, x, y, w, h, text, size=18, color=DARK, bold=False,
            align=PP_ALIGN.LEFT, font="Calibri"):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.alignment = align
    r = p.add_run(); r.text = text
    r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
    r.font.name = font
    return tb


def bullets(slide, x, y, w, h, items, size=18, color=DARK):
    tb = slide.shapes.add_textbox(x, y, w, h)
    tf = tb.text_frame; tf.word_wrap = True
    for i, it in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        lvl = 0
        if isinstance(it, tuple):
            it, lvl = it
        p.level = lvl
        r = p.add_run(); r.text = ("• " if lvl == 0 else "– ") + it
        r.font.size = Pt(size - lvl * 2)
        r.font.color.rgb = color if lvl == 0 else GREY
        r.font.name = "Calibri"
        p.space_after = Pt(6)
    return tb


def header(slide, kicker, title):
    rect(slide, 0, 0, SW, Inches(1.35), META_BLUE)
    textbox(slide, Inches(0.6), Inches(0.18), Inches(12), Inches(0.4),
            kicker, size=13, color=WHITE, bold=True)
    textbox(slide, Inches(0.6), Inches(0.55), Inches(12), Inches(0.7),
            title, size=28, color=WHITE, bold=True)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text


# ============================================================ SLIDE 1 — TITLE
s = add_slide()
rect(s, 0, 0, SW, SH, META_BLUE)
rect(s, 0, Inches(2.7), SW, Inches(0.06), WHITE)
textbox(s, Inches(1), Inches(1.5), Inches(11.3), Inches(1.2),
        "Meta Ad Policy Compliance Agent", size=44, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
textbox(s, Inches(1), Inches(2.9), Inches(11.3), Inches(0.6),
        "Agentic AI for Meta's Advertising Review Value Chain", size=22, color=WHITE, align=PP_ALIGN.CENTER)
textbox(s, Inches(1), Inches(4.6), Inches(11.3), Inches(1.4),
        "Team: [Member 1]  •  [Member 2]  •  [Member 3]  •  [Member 4]  •  [Member 5]",
        size=16, color=WHITE, align=PP_ALIGN.CENTER)
textbox(s, Inches(1), Inches(6.4), Inches(11.3), Inches(0.5),
        "Company: Meta Platforms, Inc.", size=16, color=WHITE, align=PP_ALIGN.CENTER)
notes(s, "SPEAKER 1 — see 04_Presentation_Script.md, Part 1.")

# ============================================================ SLIDE 2 — COMPANY
s = add_slide()
header(s, "SPEAKER 1  |  THE COMPANY", "Where AI Fits in Meta's Value Chain")
bullets(s, Inches(0.6), Inches(1.7), Inches(12), Inches(4.8), [
    "Meta Platforms: Facebook, Instagram, WhatsApp, Messenger",
    "~98% of Meta's revenue comes from advertising (≈ $135B in 2023)",
    "Every ad passes through one gate before going live: POLICY REVIEW",
    "Our focus in the value chain:",
    ("Marketing / Ad Operations — reviewing ads at scale", 1),
    ("Advertiser Customer Support — explaining rejections", 1),
], size=20)
notes(s, "SPEAKER 1 — Part 1 (cont.)")

# ============================================================ SLIDE 3 — PROBLEM
s = add_slide()
header(s, "SPEAKER 1  |  PROBLEM STATEMENT  [5 marks]", "Ad Review is Slow, Opaque & Inconsistent")
bullets(s, Inches(0.6), Inches(1.7), Inches(12), Inches(4.8), [
    "Millions of new ads per day from ~10M advertisers — mostly SMBs with no compliance team",
    "When an ad is rejected, the advertiser gets a VAGUE reason — not which policy or how to fix it",
    "Consequences:",
    ("Blind resubmissions → support floods", 1),
    ("Delayed campaigns → lost ad spend for advertiser AND Meta", 1),
    ("Inconsistent human decisions", 1),
    "Need: review each ad, give a policy-specific verdict, and guide a fix — instantly, at scale",
], size=19)
notes(s, "SPEAKER 1 — Part 1 (problem).")

# ============================================================ SLIDE 4 — WHY AGENTIC
s = add_slide()
header(s, "SPEAKER 2  |  WHY AGENTIC AI", "Not a Rules Engine, Not a Bare LLM")
rows = [
    ("Rules engine", "Can't handle unseen, natural-language ad copy", RED),
    ("Bare LLM", "Hallucinates policies; can't take actions", RED),
    ("AGENTIC AI", "Reasons on new ads + grounds in real policy + acts", GREEN),
]
y = Inches(1.9)
for name, desc, col in rows:
    rect(s, Inches(0.6), y, Inches(3.0), Inches(1.0), col)
    textbox(s, Inches(0.7), y + Inches(0.28), Inches(2.8), Inches(0.5), name, size=17, color=WHITE, bold=True)
    textbox(s, Inches(3.9), y + Inches(0.22), Inches(8.8), Inches(0.7), desc, size=17, color=DARK)
    y += Inches(1.2)
textbox(s, Inches(0.6), Inches(5.9), Inches(12), Inches(1.2),
        "Agent capabilities used: Goal-oriented • Planning/Reasoning • Tool-use (retrieval) • ReAct loop",
        size=16, color=META_BLUE, bold=True)
notes(s, "SPEAKER 2 — Part 2 (why agentic).")

# ============================================================ SLIDE 5 — ARCHITECTURE
s = add_slide()
header(s, "SPEAKER 2  |  THE SOLUTION", "Architecture — Retrieve → Reason → Act")
boxes = ["Submitted\nAd", "Knowledge\nRetrieval\n(Ad Standards)", "Agent\n(Gemini +\nTools)", "Verdict + Policy\n+ Fixes + Email"]
cols = [LIGHT, LIGHT, META_BLUE, GREEN]
txtc = [DARK, DARK, WHITE, WHITE]
x = Inches(0.6)
for i, (b, c, tc) in enumerate(zip(boxes, cols, txtc)):
    r = rect(s, x, Inches(2.6), Inches(2.6), Inches(1.7), c)
    tf = r.text_frame; tf.word_wrap = True; tf.vertical_anchor = MSO_ANCHOR.MIDDLE
    p = tf.paragraphs[0]; p.alignment = PP_ALIGN.CENTER
    run = p.add_run(); run.text = b; run.font.size = Pt(15); run.font.bold = True; run.font.color.rgb = tc
    if i < 3:
        textbox(s, x + Inches(2.55), Inches(2.9), Inches(0.5), Inches(0.8), "→", size=30, color=META_BLUE, bold=True)
    x += Inches(3.1)
bullets(s, Inches(0.6), Inches(4.9), Inches(12), Inches(2.2), [
    "Tools: search_advertising_standards( ) — grounds every verdict in the real policy book",
    "Tool: draft_advertiser_email( ) — writes the advertiser-facing explanation",
    "The agent loops: Reason → Act → Observe → repeat until a grounded verdict is ready",
], size=17)
notes(s, "SPEAKER 2 — Part 2 (architecture).")

# ============================================================ SLIDE 6 — DATA
s = add_slide()
header(s, "SPEAKER 3  |  DATA COLLATION  [10 marks]", "Synthetic Policy Book + Labeled Ads")
bullets(s, Inches(0.6), Inches(1.7), Inches(12), Inches(4.8), [
    "Real Meta ad data is private → we GENERATED synthetic data",
    "Knowledge base: 13 Advertising Standards policies (POL-01 … POL-13)",
    ("Prohibited: illegal, tobacco/drugs/weapons, scams, misinformation, personal attributes…", 1),
    ("Restricted: alcohol, gambling, health/weight-loss, financial, profanity, landing page…", 1),
    "Test set: 18 sample ads, each with a ground-truth verdict + policy label",
    ("Balanced mix of compliant (APPROVED) and violating (REJECTED) ads", 1),
    "Used to build the agent AND to validate its accuracy",
], size=19)
notes(s, "SPEAKER 3 — Part 3 (data).")

# ============================================================ SLIDE 7 — STACK
s = add_slide()
header(s, "SPEAKER 3  |  TECH STACK", "How It's Built")
items = [
    ("Google Gemini", "The LLM 'brain' that reasons about each ad"),
    ("LangChain (@tool)", "Defines the agent's tools — retrieval + email drafting"),
    ("LangGraph (create_react_agent)", "Runs the ReAct loop: reason → act → observe"),
    ("Streamlit", "Web-app UI + public demo link"),
]
y = Inches(1.9)
for name, desc in items:
    rect(s, Inches(0.6), y, Inches(4.2), Inches(0.9), META_BLUE)
    textbox(s, Inches(0.75), y + Inches(0.22), Inches(4.0), Inches(0.5), name, size=16, color=WHITE, bold=True)
    textbox(s, Inches(5.1), y + Inches(0.18), Inches(7.6), Inches(0.6), desc, size=16, color=DARK)
    y += Inches(1.1)
notes(s, "SPEAKER 3 — Part 3 (stack).")

# ============================================================ SLIDE 8 — DEMO
s = add_slide()
header(s, "SPEAKER 4  |  LIVE DEMO  [part of 25 marks]", "Watch the Agent Review Ads")
bullets(s, Inches(0.6), Inches(1.7), Inches(12), Inches(4.8), [
    "AD-001 — clean home-decor ad  →  ✅ APPROVED",
    "AD-005 — wine ad targeting ALL ages  →  ❌ REJECTED · POL-08 (alcohol targeting)",
    "AD-006 — 'Lose 10kg in 3 days'  →  ❌ REJECTED · POL-10 + drafted fix email",
    "AD-002 — 'Earn $5000/day, guaranteed'  →  ❌ REJECTED · POL-04 (scam)",
    "Watch live: policy retrieval → reasoning → verdict → advertiser email",
], size=20)
textbox(s, Inches(0.6), Inches(6.4), Inches(12), Inches(0.6),
        "→ Switch to the running Streamlit app now", size=18, color=META_BLUE, bold=True)
notes(s, "SPEAKER 4 — Part 4 (demo). Have the app open with the key already entered.")

# ============================================================ SLIDE 9 — RESULTS
s = add_slide()
header(s, "SPEAKER 5  |  RESULTS", "Validated Against Ground Truth")
bullets(s, Inches(0.6), Inches(1.7), Inches(12), Inches(3.4), [
    "6 / 6 correct verdicts (approve vs reject) on the tested ads",
    "5 / 6 exact policy-ID match",
    "The one variance: a multi-violation ad (scam + evasion) — agent cited a valid policy",
    "Every decision grounded in a retrieved policy — explainable, not a black box",
], size=20)
textbox(s, Inches(0.6), Inches(5.3), Inches(12), Inches(0.6),
        "Verdict accuracy: 100%  |  Policy precision: strong & defensible", size=18, color=GREEN, bold=True)
notes(s, "SPEAKER 5 — Part 5 (results).")

# ============================================================ SLIDE 10 — IMPACT
s = add_slide()
header(s, "SPEAKER 5  |  IMPACT", "Why It Matters for Meta")
bullets(s, Inches(0.6), Inches(1.7), Inches(12), Inches(4.8), [
    "Advertisers: instant, specific, actionable feedback → faster path to a live, compliant ad",
    "Meta Operations: fewer human reviews, fewer blind resubmissions, lower support volume",
    "Consistency: same policy applied the same way, every time",
    "Revenue: ads go live faster → less abandoned spend → higher advertiser retention",
], size=20)
notes(s, "SPEAKER 5 — Part 5 (impact).")

# ============================================================ SLIDE 11 — SUMMARY
s = add_slide()
rect(s, 0, 0, SW, SH, META_BLUE)
textbox(s, Inches(1), Inches(1.0), Inches(11.3), Inches(0.8),
        "Summary", size=36, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
bullets(s, Inches(2.2), Inches(2.2), Inches(9), Inches(3), [
    "Identified Meta's ad-review bottleneck in the advertising value chain",
    "Justified the need for an agentic (not rule-based, not bare-LLM) solution",
    "Generated synthetic policy data + a labeled test set",
    "Shipped a working, validated prototype agent",
], size=19)
for i in range(len(s.shapes[-1].text_frame.paragraphs)):
    for r in s.shapes[-1].text_frame.paragraphs[i].runs:
        r.font.color.rgb = WHITE
textbox(s, Inches(1), Inches(5.6), Inches(11.3), Inches(0.6),
        "Demo link: [ your-app.streamlit.app ]", size=18, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
textbox(s, Inches(1), Inches(6.4), Inches(11.3), Inches(0.6),
        "Thank you!", size=24, color=WHITE, bold=True, align=PP_ALIGN.CENTER)
notes(s, "SPEAKER 5 — Part 5 (close).")

out = "/Users/adityaishigh/Desktop/AIAgent/MetaProject/Meta_Ad_Policy_Agent.pptx"
prs.save(out)
print("SAVED:", out, "| slides:", len(prs.slides._sldIdLst))
