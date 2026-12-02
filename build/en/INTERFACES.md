# INTERFACES — how the pack holds together

English working names for the build. Each maps 1:1 to a Ukrainian name of spec section 5 and 10; translation swaps the name, never the concept. One concept, one name.

## 1. Commands and files

The owner writes the repo link and one command word. The chat reads `AGENTS.md`, opens the skill router by raw URL, then the reference file named by the current step.

| # | Command (UA) | Skill folder | Writes | Reads first |
|---|---|---|---|---|
| 1 | розвідка | `rozvidka` | draft of BUSINESS.md, every field with a source or "ask" | open web: site, social pages, maps, listings |
| 2 | допит | `dopyt` | missing BUSINESS.md fields (up to 12 questions); or completed rows of pasted tab 9, 11, 12 | BUSINESS.md |
| 3 | гіпотези | `hipotezy` | Lean Canvas (9 blocks), 10–15 hypotheses, 3 riskiest with a check card | BUSINESS.md |
| 4 | ринок | `rynok-i-konkurenty` | audience size, 3 trends, 5–7 competitors, 5 complaints, free niche | BUSINESS.md, hypotheses |
| 5 | клієнт | `kliient` | 2–3 segments, jobs/pains/gains 0–10, add/improve/remove, value proposition | BUSINESS.md, market result |
| 6 | ціна | `produkt-i-tsina` | first product version, assortment with roles, price levels, margin, discounts, revenue sources | competitors, segment, value proposition |
| 7 | перевірка | `perevirka-popytu` | invitation, focus-group guide, interview guide, protocol, conclusion cards, Lean Canvas v2, decision | hypotheses, segment, value proposition |
| 8 | тест | `test-popytu` | offer, social page, 10 personal messages, request intake, test log | value proposition, segment, Product.working_name, Tone of voice if filled |
| 9 | бренд | `brend` | ideology, names, tone of voice, brand style, SVG logo, carriers; fills DESIGN.md and BUSINESS.md "Tone of voice" | value proposition, segment, offer |
| 10 | продажі | `prodazhi-i-reklama` | channels online/offline, funnel, marketing calculation per channel, sales scripts, Facebook/Instagram ads | prices, offer, segment, Tone of voice |
| 11 | гроші | `hroshi` | finmodel inputs, 12 months, 3 scenarios, break-even point, risk budget check, stop signals | prices, channel calculation, Resources |
| 12 | запуск | `zapusk` | owner responsible and team, processes, suppliers, legal form, hiring/retention, roadmap, Action Plan, plan/fact | all Decisions so far |
| 13 | рішення | `rishennia-i-pitch` | 7 filters with evidence, Go / Pivot / Stop, self-score by jury criteria, 12-slide pitch | all Decisions, counters |
| 14 | лендинг | `lendynh` | LANDING.md screen texts and one HTML file | offer, DESIGN.md, Tone of voice, proof |

Service commands, no skill, in `AGENTS.md`: **картка** (print the filled card for moving to another chat) and **команди** (list commands and recommend the next step; donor: `kw/smb-onboard` "business diagnostic" + "closing offer").

Recommended order: 1 → 2 → 3 → 4 → 5 → 6 → 7 → 8 → 9 → 10 → 11 → 12 → 13 → 14. `produkt-i-tsina` runs before `test-popytu` (operator decision): an offer without a price does not test willingness to pay. `test-popytu` runs before `brend` (spec 4): it takes Product.working_name and reads Tone of voice only if already filled. Every skill also runs on its own (spec principle 7): missing inputs are filled from the conversation, by search with a source, or by a marked assumption.

## 2. `kartky/BUSINESS.md` fields

Smart blank in the card: `{{<field>: <hint>}}`. `rozvidka` fills from the web first, `dopyt` asks the rest.

| Section | Field (working name) | UA name (spec 5) | Required | Filled by |
|---|---|---|---|---|
| Mode | mode | режим: докручую наявне / запускаю нове | yes | dopyt |
| Business | industry | галузь | yes | rozvidka |
| | city | місто | yes | rozvidka |
| | years_in_business | років на ринку | yes | rozvidka |
| | team_size | людей у команді | yes | rozvidka |
| | annual_turnover | річний оборот | yes | rozvidka → dopyt |
| | main_products | головні продукти | yes | rozvidka |
| | main_customers | головні клієнти | yes | rozvidka |
| | main_challenge | головний виклик | yes | dopyt |
| | work_format | формат роботи | yes | rozvidka |
| | geography | географія | yes | rozvidka |
| | web_addresses | веб-адреси: сайт, соцсторінки, карти | no | rozvidka, test-popytu (social page) |
| Product | working_name | робоча назва | yes | dopyt |
| | what_we_offer | що пропонуємо | yes | dopyt |
| | one_liner | опис одним реченням | yes | dopyt |
| | category | категорія | yes | dopyt |
| | revenue_model | модель заробітку | yes | dopyt |
| Segment | customer | хто клієнт | yes | dopyt → kliient |
| | customer_job | задача клієнта | yes | dopyt → kliient |
| | use_situations | ситуації використання | yes | dopyt → kliient |
| | buyer | хто вирішує про покупку | yes | dopyt → kliient |
| Problem | problem | яку проблему розвʼязуємо | yes | dopyt → kliient |
| | why_solutions_fail | чому наявні рішення не працюють | yes | dopyt → rynok |
| | problem_cost | у що вона обходиться | yes | dopyt |
| Alternatives | direct_competitors | прямі конкуренти | yes | rynok |
| | other_ways | інші способи | yes | rynok |
| | do_nothing | «нічого не робити» | yes | rynok |
| Why now | why_now | причина | yes | dopyt |
| | months_to_first_money | строк до перших грошей | yes | dopyt |
| Resources | assets_on_hand | що вже є | yes | dopyt |
| | test_budget | бюджет перевірки | yes | dopyt |
| | risk_budget | бюджет ризику | yes | dopyt |
| Difference | differentiators | чим відрізняємось | no | rynok |
| | why_us | чому обирають нас | no | rynok |
| | hard_to_copy_advantage | важкокопійована перевага | no | rynok |
| Objections | objections | три заперечення і відповідь | no | perevirka → prodazhi |
| | not_for_whom | кому не підходимо | no | kliient |
| Switching | push / pull / habit / anxiety | що штовхає / тягне / тримає / лякає | no | perevirka |
| Customer language | customer_words | слова клієнта про проблему | no | rynok, perevirka |
| | words_to_avoid | слова, яких уникаємо | no | perevirka |
| Proof | numbers / customers / testimonials | цифри, клієнти, відгуки | no | rozvidka, test-popytu |
| Tone of voice | mood_3_words | настрій трьома словами | brend | brend |
| | tone_by_situation | тон у різних ситуаціях | brend | brend |
| | voice_words_use | слова, які вживаємо | brend | brend |
| | voice_words_avoid | слова, яких уникаємо | brend | brend |
| | voice_examples | приклади «так» і «не так» | brend | brend |
| Goals | business_goal | бізнес-ціль | no | dopyt |
| | target_action | цільова дія клієнта | no | test-popytu |
| | key_metrics | ключові метрики | no | hroshi |
| Decisions | see section 3 | Рішення | skills | skills |

Not in the card (spec 5): event-only fields of tab 1 (name, company, expectations, team colour). Donor fields left out on purpose: B2B personas (spec 5), paid-ads account context (`mk/product-marketing` §13), connected tools, cadence and output preference (`kw/onboard-checklist`). Note: `customer_words` and Tone of voice `voice_words_avoid` are two different things (customer language vs our voice); keep both names.

## 3. Decisions: the lines each skill hands on

Format, one per line, field name verbatim: `Decision → <field>: <value>` (UA: `Рішення → <назва поля>: <значення>`). These lines let the owner move the work to a new chat.

| Field (working name) | UA (spec 5) | Written by | Read by |
|---|---|---|---|
| riskiest_hypotheses | три найризиковіші гіпотези | hipotezy | perevirka, test, rishennia |
| competitors_and_niche | конкуренти й ніша | rynok-i-konkurenty | kliient, produkt-i-tsina, rishennia |
| chosen_segment | обраний сегмент | kliient | perevirka, test, brend, prodazhi, lendynh |
| value_proposition | ціннісна пропозиція | kliient | perevirka, test, brend, lendynh |
| first_product_version | перша версія продукту | produkt-i-tsina | hroshi, zapusk, rishennia |
| prices | ціни | produkt-i-tsina | prodazhi, hroshi, lendynh |
| offer | оффер | test-popytu | brend, prodazhi, lendynh |
| name | назва | brend | lendynh, rishennia |
| test_counters | лічильники перевірки | perevirka-popytu (interviews: confirmed / asked), test-popytu (requests) | rishennia |
| sales_earnings | заробіток з продажу | hroshi (from `rozrakhunok.zarobitok_z_prodazhu`) | rishennia |
| break_even_point | точка беззбитковості | hroshi | rishennia |
| startup_investment | стартові вкладення | hroshi | rishennia |
| stop_signals | стоп-сигнали | hroshi | zapusk, rishennia |
| owner_responsible | відповідальний | zapusk | rishennia |
| verdict | вердикт | rishennia-i-pitch | zapusk (roadmap), lendynh (only if Go) |
| channels_and_customer_cost | канали й вартість клієнта | prodazhi-i-reklama | hroshi |
| landing | лендинг | lendynh (points to `kartky/LANDING.md`) | — |

`dopyt`, `rozvidka` write card sections, not Decisions. `channels_and_customer_cost` and `landing` are added by the build beyond spec 5 (see "Open" below). `lendynh` writes `kartky/LANDING.md`.

## 4. Shared files: who reads what, at which step

| Shared file | Read by (step) |
|---|---|
| `spilne/kopiraityng.md` (+ `kopiraityng/frameworks.md`, `ai-tells.md`, `editing.md`, `transitions.md`) | test-popytu (before showing offer, posts, messages), brend (manifesto, names, tone examples), prodazhi-i-reklama (ad texts, scripts), lendynh (screen texts), rishennia-i-pitch (slide texts). Rule: write → check against the pre-delivery check (`kopiraityng.md`, section "Check before delivering") → `ai-tells.md` → deliver |
| `spilne/dyzain.md` (+ `dyzain/antislop.md`) | brend (logo, carriers, brand style), lendynh (HTML build, last check before output) |
| `spilne/rozrakhunok.py` | dopyt (tab 11: `karta_produktiv`), rynok (`serednie`), perevirka (`chastka`), produkt-i-tsina (`zarobitok_z_prodazhu`, `zvazhenyi_zarobitok`), prodazhi (`kanal`, `kanal_bez_pokaziv`), hroshi (`zarobitok_z_prodazhu`, `tochka_bezzbytkovosti`, `model_12_misiatsiv`, `stsenarii`), zapusk (`proideno_shliakhu`) |
| `kartky/BUSINESS.md` | every skill, step "What you need to know" |
| `kartky/DESIGN.md` | written by brend; read by lendynh (the only source of colours, fonts, logo) |
| `kartky/LANDING.md` | written and read by lendynh |
| `ZOSHYT.md` | any skill that outputs a workbook table: column headers verbatim |

## 5. Skill → reference files (from MAP.md)

| Skill | References, in step order |
|---|---|
| rozvidka | where-to-look.md, evidence.md |
| dopyt | (router holds the grilling core) grilling-laws.md, card-mode.md, tab9-risks.md, tab11-products.md, tab12-focus.md |
| hipotezy | build-measure-learn.md, lean-canvas.md, assumptions.md, experiment-card.md |
| rynok-i-konkurenty | market-size.md, competitors.md, reviews.md, positioning.md |
| kliient | segments.md, jobs-pains-gains.md, value-proposition.md |
| perevirka-popytu | recruiting.md, interview-guide.md, focus-group.md, analysis.md, conclusion-cards.md, canvas-v2.md |
| test-popytu | success-criterion.md, offer.md, social-page.md, outreach.md, intake.md, test-log.md |
| brend | platform.md, manifesto.md, naming.md, tone-of-voice.md, logo.md, design-md-format.md, carriers.md |
| produkt-i-tsina | three-approaches.md, pricing.md, monetizing.md, assortment.md |
| prodazhi-i-reklama | channels.md, funnel.md, leads-math.md, marketing-calc.md, sales-scripts.md, ads.md, ad-creative.md |
| hroshi | finmodel.md, break-even.md, metrics.md, stop-signals.md |
| zapusk | team.md, processes.md, hiring.md, legal-and-suppliers.md, roadmap.md, plan-fact.md |
| rishennia-i-pitch | filters.md, readiness.md, minto.md, pitch.md |
| lendynh | screens-copy.md, storybrand.md, cro-check.md, event.md, html-build.md |

## 6. Decided (integration, operator decisions)

1. A chat opens at most three files **per step** (AGENTS.md, "How a command runs").
2. `prodazhi-i-reklama` hands on `channels_and_customer_cost` (priority channel, cost of one customer). Added beyond spec 5; Ukrainian name to confirm: en/OPEN-QUESTIONS.md.
3. `rozvidka` writes the site and social links into `web_addresses`; `test-popytu` adds the address of the social page.
4. `test-popytu` runs before `produkt-i-tsina` and carries a test price marked as an assumption; `prices` is written later by `produkt-i-tsina`.
5. "Reaction" is not a separate term. A request (заявка) is a person who left their details or wrote to buy or ask. `test_counters` from `test-popytu` counts requests.
6. Landing form: a file without a server cannot send a form; the button leads to where the owner already takes requests (a Google Form or Tally link, Telegram, Viber or phone); the chat asks the owner for the link.
7. Empty `kartky/DESIGN.md`: run `бренд` first.
8. Financial model: workbook tab 8 has 6 months; `hroshi` gives 12 months and 3 scenarios via `spilne/rozrakhunok.py` next to the tab.
9. Loss registers: a skill keeps its register at `skills/<name>/references/losses.md`; a card, a shared file family and AGENTS.md/README.md keep theirs at `losses/<target path with / replaced by __>.md` (e.g. `losses/kartky__BUSINESS.md.md`).

Questions only the organiser can answer: `OPEN-QUESTIONS.md`.
