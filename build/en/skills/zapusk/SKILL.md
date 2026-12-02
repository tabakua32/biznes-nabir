---
name: zapusk
description: Turns a validated direction into a launch plan - who is responsible and the team, key processes, suppliers and partners, legal form and permits, whom to hire and how to keep key people, a 90-day roadmap, a personal Action Plan, and the plan/fact check a month later. Use when the owner asks what is needed to launch, who does what, how to staff it, what to do in the first 90 days, or types the command "запуск".
---

# Launch

## When to use

Command "запуск". The owner has a direction (ideally after prices and money) and needs the operating model and a plan. The owner gets a named responsible person and team, a resource list, a 90-day roadmap and an Action Plan.

## What you need to know

- Card fields: assets_on_hand, test_budget, risk_budget, team_size, main_challenge, business_goal, key_metrics, working_name, what_we_offer.
- Earlier results (all Decisions so far): first_product_version, prices, channels_and_customer_cost, break_even_point, startup_investment, stop_signals, riskiest_hypotheses, test_counters, verdict (if present).
- Shared files: spilne/rozrakhunok.py at step 7; spilne/kopiraityng.md at step 4 (job post, offer letter).
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Responsible person and team. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/team.md (section "Roles in the team").
2. Key processes: one SOP per key process, with RACI. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/processes.md (sections "How It Works", "Output", "Tips").
3. Suppliers and partners, legal form and permits, retaining key people. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/legal-and-suppliers.md.
4. Whom to hire: job post, interview guide, offer letter. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/hiring.md (Phases 1 to 5). Check every text against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md before showing it.
5. Roadmap 90 days: stages, KPIs of the first quarter, first demand tests, decision points. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/roadmap.md (section "Roadmap 90 days").
6. Personal Action Plan: up to three goals, tasks with owner, deadline, budget, how it will be checked. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/roadmap.md (section "Action Plan 90 days").
7. Plan/fact a month later: run `spilne/rozrakhunok.py` → `proideno_shliakhu()`; show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet. Then log learnings. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/plan-fact.md.

Steps 5 to 7 can run alone: the owner may come back only for the plan/fact check.

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) responsible person and team; (2) processes, suppliers, legal form, hiring; (3) roadmap 90 days; (4) Action Plan; (5) plan/fact, when asked.
- Workbook table: tab "18 Action Plan 90 днів", columns verbatim from ZOSHYT.md: | Ціль | Задача | Відповідальний | Дедлайн | Бюджет, грн | Результат: як перевіримо | Статус |
- Workbook table: tab "22 Зустріч через місяць", the owner's columns: | Факт через місяць | Коментар |

## Check yourself

- Readiness, component 12: "A list of the resources and people needed for the launch"; component 13: "A plan that the owner carries into his personal Action Plan" (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md).
- Hiring: the pre-delivery rules are in hiring.md (Phase 3, "checkable from a resume"; "compensation is a number or a band").
- Every task has one named person, a deadline and a way to check it.

## Lines for the card

```
Decision → owner_responsible: <name of the person responsible for the launch>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
