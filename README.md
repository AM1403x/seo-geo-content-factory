# CFO Silvia Content Factory

A 10-agent SEO/GEO content pipeline that produces 10 data-driven personal finance articles per day, each with inline SVG visualizations, for [cfosilvia.com](https://cfosilvia.com).

Runs entirely inside Claude Code on a Claude Max subscription. No external APIs beyond two pip packages.

## What it does

You say "Run today's batch" and the system:

1. Reads today's content calendar (10 articles on market days, 6 on weekends)
2. Runs dedup checks (keyword match, semantic similarity, topic rotation)
3. Processes each article through a 10-agent pipeline with 3 automated checks
4. Outputs finished articles with inline SVG visualizations, rendered PNGs, and JSON-LD metadata
5. Picks the best article for daily X posting

## The pipeline

```
CONTENT CALENDAR + DEDUP
  |
  v
Agent 1:  RESEARCHER          — Web search for verified data with sources
Agent 2:  RESEARCH AUDITOR    — Cross-validates every data point
Agent 3:  WRITER              — Silvia voice, variant rotation (A/B/C/D)
Agent 4:  WRITE-UP AUDITOR    — 30-point checklist (humanizer + SEO/GEO + formatting)
Agent 5:  SIMPLIFIER          — Grade 8 readability, inline term definitions
  |
CHECK 1:  Post-Simplifier Scan (Python regex — banned words, em dashes, formatting)
  |
Agent 6:  FACT CHECKER         — Independent verification via web search
  |
CHECK 2:  Compliance Scan (Python regex — no buy/sell/hold advice)
  |
Agent 7:  VIZ STRATEGIST       — Reads article, identifies 2-3 viz slots
Agent 8:  VIZ CRAFTSMAN        — Builds production SVGs one at a time
Agent 9:  VIZ DESIGN CRITIC    — 20-point quality audit, loops with Craftsman
Agent 10: VIZ INTEGRATOR       — Places visuals with lead-ins and interpretations
  |
CHECK 3:  Post-Viz Scan (Python regex — checks only Integrator-added text)
  |
  v
OUTPUT: article.md + SVGs + PNGs + meta.json
```

## Article types

| Type | SEO/GEO | Daily count | Word target |
|------|---------|-------------|-------------|
| Ticker analysis | SEO-primary | 3 | 800-1,500 |
| How-to guide | SEO-primary | 2 | 1,200-2,000 |
| Event scenario | GEO-primary | 2 | 1,200-2,000 |
| Comparison | SEO-primary | 1 | 600-1,000 |
| Investor breakdown | GEO-primary | 1 | 600-1,000 |
| Earnings recap | GEO-primary | 1 | 800-1,500 |

## Requirements

- Claude Code on a Claude Max account (this IS the system)
- Python 3.13+
- `pip install sentence-transformers playwright && playwright install chromium`

No OpenAI, no X API, no Slack, no Google APIs, no paid embedding services.

## Project structure

```
silvia_factory/
  config.py               — Constants, paths, thresholds
  main.py                 — Pipeline orchestrator (13-step state machine)
  calendar_builder.py     — Monthly content calendar generator
  refresh.py              — Freshness updater for stale articles
  review.py               — Manual approval workflow (approve/reject/publish)
  skill_sync.py           — Validates skills are reflected in prompts + checks
  skills/                 — Authoritative reference documents (source of truth)
    content-factory-spec-v4.md  — Master spec (pipeline, article types, dedup)
    humanizer-v3.md             — 56 anti-AI patterns, banned lists, auditor checklist
    article-visualizer.md       — 4-agent viz pipeline, SVG rules, 20-point audit
  prompts/                — 10 agent prompt files (derived from skills)
  checks/                 — 3 Python regex check scripts (derived from skills)
  db/                     — SQLite schema + init
  dedup/                  — Embedding, fingerprinting, rotation engine
  viz/                    — Playwright SVG-to-PNG renderer + JSON-LD schemas
  keywords/               — 500+ personal finance keywords with volumes
  output/                 — Daily output (YYYY-MM-DD/article-slug/)
  logs/                   — Pipeline run logs
  examples/               — Gold-standard sample articles
```

## Quick start

```bash
cd ~/silvia_factory

# Initialize the database
python3 db/init_db.py

# Build this month's content calendar
python3 calendar_builder.py 2026 4

# Run today's batch (articles land as pending_review)
python3 main.py

# Run a single article
python3 main.py --article <calendar_id>

# Refresh stale high-traffic articles
python3 refresh.py batch --max 10
```

## Review and approval

Articles are NOT auto-published. After a batch runs, every article is marked `pending_review`. Nothing goes live until you approve it.

```bash
# See what's pending
python3 review.py

# Review a specific date
python3 review.py --date 2026-04-01

# Approve or reject individual articles
python3 review.py --approve ba-ticker-analysis --notes "Good to go"
python3 review.py --reject fed-rate-cuts --notes "Needs updated Fed data"
python3 review.py --revise lly-ticker --notes "Fix the catalyst section"

# Approve all at once
python3 review.py --approve-all

# Publish approved articles to the database (makes them live)
python3 review.py --publish
```

The daily workflow:
1. `python3 main.py` — generates 10 articles
2. Review the output at `output/YYYY-MM-DD/preview.html`
3. `python3 review.py --approve-all` (or approve individually)
4. `python3 review.py --publish` — registers in DB, ready for WordPress

## Output per article

```
output/YYYY-MM-DD/article-slug/
  article-slug.md           — Finished article with inline SVGs
  article-slug-viz-1.svg    — Standalone SVG
  article-slug-viz-1.png    — Rendered PNG (700x400)
  article-slug-viz-2.svg
  article-slug-viz-2.png
  article-slug-meta.json    — Title, slug, keywords, FAQ schema, Article schema
  work/                     — Intermediate pipeline artifacts
```

## Skills (authoritative references)

The `skills/` directory contains the three reference documents that define how the system works. These are the source of truth. Agent prompts and check scripts are derived from them.

```
skills/content-factory-spec-v4.md   → Researcher, Research Auditor, Fact Checker, Compliance Scan
skills/humanizer-v3.md              → Writer, Write-up Auditor, Simplifier, Post-Simplifier Scan
skills/article-visualizer.md        → Viz Strategist, Viz Craftsman, Viz Design Critic, Viz Integrator
```

When the pipeline runs, each agent prompt is automatically enriched with its corresponding skill file as a reference appendix. If the prompt and skill conflict, the skill wins.

After updating a skill file, run the sync validator:

```bash
python3 skill_sync.py
```

This checks that banned words, color palettes, and key elements from each skill are properly reflected in the prompts and check scripts.

## Voice

Silvia talks like a sharp CFO over coffee. Lead with the number. Then the "so what" in one sentence. Short paragraphs. Vary the rhythm. Use "you" and "your." Have a take.

## Anti-AI detection

The system applies the Humanizer v3 ruleset (56 anti-AI patterns):

- 100+ banned words (additionally, crucial, leverage, robust, navigate...)
- 50+ banned phrases ("most people don't realize", "let that sink in"...)
- 40+ banned transition openers (Furthermore, Moreover, Additionally...)
- Zero em dashes, zero exclamation marks, zero bold-header-colon lists
- 4 writer variants rotate to prevent corpus-level style detection
- Every claim attributed to a named source with date

## Formatting rules (learned from production)

These rules are enforced by CHECK 1 (post_simplifier_scan.py) and the Write-up Auditor:

- No metadata in article body (no subtitle/meta description/read time fields)
- No bold-header-colon lists (`**Label:** value` is Pattern 15, an AI tell)
- No raw URLs anywhere in the article
- No bold on opening paragraphs
- No exclamation marks
- No bold FAQ questions (use `###` headings)
- No bold sentence openers (`**Sentence.**` is banned)
- FAQ questions use `###` headings, not `**bold**`
- Sources section is 1-2 sentences naming sources, not a numbered URL list
- "Last updated" version block required within first 5 lines
- 30-40% of article sections must contain bullet or numbered lists

## SVG rendering rules (learned from production)

These rules are enforced by the Viz Design Critic (agent 09):

- Legends go on their OWN ROW below the subtitle, left-aligned at x=24
- Legend elements must be LAST in the SVG (drawn on top of grid lines/bars)
- Every legend needs a white background rect to mask grid lines
- Never place legends in the top-right overlapping the title
- All colors from the defined palette only
- Minimum font size 11px
- viewBox="0 0 700 [height]", Inter font family
- All rects rx="8" min, cards rx="12"

## Dedup system

Three checks run before any article enters the pipeline:

1. Exact keyword match (same keyword within 7 days = reject, 7-30 days = update, 30+ = new)
2. Semantic similarity (sentence-transformers, cosine > 0.92 = block, 0.85-0.92 = flag)
3. Topic rotation cooldowns (ticker: 7d, howto: 60d, scenario: 30d, comparison: 90d)

## Cost

Your Claude Max subscription + WordPress hosting. That's it.
