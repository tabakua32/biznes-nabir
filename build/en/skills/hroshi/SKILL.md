---
name: hroshi
description: Builds the financial model of a business direction: sales earnings, break-even point, 12 months of results, three scenarios (pessimistic, base, optimistic), payback, a check against the risk budget, key metrics and stop signals. Use when the owner asks how much to invest, when it pays back, how many sales cover the bills, or what number means stop. Command word "гроші"; also "фінмодель", "беззбитковість", "окупність", "скільки треба продавати".
---

# Money (hroshi)

## When to use

Command "гроші". Prices and the first product version are set; the owner wants to know what it costs to start, how many sales cover the bills, and when to stop. The owner gets the break-even point, 12 months, three scenarios, a risk budget verdict, key metrics and stop signals.

## What you need to know

- Card fields: risk_budget, test_budget, assets_on_hand, months_to_first_money, revenue_model, key_metrics (written).
- Earlier results: Decisions → prices, first_product_version, channels_and_customer_cost from `prodazhi-i-reklama` (cost per request, requests to sales), test_counters, riskiest_hypotheses.
- Shared files: spilne/rozrakhunok.py at steps 2–5 (`zarobitok_z_prodazhu`, `tochka_bezzbytkovosti`, `model_12_misiatsiv`, `stsenarii`); ZOSHYT.md tab "8 Фінансова модель" for column headers.
- The card is the best source, not a precondition: an empty field never stops the skill. The break-even prompt says "never proceed with a missing input": here that means ask only what only the owner knows, otherwise state a labeled estimate.

## Steps

1. Collect the inputs: price, cost per unit, tax, monthly sales, fixed costs (with owner pay), startup investment. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hroshi/references/finmodel.md (section "Inputs").
2. Sales earnings. Run `spilne/rozrakhunok.py` → `zarobitok_z_prodazhu()`; show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet. Read: finmodel.md (section "Calculation").
3. Break-even point. Clean the inputs first (Step 1 of the donor prompt: fixed vs variable, owner pay, real average sale after discounts), then run `tochka_bezzbytkovosti()`. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hroshi/references/break-even.md (sections "The prompt", "How to use it", "Example"). Give the margin of safety and the three levers from the prompt.
4. 12 months and three scenarios. Run `model_12_misiatsiv()` and `stsenarii()`. Read: finmodel.md (section "Calculation").
5. Risk budget check: startup investment against `risk_budget`. Read: finmodel.md (section "Risk budget check").
6. Key metrics: one North Star, 3–5 inputs, health, business; each with definition, target, alert threshold. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hroshi/references/metrics.md (sections "Domain Context", "Instructions").
7. Stop signals: run the pre-mortem on the plan; every Launch-Blocking Tiger and every "Track" item gets the number or event that triggers it. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hroshi/references/stop-signals.md.

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) sales earnings, break-even point, margin of safety; (2) months, up to 12 rows (exception to 7 rows); (3) three scenarios and the risk budget verdict; (4) key metrics; (5) stop signals.
- Workbook table: tab "8 Фінансова модель", result block, columns verbatim from ZOSHYT.md: | Показник, грн | М1 | М2 | М3 | М4 | М5 | М6 | Разом за 6 міс |
- Every number about money comes from `spilne/rozrakhunok.py` with input, formula and result shown.

## Check yourself

- Readiness: "The model is calculated in the working workbook; the investment does not exceed the owner's risk budget" (component 11, https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md).
- Donor checks: the three classic mistakes in https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hroshi/references/break-even.md (owner pay forgotten, variable cost called fixed, list price instead of average sale after discounts).
- Every stop signal has a number or an event and an owner; the break-even is in sales per month and per working day.

## Lines for the card

```
Decision → sales_earnings: <earnings after tax per sale>
Decision → break_even_point: <sales per month, per working day>
Decision → startup_investment: <sum, and within or above risk_budget>
Decision → stop_signals: <signal, trigger, owner; one per line>
Card → key_metrics: <North Star and 3–5 input metrics>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
