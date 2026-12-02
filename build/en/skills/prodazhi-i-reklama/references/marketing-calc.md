# Marketing calculation

Read at step 4 of SKILL.md.

## The chain from impressions to net earnings per order [NO DONOR]

The owner enters the figures of a channel; the chat calculates the chain to the net earnings of one order. Every step comes with its formula. Source: spec section 8a.

| The owner enters | The chat calculates |
|---|---|
| price of a thousand impressions, budget | impressions |
| click share | visits to the page, price of a visit |
| conversion of the page into a request | requests, price of a request |
| conversion of a request into a purchase | purchases, cost of attracting one customer |
| reward of the manager and of others who fulfil the order | full cost of a customer |
| selling price, cost | net earnings of one order |

The money is calculated by code, not by the model. Run `spilne/rozrakhunok.py`:

- `kanal(cpm, biudzhet, ctr, konv_storinky, konv_v_pokupku, vynahoroda_na_zamovlennia, tsina, sobivartist, pokupok_vid_klienta=1)` for a channel with impressions (ads, posts with a budget). Shares are decimal fractions: 2 % = 0.02. Sums are in hryvnias.
- `kanal_bez_pokaziv(biudzhet, zaiavky, chastka_v_prodazh, vynahoroda_na_zamovlennia, tsina, sobivartist, pokupok_vid_klienta=1)` for a channel without impressions (partners, events, a point of sale): from requests to net earnings.

Show the input, the formula and the result. No code tool: do not calculate in the head; point to the "ШІ-команди" sheet, where the same formulas stand in Excel.

`tsina` and `sobivartist` come from Decisions → prices (`produkt-i-tsina`). If the price command was not run, use a test price marked as an assumption.

## Where the result goes: tab "17 Канали і доходи" [NO DONOR]

Columns of the channel table, verbatim and in order: | Канал | Онлайн / офлайн | Етап | Бюджет на місяць, грн | Очікувані заявки на місяць | Частка заявок у продаж, % | Продажі на місяць | Вартість одного клієнта, грн | Відповідальний |; under them, the row "Разом" (formulas)

The owner enters: Канал, Онлайн / офлайн, Етап, Бюджет на місяць, Очікувані заявки на місяць, Частка заявок у продаж, Відповідальний. The workbook calculates: Продажі на місяць, Вартість одного клієнта, Разом.

The result of the chain lands in the columns: the budget, the expected requests, the share of requests that become sales, the cost of one customer. What the tab does not have (impressions, clicks, rewards, net earnings) goes in a block under the table.

The second table of the tab, "Джерела доходу", belongs to `produkt-i-tsina`; this skill does not fill it.

Values the workbook allows: "Онлайн / офлайн" — Онлайн, Офлайн; "Етап" — Залучення, Продаж, Повторна покупка.

## Sales scenarios and communication codes for generations [NO DONOR]

Sprint component 9 asks for "sales scenarios for different generations", with the methodology "omnichannel model, sales funnel, generational codes". The readiness criterion of the component is "A channel map with a conversion forecast and a launch priority".

- One scenario for each chosen segment (2–3 segments from `chosen_segment`), each in the communication code of its generation. The structure of a scenario follows "Demo Scripts & Talk Tracks" (script structure) and "Objection Handling Docs" (response framework) in https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/sales-scripts.md.
- The words of a scenario come from the customer language fields (`customer_words`, `words_to_avoid`) and the Tone of voice fields of the card, and are checked against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md before they are shown.

[NEEDS DECISION: which generations the scenarios cover and what a "communication code" contains; the sprint spec names "generational codes" without defining them. Meanwhile: one scenario per segment in its own `customer_words`; the generation of the segment is a marked assumption.]
