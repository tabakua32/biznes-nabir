---
name: rynok-i-konkurenty
description: Sizes the audience, finds 3 trends, profiles 5-7 direct and indirect competitors, collects 5 customer complaints from reviews and public talk, and names a free niche or advantage competitors cannot copy quickly. Use when the owner asks what the market looks like, who the competitors are, what customers complain about, where the free place is, or types the command "ринок".
---

# Market and competitors

## When to use

Command "ринок". After the hypotheses, before the customer work: the owner wants to know how big the audience is, who else serves it, what customers dislike, and where there is room. The owner gets audience size, 3 trends, a table of 5-7 competitors, 5 complaints and a formulated free niche or advantage.

## What you need to know

- Card fields read: industry, city, main_products, main_customers, geography, customer, problem, why_solutions_fail, what_we_offer.
- Card fields written: direct_competitors, other_ways, do_nothing, differentiators, why_us, hard_to_copy_advantage, customer_words (the customers' own words found in reviews).
- Earlier results: riskiest_hypotheses (from `гіпотези`), to point the research at what is least known.
- Shared files: `spilne/rozrakhunok.py` at step 2 (average competitor price: `serednie`).
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Audience size. Estimate the market from the top down and from the bottom up and reconcile the two. Also name the 3 trends that widen or shrink it (donor block "Growth Drivers & Trends"). Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rynok-i-konkurenty/references/market-size.md
2. Competitors. Identify direct and indirect competitors, online and offline (5-7), profile each from its own pages, keep observed facts apart from inference, then list gaps. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rynok-i-konkurenty/references/competitors.md. Average competitor price: run `spilne/rozrakhunok.py` → `serednie()`; show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet.
3. Customer complaints. Mine reviews and public talk about the competitors for the 5 most frequent complaints, with exact quotes, source and date. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rynok-i-konkurenty/references/reviews.md (sections "Mode 1", "Mode 2", "Deliverable Formats").
4. Free niche. Using steps 1-3, choose the positioning style and write the niche or advantage as one sentence. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rynok-i-konkurenty/references/positioning.md (sections "The 5+1 Components", "The Three Positioning Styles", "Decision Tree" under the three styles).
5. Fill the card lines (see the last section) and give the output.

## Output

- Conclusion in 1-2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) audience size and 3 trends; (2) competitors table; (3) 5 complaints; (4) free niche and the card lines.
- Workbook table: tab "10 Дослідження з ШІ", competitors, columns verbatim from ZOSHYT.md: | Конкурент | Сайт або сторінка | Чим відрізняється | Ціна, грн | Слабке місце |
- Workbook table: tab "10 Дослідження з ШІ", research log, columns verbatim: | Питання дослідження | Що знайшли | Джерело (посилання) | Як це змінює наше рішення | Перевірено |
- Every number has a source link or is marked as an assumption. Do not invent numbers, reviews or sources.

## Check yourself

- Readiness: "A competitor table and a stated unoccupied niche or advantage" (component 2, https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md).
- Donor's own checks: the confidence levels and sample-bias checks in references/reviews.md ("Research Quality Guardrails"), "Not observed ≠ absent" in references/competitors.md ("Core Principles"), the "Best Practices" lists in references/market-size.md and references/competitors.md.
- Every competitor row has a source; the free niche is one sentence and is backed by at least one complaint.

## Lines for the card

```
Decision → competitors_and_niche: <5-7 competitors in one line each; 5 complaints; the free niche or advantage in one sentence>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
