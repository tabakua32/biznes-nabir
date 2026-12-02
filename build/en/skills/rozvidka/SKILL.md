---
name: rozvidka
description: Builds a draft of the business card (BUSINESS.md) from the open web, every field with a source or marked "ask". Reads the site, social pages, map and marketplace listings, the state register and news; asks the owner at most six questions for what the web could not answer. Use at the start, when the owner types "розвідка", gives the business name, a site or a social page, or asks to fill in the card from what is public.
---

# Rozvidka

## When to use

Command "розвідка". The owner names the business and gives a site or a social page, or neither. The owner gets a draft of the Business section of the card, every field with a source or "ask", and a coverage score.

## What you need to know

- Card fields written: industry, city, years_in_business, team_size, annual_turnover, main_products, main_customers, work_format, geography, web_addresses (site, socials, map listings), Proof (numbers, customers, testimonials).
- Earlier results: none.
- Shared files: none.
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Read the rules on evidence: approval gates, role, the one rule, evidence levels. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rozvidka/references/evidence.md (sections "Approval gates", "Role", "The one rule", "Evidence levels").
2. Ask the name and the website, and whether there is a public reviews page. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rozvidka/references/evidence.md (section "Setup: ask the user first").
3. Read what already exists: the chat first, then the open sources. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rozvidka/references/where-to-look.md (sections "What you do", "Where to look", "What to look for by type").
4. Give every field one of the five answers: found / ask / not in the list / variants / note. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rozvidka/references/where-to-look.md (sections "Output", "Limits").
5. Interview the owner, at most six questions, only for what the web could not answer. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rozvidka/references/evidence.md (section "Steps", step 2).
6. Show the draft, wait for approval, write it, score the coverage. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rozvidka/references/evidence.md (sections "Steps" 3 and 4, "Rules", "Output format").

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words): field, value, mark, source; "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: the draft of the card; the coverage score with the three biggest gaps.

## Check yourself

- Readiness: no sprint component covers this skill, so readiness.md has no line for it (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md); the checks below are the criterion.
- The donor's own checks: the "Rules" and "Limits" sections of the reference files; every value has a source or "ask", nothing is estimated.
- Every field has a source or an "ask"; no number is estimated; nothing was entered behind a login.

## Lines for the card

```
Card → Business: industry, city, years_in_business, team_size, annual_turnover, main_products, main_customers, work_format, geography, web_addresses; Proof: numbers, customers, testimonials
```

rozvidka writes card sections, not Decisions (INTERFACES.md section 3).

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
