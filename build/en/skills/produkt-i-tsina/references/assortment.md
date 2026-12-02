# Assortment with roles and discount policy

Read at step 4 of SKILL.md.

## Assortment matrix, price architecture, BCG logic [NO DONOR]

Source: sprint component 8 "Assortment and price policy" (`build/donors/local__sprint/sprint-spec.md`).

- What to develop: an assortment matrix with product roles (entry, core, margin, premium), a price architecture by levels, a target margin, a discount policy.
- Method: assortment matrix, price architecture, BCG logic.
- Readiness criterion: a full list of products with prices, cost and margin.
- Workbook: tab "8 Фінансова модель", columns `Джерело доходу / продукт`, `Ціна за одиницю, грн`, `Витрати на одиницю, грн` (the cells `Заробіток з продажу, грн` and `Заробіток після податку, грн` are formulas; the numbers come from `spilne/rozrakhunok.py`).
- [NEEDS DECISION: what each role (entry, core, margin, premium) means in terms of price level and margin; the spec names the roles and gives no definition. Meanwhile: ask the owner which product plays which role, or mark the role as an assumption.]
- [NEEDS DECISION: the target margin value; the spec asks for "target margin" and gives no number. Until decided, ask the owner or mark an assumption.]
- [NEEDS DECISION: the discount policy rules (what discount, to whom, when); the spec names "discount policy" only. Price psychology to use meanwhile: `pricing.md`, sections "Pricing Psychology" and "Price Anchoring".]

## Revenue sources [NO DONOR]

Source: `ZOSHYT.md`, tab "17 Канали і доходи", block "Джерела доходу". Columns, verbatim and in order: `Джерело` | `Тип` | `Опис` | `Ціна, грн` | `Частка в доході, %`. The row `Разом` is a formula. The shares must add up to 100%. `Тип` takes one of the workbook values: Разовий продаж, Підписка, Пакет послуг, Додаткові товари, Оренда, Навчання, Франшиза або ліцензія, Комісія.

## Portfolio Balance Assessment

**Healthy portfolio:** Cash Cows fund Stars and selected Question Marks. Dogs are being managed down.

| Check | Status |
|-------|--------|
| Cash Cow cash > Star + QM investment needs? | Yes/No |
| At least 1 Star positioned to become next Cash Cow? | Yes/No |
| Question Marks have clear invest/exit criteria? | Yes/No |
| Dogs have explicit exit timeline or strategic justification? | Yes/No |

Source: `zm/bcg` — https://github.com/zdenekmach/consulting-frameworks/blob/HEAD/commands/bcg.md
