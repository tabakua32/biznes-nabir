# Tab 11: product map

Read at step 5 of SKILL.md (tab 11 "Карта продуктів").

## Tab 11 columns and formulas [NO DONOR]

Source: ZOSHYT.md, tab "11 Карта продуктів"; the note of the tab; `spilne/rozrakhunok.py` → `karta_produktiv()`.

The tab adapts the matrix below: instead of market growth and relative market share it uses the change of the owner's own sales and the strength score against competitors (1–10). The 80/20 column is the contribution to positive margin profit; loss-making products are analysed separately (tab note).

Two thresholds, entered once, above the table: "Зростання власних продажів за рік від:" and "«Ми сильні», якщо оцінка проти конкурентів (1–10) не нижча за:".

Table columns, in this order: Продукт або послуга | Виручка за 12 місяців, грн | Маржинальність, % | Маржинальний прибуток, грн | Частка позитивного прибутку | Накопичена частка | Група 80/20 | Зміна продажів до минулого року, % | Сила проти конкурентів (1–10) | Група продукту | Рішення | Ресурсомісткість (1–5) | Прибуток зірок (службове).

The owner enters: Продукт або послуга; Виручка за 12 місяців, грн; Маржинальність, %; Зміна продажів до минулого року, %; Сила проти конкурентів (1–10); Рішення; Ресурсомісткість (1–5). The rest are formulas. "Група продукту" is one of: Зірка, Дійна корова, Знак питання, Баласт. Ресурсомісткість: 1 — мінімальна; 2 — низька; 3 — середня; 4 — висока; 5 — дуже висока; it counts the time of the team and the owner, the complexity of processes and the load of equipment, and does not affect the BCG group.

Summary under the table: Група продукту | Кількість | Частка прибутку (for Зірка, Дійна корова, Знак питання, Баласт); "Продукти, що формують близько 80% позитивного прибутку (А)"; "Усього продуктів у карті".

Numbers: run `spilne/rozrakhunok.py` → `karta_produktiv(produkty, porih_zrostannia, porih_syly)`; show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet. "Група 80/20" follows the workbook formula, and `karta_produktiv()` returns the same: A while the cumulative share before the product is under 80%, B under 95%, C otherwise; a product with margin profit of 0 or less is C. The threshold "Зростання власних продажів за рік від:" is 0.05 in the workbook unless the owner changes it. "Рішення" takes one of: Посилюємо, Тримаємо, Тестуємо, Оптимізуємо, Скорочуємо, Прибираємо.

## BCG Growth-Share Matrix

**Purpose:** Portfolio analysis — classify business units/products by market growth and relative market share

Analyze portfolio for: the owner's products and services.

---

## When to Use

- Portfolio strategy (where to invest, divest, harvest)
- Resource allocation across business units or products
- Product line rationalization
- Strategic planning — balancing growth vs cash generation

---

## Workflow

1. **Define portfolio** — List all business units, product lines, or offerings to analyze
2. **Assess each unit** — Market growth rate + relative market share for each
3. **Plot on matrix** — Classify into Stars, Cash Cows, Question Marks, Dogs
4. **Analyze cash flow dynamics** — Which units generate cash vs consume it?
5. **Determine strategic direction** — Invest, Hold, Harvest, or Divest for each
6. **Check portfolio balance** — Healthy portfolio has all four quadrants represented
7. **Save analysis** — Give the rows to the owner for the workbook

---

## The Matrix

```
                    Relative Market Share
                    HIGH              LOW
                ┌─────────────┬─────────────┐
        HIGH    │   STARS     │  QUESTION   │
  Market        │             │   MARKS     │
  Growth        │  High share │  Low share  │
  Rate          │  High growth│  High growth│
                │  → Invest   │  → Invest   │
                │    heavily  │    or exit   │
                ├─────────────┼─────────────┤
        LOW     │  CASH COWS  │   DOGS      │
                │             │             │
                │  High share │  Low share  │
                │  Low growth │  Low growth │
                │  → Harvest  │  → Divest   │
                │    cash     │    or niche  │
                └─────────────┴─────────────┘
```

### Quadrant Definitions

**Stars** (High Growth + High Share)
- Market leaders in growing markets
- Generate revenue but also consume cash (investment needed to maintain position)
- Strategy: Invest to maintain/grow share. Future Cash Cows.

**Cash Cows** (Low Growth + High Share)
- Market leaders in mature markets
- Generate more cash than needed to maintain position
- Strategy: Harvest cash, invest minimally. Fund Stars and Question Marks.

**Question Marks** (High Growth + Low Share)
- Small players in growing markets. Require heavy investment to compete.
- Binary outcome: become Stars or become Dogs
- Strategy: Selectively invest in the best ones, exit the rest.

**Dogs** (Low Growth + Low Share)
- Weak position in stagnant markets
- Neither generate nor consume significant cash
- Strategy: Divest unless they serve a strategic purpose (loss leader, cross-sell enabler).

---

## Assessment Template

| Business Unit | Market Growth (%) | Relative Share | Quadrant | Cash Flow | Strategic Direction |
|---------------|-------------------|----------------|----------|-----------|-------------------|
| [Name] | [X%] | [vs largest competitor] | Star/Cow/QM/Dog | +/- | Invest/Hold/Harvest/Divest |

**Relative Market Share:** Your share / Largest competitor's share
- > 1.0 = You're the leader
- < 1.0 = You're a follower
- 0.5 = You have half the leader's share

**Market Growth Rate:** Industry growth rate
- Threshold: typically 10% separates "high" from "low" (adjust for industry)

---

## Rules

| Situation | Action |
|---------|------|
| Only Cash Cows, no Stars | Danger — short-term cash but no growth pipeline |
| Only Stars, no Cash Cows | Danger — cash drain, no stable funding source |
| Too many Question Marks | Choose — can't fund them all. Pick winners, exit losers |
| "Dog" has strategic value | Label as "Strategic Dog" with explicit justification |
| Growth rate unclear | Use industry reports, analyst estimates, or 3-year CAGR |
| Relative share hard to calculate | Estimate ranges. Precision matters less than directional accuracy |

---

Portfolio balance (product roles by BCG logic): https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/assortment.md (section "Portfolio balance assessment").

## Output

```markdown
# BCG Matrix Analysis: [Portfolio]

## Portfolio Overview
[Context, number of units, total revenue]

## Matrix Positioning

| Unit | Growth | Rel. Share | Quadrant | Revenue | Direction |
|------|--------|-----------|----------|---------|-----------|

## Cash Flow Dynamics
[Which units fund which? Is the portfolio self-sustaining?]

## Strategic Recommendations
1. **Invest:** [Stars and selected QMs]
2. **Hold:** [Strong Cash Cows]
3. **Harvest:** [Mature Cash Cows]
4. **Divest:** [Dogs without strategic value]

## Portfolio Balance
[Assessment of overall health and 2-3 year outlook]
```

---

In tab-review mode the result is the table with the tab's headers (above), not this template.

## Gates

- [ ] All business units/products listed and assessed
- [ ] Market growth rate sourced (not guessed)
- [ ] Relative market share calculated (vs largest competitor)
- [ ] Strategic direction assigned with rationale
- [ ] Portfolio balance assessed
- [ ] Cash flow dynamics mapped (who funds whom)

Source: zm/bcg — https://github.com/zdenekmach/consulting-frameworks/blob/HEAD/commands/bcg.md
