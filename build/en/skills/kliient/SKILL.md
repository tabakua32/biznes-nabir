---
name: kliient
description: Finds 2-3 customer segments, rates their jobs, pains and gains 0-10, chooses the priority segment and writes the value proposition for it. Use when the owner asks who the customer is, which segment to start with, what to say to them, or types the command "клієнт".
---

# Customer: segments and value proposition

## When to use

Command "клієнт". After the market result (`ринок`) or on its own. The owner gets 2-3 segments, jobs/pains/gains rated 0-10, add/improve/remove per segment, one chosen segment and a value proposition for it.

## What you need to know

- Card fields: customer, customer_job, use_situations, buyer, problem, why_solutions_fail, direct_competitors, other_ways, do_nothing, customer_words, what_we_offer, one_liner. Writes: customer, customer_job, use_situations, buyer, problem, not_for_whom.
- Earlier results: competitors_and_niche (from `ринок`), riskiest_hypotheses (from `гіпотези`).
- Shared files: `kartky/BUSINESS.md` at step 1.
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Build the segments: personas from reviews and research, then segments from behaviour, jobs and needs (at least 3 candidates, keep 2-3). Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/kliient/references/segments.md (sections "Persona Generation", "Purpose", "Instructions", "Best Practices").
2. For each segment, write jobs, pains and gains on the 0-10 hierarchy, then add / improve / remove. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/kliient/references/jobs-pains-gains.md.
3. Choose the priority segment (the "Segment Prioritization" part of step 1 gives the criteria); write `not_for_whom`.
4. Write the value proposition for that segment: 6 parts, then 1-2 sentences, then the positioning statement. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/kliient/references/value-proposition.md.

## Output

- Conclusion in 1-2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) segments with jobs/pains/gains 0-10 and add/improve/remove; (2) chosen segment and value proposition.
- Workbook table: tab "6 Lean Canvas", version 1, blocks "2. Сегменти клієнтів" and "4. Унікальна ціннісна пропозиція"; row hints verbatim from ZOSHYT.md.

## Check yourself

- Readiness: "A priority segment is chosen; the proposition matches its three main problems" (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md, block A, component 3).
- Segments are distinct and serve different core needs; no persona is built from fewer than 5 data points (see "Best Practices" in segments.md).
- Every claim in the proposition traces to a pain of the chosen segment.

## Lines for the card

```
Decision → chosen_segment: <segment, its three main problems>
Decision → value_proposition: <1-2 sentence statement>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
