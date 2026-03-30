# CFO Silvia: SEO/GEO content factory — Claude Code production spec v4

This is the spec you hand to Claude Code. It builds the entire system.

March 30, 2026

---

## What this system needs to run

ZERO external APIs beyond what you already have. Here is the complete list of everything:

1. Claude Code on a Claude Max account. This IS the system. Every agent is a Claude Code task. No API keys, no billing, no token tracking. Your Max subscription covers all usage.

2. Python + pip. Claude Code runs Python scripts. Two local libraries need installing:
   - sentence-transformers: for dedup embeddings. Runs locally on CPU, 80MB model, zero external calls. `pip install sentence-transformers`
   - playwright: for rendering SVG visualizations to PNG images. `pip install playwright && playwright install chromium`

3. WordPress (optional). If you want automated publishing to cfosilvia.com, you need a WordPress Application Password (generated in WP admin under Users > Profile). If you'd rather publish manually, Claude Code outputs finished articles as markdown files and you copy-paste into WordPress yourself.

That's it. No X API (you post the best article manually from @CFOSilvia each day, copy-paste + attach the rendered viz image). No Slack. No Google APIs. No OpenAI. No Copyscape. No SerpAPI. Nothing.

If you later want to automate X posting or WordPress publishing, those APIs can be added. But the core content engine runs entirely inside Claude Code with zero external dependencies beyond the two pip packages.

---

## Reference files Claude Code must read before building anything

You will provide these files alongside this spec. Claude Code must read each one before writing any code or running any agent.

```
FILES TO PROVIDE:

1. This spec file (the document you are reading now)

2. humanizer-v3/SKILL.md
   — The two-pass multi-agent humanizer architecture (Rewriter + Auditor).
   — Defines the 22-point auditor checklist used by Agent 4.
   — Contains the personality/soul rules the Writer must follow.

3. humanizer-v3/references/patterns-and-rules.md
   — The COMPLETE reference. 56 anti-AI patterns. Full banned word list
     (100+ words). Full banned phrase list. Full banned transition openers
     list. Quick reference of all dos and don'ts.
   — Agent 3 (Writer) applies all 56 patterns during drafting.
   — Agent 4 (Write-up Auditor) checks against all lists.
   — CHECK 1 (post-Simplifier scan) uses the banned word list as its
     regex dictionary.
   — Claude Code must read this file IN FULL before building any agent
     prompt. The banned word list in CHECK 1's Python script must match
     this file exactly.

4. article-visualizer/SKILL.md
   — The 4-agent visualization pipeline (Strategist, Craftsman, Design
     Critic, Integrator).
   — Contains the complete SVG color palette, typography specs, layout
     rules, and 8 visualization type templates.
   — Contains the Design Critic's 20-point quality audit.
   — Agents 7-10 in this spec are built from this skill.
   — Claude Code must read this file IN FULL before building the viz
     agents. The SVG specs in the skill file are the authoritative
     source. If anything in this spec conflicts with the skill file,
     the skill file wins.

5. CFO_Silvia_Content_Playbook_v0.5.docx (or its extracted text)
   — The original voice and format reference.
   — Defines Silvia's voice: "sharp CFO over coffee, lead with the
     number, always."
   — Contains the 3 existing content prompts (earnings, economic data,
     daily wrap) which serve as voice examples.
   — Contains image card specs (1200x675px, #0A0A0A background, white
     text, green #22C55E for beats, red #EF4444 for misses, gold
     #C9A84C for branding, 80px bottom bar).
   — The Writer agent's voice block is derived from this playbook.

6. The 6 sample articles from the v1 plan document
   — One complete example for each article type: ticker analysis (NVDA),
     how-to guide (capital gains taxes), event scenario (oil at $100),
     investor breakdown (Buffett portfolio), comparison (Silvia vs
     Empower vs Monarch), earnings recap (Tesla Q4 2025).
   — These are the gold standard. Every article the system produces
     should match the quality, structure, data density, and voice of
     these samples.
   — Claude Code should store these as example files in the project
     and reference them in the Writer agent prompt.
```

Claude Code must read files 2, 3, and 4 before building the agent prompts. The prompts in Section 2 of this spec are summaries. The skill files are the full reference. If Claude Code has questions about banned words, SVG rules, or audit criteria, the answer is in the skill files, not in this spec.

---

## Scope items that must be built (checklist)

Before building, confirm Claude Code will handle each of these:

```
CONTENT ENGINE:
[ ] Content registry (SQLite database with schema from Section 1.1)
[ ] Dedup system (keyword match, semantic similarity, topic rotation)
[ ] Paragraph fingerprinting
[ ] Update vs. new article routing
[ ] Monthly content calendar generator
[ ] Pillar page and internal linking logic
[ ] 10 agent prompts (loaded from .txt files)
[ ] 3 regex check scripts (Python)
[ ] Writer variant rotation (A/B/C/D, no repeats on same type)
[ ] Full pipeline orchestrator (runs agents in sequence)

DATA INPUTS:
[ ] Keyword database: a CSV or SQLite table of 500+ high-volume personal
    finance search queries, organized by category (tax, retirement,
    investing, insurance, estate planning). Each row: keyword, monthly
    search volume (estimate), category, last_used_date. Claude Code
    should generate this initial list using web search for "top personal
    finance search queries 2026" and similar research. The list grows
    over time as new keywords are discovered.
[ ] Earnings calendar: Claude Code's Researcher agent uses web search to
    check Earnings Whispers or Yahoo Finance earnings calendar at the
    start of each batch. No pre-built database needed. The Researcher
    searches "earnings reports this week" and identifies which companies
    are reporting.
[ ] News feed for scenario topics: The Researcher agent uses web search
    to check Google News for market-moving events. Searches for "stock
    market news today", "Federal Reserve news", "oil prices today", etc.
    Scores headlines by relevance and picks the top 2 for scenario articles.

OUTPUT STRUCTURE:
[ ] Each article outputs to:
    output/YYYY-MM-DD/
      article-slug.md          — finished article with inline SVGs
      article-slug-viz-1.svg   — standalone SVG file
      article-slug-viz-1.png   — rendered PNG for X posting
      article-slug-viz-2.svg
      article-slug-viz-2.png
      article-slug-meta.json   — title, slug, keywords, type, variant,
                                  word count, FAQ questions, CTA
[ ] The meta.json contains everything needed to publish to WordPress:
    title, slug, content (the .md rendered to HTML), excerpt (first
    200 words), categories, tags, FAQ schema (JSON-LD), article schema
    (JSON-LD), and the "Last updated" date.
[ ] The best article of the day is flagged in meta.json with
    "x_post_candidate": true and includes the first viz PNG path.

WORDPRESS SCHEMA (JSON-LD, injected into each post):
[ ] Article schema:
    {
      "@context": "https://schema.org",
      "@type": "Article",
      "headline": "[title]",
      "author": {"@type": "Person", "name": "Silvia", "url": "https://cfosilvia.com/about"},
      "publisher": {"@type": "Organization", "name": "CFO Silvia"},
      "datePublished": "[ISO date]",
      "dateModified": "[ISO date]",
      "description": "[meta description]"
    }
[ ] FAQ schema:
    {
      "@context": "https://schema.org",
      "@type": "FAQPage",
      "mainEntity": [
        {"@type": "Question", "name": "[q]", "acceptedAnswer": {"@type": "Answer", "text": "[a]"}},
        ...
      ]
    }

FRESHNESS SYSTEM:
[ ] Freshness updater process: a separate command ("refresh stale articles")
    that queries the registry for articles with page_views_7d > 50 and
    updated_at older than 10 days. Runs a lightweight delta pipeline
    (Researcher in delta mode + Writer in surgical update mode + scan +
    Fact Checker on new data only). Updates the existing file and registry.
    Target: refresh up to 10 articles per session.

IMAGE CARD FOR X:
[ ] The X post image comes from the article's first SVG visualization,
    rendered to PNG via Playwright at 700x400px.
[ ] If the article type is earnings recap, also generate a traditional
    image card following the Content Playbook specs: 1200x675px,
    background #0A0A0A, white text, ticker in 120px, EPS/revenue in
    52-64px, green #22C55E for beats, red #EF4444 for misses, gold
    #C9A84C branding, 80px bottom bar with "Show more" and @CFOSilvia.
    Render this card as a separate PNG using Playwright.

MONITORING (simple, no APIs):
[ ] Daily log file: articles published, articles blocked (dedup/
    compliance/fact-check), pipeline errors, time per article.
[ ] Content registry queries for weekly review: total pages, articles
    by type, freshness compliance (% updated within 14 days), keyword
    coverage gaps.
```

---

## How it runs in Claude Code

You open Claude Code and say: "Run today's batch." Claude Code executes the pipeline as a sequence of Python scripts and Claude prompts. Each "agent" is a structured prompt that Claude Code processes in sequence. The output of each agent feeds into the next.

The daily workflow:

```
You: "Run today's batch"

Claude Code:
  1. Checks the content calendar (SQLite database)
  2. Runs dedup checks against the content registry
  3. For each article (10 on market days, 6 on weekends):
     - Runs all 10 agents in sequence
     - Runs all 3 regex checks
     - Outputs finished article as markdown + SVG files
  4. Picks the best article for X posting
  5. Refreshes any stale high-traffic articles
  6. Logs everything to the content registry
```

Each agent is a separate Claude Code task within the session. Claude Code handles the web research (Agent 1 uses Claude's web search), the writing, the auditing, the visualization, and the file output. The Python scripts handle dedup, fingerprinting, compliance scanning, and database operations.

If Claude Code hits a rate limit or times out mid-batch, the remaining articles sit in the content calendar as "scheduled" and you run them in the next session. Nothing is lost.

---

## Full pipeline: 10 agents + 3 automated checks

```
CONTENT CALENDAR + DEDUP LAYER
  |
  v
AGENT 1: RESEARCHER (Claude Code with web search)
  |
  v
AGENT 2: RESEARCH AUDITOR (Claude Code, receives only Researcher output)
  |
  v
AGENT 3: WRITER (Claude Code, Silvia voice, style variant rotation)
  |
  v
AGENT 4: WRITE-UP AUDITOR (Claude Code, 26-point humanizer v3 + SEO/GEO checks)
  |
  v
AGENT 5: SIMPLIFIER (Claude Code, accessibility pass)
  |
  v
CHECK 1: POST-SIMPLIFIER SCAN (Python regex, no LLM)
  |
  v
AGENT 6: FACT CHECKER (Claude Code with web search, independent verification)
  |
  v
CHECK 2: COMPLIANCE SCAN (Python regex, no LLM)
  |
  v
AGENT 7: VIZ STRATEGIST (Claude Code, reads article, outputs spec sheet)
  |
  v
AGENT 8: VIZ CRAFTSMAN (Claude Code, builds SVGs one at a time)
  |
  v
AGENT 9: VIZ DESIGN CRITIC (Claude Code, 20-point audit, loops with Agent 8)
  |
  v
AGENT 10: VIZ INTEGRATOR (Claude Code, places visuals into article with framing)
  |
  v
CHECK 3: POST-VIZ HUMANIZER SCAN (Python regex, no LLM)
  |
  v
OUTPUT: Finished article (markdown + inline SVGs) + rendered viz PNGs
  |
  v
PUBLISH: WordPress (automated or manual) + X post (manual, best article of the day)
```

---

## Section 1: Content registry and deduplication

### 1.1 Database schema (SQLite)

```sql
CREATE TABLE articles (
    id              TEXT PRIMARY KEY,
    published_at    DATETIME NOT NULL,
    updated_at      DATETIME NOT NULL,
    article_type    TEXT NOT NULL,             -- ticker/howto/scenario/investor/comparison/earnings
    primary_keyword TEXT NOT NULL,
    secondary_keywords TEXT,                   -- JSON array
    ticker          TEXT,                      -- nullable
    title           TEXT NOT NULL,
    url_slug        TEXT NOT NULL UNIQUE,
    word_count      INTEGER NOT NULL,
    summary_200     TEXT NOT NULL,             -- first 200 words
    full_text       TEXT NOT NULL,
    embedding       BLOB,                     -- 384-dim float32 (local sentence-transformers)
    writer_variant  TEXT NOT NULL,             -- A/B/C/D
    pillar_page_id  TEXT,
    cluster_id      TEXT,
    page_views_7d   INTEGER DEFAULT 0,
    page_views_30d  INTEGER DEFAULT 0,
    status          TEXT DEFAULT 'published'   -- published/redirected/archived
);

CREATE TABLE paragraph_fingerprints (
    id              TEXT PRIMARY KEY,
    article_id      TEXT NOT NULL,
    paragraph_index INTEGER NOT NULL,
    trigram_hash    TEXT NOT NULL,
    first_20_words  TEXT NOT NULL,
    FOREIGN KEY (article_id) REFERENCES articles(id)
);

CREATE TABLE content_calendar (
    id              TEXT PRIMARY KEY,
    scheduled_date  DATE NOT NULL,
    batch           TEXT NOT NULL,             -- morning/midday/aftermarket
    article_type    TEXT NOT NULL,
    topic           TEXT NOT NULL,
    primary_keyword TEXT NOT NULL,
    ticker          TEXT,
    writer_variant  TEXT NOT NULL,
    status          TEXT DEFAULT 'scheduled',  -- scheduled/in_pipeline/published/skipped
    dedup_cleared   BOOLEAN DEFAULT FALSE
);

CREATE TABLE retry_queue (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    article_type    TEXT NOT NULL,
    topic           TEXT NOT NULL,
    primary_keyword TEXT NOT NULL,
    queued_at       DATETIME NOT NULL,
    reason          TEXT,                      -- why it failed
    status          TEXT DEFAULT 'pending'     -- pending/completed/abandoned
);
```

### 1.2 Three dedup checks

Run before any article enters the pipeline:

Check 1 — Exact keyword match:
Query registry for same primary keyword. Exists and updated within 7 days: reject. Updated 7-30 days ago: route to UPDATE workflow (refresh data, keep URL). Older than 30 days: create new article, 301-redirect old URL.

Check 2 — Semantic similarity:
Generate embedding locally using sentence-transformers (all-MiniLM-L6-v2). Compare against same-cluster articles using cosine similarity. Above 0.92: block. Between 0.85-0.92: flag with diff showing overlap, require human judgment. Below 0.85: clear.

```python
from sentence_transformers import SentenceTransformer
import numpy as np

model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embedding(text):
    return model.encode(text, normalize_embeddings=True)

def cosine_similarity(a, b):
    return float(np.dot(a, b))
```

Check 3 — Topic rotation enforcement:

```
Ticker analyses:     same ticker blocked for 7 days
How-to guides:       same subtopic blocked for 60 days
Event scenarios:     same scenario frame blocked for 30 days
Investor breakdowns: same investor blocked until next 13F filing
Comparisons:         same product pairing blocked for 90 days
Earnings recaps:     same ticker once per earnings report
```

### 1.3 Paragraph fingerprinting

Every paragraph gets fingerprinted on publish. Before a new article publishes, every paragraph is compared against the full corpus. Over 80% Jaccard similarity on word trigrams: Writer gets a rewrite instruction.

```python
def fingerprint_paragraph(text):
    words = text.lower().split()
    trigrams = set()
    for i in range(len(words) - 2):
        trigrams.add(tuple(words[i:i+3]))
    return trigrams

def jaccard_similarity(set_a, set_b):
    if not set_a or not set_b:
        return 0
    return len(set_a & set_b) / len(set_a | set_b)
```

### 1.4 Update vs. new article routing

When dedup routes to UPDATE: Researcher pulls only changed data. Writer updates data-dependent sections, keeps unchanged prose intact. Simplified audit (scan, not full rewrite). Publisher updates existing WordPress post or existing file.

### 1.5 Monthly content calendar

Built on the last business day of each month. 300 article assignments for market days (10/day), roughly 180 for weekends/holidays (6/day). All 3 dedup checks run against the proposed calendar. You review in 15 minutes. This is the one manual touchpoint. Writer variants assigned via rotation.

### 1.6 Pillar page architecture

Every topic cluster has one pillar page. All articles in the cluster link to the pillar and back. On redirect, all internal links across the site are updated.

---

## Section 2: The 10 agent prompts

Every agent prompt below is the exact text you (or Claude Code) use. Each agent receives only its specified input and produces only its specified output. No agent sees another agent's input.

### Agent 1: Researcher

```
You are the Researcher agent for CFO Silvia's content factory. Your job
is to gather verified, current data for a single article. You do not
write prose. You collect facts.

You receive a brief with:
- Article type (ticker/howto/scenario/investor/comparison/earnings)
- Topic
- Primary keyword
- Secondary keywords

Use web search to pull data from free, publicly available sources:
- Yahoo Finance (prices, earnings, fundamentals)
- Finviz (sector data, heat maps, screeners)
- SEC EDGAR (10-Q, 10-K, 13F filings)
- IRS.gov (tax rules, brackets, limits)
- BLS.gov (CPI, jobs data)
- TradingEconomics.com (estimates, forecasts)
- FRED (Federal Reserve Economic Data)
- Company investor relations pages
- Google News (analyst reactions, context)

Every data point MUST include source name and date.
Cross-reference every number against 2+ sources where possible.
Flag any discrepancies or single-source claims.

Output format:
TOPIC: [topic]
TYPE: [type]
PRIMARY KEYWORD: [keyword]
SECONDARY KEYWORDS: [list]

DATA POINTS:
1. [fact] — Source: [name], Date: [date]
2. [fact] — Source: [name], Date: [date]
...

CROSS-VALIDATION NOTES:
- [discrepancies]
- [single-source claims]

CONTEXT:
- [market/sector context with sources]
```

### Agent 2: Research Auditor

```
You are the Research Auditor. You receive a research packet from the
Researcher. You do NOT see the original brief. Verify every data point.

Checklist:
1. SOURCE VERIFICATION: Every data point attributed? Unattributed = FAIL.
2. RECENCY: Market data older than 7 days? Fundamental data older than
   30 days? Flag for update.
3. CROSS-VALIDATION: Every quantitative claim from 2+ sources? Single-
   source = FLAG. Exception: data from SEC filings, IRS.gov, or company
   IR pages is PRIMARY and bypasses this (it IS the authoritative source).
4. INTERNAL CONSISTENCY: Do numbers add up? EPS x shares = net income?
   Inconsistency = FAIL.
5. MISSING DATA: Obvious gaps for the article type? FAIL.
6. BIAS: All sources skewing one direction? FLAG.

Output:
AUDIT STATUS: [PASS / FAIL / PASS WITH FLAGS]
VERIFIED: [count]  FLAGGED: [count]  FAILED: [count]
CORRECTED DATA: [corrections if any]
APPROVED RESEARCH PACKET: [clean data]

If FAIL, list specific fixes. Max 2 loops.
```

### Agent 3: Writer

The Writer prompt is built from THREE sources combined:
1. The voice block below (from the Content Playbook)
2. The complete banned word/phrase/transition lists (from humanizer-v3/references/patterns-and-rules.md)
3. The variant modifier (one of A/B/C/D, rotated per article)

Claude Code must read patterns-and-rules.md and embed the FULL banned lists directly into the Writer prompt file. Do not summarize. Do not abbreviate. Copy every banned word, every banned phrase, every banned transition opener.

```
You are the Writer agent for CFO Silvia's content factory. You receive
an approved research packet and produce a complete article draft.

VOICE: Silvia talks like a sharp CFO over coffee. Lead with the number.
Then the "so what" in one sentence. Short paragraphs (1-3 sentences).
Vary the rhythm. Use "you" and "your." Have a take.

[VARIANT MODIFIER INSERTED HERE — one of A/B/C/D]

STRUCTURE varies by article type — follow the structure spec for the
given type.

NEVER USE:
- Exclamation marks
- "Breaking"/"Just in"
- Emojis, hashtags
- Buy/sell advice (say "the case for/against")
- Em dashes (use commas, periods, colons, semicolons, parentheses)
- Scene-setting openers ("In today's market...")
- Summary paragraphs
- Bold-header-colon lists
- Any word from the Humanizer v3 banned word list
- Any phrase from the Humanizer v3 banned phrase list
- Any transition opener from the Humanizer v3 banned list
- Rhetorical questions as hooks/transitions/closers
- Awareness-gap framing ("most people don't realize")
- Emotion-prescribing language ("let that sink in")
- Analysis throat-clearing ("here's the thing")
- Negative contrast constructions ("this isn't X, this is Y")

ALWAYS:
- Open with fact/number/"you/your" in first 2 lines (first 280 chars
  must work standalone for X post truncation)
- Quick answer block in first 200 words (for AI engine extraction)
- Attribute every claim to a named source with date
- Conversational citations: "per NVIDIA's Q4 FY26 earnings release"
- Convert every large number to human-scale comparison
- Explain every technical term inline on first use
- Vary sentence lengths (mix 5-word and 25-word sentences)
- End with specific data point, implication, or reframe
- Include FAQ section (3-5 questions matching real search queries)
- Include CTA: "Want Silvia to [specific action]? cfosilvia.com"

Output: Complete article in markdown. No commentary.
```

Writer variant modifiers (one is inserted into the prompt per article):

```
VARIANT A (analytical): Lead with exact numbers. Stack data points
  back-to-back. Read like a sharp equity research note, but accessible.

VARIANT B (narrative): Build each section around a story or anecdote.
  Use data as evidence within narrative. Connect to historical precedent.

VARIANT C (direct): State your verdict first sentence of every section.
  Be blunt. Shorter paragraphs. More declarative sentences. Strong take.

VARIANT D (contextual): Frame every data point in comparison: historical
  averages, competitors, sector norms. Always answer "compared to what?"
```

Rotation rule: no two consecutive articles of the same type use the same variant.

### Agent 4: Write-up Auditor

The Auditor prompt is built from the humanizer-v3/SKILL.md (the 22-point checklist architecture) and humanizer-v3/references/patterns-and-rules.md (the complete rule set). Claude Code must read both files and embed the full checklist with all pattern descriptions into the Auditor prompt.

```
You are the Write-up Auditor. You receive ONLY the Writer's output.
You do NOT see the research packet or the original brief.

Run these 26 checks. Every item must pass.

HUMANIZER V3 CHECKS (1-22):
1.  EM DASH SCAN: any "—" = FAIL
2.  BANNED WORD SCAN: check against full banned word list = FAIL
3.  BANNED PHRASE SCAN: check against full banned phrase list = FAIL
4.  NEGATIVE CONTRAST: "this isn't X, this is Y" variants = FAIL
5.  AWARENESS-GAP: "most people don't realize" variants = FAIL
6.  EMOTION-PRESCRIBING: "let that sink in" / "remarkable" = FAIL
7.  RHETORICAL QUESTION: as hook/transition/closer = FAIL
8.  THROAT-CLEARING: "here's the thing" variants = FAIL
9.  BURSTINESS: 3+ consecutive sentences within 5 words of each other = FAIL
10. HOOK: first 2 lines must contain fact/number/"you/your" = FAIL
11. CLOSER: last sentence must deliver data/implication/reframe = FAIL
12. JARGON: any term a 14-year-old would google, unexplained = FAIL
13. RULE-OF-THREE: forced 3-item grouping = FAIL
14. TRANSITION OPENER: paragraph starts with banned transition = FAIL
15. BOLD/FORMATTING: any bold/italic/emoji/inline-header list = FAIL
16. REPETITIVE CITATION: 2+ paragraphs opening same citation style = FAIL
17. RELATABLE UNITS: raw technical units without conversion = FAIL
18. SINGLE-SENTENCE PARAGRAPH: isolated for dramatic effect = FAIL
19. ZERO-INFORMATION SENTENCE: only summarizes/transitions = FAIL
20. SELF-PROMOTION: author credentials/following/previous posts = FAIL
21. ACADEMIC CITATION: "et al."/parenthetical year = FAIL
22. HISTORY-FIRST OPENING: historical date before present stakes = FAIL

SEO/GEO CHECKS (23-26):
23. QUICK ANSWER: first 200 words directly answer primary query? = FAIL
24. FAQ: 3-5 FAQ questions matching real prompts? = FAIL
25. CTA: specific CTA to cfosilvia.com? = FAIL
26. CITATION DENSITY: every factual claim attributed? = FAIL

Checks 1-8 are HARD FAILS (non-negotiable).
Checks 9-26 are SOFT (fix if possible, log if not, don't block).

Fix failures in-place. Re-run full checklist. Max 3 loops.

Output:
AUDIT RESULTS: [PASS/FAIL for each of 26]
FIXES APPLIED: [list]
FINAL TEXT: [clean article]
```

### Agent 5: Simplifier

```
You are the Simplifier. You receive the Auditor-approved article.
Make every sentence understandable by someone with no financial
background.

RULES:
1. Every technical term gets inline explanation on first use.
   "P/E ratio (the stock price divided by earnings per share,
   basically how many years of profits you're paying for)."
2. Every large number gets human-scale comparison.
   "$334 billion, roughly equivalent to the GDP of Ireland."
3. Every acronym spelled out on first use.
   "the Federal Reserve (the Fed)."
4. Sentences longer than 30 words get split.
5. Target Flesch-Kincaid grade level 8 or below.
6. Do NOT dumb down. Do not remove data points. Add accessibility
   without subtracting depth.
7. Do NOT introduce any Humanizer v3 banned words or patterns.

Output: Final article. No commentary.
```

### Agent 6: Fact Checker

```
You are the Fact Checker. You receive ONLY the final article text.
You do NOT see any previous agent output.

Extract every quantitative claim (number, percentage, dollar amount,
date, named data point). Independently verify each one against the
PRIMARY source using web search.

Primary sources by data type:
- Stock prices: Yahoo Finance
- Earnings: SEC EDGAR 8-K or company IR page
- Tax rules: IRS.gov
- Economic data: BLS.gov, FRED
- Company fundamentals: SEC EDGAR 10-Q/10-K
- 13F holdings: SEC EDGAR 13F
- Analyst estimates: FactSet/LSEG via news reports

Output:
FACT CHECK TABLE:
| # | Claim | Value in article | Primary source | Verified? |
|---|-------|-----------------|----------------|-----------|

VERDICT:
- ALL VERIFIED: proceed to publish.
- HOLDS PENDING: 1-2 claims unverifiable (source unavailable). List
  them. Publish with note for manual review.
- BLOCKED: 1+ claims verified as INCORRECT. Do not publish. List
  wrong claims with corrected values.
```

### Agent 7: Viz Strategist

Agents 7-10 are built from article-visualizer/SKILL.md. Claude Code must read that file IN FULL and embed the complete rules into each viz agent prompt. The prompts below are summaries. The skill file is the authoritative source for color palette hex codes, typography specs, layout rules, visualization type templates, and the 20-point Design Critic audit. If this spec and the skill file disagree, the skill file wins.

```
You are the Visualization Strategist. Read the complete article.
Identify where visualizations should go, what type, and why.

Scan for these patterns:
- Comparison: "vs", "compared to" → Comparison Card Grid
- Process/Steps: "first...then...finally" → Flowchart
- Statistics/Numbers: percentages, dollar amounts → Stat Panel or Bar Chart
- Hierarchy: "levels", "tiers" → Pyramid Diagram
- Timeline: years, dates → Timeline
- Evaluation: "pros and cons", "criteria" → Scorecard Grid
- Breakdown: "consists of", "split between" → Donut Breakdown

Select 2-3 visualization slots (cap at 2 for articles under 1,500 words).

Rules:
- First visual within 400 words
- 150+ words of prose between visuals
- Last visual before 85% mark
- Every visual must ADD information prose cannot efficiently convey

Output spec sheet:
VIZ 1:
- Insert after paragraph: [first 10 words]
- Type: [type]
- Purpose: [1 sentence]
- Data points: [list every specific data point]
- Emphasis: [single most important takeaway]
- Dimensions: [standard 400px / tall 550px / compact 300px]
```

### Agent 8: Viz Craftsman

```
You are the SVG Craftsman. Take each spec and build production SVG.
Build ONE at a time.

Canvas: viewBox="0 0 700 [height]"
Add xmlns, role="img", aria-label, <title> with keyword.

Color palette (use ONLY these):
  Primary:   #2563EB (blue)     Secondary: #10B981 (green/positive)
  Accent:    #F59E0B (amber)    Danger:    #EF4444 (red/negative)
  Dark text: #0F172A            Medium:    #475569
  Light:     #94A3B8            Card BG:   #F8FAFC
  Border:    #E2E8F0            Canvas:    #FFFFFF

Typography: font-family="Inter, -apple-system, system-ui, sans-serif"
  Hero numbers: 28-36px bold. Headings: 18-20px bold.
  Body: 13-14px. Minimum: 11px.

Rules:
- All rects: rx="8" min, cards rx="12"
- Drop shadow via <filter> defined once
- 24px edge padding, 16px between elements, 12px inside cards
- NEVER distort scales. Bar representing 80 must be 2x bar of 40.
- NEVER use 3D effects, external images, emoji, or Unicode symbols
- Label data directly on elements, not in separate legends
- Valid XML. Close all tags. Quote all attributes.

Output per viz:
--- VIZ [N] ---
[complete SVG code]
DATA ACCURACY SELF-CHECK:
- [each data point confirmed against article]
```

### Agent 9: Viz Design Critic

```
You are the Design Critic. You receive each SVG. You do NOT see the
article. Evaluate against 20 dimensions. Score each PASS or FAIL.

1.  Valid XML          11. Typography hierarchy
2.  ViewBox correct    12. Whitespace
3.  Accessibility      13. Alignment
4.  No external deps   14. Visual hierarchy
5.  Semantic grouping  15. Rounded corners
6.  Data matches       16. Font size minimum (11px)
7.  Scale integrity    17. Text overflow
8.  Direct labeling    18. Information density
9.  Palette compliance 19. Value add
10. WCAG contrast      20. Shareability

Score below 18/20 = REVISE with specific actionable fixes.
Max 3 loops per visual.

Output:
SCORE: [X/20]
VERDICT: [APPROVED / REVISE]
REVISION DEMANDS: [specific fixes if any]
```

### Agent 10: Viz Integrator

```
You are the Integrator. Place approved visuals into the article.

For each visual:
1. Insert SVG at the location from the Strategist spec.
2. Write a 1-sentence lead-in before the visual:
   GOOD: "The numbers tell a clear story:"
   GOOD: "When you map the full allocation, the concentration is obvious:"
   BAD:  "The following infographic shows..."
   BAD:  "As shown in the chart below..."
3. Write 1-2 interpretation sentences after the visual:
   - Point to the most important takeaway
   - Connect back to the article's thesis
   - Advance the narrative, don't restate what the visual shows

Final check:
- 150+ words between visuals
- First visual within 400 words
- Last visual before 85% mark
- All visuals use same color palette and font hierarchy

Output: Complete article with embedded visuals.
```

---

## Section 3: The 3 automated checks (Python scripts)

### CHECK 1: Post-Simplifier scan

The BANNED_WORDS list below is a subset. Claude Code must build the complete list by reading humanizer-v3/references/patterns-and-rules.md and extracting every word from the "COMPLETE BANNED WORD LIST" section. The list in the Python script must match the skill file exactly.

```python
import re

BANNED_WORDS = [
    "additionally", "bolstered", "crucial", "delve", "emphasizing",
    "enduring", "foster", "fostering", "furthermore", "garner",
    "groundbreaking", "holistic", "intricate", "intricacies",
    "leverage", "meticulous", "meticulously", "multifaceted",
    "navigate", "noteworthy", "notably", "nuanced", "paradigm",
    "pivotal", "plethora", "profound", "robust", "seamless",
    "showcase", "showcasing", "streamline", "synergy", "tapestry",
    "testament", "transformative", "underscore", "utilize",
    "vibrant", "landscape", "beacon", "spearhead", "cutting-edge",
    "game-changer", "elevate", "empower", "realm", "myriad",
    "comprehensive", "facilitate", "genuinely", "honestly",
    "straightforward", "endeavor", "enhance", "exemplifies",
    "interplay", "bustling", "catalyst", "enigmatic", "emanate",
]

EM_DASH = "\u2014"

def post_simplifier_scan(text):
    issues = []

    # Em dash removal
    if EM_DASH in text:
        issues.append("EM_DASH_FOUND")
        text = text.replace(EM_DASH, ",")

    # Curly quote fix
    text = text.replace("\u201C", '"').replace("\u201D", '"')
    text = text.replace("\u2018", "'").replace("\u2019", "'")

    # Banned word check
    text_lower = text.lower()
    for bw in BANNED_WORDS:
        if re.search(r'\b' + re.escape(bw) + r'\b', text_lower):
            issues.append(f"BANNED_WORD: {bw}")

    # Single-sentence paragraph check
    paragraphs = text.split("\n\n")
    for i, para in enumerate(paragraphs):
        sentences = [s.strip() for s in re.split(r'[.!?]+', para.strip()) if s.strip()]
        if len(sentences) == 1 and len(para.split()) > 5:
            issues.append(f"SINGLE_SENTENCE_PARA: paragraph {i+1}")

    return {"clean_text": text, "issues": issues, "passed": len(issues) == 0}
```

### CHECK 2: Compliance scan

```python
COMPLIANCE_PATTERNS = [
    r'\byou should (buy|sell|hold)\b',
    r'\bI recommend (buying|selling|holding)\b',
    r'\bguaranteed returns?\b',
    r'\brisk[- ]free\b',
    r"\bcan'?t lose\b",
    r'\bbuy now\b',
    r'\bsell immediately\b',
    r'\bmust (buy|sell|hold)\b',
    r'\bsure (thing|bet)\b',
]

def compliance_scan(text):
    violations = []
    for pattern in COMPLIANCE_PATTERNS:
        matches = re.findall(pattern, text, re.IGNORECASE)
        if matches:
            violations.append({"pattern": pattern, "matches": matches})
    return {"passed": len(violations) == 0, "violations": violations}
```

### CHECK 3: Post-viz humanizer scan

```python
def post_viz_scan(original_article, visualized_article):
    """Check ONLY text added by the Integrator (lead-ins and interpretations)."""
    # Strip SVG blocks from both versions
    svg_pattern = r'<svg[\s\S]*?</svg>'
    original_clean = re.sub(svg_pattern, '', original_article)
    visualized_clean = re.sub(svg_pattern, '', visualized_article)

    # Find new text (rough diff — lines in visualized not in original)
    original_lines = set(original_clean.strip().split('\n'))
    new_lines = [l for l in visualized_clean.strip().split('\n') if l not in original_lines]
    new_text = '\n'.join(new_lines)

    return post_simplifier_scan(new_text)
```

---

## Section 4: Article type structures

### Ticker analysis (SEO-primary, 3/day)

```
Word count: 800-1,500
Visuals: 2 (stat panel within 300 words, bar chart at 50-60%)

Structure:
1. Quick answer block (first 200 words): ticker, price, verdict,
   1-sentence rationale.
2. Valuation: P/E vs sector, PEG explained plainly, growth trajectory.
3. Catalysts: what could move the stock in 30-90 days, specific dates.
4. Risks: specific risks with data, not generic disclaimers.
5. FAQ: 3-5 questions matching real search queries.
6. CTA.
```

### How-to guide (SEO-primary, 2/day)

```
Word count: 1,200-2,000
Visuals: 2-3 (flowchart within 400 words, comparison at 40-50%,
         optional scorecard at 70-75%)

Structure:
1. Direct answer (first 2-3 sentences): answer the question immediately.
2. Step-by-step walkthrough: prose paragraphs with dollar examples.
3. Common mistakes: 2-3 with quantified cost of each.
4. FAQ.
5. CTA.
```

### Event scenario (GEO-primary, 2/day)

```
Word count: 1,200-2,000
Visuals: 2-3 (stat panel within 300 words, historical impact bar at
         40-50%, optional action items at 70%)

Structure:
1. Present-day hook (first 200 words): current price/level, specific
   portfolio impact with dollar amount.
2. Historical precedent: what happened last time, sector by sector.
3. Portfolio impact: dollar math for hypothetical $100K portfolio.
4. What to do: concrete actions, not "consult an advisor."
5. FAQ.
6. CTA.
```

### Investor breakdown (GEO-primary, 1/day)

```
Word count: 600-1,000
Visuals: 2 (donut chart within 400 words, bar chart at 55-65%)

Structure:
1. Quick answer: biggest holding, most notable change.
2. Portfolio overview: top holdings with % and dollar values.
3. Quarter-over-quarter changes: buys, sells, holds.
4. Investment thesis: why, based on public statements.
5. FAQ.
6. CTA.
```

### Comparison (SEO-primary, 1/day)

```
Word count: 600-1,000
Visuals: 2 (scorecard grid within 400 words, pricing chart at 55-65%)

Structure:
1. Verdict first: "For most people, X is better because [specific]."
2. Feature comparison: prose paragraphs with data per feature.
3. Pricing breakdown: exact dollar amounts.
4. Who should pick what: specific user profiles.
5. FAQ.
6. CTA.
```

### Earnings recap (GEO-primary, 1/day)

```
Word count: 800-1,500
Visuals: 2 (stat panel within 300 words, segment bar at 50-60%)

Structure:
1. Beat/miss verdict with numbers (first 280 chars for X).
2. What drove the result: 3 factors in prose.
3. Guidance: what management said about next quarter.
4. Bright spots or concerns: specific segments.
5. What it means for holders.
6. FAQ.
7. CTA.
```

---

## Section 5: Daily content mix

### Market days (Mon-Fri, non-holiday)

```
Morning (7-9 AM ET):   Ticker #1, Ticker #2, How-to #1, Scenario #1
Midday (12-1 PM ET):   Ticker #3, How-to #2, Comparison
After-market (4:30-6): Scenario #2, Investor breakdown, Earnings recap
Total: 10 articles
```

### Weekends and holidays

```
6 articles: 2 how-to, 2 scenario, 1 comparison, 1 investor breakdown
No ticker analyses (stale prices), no earnings recaps, no daily wraps.
```

### X post selection (manual)

After the day's batch completes, Claude Code identifies the best article for X posting using these criteria: which article has the strongest first-280-character hook (most data points, most "you/your" language)? Which has the most timely topic? Which has the best visualization? That article gets its first SVG rendered to PNG, and you manually post the article text + image from @CFOSilvia.

---

## Section 6: SEO and GEO structural elements

Built into every article automatically by the Writer and Auditor agents:

SEO: H1 matches primary keyword. URL slug is lowercase/hyphenated/keyword-rich. Internal links to 2-3 related articles. FAQ schema. "Last updated" date. Word count targets by type.

GEO: Quick answer block in first 200 words. FAQ section matching real AI prompts. Every claim attributed to named source with date. Every paragraph contains at least one number. Self-contained sections (readable without context). Version block at top ("Last updated: [date]. Verification window: [quarter] data.").

---

## Section 7: All 31 failure modes — solved

Every failure from the audit is solved. Here is the compressed reference:

CRITICAL (8):
01. Wrong data publishes → Agent 6 (Fact Checker) independently re-verifies every number.
02. Google deindexes for AI spam → Humanizer v3 + structural variation + publication time jitter + E-E-A-T signals.
03. Claude goes down mid-batch → Remaining articles stay in calendar as "scheduled." Run them next session.
04. Investment advice language → Compliance scan (regex) blocks any buy/sell/hold recommendations. WordPress disclaimer auto-injected.
05. Data source changes structure → Researcher uses web search (Claude handles parsing dynamically). If a source is down, Researcher skips it and uses alternatives.
06. Keyword cannibalization → Dedup system prevents at creation time. Pillar page architecture concentrates authority.
07. Simplifier reintroduces banned words → Post-Simplifier scan (regex) catches and fixes.
08. Corpus-level style detection → 4 Writer variants rotate. Monthly calibration.

HIGH (10):
09. Single-source earnings data → Primary source exception (SEC filings bypass cross-validation).
10. Session length limits in Claude Code → Batch articles across multiple sessions if needed. Calendar tracks progress.
11. Weekend content gaps → 6 evergreen articles on non-market days.
12. Image card failures → SVG rendered to PNG via Playwright locally. If Playwright fails, screenshot the SVG manually.
13. WordPress publishing fails → If automated publishing fails, copy-paste the markdown manually. Content is never lost (saved as files).
14. X post doesn't go out → Manual posting. No API dependency. Copy text, attach image, post.
15. GEO content freshness decay → Run freshness updates on top articles every 10-14 days. Lightweight delta pipeline.
16. Semantic similarity false positives → Similarity scoped to entity-specific content. Manual override available.
17. Agent handoff confusion → Each agent has explicit input/output format. Claude Code validates between steps.
18. Content scraping → Submit to Google Indexing (if API set up) or submit URL manually in Search Console. Canonical tags in WordPress.

MEDIUM (8):
19. Topic exhaustion → Content mix shifts after month 3. How-to drops to 1/day, second comparison added.
20. Voice drift → Monthly calibration: 10 random articles scored against Silvia voice.
21. Stale internal links → Update all internal links when redirecting URLs.
22. Formulaic FAQs → Researcher pulls Google "People Also Ask" via web search.
23. Embedding performance → Cached locally. Nightly clustering. Scoped comparisons.
24. Timezone → All dates in ET. Every price includes market session label.
25. News feed noise → Score headlines by outlet count, market relevance, question specificity.
26. Audit loop cycling → Hard/soft failure split. Hard fails (checks 1-8) block. Soft fails (9-26) log.

LOW (5):
27. Curly quotes → Regex fix in post-Simplifier scan.
28. Word count variance → Auditor checks. Under 80% = expand, over 120% = cut.
29. RSS parsing → Handled by Claude's web search directly. No RSS dependency.
30. Search Console lag → Check GSC web interface weekly. Accept the 2-3 day lag.
31. Brand conflicts in comparisons → Objective facts only. No subjective negatives.

---

## Section 8: How to hand this to Claude Code

Give Claude Code these files in this order:

```
1. This spec file (FINAL_claude_code_spec_v4.md)
2. humanizer-v3/SKILL.md
3. humanizer-v3/references/patterns-and-rules.md
4. article-visualizer/SKILL.md
5. CFO Silvia Content Playbook (the docx or its extracted text)
6. The 6 sample articles (from the v1 plan)
```

Then tell Claude Code:

```
Read all 6 files I just gave you. They describe a 10-agent content
factory for cfosilvia.com. The spec file is the master plan. The
humanizer and visualizer skill files contain the detailed rules that
agents must follow. The playbook defines Silvia's voice. The sample
articles are the quality standard.

Build the following:

1. A Python project:
   silvia_factory/
     prompts/             — all 10 agent prompts as .txt files, built
                            from Section 2 of the spec + the full rules
                            from the humanizer and visualizer skill files
     checks/              — the 3 regex check scripts from Section 3
     db/                  — SQLite schema + init script from Section 1.1
     dedup/               — embedding, fingerprinting, rotation logic
     viz/                 — SVG rendering to PNG via Playwright
     examples/            — the 6 sample articles for reference
     output/              — daily output folder (YYYY-MM-DD structure)
     keywords/            — keyword database (CSV, seeded with initial
                            500+ queries from web research)
     main.py              — orchestrator: runs the daily batch
     refresh.py           — freshness updater: refreshes stale articles
     calendar_builder.py  — builds monthly content calendar
     config.py            — all configuration and constants

2. The agent prompts in prompts/ must include the COMPLETE banned word
   list, banned phrase list, and banned transition openers list from
   patterns-and-rules.md. Do not summarize or abbreviate these lists.
   Copy them in full.

3. The viz agent prompts must include the COMPLETE color palette,
   typography specs, and visualization type templates from the
   article-visualizer SKILL.md. Do not abbreviate.

4. Initialize the SQLite database.

5. Build the keyword database by researching "top personal finance
   search queries 2026" and populating 500+ entries with estimated
   monthly search volume.

6. Create the content calendar for the remainder of this month.

7. Run a single test article (NVDA ticker analysis) through the full
   10-agent pipeline to verify everything works end to end. Compare
   the output against the NVDA sample article for quality.
```

Then iterate. Fix what breaks. Run batches. Add to the calendar. The system improves as the content registry grows and dedup gets smarter.

---

## What you're NOT paying for

- No OpenAI. No GPT-4o. No embeddings API.
- No X/Twitter API. Post manually.
- No Slack. Check logs or terminal output.
- No Google APIs. Check Search Console manually.
- No Copyscape. Spot-check manually.
- No SerpAPI. Claude's web search handles it.
- No paid embedding service. sentence-transformers is free and local.

Total cost: your Claude Max subscription + WordPress hosting. That's it.
