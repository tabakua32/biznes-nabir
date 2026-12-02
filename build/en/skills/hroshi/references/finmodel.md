# Finmodel

Read at steps 1, 2, 4 and 5 of SKILL.md.

## Inputs [NO DONOR]

Source: sprint spec component 11 and `ZOSHYT.md` tab "8 Фінансова модель". Product, price and cost per unit come from `produkt-i-tsina` (Decisions → prices, first_product_version); the rest is `hroshi`'s. Fill every row from the conversation or a marked assumption.

| Tab 8 label | Owner | Value comes from |
|---|---|---|
| Джерело доходу / продукт | produkt-i-tsina | Decisions → first_product_version |
| Ціна за одиницю, грн | produkt-i-tsina | Decisions → prices |
| Витрати на одиницю, грн | produkt-i-tsina | Decisions → prices |
| Податок, % від виручки | hroshi | owner; if unknown, a marked assumption |
| Продажі М1, шт … М6, шт | hroshi | owner; test counters from `test_counters` as a guide |
| Постійні витрати на місяць (Сума, грн) | hroshi | list: Оренда, Зарплата команди, Зарплата власника, Реклама, Бренд і сайт, Зв'язок і програми, Доставка і логістика, Бухгалтерія, Інше |
| Стартові вкладення | hroshi | list: Обладнання, Ремонт і облаштування, Перша партія товару, Реклама на старті, Інше |

Owner pay goes into fixed costs as "Зарплата власника" (see references/break-even.md, "The prompt", Step 1).

## Calculation [NO DONOR]

Every number comes from `spilne/rozrakhunok.py`; show input, formula and result. No code tool: do not compute in the head; point to the "ШІ-команди" sheet.
Raw URL: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/rozrakhunok.py

1. `zarobitok_z_prodazhu(tsina, zminni_vytraty, podatok_vidsotok)` → "Заробіток з продажу, грн" and "Заробіток після податку, грн".
2. `tochka_bezzbytkovosti(postiini_vytraty_na_misiats, zarobitok_z_prodazhu)` → "Скільки треба продавати на місяць, щоб вийти в нуль, шт" and "Це приблизно на робочий день (22 дні на місяць), шт". Pass the earnings after tax.
3. `model_12_misiatsiv(prodazhi_po_misiatsiakh, zarobitok_z_prodazhu, postiini_vytraty, startovi_vkladennia)` → monthly profit, accumulated result, "Місяць, коли вкладення повернуться" (payback month).
4. `stsenarii(...)` → three scenarios, multipliers 0.5 / 1.0 / 1.5 by default. The workbook fixes only the pessimistic multiplier ("Якщо продажі будуть удвічі меншими"); 1.5 is a default the owner may change.

Result rows of the workbook, columns verbatim: `Показник, грн | М1 … М6 | Разом за 6 міс`; rows: Виручка, Витрати на продукти, Заробіток з продажів, Податок, Постійні витрати, Прибуток за місяць, Накопичений результат (з урахуванням вкладень).

The workbook tab 8 has 6 months (М1–М6). The chat gives 12 months and 3 scenarios from `spilne/rozrakhunok.py` next to the tab: М1–М6 go into the tab as they are; months 7–12 and the scenarios stay in the chat as a block under the table.

## Risk budget check [NO DONOR]

Source: sprint spec, component 11 readiness criterion and filter "Ризик для ядра".

Compare "Стартові вкладення, грн" (the number from `startovi_vkladennia`) with `risk_budget` from the card. Two outcomes only: investment is within the risk budget, or it is above it by a stated amount. If `risk_budget` is empty, say so, state a marked assumption and show the result under it.
