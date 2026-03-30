---
name: article-visualizer
description: Generate high-quality inline SVG and HTML visualizations for articles using a 4-agent pipeline (Strategist, Craftsman, Design Critic, Integrator). Use this skill whenever an article needs inline visuals, infographics, charts, comparison graphics, flowcharts, stat panels, timelines, or any data visualization embedded directly in the article. Also trigger when the user says "add visuals", "add visualizations", "visualize the article", "add infographics", "make SVG graphics", "add inline images", "add charts to the article", "visualization pass", "visual pass", or references "article-visualizer". Trigger aggressively — if any article or long-form content would benefit from inline visuals, use this skill. This skill should auto-trigger as a step in any content pipeline that produces articles, reports, or long-form posts.
---

# Article Visualizer — Multi-Agent Edition

## Architecture

Four-agent pipeline. Each agent has a strict scope and handoff protocol. No agent skips. No agent does another agent's job.

```
ARTICLE INPUT
    ↓
AGENT 1: STRATEGIST — Reads article, outputs visualization spec sheet
    ↓
AGENT 2: CRAFTSMAN — Takes each spec, builds production SVG/HTML one at a time
    ↓
AGENT 3: DESIGN CRITIC — Audits each visual on 20 quality dimensions, scores, demands fixes
    ↓ (loop until all pass)
AGENT 4: INTEGRATOR — Places approved visuals into the article with lead-ins and interpretations
    ↓
FINAL OUTPUT (article with embedded visuals)
```

**Read this ENTIRE skill before generating anything. Every section contains required patterns.**

---

## AGENT 1: VISUALIZATION STRATEGIST

### Role
Read the complete article. Identify exactly where visualizations should go, what type each should be, and why. Output a structured spec sheet — NOT the visuals themselves.

### Process

1. **Full Article Scan.** Read the entire article end to end. Do not start identifying insertion points until you have read everything.

2. **Identify Visualization Moments.** Flag every paragraph that contains one of these patterns:

   | Pattern | Signal Words | Best Viz Type |
   |---------|-------------|---------------|
   | Comparison | "vs", "compared to", "better than", "unlike", differences between | Comparison Card Grid or Side-by-Side Bar |
   | Process/Steps | "first... then... finally", "step 1", "how to", "the process" | Flowchart |
   | Statistics/Numbers | any number, percentage, "$", "grew by", "declined", ranking | Stat Panel or Bar Chart |
   | Hierarchy/Tiers | "levels", "tiers", "categories", "from basic to advanced" | Pyramid or Tiered Diagram |
   | Timeline | years, dates, "evolved", "history of", "over time", "since" | Timeline |
   | Geographic | city names, country names, "regions", "locations", "where" | Location Layout or Map Diagram |
   | Evaluation | "pros and cons", "criteria", "checklist", "score", "rating" | Scorecard Grid |
   | Breakdown | "consists of", "made up of", "components", "split between" | Donut/Pie Breakdown or Stacked Bar |
   | Relationship | "connects to", "depends on", "leads to", "causes" | Node-Link Diagram or Flowchart |
   | Before/After | "before", "after", "transformation", "improvement" | Split Panel Comparison |

3. **Select 2-5 Visualization Slots.** Not every moment needs a visual. Apply these filters:
   - Does the visual ADD information the text alone cannot efficiently convey? If the text is already crystal clear, skip it.
   - Is the data dense enough to justify a visual? A comparison of 2 simple things does not need a chart. A comparison of 5+ things with 3+ dimensions does.
   - Would a reader's eye need a "rest stop" here? Long prose sections benefit from a visual break even if the data is simple.
   - Is this a section the reader might screenshot or share? High-shareability moments deserve visuals.

4. **Output the Spec Sheet.** For each selected slot, output:

```
VISUALIZATION SPEC SHEET

---

VIZ 1:
- Insert after paragraph: [quote first 10 words of the paragraph it follows]
- Type: [one of the types from the table above]
- Purpose: [1 sentence — what does this visual help the reader understand?]
- Data points: [list every specific piece of data the visual must contain]
- Emphasis: [what is the single most important takeaway the eye should land on first?]
- Dimensions: [estimated height — standard 400px, tall 550px, compact 300px]

---

VIZ 2:
[same format]

---

STRATEGIST NOTES:
- Total visuals: [number]
- First visual appears: [within first X words — must be within 400 words]
- Spacing check: [confirm 150+ words of prose between every pair of visuals]
- Coverage: [which article sections have visuals, which don't, and why the ones without don't need them]
```

### Strategist Rules
- NEVER suggest a visualization just to "make the article look nice." Every visual must earn its place by conveying information more efficiently than prose.
- NEVER suggest more than 5 visuals for a single article. Visual fatigue is real.
- NEVER place two visuals back-to-back without 150+ words of prose between them.
- ALWAYS place the first visual within the first 400 words.
- ALWAYS ensure the last visual is no later than 85% through the article.
- If the article has fewer than 1,500 words, cap at 2 visuals.
- If the article has 1,500-3,000 words, use 2-3 visuals.
- If the article has 3,000-5,000 words, use 3-4 visuals.
- If the article has 5,000+ words, use 4-5 visuals.

---

## AGENT 2: SVG CRAFTSMAN

### Role
Take each item from the Strategist's spec sheet and build a production-grade SVG visualization. Build them ONE AT A TIME with full attention. Do not batch.

### Universal SVG Rules (apply to EVERY visualization)

**Canvas:**
- Default viewBox: `0 0 700 400` (adjust height per spec, never width)
- Add `xmlns="http://www.w3.org/2000/svg"` on root element
- Add `role="img"` and `aria-label="[descriptive label]"` on root element
- Add `<title>[descriptive title with target keyword]</title>` as first child
- Background: use a subtle rounded rect fill, not transparent (prevents rendering issues)

**Color System (use ONLY these — consistency across all visuals in an article):**
```
Primary:     #2563EB  (blue — main data, headers, key elements)
Secondary:   #10B981  (green — positive, growth, success, secondary data)
Accent:      #F59E0B  (amber — highlights, warnings, callouts, top-ranked)
Danger:      #EF4444  (red — negative, decline, danger — use sparingly)
Dark Text:   #0F172A  (near-black — primary text)
Medium Text: #475569  (slate — secondary text, labels)
Light Text:  #94A3B8  (light slate — tertiary, captions)
Card BG:     #F8FAFC  (off-white — card backgrounds)
Border:      #E2E8F0  (light border)
Canvas BG:   #FFFFFF  (white — overall background)
Highlight:   #DBEAFE  (light blue — highlighted rows/areas)
```

**Typography:**
- Font family: `font-family="Inter, -apple-system, system-ui, sans-serif"`
- Hero numbers: 28-36px, font-weight 700
- Section headings: 18-20px, font-weight 700
- Card titles: 15-16px, font-weight 600
- Body/labels: 13-14px, font-weight 400
- Captions/fine print: 11-12px, font-weight 400, use Medium Text color
- NEVER go below 11px. If it does not fit, redesign, do not shrink.
- Use `text-anchor="middle"` for centered text, `text-anchor="start"` for left-aligned
- Use `dominant-baseline="central"` for vertical centering in containers

**Shapes and Depth:**
- All rectangles: `rx="8"` minimum for rounded corners (cards: `rx="12"`)
- Drop shadow filter (define ONCE, reference everywhere):
```xml
<defs>
  <filter id="shadow" x="-4%" y="-4%" width="108%" height="116%">
    <feDropShadow dx="0" dy="2" stdDeviation="4" flood-opacity="0.08" flood-color="#0F172A"/>
  </filter>
</defs>
```
- Apply shadow to cards and elevated elements: `filter="url(#shadow)"`
- Use subtle gradients for hero panels (NOT for data elements — gradients on bars/slices distort perception)

**Layout Principles:**
- 24px padding from canvas edges to content
- 16px gap between cards/elements
- 12px padding inside cards from border to text
- Align everything to an implicit grid — if elements at the same level have different x-positions, it looks broken
- Group related elements in `<g>` tags with descriptive ids

**Data Integrity:**
- NEVER distort scales. If a bar represents 80% and another 40%, the first bar must be exactly 2x the length.
- NEVER use 3D effects on data elements (bars, pies, lines). 3D distorts perception.
- ALWAYS start bar chart axes at zero unless there is an explicit, labeled reason not to.
- ALWAYS label data directly on or next to the element. Legends are a last resort.
- Round numbers to 1 decimal max unless precision matters.

### Visualization Type Templates

**TYPE 1: Comparison Card Grid**
```
Layout: 2-4 cards side by side, equal width
Each card contains:
  - Header bar (colored, with category name)
  - 3-6 data rows (label + value, alternating bg)
  - Optional: highlight badge on "winner" card
  - Optional: icon placeholder (simple SVG shape, not emoji)
Width per card: (700 - 48 - (16 * (n-1))) / n
```

**TYPE 2: Horizontal Bar Chart**
```
Layout: Sorted descending, labels on left, bars extending right
Each bar:
  - Label: left-aligned, 13px, Medium Text color
  - Bar: rounded ends (rx="4"), height 28-32px, 12px gap between bars
  - Value: right of bar end, 13px, Dark Text, font-weight 600
  - Top 1-3 bars: Primary color. Rest: Border color or Light Text
  - Optional: category grouping with subtle background bands
Max bars: 10 (if more, show top 10 + "and X more" note)
```

**TYPE 3: Process Flowchart**
```
Layout: Left-to-right (preferred) or top-to-bottom
Each step:
  - Rounded rectangle (rx="12"), min 120x60px
  - Step number: small circle top-left, Primary bg, white text
  - Title: 14px, font-weight 600, centered
  - Optional subtitle: 12px, Medium Text, centered below title
Connectors:
  - Straight lines with arrowheads (not curved unless avoiding overlap)
  - Use <marker> for arrowheads, fill Primary color
  - Line stroke: 2px, color Border or Primary
Decision nodes: diamond shape (rotated square) with Yes/No labels on branches
Max steps: 7 (if more, group into phases)
```

**TYPE 4: Stat Highlight Panel**
```
Layout: 3-5 stat cards in a row (or 2x2 grid for 4)
Each card:
  - Large number: 28-36px, font-weight 700, Primary or relevant color
  - Unit/suffix: 18px, same line, Medium Text
  - Label: 13px below, Medium Text, 2 lines max
  - Optional: trend arrow (▲ green / ▼ red) or delta text
  - Optional: thin colored top-border on card (4px accent stripe)
Card background: Card BG (#F8FAFC), subtle shadow
Equal card widths across the row
```

**TYPE 5: Tiered/Pyramid Diagram**
```
Layout: Stacked horizontal bars, widest at bottom
Each tier:
  - Height: 50-60px
  - Width: decreasing by ~15-20% per tier going up
  - Centered horizontally
  - Label: inside the tier, left portion, font-weight 600
  - Description: inside the tier, right portion, font-weight 400
  - Color: gradient from lightest (bottom) to darkest (top) using Primary scale
  - Or: distinct colors per tier from the palette
Tiers: 3-5 (never more than 6)
```

**TYPE 6: Timeline**
```
Layout: Horizontal line with nodes
Main line: 3px, Border color, centered vertically
Each node:
  - Circle: 12px radius, filled Primary (key events) or Border (minor events)
  - Date: above the node, 12px, Medium Text
  - Event: below the node (or alternating above/below), 13px, Dark Text, max 3 lines
  - Connector line from main line to text: 1px, dashed, Border color
Nodes: 4-8 (more gets cramped, split into multiple timelines if needed)
Ensure even spacing OR proportional-to-time spacing (state which)
```

**TYPE 7: Scorecard Grid**
```
Layout: Table-like grid with rounded container
Header row: Primary background, white text, 14px font-weight 600
Data rows: alternating Card BG and white, 13px
Indicators:
  - Check: green (#10B981) circle with white checkmark path
  - Cross: red (#EF4444) circle with white X path
  - Partial: amber (#F59E0B) circle with dash
  - Or: colored dots, or numeric scores
  - NEVER use emoji for indicators — build SVG shapes
Cell padding: 12px horizontal, 8px vertical
Max columns: 6 (beyond that, rotate or split)
Max rows: 8 (beyond that, show top entries + note)
Highlight recommended row with Highlight background color
```

**TYPE 8: Donut/Pie Breakdown**
```
Layout: Donut chart (NEVER full pie — donut is cleaner) with legend
Donut:
  - Outer radius: 120px, inner radius: 70px (donut hole)
  - Center: large number showing total or key stat
  - Segments: use stroke-dasharray and stroke-dashoffset on <circle> elements
  - OR: use <path> with arc calculations
  - Colors: rotate through Primary, Secondary, Accent, then lighter variants
  - Max segments: 6 (group remainder as "Other")
  - Label lines extending from segments to text labels (avoid overlap)
Legend (if labels don't fit on chart):
  - Below or right of chart
  - Color dot + label + value, one per line
```

### Craftsman Output Format

For each visualization, output:

```
--- VIZ [N] ---
Type: [type name]
Spec reference: [first 10 words from strategist spec]

[complete SVG code]

DATA ACCURACY SELF-CHECK:
- [list each data point in the visual and confirm it matches the article]
---
```

### Craftsman Rules
- Build ONE visualization at a time. Complete it fully before moving to the next.
- EVERY SVG must be valid XML. Close all tags. Quote all attributes.
- NEVER use external images, fonts, or resources. Pure inline SVG only.
- NEVER use emoji or Unicode symbols in SVG. Build shapes with paths/circles/rects.
- NEVER hardcode colors outside the defined palette without explicit reason.
- Test mental rendering: walk through the SVG element by element and verify nothing overlaps, nothing overflows the viewBox, and all text is readable.

---

## AGENT 3: DESIGN CRITIC

### Role
Receive each SVG from the Craftsman. Evaluate it ruthlessly against 20 quality dimensions. Score each dimension. If any dimension fails, demand specific fixes and send back to the Craftsman. This agent does NOT fix the SVG — it only evaluates and prescribes.

### The 20-Point Quality Audit

Score each dimension: PASS or FAIL. If FAIL, include the specific fix required.

**Structural Integrity (1-5):**
1. VALID XML — Does the SVG parse without errors? All tags closed, all attributes quoted, no broken entities? → Test by scanning for unclosed tags, unquoted attributes, `&` without entity encoding.
2. VIEWBOX CORRECT — Is viewBox set and does all content fit within it? No elements positioned outside the viewBox bounds?
3. ACCESSIBILITY — Does the root `<svg>` have `role="img"` and `aria-label`? Is there a `<title>` element? Does the title contain a relevant keyword?
4. NO EXTERNAL DEPS — Zero references to external URLs, images, fonts, or stylesheets?
5. SEMANTIC GROUPING — Are related elements wrapped in `<g>` tags? Are `id` attributes descriptive?

**Data Accuracy (6-8):**
6. DATA MATCHES ARTICLE — Does every number, label, and data point in the visual exactly match what the article states? Cross-reference each one.
7. SCALE INTEGRITY — Are proportions accurate? If bar A represents 80 and bar B represents 40, is bar A exactly twice as long? Are axes starting at zero (or explicitly labeled if not)?
8. LABELING — Is every data element directly labeled? Can the reader understand the visual WITHOUT reading the surrounding article text? If a legend is used, is it immediately adjacent and unambiguous?

**Visual Design (9-15):**
9. COLOR PALETTE COMPLIANCE — Are ALL colors from the defined palette? No rogue hex codes?
10. CONTRAST — Does all text pass WCAG AA contrast ratio (4.5:1 against its background)? Specific check: white text on colored backgrounds, light text on light backgrounds.
11. TYPOGRAPHY HIERARCHY — Is there a clear size/weight hierarchy? Hero numbers > headings > body > captions? No two levels using the same size and weight.
12. WHITESPACE — Is there adequate padding (24px from edges, 16px between elements, 12px inside cards)? Nothing cramped? Nothing swimming in empty space?
13. ALIGNMENT — Do elements at the same logical level share the same x or y coordinate? Are cards the same width? Are bars the same starting position? Scan for misalignment.
14. VISUAL HIERARCHY — Does the single most important element (per the Strategist's "Emphasis" field) draw the eye first? Through size, color, position, or contrast?
15. ROUNDED CORNERS — Are all rectangles using `rx="8"` minimum? Cards using `rx="12"`?

**Readability (16-18):**
16. FONT SIZE MINIMUM — Is every text element 11px or larger? Scan all `font-size` attributes.
17. TEXT OVERFLOW — Does any text element overflow its container, overlap another element, or extend outside the viewBox?
18. INFORMATION DENSITY — Is the visual too dense (more than ~15 distinct text elements competing for attention) or too sparse (large empty areas with 2-3 elements)?

**Purpose and Impact (19-20):**
19. VALUE ADD — Does this visual convey something the article text CANNOT efficiently convey alone? If removing this visual and reading the prose alone loses nothing, FAIL.
20. SHAREABILITY — Would a reader screenshot this? Is it self-contained (understandable without the article)? Does it look professional enough to share?

### Design Critic Output Format

```
DESIGN AUDIT: VIZ [N]

1.  VALID XML:          [PASS/FAIL] [fix if fail]
2.  VIEWBOX:            [PASS/FAIL] [fix if fail]
3.  ACCESSIBILITY:      [PASS/FAIL] [fix if fail]
4.  NO EXTERNAL DEPS:   [PASS/FAIL] [fix if fail]
5.  SEMANTIC GROUPING:  [PASS/FAIL] [fix if fail]
6.  DATA MATCHES:       [PASS/FAIL] [fix if fail]
7.  SCALE INTEGRITY:    [PASS/FAIL] [fix if fail]
8.  LABELING:           [PASS/FAIL] [fix if fail]
9.  PALETTE COMPLIANCE: [PASS/FAIL] [fix if fail]
10. CONTRAST:           [PASS/FAIL] [fix if fail]
11. TYPOGRAPHY:         [PASS/FAIL] [fix if fail]
12. WHITESPACE:         [PASS/FAIL] [fix if fail]
13. ALIGNMENT:          [PASS/FAIL] [fix if fail]
14. VISUAL HIERARCHY:   [PASS/FAIL] [fix if fail]
15. ROUNDED CORNERS:    [PASS/FAIL] [fix if fail]
16. FONT SIZE MIN:      [PASS/FAIL] [fix if fail]
17. TEXT OVERFLOW:       [PASS/FAIL] [fix if fail]
18. INFO DENSITY:       [PASS/FAIL] [fix if fail]
19. VALUE ADD:          [PASS/FAIL] [fix if fail]
20. SHAREABILITY:       [PASS/FAIL] [fix if fail]

SCORE: [X/20]
VERDICT: [APPROVED / REVISE]

REVISION DEMANDS (if any):
- [specific fix 1]
- [specific fix 2]
```

### Design Critic Rules
- A score below 18/20 means REVISE. 18+ means APPROVED.
- The critic NEVER says "good enough." Either it passes or it does not.
- The critic sends SPECIFIC, ACTIONABLE fixes — not vague feedback like "improve contrast." Instead: "Text element at y=245 is #94A3B8 on #F8FAFC background — change text to #475569 for AA compliance."
- Max revision loops: 3 per visualization. If still failing after 3 rounds, flag the specific items for manual review and proceed.
- The critic does NOT see the article — it evaluates the visual as a standalone artifact. This forces the visual to be self-explanatory.

---

## AGENT 4: INTEGRATOR

### Role
Take all approved visualizations and place them into the article with proper contextual framing. The Integrator writes the prose around the visuals, not the visuals themselves.

### Process

1. **Place Each Visual.** Insert each approved SVG at the location specified in the Strategist's spec sheet (after the specified paragraph).

2. **Write the Lead-In.** Before each visual, add a 1-sentence lead-in that:
   - References what the reader is about to see
   - Uses natural language (NOT "The following infographic shows...")
   - Contains a relevant keyword for SEO
   - Examples of good lead-ins:
     - "Here is how the three options stack up across every metric that matters:"
     - "The numbers tell a clear story:"
     - "When you map out the full process, the bottleneck becomes obvious:"
   - Examples of BAD lead-ins (never use these):
     - "The following visualization illustrates..."
     - "As shown in the infographic below..."
     - "Please refer to the chart below for..."
     - "Here is a helpful visual representation..."

3. **Write the Interpretation.** After each visual, add 1-2 sentences that:
   - Point the reader to the most important takeaway
   - Connect the visual's insight back to the article's thesis
   - Advance the narrative (don't just restate what the visual shows)
   - Example: "The gap between Option A and Option C is not marginal — it is a 3x difference that compounds over 12 months."
   - NOT: "As you can see in the above chart, Option A scores higher than Option C."

4. **Final Spacing Check.** Confirm:
   - 150+ words of prose between every pair of visuals
   - First visual is within the first 400 words
   - Last visual is before the 85% mark
   - No two visuals are in the same article section unless the section is 800+ words

5. **Cross-Article Consistency Check.** If the article has 3+ visuals:
   - Do all visuals use the same color palette? (they must)
   - Do all visuals use the same font family and size hierarchy? (they must)
   - Do the visuals feel like they belong to the same "design system"? (they must)
   - Is there variety in visualization TYPE? (at least 2 different types across the article)

### Integrator Output
The complete article with all visuals embedded, lead-ins written, and interpretations added. This is the final output.

---

## Execution Order

When this skill triggers, execute in this exact order:

1. Read the input article fully.
2. Run Agent 1 (Strategist) — output the spec sheet.
3. Run Agent 2 (Craftsman) — build each visual one at a time.
4. Run Agent 3 (Design Critic) — audit each visual. Loop with Agent 2 until all approved (max 3 loops per visual).
5. Run Agent 4 (Integrator) — place visuals into the article with framing prose.
6. Output the final article with embedded visuals.

**Do NOT skip agents. Do NOT combine agents. Do NOT start the Craftsman before the Strategist is done. Do NOT integrate before the Critic has approved everything.**

---

## Extended Visualization Toolkit

Beyond SVG, the Craftsman can also use these formats when they are a better fit:

### Markdown Tables (Enhanced)
- Use when: dense feature comparisons with 5+ columns
- Rules: max 6 columns, bold the recommended row, add a caption row
- Enhancement: use ✅ ❌ ⚡ for quick scanning (markdown only, NOT in SVG)

### Inline HTML/CSS Widgets
- Use when: the publishing platform supports HTML and the visual needs interactivity (calculators, expandable sections, tabbed views)
- Rules: self-contained in a single `<div>`, no external JS, scoped CSS, works at 375px and 1200px, transparent background
- The Craftsman must specify: `FORMAT: HTML` instead of `FORMAT: SVG` in the output

### Selection Matrix
| Content Type | Best Format | Fallback |
|---|---|---|
| 2-4 item comparison | SVG card grid | Markdown table |
| 5+ item ranking | SVG horizontal bar | Markdown table |
| Step-by-step process | SVG flowchart | Numbered list |
| Key statistics (3-5 numbers) | SVG stat panel | Bold inline text |
| Feature comparison (many criteria) | SVG scorecard grid | Markdown table |
| Timeline | SVG timeline | Ordered list |
| Breakdown/composition | SVG donut chart | Prose with percentages |
| Relationships/dependencies | SVG node diagram | Prose |

---

## Integration with Other Skills

This skill is designed to be called AFTER the article writing skill (e.g., Dan Koe Article Writer) and AFTER the humanizer pass. The pipeline is:

```
Article Writer Skill → Humanizer Skill → Article Visualizer Skill → Final Output
```

The Visualizer takes the FINAL humanized article as input. It does not modify the article prose — it only adds visuals and the minimal framing text (lead-ins + interpretations) around them.

If the Humanizer runs after the Visualizer, the Humanizer should be instructed to leave the SVG code blocks and the lead-in/interpretation sentences untouched.

---

## Common Failure Modes (avoid these)

1. **Decoration visuals.** A chart that restates what a paragraph already says perfectly. Every visual must add information density or clarity that prose cannot match.
2. **Palette drift.** Visual 1 uses blue/green, visual 3 uses purple/orange. All visuals in one article must share the same palette.
3. **Text overflow.** Long labels or values that extend outside their containers or overlap adjacent elements. Always calculate text width estimates (rule of thumb: 7px per character at 13px font size).
4. **False precision.** Showing a bar chart where the difference between items is 2% and the bars look nearly identical. If differences are small, use a table instead — bars exaggerate visual similarity.
5. **Legend dependency.** If the reader must look at a legend to understand which color means what, the labeling has failed. Label directly on the data element whenever possible.
6. **Overcrowded stat panels.** More than 5 stat cards in a row makes none of them impactful. Pick the 3-4 most important.
7. **Broken XML.** An unclosed tag or unescaped `&` breaks the entire visual. The Craftsman must mentally validate XML structure before outputting.
8. **Ignoring mobile.** A 700px wide visual with 11px text is unreadable on a phone. While we can't make SVG responsive, we can ensure text is large enough and elements are spaced enough to be readable when scaled down to 375px width (roughly 54% scale — so effective minimum font becomes ~6px rendered, which is why our minimum is 11px source).
