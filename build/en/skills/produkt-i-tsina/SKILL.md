---
name: produkt-i-tsina
description: Builds the first version of the product, an assortment with roles (entry, core, margin, premium), price levels, margin, discount policy and revenue sources, and checks the price against cost, competitors and customer value. Use when the owner asks what to sell first, what to charge, whether the price is too low or too high, how to set discounts, or writes the command "ціна". Also use when a price is needed before a demand test.
---

# Product and price

## When to use

Command "ціна". The owner needs the first version of the product and prices they can learn from. The owner gets: first product version, assortment with roles, price levels, margin per product, discount policy, revenue sources.

## What you need to know

- Card fields: what_we_offer, main_products, revenue_model, customer, customer_job, problem_cost, direct_competitors, other_ways, do_nothing, differentiators, why_us, assets_on_hand, test_budget.
- Earlier results: offer (if it exists), competitors_and_niche, chosen_segment, value_proposition.
- Shared files: `spilne/rozrakhunok.py` at steps 5 and 6.
- The card is the best source, not a precondition: an empty field never stops the skill.
- In the recommended order this command runs before the demand test (`test-popytu`). It sets `prices`; the test takes the price from here.

## Steps

1. Look at the current or planned price through three lenses: cost-plus, competitive, value-based. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/three-approaches.md (sections "The prompt", "How to use it", "Example", "Pro tip").
2. Set the first price as a bet you can learn from; pick the value metric, the levels and the way to research willingness to pay. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/pricing.md (sections "Initial Pricing", "Value Metrics", "Tier Structure Overview", "Pricing Research", "Pricing Checklist", "Task-Specific Questions"). Come back to "When to Raise Prices", "Pricing Page Best Practices" and "Pricing Page Teardown" when the price already exists or goes onto a page.
3. Diagnose the product against the four failure types, choose how you charge, and apply the "because" test. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/monetizing.md (sections "The 4 Failure Types", "Critical Frameworks", "Decision Trees", "The "BECAUSE" Test", "Quick Reference Checklist", "Caveat on WTP Research").
4. Give every product a role (entry, core, margin, premium), set the price architecture by levels, the target margin and the discount policy; check the balance of the assortment. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/assortment.md.
5. Money step: for each product run `spilne/rozrakhunok.py` → `zarobitok_z_prodazhu(tsina, zminni_vytraty, podatok_vidsotok)`; for several products also `zvazhenyi_zarobitok(produkty)`. Show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet.
6. Fill revenue sources (tab "17 Канали і доходи", block "Джерела доходу"); the shares add up to 100%. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/assortment.md (section "Revenue sources").
7. Fix the first product version and the prices as lines for the card.

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) first product version and assortment with roles; (2) price levels and margin with the calculation; (3) discount policy and revenue sources.
- Workbook table: tab "8 Фінансова модель", columns verbatim from ZOSHYT.md: | Джерело доходу / продукт | Ціна за одиницю, грн | Витрати на одиницю, грн | Заробіток з продажу, грн | Заробіток після податку, грн |
- Workbook table: tab "17 Канали і доходи", block "Джерела доходу": | Джерело | Тип | Опис | Ціна, грн | Частка в доході, % |

## Check yourself

- Readiness: "A full list of products with prices, cost and margin" (component 8, https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md).
- Donor's own pre-delivery checks: "Pricing Checklist" in https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/pricing.md and "Quick Reference Checklist" in https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/monetizing.md; the balance table in https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/produkt-i-tsina/references/assortment.md.
- Every price ends with a "because" that traces to customer data, a cost or a competitor you named.

## Lines for the card

```
Decision → first_product_version: <products with roles>
Decision → prices: <price per product / level, margin>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
