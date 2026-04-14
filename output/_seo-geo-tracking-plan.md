# SEO + GEO Tracking Plan: CFO Silvia Blog (44 Articles, April 9-13, 2026)

Last updated: April 13, 2026
Owner: CFO Silvia content operations
Platform anchor: Profound (tryprofound.com) + Google Search Console + GA4 + Ahrefs
Scope: 44 newly published articles across five batches (April 9 = 12 articles, April 10 = 10, April 11 = 6, April 12 = 6, April 13 = 10)

---

## Why This Document Exists

cfosilvia.com just pushed 44 articles in five days across a very specific set of Q1 2026 stories: the Iran ceasefire oil crash, Warsh Fed nomination, Q1 bank earnings, IEEPA tariff refunds starting April 20, the $600B AI capex boom, private credit stress (BIZD), SpaceX's $1.75T S-1, the 47.6 consumer sentiment print, and the 10-year Treasury at 4.31%. Every one of those topics is a live AI search query right now. If Silvia is not in the citation set by Day 14 for at least half of them, something is broken in distribution or schema, not in the writing. This document is how we find out which.

We have two tracking problems, not one:

1. **GEO (generative engine optimization).** Are ChatGPT, Perplexity, Google AI Overviews, Claude, and Gemini citing cfosilvia.com when users ask the questions these 44 articles answer? Profound is the primary instrument here.
2. **Traditional SEO.** Are the same articles ranking on Google, drawing organic clicks, and converting to Ask Silvia sign-ups? Google Search Console, GA4, and Ahrefs are the primary instruments here.

The rhythm below treats both as the same job. An article that gets cited by ChatGPT but has no Search Console impressions is still failing. An article that gets 5,000 GSC impressions but zero AI citations is failing differently. The dashboard has to show both.

---

## Section 1: The Baseline Question — What Are We Measuring

Four KPI groups. Every one of the 44 articles gets scored against all four.

### 1A. Traditional SEO Metrics

| KPI | Source | Target by Day 30 | Target by Day 90 |
|---|---|---|---|
| Total organic impressions (all 44 URLs) | Google Search Console | 50,000 | 250,000 |
| Total organic clicks (all 44 URLs) | Google Search Console | 1,500 | 10,000 |
| Articles ranking in top 10 for any keyword | GSC + Ahrefs | 8 of 44 | 20 of 44 |
| Articles ranking in top 3 for any keyword | GSC + Ahrefs | 2 of 44 | 8 of 44 |
| Average CTR across tracked queries | GSC | 3.2% | 4.5% |
| Referring domains (fresh backlinks to these 44) | Ahrefs | 15 | 60 |
| Featured snippets won | GSC + manual check | 1 | 5 |
| Indexed URLs (of 44) | GSC Coverage | 44 | 44 |

Why these numbers: financial content with author credentials and structured data typically gets indexed in 3-10 days for established domains, hits its first impressions around Day 7, and reaches 30% of peak traffic by Day 30. For brand new articles, 250K impressions across 44 pieces by Day 90 is aggressive but realistic given the topical currency (Warsh, Iran, SpaceX IPO, tariff refunds are all high-volume queries in April 2026).

### 1B. GEO Metrics (Profound is the primary source)

| KPI | Profound metric | Target by Day 30 | Target by Day 90 |
|---|---|---|---|
| Visibility Score (% of tracked prompts where Silvia appears) | Answer Engine Insights | 8% | 22% |
| Share of Voice vs. competitors | Answer Engine Insights | 4% | 12% |
| Citation count across all tracked prompts | Answer Engine Insights | 40 | 250 |
| Sentiment score (positive share) | Answer Engine Insights | 70%+ positive | 80%+ positive |
| Unique prompts where Silvia is cited | Prompt-level view | 12 | 45 |
| AI bot crawl frequency (GPTBot, ClaudeBot, PerplexityBot, etc.) | Agent Analytics | 500 crawls | 3,000 crawls |
| On-demand retrieval bot visits (RAG-time fetches) | Agent Analytics | 50 | 400 |
| AI referral traffic (humans clicking through from AI answers) | Agent Analytics + GA4 | 100 sessions | 800 sessions |

Why these numbers: Profound's benchmark data shows a new well-optimized domain in a verticalized niche reaches a Visibility Score of 5-10% in month one, climbing to 20-30% by month three if cited content is refreshed. The AI bot crawl targets assume GPTBot and PerplexityBot hit within 48 hours of an article appearing in a new sitemap submission, which is the observed behavior when `llms.txt` is published and the site is linked from one high-authority referrer.

### 1C. Engagement Metrics (on-site, post-click)

| KPI | Source | Target |
|---|---|---|
| Average time on page (for the 44) | GA4 | 2:30+ |
| Scroll depth 75%+ rate | GA4 custom event | 45%+ |
| Internal link CTR (article -> related article) | GA4 | 18%+ |
| Ask Silvia CTA click rate (per article view) | GA4 custom event | 6%+ |
| FAQ interaction rate (expand/scroll to FAQ) | GA4 | 30%+ |
| Bounce rate (single-page sessions, non-AI referrals) | GA4 | Under 55% |

### 1D. Conversion Metrics (what actually matters)

| KPI | Source | Target by Day 30 | Target by Day 90 |
|---|---|---|---|
| Ask Silvia sign-ups attributed to the 44 articles | GA4 + app DB join | 120 | 800 |
| Newsletter subscribes from these URLs | GA4 + email platform | 300 | 2,000 |
| Assisted conversions (AI referral -> signup within 7 days) | GA4 + Profound Agent Analytics | 40 | 300 |
| Revenue attribution (if Ask Silvia tiers are paid) | Stripe + GA4 | TBD | TBD |

The conversion funnel to prove: AI citation -> article click -> scroll past 50% -> CTA click -> sign-up. Every one of those stages gets its own event.

---

## Section 2: Setting Up Tracking in Profound (Concrete Setup Steps)

The user already has Profound access and cfosilvia.com is connected. The 44 articles need to be surfaced inside Profound's tracking model in a specific order.

### Step 2.1 Confirm the domain is recognized as a Tracked Brand

- In Profound's dashboard, navigate to Answer Engine Insights -> Settings -> Brand Configuration
- Confirm `cfosilvia.com` is set as the primary owned domain
- Add known subdomains or alternative URLs (if any)
- Set brand aliases: "CFO Silvia", "Silvia", "cfosilvia.com", "Silvia Finance" (the articles use all four)
- Classify the brand category: "Personal finance / macro commentary / investment research"

### Step 2.2 Define Topics (not individual prompts — Profound groups prompts into Topics)

Create these 10 Topics in Answer Engine Insights. Each Topic will hold 20-30 tracked prompts.

| Topic | Why | Articles that map to it |
|---|---|---|
| Warsh Fed Chair Transition | Dominates news cycle April-May 2026 | `warsh-fed-pick-explained`, `how-to-read-warsh-fed-hearing`, `warsh-fed-chair-confirmation-delayed` |
| Iran Oil Ceasefire Portfolio Impact | Hot query through April | `oil-crash-portfolio-impact`, `oil-ceasefire-crash-13-percent-trade`, `oil-geopolitical-risk-premium`, `gold-defense-stocks-after-ceasefire` |
| IEEPA Tariff Refunds | Date-locked event (April 20) | `tariff-refund-guide`, `tariff-refund-stocks-ieepa-ruling-explained`, `tariff-refund-playbook-april-20`, `tariff-refund-delay-retail-scenario` |
| Q1 2026 Bank Earnings | 2-week window | `q1-2026-earnings-preview-financials`, `q1-bank-earnings-preview-jpm-bac-wfc`, `bank-earnings-preview-jpm-citi-tuesday`, `regional-vs-big-banks`, `regional-banks-kre-105-pe-rate-cut-playbook` |
| AI Capex + AI Job Displacement | Evergreen + current | `ai-capex-boom-600-billion-nvda-avgo`, `ai-job-displacement-numbers`, `ai-layoffs-million-jobs`, `ai-hiring-freeze-78000-tech-layoffs-q1`, `semiconductor-stocks-q1-2026` |
| Consumer Sentiment 47.6 Record Low | Data-point query | `consumer-sentiment-record-low`, `consumer-sentiment-47-6-record-low` |
| 10-Year Treasury Yield Strategy | Evergreen | `treasury-yield-curve-april-2026`, `reading-10-year-treasury-yield`, `dividend-stocks-rate-cut-evaluation` |
| SpaceX IPO + Private Credit Stress | Hot narrative | `spacex-ipo-175-trillion-explained`, `private-credit-stress-bizd-down-13-percent` |
| Rebalancing + Portfolio Playbooks | Evergreen how-to | `401k-rebalancing-oil-shock-q1-2026`, `portfolio-5-percent-cash-rebalance`, `rebalancing-after-whipsaw-week`, `evaluate-stock-after-geopolitical-shock` |
| Value vs Growth Rotation | Seasonal | `value-over-growth-april-2026-rotation`, `three-charts-defining-q2-2026` |

### Step 2.3 Load the tracked prompts

Profound allows 50 prompts on Lite, 100 on Growth, tailored on Enterprise. If the account is on Growth or Enterprise, load all of the below. If on Lite, start with the top 50 (marked with *).

Load these prompts through Answer Engine Insights -> Modify Prompts. The three loading methods available are: (a) auto-generate from brand config, (b) manual upload (CSV), (c) pull from Prompt Volumes. Use **manual upload via CSV** for control, then layer in Prompt Volumes suggestions once the baseline is captured.

**Warsh Fed (5 prompts):**
- * Who is Kevin Warsh and what will he do as Fed Chair
- * When is the Warsh Senate confirmation hearing
- * What is the market expecting from Warsh as Fed Chair
- How will a Warsh Fed change mortgage rates
- What is the short duration trade under Warsh

**Iran / Oil (6 prompts):**
- * What happens to oil stocks after the Iran ceasefire
- * Should I sell energy stocks after the 14% oil crash
- * Is the Iran ceasefire oil trade over
- Brent crude forecast after Iran ceasefire
- What to do with gold after Iran ceasefire
- Defense stocks sell signal after Iran

**Tariff Refunds (6 prompts):**
- * CBP IEEPA refund process explained
- * Who qualifies for tariff refunds April 2026
- * Which stocks benefit from tariff refunds
- IEEPA Phase 1 retailer impact Walmart Target Costco
- How to file a CAPE claim for tariff refund
- When will tariff refunds actually arrive

**Bank Earnings (6 prompts):**
- * JPMorgan Q1 2026 earnings preview
- * Should I buy regional banks before earnings
- * Bank of America vs Wells Fargo Q1 earnings
- What is a NII guide in bank earnings
- KRE vs XLF YTD comparison
- Regional bank CRE exposure Q1 2026

**AI + Jobs (6 prompts):**
- * NVIDIA AVGO AI capex breakdown 2026
- * How many jobs has AI actually eliminated in 2026
- * AI hiring freeze tech layoffs Q1 2026
- Semiconductor sector Q1 2026 position sizing
- Hyperscaler capex $600 billion what does it mean
- Staffing stocks avoid AI layoffs

**Consumer Sentiment (3 prompts):**
- * Michigan consumer sentiment 47.6 record low meaning
- * Is record low sentiment a buy signal
- Consumer sentiment sector playbook

**Treasury + Dividends (5 prompts):**
- * How to read the 10 year Treasury yield
- * 2s10s yield curve April 2026
- * Are dividend stocks worth it at 4.31% Treasury yield
- 3 to 5 year Treasury ladder strategy
- Dividend Aristocrats vs bonds 2026

**SpaceX + Private Credit (4 prompts):**
- * SpaceX IPO S-1 filing what retail investors need to know
- * SpaceX $1.75 trillion valuation fair or rich
- Is BIZD private credit stress contagious
- Blue Owl BDC decline reasons

**Rebalancing (5 prompts):**
- * How to rebalance 401k after oil shock
- * Portfolio 5% cash rebalance math
- How to evaluate a stock after a geopolitical shock
- Tax-efficient rebalancing after volatility
- When to rebalance across accounts

**Rotation + Market State (4 prompts):**
- * Value vs growth rotation April 2026
- * S&P 500 6886 week ahead
- Q2 2026 three charts to watch
- Q1 earnings season themes

That is 50 high-priority prompts (all marked *). The remaining 30 fill in if the plan tier allows.

### Step 2.4 Tag prompts for dashboard filtering

In Profound, tags sit alongside Topics as a second axis. Apply these tags to every prompt so we can filter the dashboard by intent:

- `#bottom-of-funnel` — buy/sell, "should I"
- `#top-of-funnel` — "what is", "explain"
- `#date-locked` — tied to a dated event (April 20 refunds, April 16 hearing)
- `#evergreen` — topic that does not decay
- `#high-commercial-intent` — queries where a reader is deciding to act

### Step 2.5 Set up the competitor set

Answer Engine Insights lets you define a Competition set that shows up in Share of Voice comparisons. Add these, which are the realistic competitive set for what cfosilvia.com publishes:

| Competitor | Why they're in the set |
|---|---|
| Citrini Research (citriniresearch.com) | Thematic macro + equity, Substack, overlapping readership |
| Stratechery (stratechery.com) | Tech/macro, high AI citation share |
| The Transcript (thetranscript.com) | Earnings call digest, Q1 earnings coverage overlap |
| Bespoke Investment Group (bespokepremium.com) | Sentiment + macro charts |
| Apollo Academy / Torsten Slok (apolloacademy.com) | Macro commentary, high institutional SOV |
| Morning Brew (morningbrew.com) | High-volume financial content, AI citation incumbent |
| The Daily Upside (thedailyupside.com) | Free newsletter, similar reader |
| Yahoo Finance (yahoo.com/finance) | Default AI citation anchor |
| CNBC (cnbc.com) | Default AI citation anchor for breaking news |
| Forbes (forbes.com) | Top-3 ChatGPT cited domain at 1.1% share |
| Investopedia (investopedia.com) | Evergreen topic authority |
| Bloomberg (bloomberg.com) | High-authority paywalled peer |

This set is a mix of direct voice competitors (Citrini, Stratechery, Bespoke, Apollo), tactical competitors (Morning Brew, Daily Upside), and citation incumbents (Yahoo, CNBC, Forbes, Investopedia, Bloomberg). We want to beat the voice competitors on SOV and steal citation share from the incumbents on niche queries.

### Step 2.6 Configure alerts

Profound supports alerting via Slack (Enterprise) or email. Set these five alerts:

1. **New citation alert** — fire when cfosilvia.com is cited in any tracked prompt across any platform. Daily digest if Growth, real-time if Enterprise.
2. **Competitor surge alert** — fire when any competitor jumps >5% in SOV week-over-week on a topic where we are also tracking.
3. **Negative sentiment alert** — fire immediately if sentiment for Silvia drops below neutral on any tracked prompt.
4. **Visibility drop alert** — fire if Visibility Score drops >20% week-over-week on a priority topic.
5. **Bot anomaly alert (Agent Analytics)** — fire if GPTBot or ClaudeBot crawl rate drops to zero for 48 hours (signals sitemap or robots issue).

### Step 2.7 Build two custom dashboards in Profound

**Dashboard A: "Batch Performance Apr 9-13"**

One row per Topic (10 rows). Columns: Prompts tracked, Visibility Score, SOV, Citations This Week, Citations Last Week, Delta, Top Competitor, Our Highest-Citing Article. Filter pinned to the `#high-commercial-intent` tag.

**Dashboard B: "Agent Analytics Health"**

- GPTBot crawl rate over 30 days (line)
- ClaudeBot crawl rate over 30 days (line)
- PerplexityBot crawl rate over 30 days (line)
- Google-Extended crawl rate over 30 days (line)
- On-demand retrieval visits heat-mapped by URL (table of 44 articles, sorted by retrieval count)
- AI referral sessions per source (bar, by platform)

### Step 2.8 Pull in Prompt Volumes data

After 10 days of tracking the 50 prompts above, open Prompt Volumes and look at what else is actually being asked. Profound surfaces real ChatGPT search data. Use this to:

- Remove any prompt where real search volume is under 50/month (we wasted a slot)
- Add any prompt related to our 10 Topics that is being asked >500/month that we missed
- Feed the top 20 Prompt Volumes into the April refresh cycle as content prompts

---

## Section 3: Traditional SEO Tracking (Complementary to Profound)

Profound does not replace Search Console, Ahrefs, or GA4. It sits on top of them. Here is what to set up beyond Profound.

### 3.1 Google Search Console

1. Confirm `cfosilvia.com` is verified in GSC (both `https://cfosilvia.com` and the `sc-domain:cfosilvia.com` property, so all subdomains are covered).
2. Submit two sitemaps: the default XML sitemap and a news sitemap if the publisher has one.
3. Submit the 44 URLs via URL Inspection -> Request Indexing. Batch this using the URL Inspection API if >20 URLs (manual UI limits at 10/day).
4. Set up URL inspection monitoring — a simple script that calls the Inspection API weekly for all 44 URLs and logs indexing state.
5. Pin a Search Analytics saved filter: Page contains any of the 44 slugs. Check daily for first 14 days, weekly thereafter.
6. Enable email notifications for Coverage errors, Manual Actions, Security issues, Core Web Vitals.

### 3.2 Google Analytics 4

Create these custom events. Every one of them needs to be configured as a conversion or micro-conversion:

| Event | Trigger | Parameter |
|---|---|---|
| `article_scroll_50` | User scrolls past 50% of article height | article_slug |
| `article_scroll_75` | User scrolls past 75% | article_slug |
| `article_complete` | User reaches FAQ or Sources section | article_slug |
| `ask_silvia_cta_click` | Click on "Ask Silvia" CTA before Sources | article_slug, position (inline/sticky/footer) |
| `ask_silvia_signup_complete` | User completes Ask Silvia registration | source_article, attribution_window |
| `newsletter_subscribe` | Newsletter form submission | source_article |
| `faq_expand` | User clicks/scrolls to an FAQ question | article_slug, question_index |
| `internal_link_click` | Click from one Silvia article to another | from_slug, to_slug |
| `ai_referral_landing` | Session with referrer matching ChatGPT/Perplexity/Gemini/Claude UTM patterns | ai_source |

Create a GA4 Audience: "Read any Apr 9-13 article" using Page path matches regex `oil-crash|warsh-fed|tariff-refund|q1-earnings|ai-capex|consumer-sentiment|treasury-yield|spacex-ipo|private-credit|rebalancing|value-over-growth` (etc., covering all 44 slugs).

Create a GA4 exploration report: "Attribution path for Ask Silvia signups" using Conversion path report filtered to the above audience.

### 3.3 Bing Webmaster Tools

Mirror the GSC setup. Bing's crawler (bingbot) is also the source for ChatGPT Search and Copilot retrieval, so indexing in Bing is more important for GEO than many operators realize. Bing also has an IndexNow endpoint that pushes new URLs within minutes.

- Verify cfosilvia.com in Bing Webmaster
- Submit the sitemap
- Enable IndexNow and add a WordPress/Next.js plugin (or server-side hook) that pings IndexNow on publish
- Submit the 44 URLs via URL submission tool (up to 10,000/day allowed, so batch all 44 at once)

### 3.4 Backlink Monitoring (Ahrefs)

- Set up a fresh project for `cfosilvia.com`
- Create a monitoring alert: "New referring domain" — email daily
- Create a monitoring alert: "Lost backlink" — email daily
- Add Citrini, Stratechery, The Transcript, Bespoke, Apollo, Morning Brew, Daily Upside as tracked competitors
- Save a Site Explorer view pinned to the 44 URLs (one-click list view of backlinks to any of them)
- Pull a Content Gap report weekly: keywords our competitors rank for that we don't

If the budget does not support Ahrefs, Semrush integrates natively with Profound (Semrush-inside-Profound). That is the lower-friction path — keyword research and backlink monitoring show up in the same dashboard as GEO metrics. This is the recommended stack if the user is choosing one.

### 3.5 Core Web Vitals

Poor Core Web Vitals will tank both traditional SEO rankings and citation authority (AI crawlers deprioritize slow pages). Set up:

- PageSpeed Insights API weekly run for all 44 URLs (simple script, logs CLS/LCP/INP/FCP to a CSV)
- Chrome UX Report (CrUX) data via the CrUX API — origin-level and URL-level
- Real User Monitoring via GA4's built-in Web Vitals collection
- Alert: if p75 LCP >2.5s or CLS >0.1 on any article URL, file an engineering ticket within 48 hours

---

## Section 4: GEO-Specific Tactics (What To Do To Get Cited)

Four moves. Do all of them in the first 14 days.

### 4.1 Schema markup priorities (order of ROI)

Add in this order. Each is a ship-today task.

**Priority 1: Article schema (all 44 URLs)**

JSON-LD embedded per article. Fields that matter: `headline`, `datePublished`, `dateModified`, `author` (with `Person` sub-type and a `sameAs` array pointing to Silvia's LinkedIn/X/personal site), `publisher` (with `Organization` and logo), `mainEntityOfPage`, `image`, `keywords`, `wordCount`, `articleBody` (or `description` if articleBody is too long). `dateModified` gets updated every time the article gets refreshed — this is the single biggest freshness signal for AI citation.

**Priority 2: FAQPage schema (all 44 URLs)**

Every article has a `## Frequently Asked Questions` section with 3-5 `### Question?` sub-headings. Serialize these as `FAQPage` JSON-LD. Profound's citation pattern research shows FAQ schema is the highest-performing structured data type for AI search, and chatGPT pulls FAQ blocks directly into responses for commercial-intent queries.

**Priority 3: BreadcrumbList schema (all 44 URLs)**

`Home > Blog > [Category] > [Article Title]`. Helps AI models understand site structure and improves click-through in Google AI Overviews.

**Priority 4: HowTo schema (selective, ~12 of 44)**

Articles with step-based structure: `how-to-read-warsh-fed-hearing`, `how-to-read-10-year-treasury-yield`, `401k-rebalancing-oil-shock-q1-2026`, `portfolio-5-percent-cash-rebalance`, `rebalancing-after-whipsaw-week`, `evaluate-stock-after-geopolitical-shock`, `tariff-refund-playbook-april-20`, `dividend-stocks-rate-cut-evaluation`, `monday-april-13-checklist`, `oil-geopolitical-risk-premium`, `reading-10-year-treasury-yield`. Each gets a `HowTo` type with `HowToStep` items mapping to the article's numbered sections. Google deprecated the HowTo rich result in 2023 but LLMs still parse the markup heavily.

**Priority 5: `sameAs` and `mentions` (entity optimization)**

Inside Article schema, populate `mentions` with every ticker and company named in the article. Example from `ai-capex-boom-600-billion-nvda-avgo`:

```
"mentions": [
  { "@type": "Organization", "name": "NVIDIA", "sameAs": "https://www.wikidata.org/wiki/Q182477" },
  { "@type": "Organization", "name": "Broadcom", "sameAs": "https://www.wikidata.org/wiki/Q636168" },
  { "@type": "Organization", "name": "Alphabet", "sameAs": "https://www.wikidata.org/wiki/Q20800404" }
]
```

This is the single biggest entity-optimization move. AI models use `sameAs` Wikidata links to disambiguate which entity is meant. Silvia articles mention tickers constantly, so this has outsized impact.

### 4.2 `llms.txt` and `robots.txt`

- Add a root-level `/llms.txt` (and `/llms-full.txt`) declaring the canonical URLs AI crawlers should prioritize. Use the `llms.txt` spec (llmstxt.org). List the 44 articles plus the top 20 pillar pages.
- Keep `robots.txt` permissive for GPTBot, ClaudeBot, PerplexityBot, Google-Extended, BingBot, MSN. Do not block any of these. Some Silvia operators reflexively block `CCBot` (Common Crawl) — do not block it, because Common Crawl feeds multiple LLM training and retrieval pipelines.
- Verify `Crawl-delay` is not set aggressively (should be 0 or omitted for AI bots).

### 4.3 Citation-worthy content patterns (what AI actually pulls)

Profound's research on 27M citations shows AI citations cluster around these content shapes. The 44 articles already follow most of these. Enforce them in refreshes.

- **Exact numbers with a source name** — "Michigan sentiment hit 47.6, the lowest reading in history." This is already the Silvia voice.
- **Dated events** — "CBP Phase 1 refund window opens April 20." Include exact dates in H2 headings where relevant.
- **Named individuals with role + quote** — "Kevin Warsh's April 16 Senate hearing" — AI models use the name + date + role as a query-matching feature.
- **Comparison tables** — tables with rows of comparable data points are parsed and quoted directly. All 44 articles have at least one `<table>` — verify every table has `<thead>` and `<tbody>` tags (already passing per QA audit).
- **Definition-lead sentences** — `[Entity] is a [category] that [differentiator]`. Silvia voice already leans this way; explicit pattern enforcement in the Writer prompt will increase citation rate further.
- **Visual data** — the inline SVG charts each article carries help because AI models now parse image alt text and caption context. Verify every SVG has a descriptive `<title>` and `<desc>` tag inside the SVG. This is a 20-minute fix across 44 files that materially raises extraction likelihood.

### 4.4 Freshness signals

AI models re-score pages by recency. Two moves.

- **Last updated field** — every article has `Last updated: April [N], 2026` on line 2. Also update `dateModified` in Article schema every time the article is refreshed.
- **Quarterly refresh pipeline** — `refresh.py batch --max 10` is already in the Silvia factory. Schedule: (a) re-run on any article older than 60 days that has organic traffic, (b) refresh all date-locked articles the week after their event (April 20 tariff refund articles get refreshed April 27). Profound's guide recommends updating 10-15% of page content regularly — the Silvia refresh flow does exactly that.

### 4.5 Prompt engineering for AI visibility (what external prompts should route to Silvia)

This is the overlooked one. To get cited by AI models, we need to make the brand appear in an initial training signal and then retrieval. The retrieval half is schema + freshness. The training signal half is off-page: Reddit, Substack, X, Wikipedia peripheral mentions, LinkedIn.

Specific tactics for the 44-article set:

- **Reddit** — Perplexity cites Reddit 46.7% of the top-10 source share and Google AIO cites it 21%. For each high-commercial-intent article, find the most relevant subreddit (r/investing, r/personalfinance, r/stocks, r/SecurityAnalysis, r/FINRA) and post a top-level comment that summarizes the article's key number and cites Silvia by name. Do not spam; participate.
- **Substack notes** — Silvia already has a presence here; a Substack Note for each of the 10 Topics pushes recency signal.
- **Wikipedia adjacency** — do not edit Wikipedia directly, but the mentioned entities (Warsh, Kevin; Bessent, Scott; IEEPA; BIZD etf) should have Wikipedia pages where the `External links` or `References` eventually accumulate cfosilvia.com links naturally as the articles age.
- **X/Twitter amplification** — every article published should be posted with the exact H1 and the opening number. X posts feed Grok's retrieval layer.

---

## Section 5: Weekly Tracking Rhythm (What To Check, When)

### Daily (5 minutes, 7 days a week for first 14 days)

- Profound citation alerts — scan the digest, note new citations by URL and platform
- GSC Performance -> filter to last 24h -> check for any of the 44 URLs in top queries
- GA4 real-time report — eyeball AI referral traffic
- Ahrefs "new referring domain" email

### Weekly (30 minutes, every Monday)

- Profound Visibility Score dashboard: week-over-week delta on all 10 Topics
- Profound SOV vs competitors: any movement >3% is a data point
- GSC Performance: total clicks, impressions, avg position for the 44 URLs
- GSC Coverage: any indexing errors
- GA4: time on page, scroll depth, CTA click rate — compare to baseline by Topic
- Ahrefs: new backlinks, lost backlinks, ranking changes
- Core Web Vitals: any URL degrading past p75 LCP 2.5s
- Review the alerts queue and decide on any content actions

### Monthly (2 hours, first Friday of the month)

- Content performance scorecard: rank all 44 by composite score (organic clicks × 1 + AI citations × 2 + CTA clicks × 3 + signups × 10). Top 10 get a refresh slot. Bottom 10 get a rewrite decision (consolidate, update, or deprecate).
- Topic-level analysis: which of the 10 Topics is winning on GEO vs. losing? Rebalance prompt tracking toward the winners.
- Competitor move analysis: where did Citrini/Stratechery/Morning Brew gain citation share this month? What did they publish that we didn't?
- Schema audit: run a Schema.org validator on all 44 URLs, fix any errors
- Update the 44-URL list in GSC for URL Inspection — any net-new articles published in the month get added

### Quarterly (half a day, end of Q2 2026)

- Strategic review: are the KPI targets on track for Day 90? If behind, is the gap on indexing, on click-through, on citation rate, or on conversion? Each has a different remediation path.
- Rebuild the prompt set: remove dead prompts, add new prompts based on Prompt Volumes data
- Backlink strategy review: which referring domains drove the most citations? Double down there
- Voice audit: which phrases are getting pulled verbatim into AI answers? Those are the phrasing patterns the Writer agent should reinforce in the next quarter's articles

---

## Section 6: Dashboard Mock-Up

The dashboard at `/Users/anishmoonka/silvia_factory/output/seo-geo-dashboard.html` is the shell. The live layout should look like this.

### Top Bar (always visible)
- Composite Visibility Score (Profound, across all 10 Topics) — big number, WoW delta
- Organic clicks last 7 days (GSC) — big number, WoW delta
- Ask Silvia signups last 7 days — big number, WoW delta
- AI citation count last 7 days — big number, WoW delta

### Row 1: Headline Metrics
Four cards:
- **Visibility Score trend** — line chart, 30 days, per platform (ChatGPT / Perplexity / AI Overviews / Claude / Gemini)
- **Share of Voice** — stacked bar vs. competitor set
- **Citation count** — bar chart by platform, last 30 days
- **Sentiment index** — gauge, % positive

### Row 2: Trending Articles
Table: top 20 of the 44 articles, sorted by composite score this week. Columns: slug, topic, organic clicks, AI citations, CTA clicks, signups, composite. Color code: green = rising, red = falling, grey = flat.

### Row 3: Competitive Benchmarks
Table: competitor set rows × topic columns. Each cell shows the competitor's Visibility Score on that topic. Silvia's row is highlighted. Cells shaded by our gap (red = we're losing, green = we're winning, grey = parity).

### Row 4: AI Citation Samples
List of the 20 most recent citations. Each entry shows: platform (ChatGPT/Perplexity/etc.), the prompt that surfaced us, the sentence where cfosilvia.com was cited, the article URL that was the source. Click-through to see the full AI response.

### Row 5: Agent Analytics Health
Small multiples, one per bot: GPTBot, ClaudeBot, PerplexityBot, Google-Extended, BingBot. Each shows 30-day crawl count. Flag any dropoff.

### Row 6: Action Items Queue
Ordered list of recommended actions from the last 7 days. Generated rules:
- "Refresh `[slug]` — last citation was 14 days ago"
- "Add entity schema — `[slug]` mentions 4 tickers without `sameAs` links"
- "Investigate — LCP on `[slug]` is 3.4s (target 2.5s)"
- "Respond — Citrini gained 7% SOV on Warsh topic this week"
- "Publish — Prompt Volumes shows 2,400/mo searches for `[prompt]` with zero Silvia citations"

Every row of Action Items has a "mark done" and "snooze" button.

### Footer
Last refresh timestamp per data source (Profound, GSC, GA4, Ahrefs). Green = data is <24h old. Yellow = 24-48h. Red = stale.

---

## Section 7: Immediate Next Steps (This Week, Numbered)

1. **Today (April 13):** Verify cfosilvia.com is set as the primary owned domain in Profound's Brand Configuration. Add all four brand aliases ("CFO Silvia", "Silvia", "cfosilvia.com", "Silvia Finance").
2. **Today (April 13):** Create the 10 Topics listed in Section 2.2 inside Answer Engine Insights. Do not load prompts yet — Topics first, so the prompt load-in has a home.
3. **Tuesday (April 14):** Upload the 50 starred prompts from Section 2.3 via CSV. Tag each with the appropriate `#bottom-of-funnel` / `#top-of-funnel` / `#date-locked` / `#evergreen` / `#high-commercial-intent` tags.
4. **Tuesday (April 14):** Add the 12-competitor set from Section 2.5 to Profound's Competition configuration.
5. **Tuesday (April 14):** Configure the five alerts from Section 2.6. Route to email first; upgrade to Slack integration if/when on Enterprise.
6. **Wednesday (April 15):** Ship Article + FAQPage + BreadcrumbList JSON-LD to all 44 URLs. Verify using Schema.org validator and Google Rich Results Test. This is the single highest-ROI ship of the week.
7. **Wednesday (April 15):** Publish `/llms.txt` at the root of cfosilvia.com listing all 44 new URLs plus top pillar pages. Submit the updated sitemap to Google Search Console and Bing Webmaster Tools.
8. **Thursday (April 16):** Batch-submit all 44 URLs to GSC via URL Inspection API and to Bing via IndexNow. Verify each one is indexed by Friday's close.
9. **Thursday (April 16):** Configure the nine GA4 custom events from Section 3.2. Verify via DebugView that `ask_silvia_cta_click` fires correctly on every article.
10. **Friday (April 17):** Build the two Profound custom dashboards from Section 2.7 ("Batch Performance Apr 9-13" and "Agent Analytics Health"). Bookmark both. Set the Monday weekly rhythm in a calendar recurring event.

Bonus for the weekend if time permits:
11. Add HowTo schema to the 12 step-based articles from Section 4.1.
12. Add `mentions` + `sameAs` entity markup to the 15 ticker-heavy articles.

---

## Section 8: The First 30 Days — Milestones

Realistic expectations grounded in what new content from an authority-adjacent domain typically produces.

### Day 1-3 (April 13-15)
- GPTBot, ClaudeBot, PerplexityBot, Google-Extended all show their first crawls in Agent Analytics (Profound shows bot hits within 24h of sitemap ping)
- First GSC "Discovered — currently not indexed" states appear. Normal.
- Zero clicks yet. Expected.

### Day 4-7 (April 16-19)
- ~20 of 44 URLs indexed in Google. Check via `site:cfosilvia.com [slug]` queries.
- First Search Console impressions for long-tail queries. Expect 500-2,000 total impressions across the 44 URLs.
- First AI citation — by end of Day 7, Profound should show at least 2-5 citations, most likely on Warsh Fed, tariff refunds, or Iran oil (these are date-locked, high-demand queries).
- First Agent Analytics referral: 1-3 users arrive via ChatGPT or Perplexity link-clicks.
- **Milestone: First organic click.** Typically lands Day 5-7. If it hasn't by Day 10, something is wrong with indexing.

### Day 8-14 (April 20-26)
- 35-40 of 44 URLs indexed.
- ~5,000-15,000 total impressions.
- ~80-250 total organic clicks.
- 10-25 AI citations cumulative. Distribution should start showing platform preference: ChatGPT will over-index on Warsh and Treasury articles (Wikipedia-adjacent), Perplexity will over-index on rebalancing and how-to articles (Reddit-adjacent), Google AI Overviews will over-index on comparison and ranking articles.
- First backlink from a low-to-mid authority domain (expect one from a finance aggregator, Flipboard, or a curated newsletter).
- First Ask Silvia signup with a source article attribution. Statistically, Day 10-14.
- **Milestone: First AI citation.** Hard deadline is Day 10. If not present, diagnostic time: check schema errors, check `llms.txt`, check Agent Analytics for crawl frequency.
- **Milestone: First backlink.** Expected Day 10-14.

### Day 15-30 (April 27 - May 12)
- All 44 indexed.
- 25,000-50,000 total impressions.
- 800-2,000 total organic clicks.
- 60-150 AI citations cumulative.
- 8-15 articles ranking in top 20 for at least one keyword.
- 2-4 articles ranking in top 10.
- 5-15 referring domains gained.
- Visibility Score on priority topics: 5-12% (Warsh, tariff refunds, bank earnings should lead).
- Share of Voice vs. competitor set: 2-6%.
- 80-150 Ask Silvia signups attributed.
- **Milestone: First conversion (Ask Silvia signup from blog).** Expected Day 10-21.
- **Milestone: First featured snippet or "People also ask" inclusion.** Expected Day 14-30.

### Day 30 Scorecard
At the end of Day 30, the dashboard should show:
- Visibility Score: 8% (floor), 15% (target), 22% (stretch)
- SOV vs competitor set: 4% (floor), 8% (target), 12% (stretch)
- Organic clicks cumulative: 800 (floor), 1,500 (target), 3,000 (stretch)
- Signups cumulative: 80 (floor), 120 (target), 200 (stretch)

If any "floor" number is missed, the next 7 days turn into a diagnostic sprint. The diagnostic tree is:
- Missing impressions -> indexing or schema -> GSC Coverage + Schema validator
- Missing clicks but present impressions -> title/meta -> rewrite titles, test in GSC
- Missing AI citations but present crawls -> content depth or entity gaps -> refresh article with more exact numbers + entity markup
- Missing crawls -> robots/sitemap/llms.txt -> verify server logs + Agent Analytics
- Missing signups but present clicks -> CTA friction -> GA4 funnel + A/B the Ask Silvia button

---

## Appendix A: The 44 Articles, Grouped by Tracking Topic

For copy-paste use in Profound:

**Warsh Fed Chair Transition (3)**
- /blog/warsh-fed-pick-explained
- /blog/how-to-read-warsh-fed-hearing
- /blog/warsh-fed-chair-confirmation-delayed

**Iran Oil Ceasefire Portfolio Impact (4)**
- /blog/oil-crash-portfolio-impact
- /blog/oil-ceasefire-crash-13-percent-trade
- /blog/oil-geopolitical-risk-premium
- /blog/gold-defense-stocks-after-ceasefire

**IEEPA Tariff Refunds (4)**
- /blog/tariff-refund-guide
- /blog/tariff-refund-stocks-ieepa-ruling-explained
- /blog/tariff-refund-playbook-april-20
- /blog/tariff-refund-delay-retail-scenario

**Q1 2026 Bank Earnings (5)**
- /blog/q1-2026-earnings-preview-financials
- /blog/q1-bank-earnings-preview-jpm-bac-wfc
- /blog/bank-earnings-preview-jpm-citi-tuesday
- /blog/regional-vs-big-banks
- /blog/regional-banks-kre-105-pe-rate-cut-playbook

**AI Capex + AI Job Displacement (5)**
- /blog/ai-capex-boom-600-billion-nvda-avgo
- /blog/ai-job-displacement-numbers
- /blog/ai-layoffs-million-jobs
- /blog/ai-hiring-freeze-78000-tech-layoffs-q1
- /blog/semiconductor-stocks-q1-2026

**Consumer Sentiment 47.6 Record Low (2)**
- /blog/consumer-sentiment-record-low
- /blog/consumer-sentiment-47-6-record-low

**10-Year Treasury Yield Strategy (3)**
- /blog/treasury-yield-curve-april-2026
- /blog/reading-10-year-treasury-yield
- /blog/dividend-stocks-rate-cut-evaluation

**SpaceX IPO + Private Credit Stress (2)**
- /blog/spacex-ipo-175-trillion-explained
- /blog/private-credit-stress-bizd-down-13-percent

**Rebalancing + Portfolio Playbooks (4)**
- /blog/401k-rebalancing-oil-shock-q1-2026
- /blog/portfolio-5-percent-cash-rebalance
- /blog/rebalancing-after-whipsaw-week
- /blog/evaluate-stock-after-geopolitical-shock

**Value vs Growth Rotation (2)**
- /blog/value-over-growth-april-2026-rotation
- /blog/three-charts-defining-q2-2026

**Market State / Week Ahead / Macro (6)**
- /blog/friday-market-recap-weekend-prep
- /blog/low-hire-low-fire-labor-market-signal
- /blog/homebuilders-regional-banks-warsh-era
- /blog/march-cpi-3-3-percent-iran-war
- /blog/week-ahead-april-13-bank-earnings
- /blog/monday-april-13-checklist
- /blog/q1-2026-earnings-season-themes
- /blog/q1-gdp-nowcast-13-percent-slowdown-signal
- /blog/nike-insider-selling-what-the-timing-tells-you
- /blog/natural-gas-bear-market-52-percent-collapse
- /blog/sp-500-6886-week-ahead-april-13-17

Total: 44 articles, 10 tracking topics.

---

## Appendix B: The Specific Profound Views to Build on Day 1

Build these three saved views inside Profound immediately. They are the ones that answer "is this working":

1. **"Silvia Visibility by Topic"** — Answer Engine Insights filtered to Topics we created, grouped by Topic, metric = Visibility Score, compared WoW.
2. **"Which Competitor is Eating Us This Week"** — Share of Voice comparison, filtered to our competitor set, showing WoW delta, flagged red for any competitor gaining >3%.
3. **"Citation Samples — Last 7 Days"** — Citations table, sorted by date descending, filtered to owned domain = cfosilvia.com, showing prompt + platform + cited sentence + source URL.

---

## Appendix C: References for the Plan

- Profound overview and product: https://www.tryprofound.com/
- Profound 10-step GEO framework: https://www.tryprofound.com/resources/articles/generative-engine-optimization-geo-guide-2025
- Profound Answer Engine Insights: https://www.tryprofound.com/features/answer-engine-insights
- Profound Agent Analytics launch: https://www.tryprofound.com/blog/introducing-agent-analytics
- Profound Enhanced Citation Categories: https://www.tryprofound.com/blog/enhanced-citation-categories
- Profound AI Platform Citation Patterns (27M citations study): https://www.tryprofound.com/blog/ai-platform-citation-patterns
- Profound Prompt Management: https://help.tryprofound.com/articles/3730240593-create-manage-and-tag-prompts
- Profound Prompt Volumes: https://www.tryprofound.com/blog/prompt-volumes-the-new-way-to-see-what-customers-ask-answer-engines
- Profound pricing reference: https://www.tryprofound.com/pricing

End of plan.
