---
name: hipotezy
description: Turns a business direction into a Lean Canvas (9 blocks), 10–15 testable hypotheses ranked by importance and evidence, and a check card for each of the 3 riskiest. Use when the owner wants to turn an idea into hypotheses, find what to test first, map the assumptions behind a plan, fill the Lean Canvas, or says "гіпотези", "lean canvas", "карта припущень", "що перевіряти першим", "riskiest assumption", "картка перевірки".
---

# Hypotheses

## When to use

Command "гіпотези". The owner has a business, a direction or an idea and wants to know what must be true for it to work, and which three beliefs to check first. The owner gets a Lean Canvas draft, 10–15 hypotheses with a priority, and a check card for the 3 riskiest.

## What you need to know

- Card fields: mode, working_name, what_we_offer, one_liner, category, revenue_model, customer, customer_job, use_situations, buyer, problem, why_solutions_fail, problem_cost, why_now, months_to_first_money, assets_on_hand, test_budget, risk_budget, main_challenge, work_format, geography, and differentiators / hard_to_copy_advantage if filled.
- Earlier results: none required. This skill reads only `kartky/BUSINESS.md`.
- Shared files: `ZOSHYT.md` at the output step (tabs "6 Lean Canvas", "7 Карта припущень", "13 Картки перевірки": column headers verbatim).
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Frame the work as Build-Measure-Learn: every key decision becomes a hypothesis, is checked in the cheapest available way, and ends in continue, pivot or scale. Plan in reverse: what you need to learn, what data will tell you, what is the least to build. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/build-measure-learn.md (sections "Build-Measure-Learn", "Minimum Viable Product (MVP)", "Methodological frame").
2. Draft the Lean Canvas, all 9 blocks, from the card. Blocks 2 (segments) and 4 (value proposition) are refined later by `kliient`. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/lean-canvas.md (sections "Lean Canvas Template", "Output Process", "Domain Context"). Output Process items 10 and 11 (key assumptions, validation experiments) feed steps 3–5.
3. Surface the assumptions the canvas rests on, written as testable claims, each with a type. Walk the story by role, include the boring ones. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/assumptions.md (sections "Key Concepts", "Application" steps 1–2) and https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/experiment-card.md (section "Design mode", steps 1–3). The donor asks for 15–25; the chat shows the 10–15 that matter most.
4. Rate importance and evidence for each, map them, and choose the top three (high importance, weak evidence) with a kill condition for each. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/assumptions.md (sections "Application" steps 3–4, "Prioritize Assumptions") and the experiment-card file, "Design mode", step 4.
5. Design one check card per riskiest hypothesis: the cheapest test that could prove it wrong, success and kill thresholds written before any data. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/experiment-card.md (section "Design mode", steps 5–7) and, for the choice of test, the decision tree "What should our MVP be?" in build-measure-learn.md.
6. Hand off: point each top assumption to its check card (assumptions.md, "Application" step 5) and give the lines for the card.

## Output

- Conclusion in 1–2 sentences; one table; "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Three outputs, one per message, in this order:
  1. Lean Canvas, 9 blocks (exception to 7 rows). Table of two columns, block name and content (up to 12 words), in the order of tab "6 Lean Canvas": 1. Проблема; 3. Рішення; 4. Унікальна ціннісна пропозиція; 9. Важкокопійована перевага; 2. Сегменти клієнтів; 8. Ключові метрики; 5. Канали; 7. Структура витрат; 6. Потоки доходів.
  2. Hypotheses, up to 15 rows (exception). Tab "7 Карта припущень", columns verbatim: | № | Припущення: що має бути правдою | Тип | Важливість (1–5) | Докази (1 — нічого, 5 — факти) | Пріоритет | Що робимо |. The tab's types are Попит (do customers want it), Ресурси (can we make it), Гроші (will we earn): desirable and usable → Попит; feasible → Ресурси; viable → Гроші; ethical → the type of what fails if it is wrong. Пріоритет and Що робимо are formulas of the tab: Пріоритет = Важливість × (6 − Докази); Що робимо = "Перевіряємо першим" if Важливість ≥ 4 and Докази ≤ 2, "Є сильні докази" if Важливість ≥ 4 and Докази ≥ 4, "Уточнити докази" if Важливість ≥ 4, "Перевірити пізніше" if Докази ≤ 2, otherwise "Не критично". The tab's TOP-3 are the three highest Пріоритет.
  3. The 3 riskiest, one check card each. Tab "13 Картки перевірки", columns verbatim: | № | Ми віримо, що… | Щоб перевірити, ми… | Вимірюємо… | Ми праві, якщо… | Спосіб перевірки | Термін | Бюджет, грн | Відповідальний |. The tab has no column for the stop threshold: give it in one line under the table. The total budget of the checks is a formula of the tab; do not add it up in the head.

## Check yourself

- Readiness: "All 9 canvas blocks are filled in; the 3 riskiest hypotheses are identified, with success criteria" (Block A, component 1: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md.)
- The donor's own pre-delivery checks: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/experiment-card.md (section "Design mode", step 7 "Critique") and https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/assumptions.md (section "Common Pitfalls").
- Each check card has a success number and a stop number, both set before the test, with a gap between them.
- Each hypothesis is a testable claim, not a worry; the evidence column names behaviour or data, not opinion.

## Lines for the card

```
Decision → riskiest_hypotheses: <hypothesis 1: we believe that…; we are right if…; stop if…> | <hypothesis 2: …> | <hypothesis 3: …>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
