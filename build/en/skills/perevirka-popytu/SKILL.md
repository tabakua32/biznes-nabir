---
name: perevirka-popytu
description: Checks the riskiest hypotheses with real people before anything is built or sold. Writes the invitation, the interview guide and the focus-group guide, keeps the protocol of what respondents said, counts how many confirmed the problem, fills the conclusion cards, rewrites the Lean Canvas as version 2 and gives a decision, pivot or scale. Use when the owner wants to check an idea with customers, interview people, run a focus group, see who confirms the problem, or says "перевірка".
---

# Demand check with people (перевірка)

## When to use

Command "перевірка". The owner has hypotheses and a segment and needs facts from customers, not opinions. The owner gets: an invitation, an interview guide, a focus-group guide, a protocol with counters, conclusion cards for the three riskiest hypotheses, Lean Canvas version 2 and a decision.

## What you need to know

- Card fields: customer, customer_job, use_situations, buyer, problem, why_solutions_fail, problem_cost, city, test_budget. Writes: objections, push / pull / habit / anxiety, customer_words, words_to_avoid.
- Earlier results: riskiest_hypotheses (from `hipotezy`), chosen_segment and value_proposition (from `kliient`), the Lean Canvas version 1.
- Shared files: `spilne/kopiraityng.md` at step 1 (the invitation); `spilne/rozrakhunok.py` at step 4 (`chastka`, `serednie`); `ZOSHYT.md` at steps 4, 6 and 7 (tabs 6, 14, 15: column headers verbatim).
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Find the people and write the invitation: 10 invited, be happy with 5; the owner's best customers first; every call ends with "Who else should we talk to?". Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/perevirka-popytu/references/recruiting.md (sections "Customer Interviews (Live Conversations)", "Outreach email template"; "Local SMB Prospecting Reference" when the segment is local small businesses). Write the invitation, then check it against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md before showing it.
2. Write the interview guide for the 3 riskiest hypotheses: questions about the past, no pitch. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/perevirka-popytu/references/interview-guide.md (section "Customer Interview Script"). Add "Keep Asking Why" from recruiting.md.
3. Write the focus-group guide: roles and 8 questions. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/perevirka-popytu/references/focus-group.md (section "Guide: focus-group questions").
4. Run the focus group and 3–5 interviews (the owner does this; the chat does not contact anyone). Record facts and quotes in the protocol, then count: `spilne/rozrakhunok.py` → `chastka()` (confirmed of asked) and `serednie()` (average current spending); show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet. Read: focus-group.md (sections "Protocol", "Counters of the tab").
5. Summarise each interview and analyse all of them: compliments and future promises are not evidence; separate facts from interpretation; a commitment is not a completed action. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/perevirka-popytu/references/analysis.md (sections "Summarize Customer Interview", "Workflow", "Review before handing off").
6. Fill one conclusion card per hypothesis against the thresholds written before the check. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/perevirka-popytu/references/conclusion-cards.md (section "Learning mode").
7. Rewrite the Lean Canvas as version 2: what was confirmed, what changed and why, what to test next. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/perevirka-popytu/references/canvas-v2.md.
8. Give the decision, pivot or scale, with the counters. In tab "15 Картки висновку" each card's "Рішення" takes a workbook value (conclusion-cards.md); the cell "Рішення щодо напряму" belongs to `rishennia-i-pitch`, and this decision is its input. Words the owner used about the problem go to `customer_words`; words that put people off go to `words_to_avoid`.

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Parts, one per message, in this order: (1) invitation; (2) interview guide; (3) focus-group guide; (4) protocol and counters; (5) conclusion cards; (6) Lean Canvas version 2 (9 blocks, own message); (7) decision with the lines for the card.
- Workbook table, tab "14 Фокус-група", columns verbatim from ZOSHYT.md: | Респондент | Хто він, який досвід | Як розв'язує проблему зараз | Біль (цитата) | Скільки платить зараз, грн/міс | Реакція на ідею | Залишив контакт |. More than 7 respondents: the rest in the next message.
- Workbook table, tab "15 Картки висновку": | № | Ми вірили, що… (з картки перевірки) | Ми праві, якщо… (критерій) | Ми побачили, що… (фактичний результат та джерело даних) | Висновок | Рішення | Наступний крок |.
- Workbook table, tab "6 Lean Canvas", version 2: 9 blocks and the lines "Що підтвердилося?", "Що змінили та чому?", "Що ще перевірити?".

## Check yourself

- Readiness: "Conclusion cards on 3 hypotheses and a pivot or scale decision" (block A, component 4, https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md).
- The donor's own check: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/perevirka-popytu/references/analysis.md (section "Review before handing off").
- Every protocol cell is a fact or a quote; the counters come from `chastka`; the threshold on each card was set before the check and was not moved.

## Lines for the card

```
Decision → test_counters: interviews — confirmed <N> of <M> asked
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
