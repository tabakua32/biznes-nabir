---
name: rishennia-i-pitch
description: Judges whether the direction has the right to exist: passes seven filters with evidence, gives a verdict Go, Pivot or Stop, self-scores against the jury criteria, and builds a 12-slide pitch with the answer first. Use at the end of the work, or when the owner types "рішення", "вердикт", "go pivot stop", "пітч", "презентація", "чи варто запускати".
---

# Decision and pitch

## When to use

Command "рішення". All the checks, the model and the plan exist (or partly exist) and the owner needs one honest answer: launch, change, or stop. The owner gets the verdict with proof for each filter, a self-score out of 100, and a 12-slide pitch.

## What you need to know

- Card fields: working_name, one_liner, customer, problem, risk_budget, test_budget.
- Earlier results: riskiest_hypotheses, competitors_and_niche, chosen_segment, value_proposition, first_product_version, prices, offer, name, test_counters, channels_and_customer_cost, sales_earnings, break_even_point, startup_investment, stop_signals, owner_responsible.
- Shared files: spilne/kopiraityng.md at step 4 (slide texts).
- The card is the best source, not a precondition: an empty field never stops the skill. A filter with no proof is marked "no proof yet", not passed.

## Steps

1. Pass the seven filters. For each filter give the proof from the earlier results next to the benchmark; no proof means the filter is not passed. Count the passed filters and read the verdict (6–7 Go, 4–5 Pivot, fewer than 4 Stop). Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/filters.md.
2. Check the readiness of the 14 components against their criteria; name what is not ready. The verdict must be backed by validation facts and model numbers. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md.
3. Put the answer first. Write the reader's question (does this direction have the right to exist?), the answer in one sentence, three or four same-kind supports, then order them. Use the intent and write modes; use audit if the owner already has a text. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/minto.md.
4. Self-score by the six jury criteria (100 points) and build the 12 slides in the pitch order, one idea per slide. Check each slide text against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md (section "Check before delivering") before showing it. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/pitch.md.
5. Money on the slides comes only from the earlier results (sales_earnings, break_even_point, startup_investment). Do not compute here; if a number is missing, point to the "ШІ-команди" sheet and the `hroshi` command.

## Output

- Conclusion in 1–2 sentences: the verdict and the number of filters passed; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Parts, one per message, in this order: (1) verdict and the seven filters | Filter | Proof | Passed |; (2) self-score | Criterion | Points of weight | Own score | Why |, six criteria and the total of 100; (3) the 12 slides, 12 rows, each slide a headline and 3 points.
- Workbook table: tab "19 Презентація", columns verbatim from ZOSHYT.md: | Слайд | Звідки взяти | Готово |
- Workbook cells, tab "15 Картки висновку": «Рішення щодо напряму» (one of Go, Pivot, Stop, Потрібні додаткові перевірки) and «Чому прийняли таке рішення».

## Check yourself

- Readiness: "The verdict is backed by validation facts and model numbers." (component 14, https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md).
- Pre-delivery check of the slide texts: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md.
- Every filter shows a proof or the words "no proof yet"; the verdict is not softer than the count of passed filters.
- The pitch has 12 slides and ends with the verdict and the 90-day roadmap.

## Lines for the card

```
Decision → verdict: <Go | Pivot | Stop> (<n> of 7 filters passed)
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
