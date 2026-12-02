# GLOSSARY — English working names → Ukrainian

For the translation stage. One concept, one Ukrainian word: translation swaps the name, never the concept (INTERFACES.md). Sources: spec section 10 (dictionary), spec 5 (card), spec 9 (SKILL.md format), INTERFACES.md, `../ZOSHYT.md` (tab and column names, verbatim).

Rules for the translator:

- Method names stay as they are: Lean Canvas, Mom Test, BCG, PESTEL, StoryBrand, Jobs To Be Done (JTBD), Build-Measure-Learn, Minto, AARRR, Bullseye, Core Four, SMILE & SCRATCH, RACI, SOP, North Star, CRO, Action Plan, Go / Pivot / Stop.
- Workbook tab names and column headers stay verbatim in Ukrainian, even where the word is in the "instead of" column of spec 10 (for example «Припущення», «Реакція на ідею»). The English gloss is only for reading.
- Card field names (`snake_case`) and command words stay as they are in the code; the Ukrainian name goes into prose and into `Рішення → <назва поля>: <значення>` lines only if the operator decides so. Until then the line keeps the field name.
- Donor names (`mk/offers`, …), file paths and raw URLs are not translated.

## 1. Concepts (spec 10 and recurring)

| English | Ukrainian | Note |
|---|---|---|
| hypothesis | гіпотеза | not «припущення», not «віримо, що» (except verbatim tab headers) |
| assumption | гіпотеза | donor word in hipotezy references; same concept |
| success criterion | критерій успіху | not «поріг», not «праві, якщо» |
| threshold (success / stop) | поріг успіху / поріг зупинки | only inside a success criterion; the concept is the criterion |
| segment | сегмент | not «аудиторія», not «цільова» |
| chosen segment | обраний сегмент | Decisions field |
| audience size | розмір аудиторії | fixed output of `ринок` (spec 4, tab 10 «Розмір аудиторії»); not a segment |
| value proposition | ціннісна пропозиція | not «обіцянка клієнту»; tab 16 «Наша обіцянка» is a verbatim label |
| offer | оффер | only the test offer with a price |
| test price | тестова ціна | price in the offer when `ціна` has not run; marked as an assumption |
| request | заявка | a person who left their details or wrote to buy or ask; not «лід», «контакт», «реакція» |
| lead (donor text) | заявка | donor word; same concept |
| reaction | — | not a separate term; count requests (operator decision) |
| sales earnings | заробіток з продажу | not «unit-економіка», «маржа з одиниці» |
| unit economics (donor text) | заробіток з продажу | donor / sprint word; same concept |
| earnings after tax | заробіток після податку | tab 8 |
| net earnings of an order | чистий заробіток з замовлення | spec 8a |
| cost of one customer | вартість одного клієнта | spec 8a, tab 17 |
| full cost of a customer | повна вартість клієнта | spec 8a |
| break-even point | точка беззбитковості | not «точка нуля», «вихід у нуль» |
| margin of safety | запас міцності | `hroshi`, break-even.md |
| payback (month) | окупність (місяць окупності) | tab 8 «Місяць, коли вкладення повернуться» |
| startup investment | стартові вкладення | not the same as test budget or risk budget |
| test budget | бюджет перевірки | card field `test_budget` |
| risk budget | бюджет ризику | card field `risk_budget` |
| fixed costs | постійні витрати | tab 8 |
| cost per unit | витрати на одиницю | tab 8 |
| owner pay | зарплата власника | tab 8 |
| scenario (pessimistic, base, optimistic) | сценарій (песимістичний, базовий, оптимістичний) | `stsenarii` |
| financial model | фінмодель | |
| stop signal | стоп-сигнал | |
| key metrics | ключові метрики | |
| brand style | фірмовий стиль | not «айдентика», «стиль» |
| brand guide | брендбук | the 1–2-page guide in the style card (sprint component 7) |
| style card | картка стилю | `kartky/DESIGN.md` |
| business card (the card) | картка бізнесу | `kartky/BUSINESS.md`; not the printed business card |
| landing card | картка лендингу | `kartky/LANDING.md` |
| printed business card (carrier) | візитка | a carrier, not the card |
| carrier | носій | post, story, avatar; sign, packaging, business card, merch |
| logo | логотип | |
| name (brand) | назва | Decisions field `name` |
| working name | робоча назва | card field `working_name` |
| ideology | ідеологія | brand platform + manifesto |
| brand platform | платформа бренду | |
| manifesto | маніфест | |
| tone of voice | тон голосу | not «голос бренду», not «tone of voice» |
| voice attribute | риса голосу | tone-of-voice.md |
| customer language | мова клієнта | card section; different from our voice |
| social page | соцсторінка | a separate thing from the landing |
| landing | лендинг | a separate thing from the social page; «landing page» in donor text = лендинг |
| screen (of a landing) | екран | |
| screen set | набір екранів | service, product, event |
| target action | цільова дія | one per page |
| request intake | прийом заявок | test-popytu step 5 |
| personal message | особисте звернення | 10 messages in `тест` |
| test log | журнал тесту | |
| demand test | тест попиту | `тест` |
| check card | картка перевірки | tab 13 |
| conclusion card | картка висновку | tab 15 |
| focus group | фокус-група | |
| in-depth interview | глибинне інтервʼю | |
| interview guide | гайд інтервʼю | |
| focus-group guide | гайд фокус-групи | |
| protocol | протокол | tab 14 |
| test counters | лічильники перевірки | Decisions field |
| invitation | запрошення | to respondents |
| first product version | перша версія продукту | not «MVP» in our text; MVP stays only as a method name in donor text |
| MVP (donor text) | перша версія продукту | same concept |
| assortment | асортимент | |
| product role (entry, core, margin, premium) | роль продукту (вхідний, основний, маржинальний, преміальний) | definitions open (OPEN-QUESTIONS.md) |
| price level | ціновий рівень | |
| target margin | цільова маржа | |
| discount policy | знижкова політика | |
| revenue source | джерело доходу | tab 17 |
| channel | канал | online / offline |
| priority channel | пріоритетний канал | |
| funnel | воронка | |
| sales script / sales scenario | сценарій продажу | one name in UA |
| generational code | код покоління | open (OPEN-QUESTIONS.md) |
| competitor | конкурент | direct, other ways, do nothing |
| free niche | вільна ніша | |
| customer complaint | скарга клієнта | |
| roadmap (90 days) | дорожня карта | not «план проєкту на 90 днів» |
| Action Plan | Action Plan | the owner's personal plan; stays in English |
| plan/fact | план/факт | tab 22 |
| owner responsible | відповідальний | Decisions field |
| verdict | вердикт | Go / Pivot / Stop |
| seven filters ("Right to Exist") | сім фільтрів («Право на життя») | |
| readiness criterion | критерій готовності | readiness.md |
| pitch | пітч | 12 slides |
| owner | власник | the business owner who writes the command |
| direction | напрям | the new business direction being checked |
| mode: improve what exists / launch new | режим: докручую наявне / запускаю нове | card field `mode` |
| pre-delivery check | перевірка перед видачею | kopiraityng.md, section "Check before delivering" |
| AI tells | штампи ШІ | ai-tells.md |
| smart blank | розумний пропуск | `{{field: hint}}` |
| marked assumption | чесне припущення з позначкою | not a hypothesis; a stand-in value |
| loss register | реєстр втрат | build file, not translated for the owner |
| "ask" (field mark) | «питати» | rozvidka mark |
| workbook | зошит | |
| "ШІ-команди" sheet | аркуш «ШІ-команди» | verbatim |

## 2. Card fields (`kartky/BUSINESS.md`)

| English (field) | Ukrainian | Note |
|---|---|---|
| mode | режим | Mode |
| industry | галузь | Business |
| city | місто | |
| years_in_business | років на ринку | |
| team_size | людей у команді | |
| annual_turnover | річний оборот | |
| main_products | головні продукти | |
| main_customers | головні клієнти | |
| main_challenge | головний виклик | |
| work_format | формат роботи | |
| geography | географія | |
| web_addresses | веб-адреси | added by the build; name to confirm (OPEN-QUESTIONS.md) |
| working_name | робоча назва | Product |
| what_we_offer | що пропонуємо | |
| one_liner | опис одним реченням | |
| category | категорія | |
| revenue_model | модель заробітку | |
| customer | хто клієнт | Segment |
| customer_job | задача клієнта | |
| use_situations | ситуації використання | |
| buyer | хто вирішує про покупку | |
| problem | яку проблему розвʼязуємо | Problem |
| why_solutions_fail | чому наявні рішення не працюють | |
| problem_cost | у що вона обходиться | |
| direct_competitors | прямі конкуренти | Alternatives |
| other_ways | інші способи | |
| do_nothing | «нічого не робити» | |
| why_now | причина | Why now |
| months_to_first_money | строк до перших грошей | |
| assets_on_hand | що вже є | Resources |
| test_budget | бюджет перевірки | |
| risk_budget | бюджет ризику | |
| differentiators | чим відрізняємось | Difference |
| why_us | чому обирають нас | |
| hard_to_copy_advantage | важкокопійована перевага | |
| objections | три заперечення і відповідь | Objections |
| not_for_whom | кому не підходимо | |
| push / pull / habit / anxiety | що штовхає / тягне / тримає / лякає | Switching |
| customer_words | слова клієнта про проблему | Customer language |
| words_to_avoid | слова, яких уникаємо (мова клієнта) | not the same as voice_words_avoid |
| numbers / customers / testimonials | цифри, клієнти, відгуки | Proof |
| mood_3_words | настрій трьома словами | Tone of voice |
| tone_by_situation | тон у різних ситуаціях | |
| voice_words_use | слова, які вживаємо | |
| voice_words_avoid | слова, яких уникаємо (тон голосу) | not the same as words_to_avoid |
| voice_examples | приклади «так» і «не так» | |
| business_goal | бізнес-ціль | Goals |
| target_action | цільова дія клієнта | |
| key_metrics | ключові метрики | |

### Decisions (`Decision → <field>: <value>` = `Рішення → <назва поля>: <значення>`)

| English (field) | Ukrainian | Note |
|---|---|---|
| riskiest_hypotheses | три найризиковіші гіпотези | hipotezy |
| competitors_and_niche | конкуренти й ніша | rynok-i-konkurenty |
| chosen_segment | обраний сегмент | kliient |
| value_proposition | ціннісна пропозиція | kliient |
| first_product_version | перша версія продукту | produkt-i-tsina |
| prices | ціни | produkt-i-tsina |
| offer | оффер | test-popytu |
| name | назва | brend |
| test_counters | лічильники перевірки | perevirka-popytu, test-popytu |
| sales_earnings | заробіток з продажу | hroshi |
| break_even_point | точка беззбитковості | hroshi |
| startup_investment | стартові вкладення | hroshi |
| stop_signals | стоп-сигнали | hroshi |
| owner_responsible | відповідальний | zapusk |
| verdict | вердикт | rishennia-i-pitch |
| channels_and_customer_cost | канали й вартість клієнта | prodazhi-i-reklama; added by the build, to confirm |
| landing | лендинг | lendynh; added by the build, to confirm |

## 3. SKILL.md format (spec 9)

| English | Ukrainian | Note |
|---|---|---|
| When to use | Коли брати | section 1 |
| What you need to know | Що потрібно знати | section 2 |
| Steps | Кроки | section 3 |
| Output | Результат | section 4 |
| Check yourself | Перевір сам | section 5 |
| Lines for the card | Рядки для картки | section 6 |
| What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows. | Чого бракує, добирай сам: з розмови, пошуком із джерелом, чесним припущенням із позначкою. Питай лише те, що знає тільки власник | final line, verbatim (spec 9) |
| Read at step N of SKILL.md | Читай на кроці N SKILL.md | first line of a reference file |
| Source: | Джерело: | attribution line, donor alias and URL untranslated |
| Card fields read / written | Поля картки: читає / пише | |
| Earlier results | Результати попередніх команд | |
| Shared files | Спільні файли | |
| Readiness | Готовність | quote from readiness.md |
| Donor's own checks | Власні перевірки донора | |
| [NO DONOR] | [БЕЗ ДОНОРА] | build marker; may be removed in the release |
| [NEEDS DECISION: …] | [ПОТРІБНЕ РІШЕННЯ: …] | build marker |

## 4. Commands and files

| English | Ukrainian | Note |
|---|---|---|
| command `rozvidka` (scouting) | розвідка | command word, stays |
| `dopyt` (grilling) | допит | also «загриль» as a trigger |
| `hipotezy` | гіпотези | |
| `rynok-i-konkurenty` | ринок | |
| `kliient` | клієнт | |
| `perevirka-popytu` | перевірка | |
| `test-popytu` | тест | |
| `brend` | бренд | |
| `produkt-i-tsina` | ціна | |
| `prodazhi-i-reklama` | продажі | |
| `hroshi` | гроші | |
| `zapusk` | запуск | |
| `rishennia-i-pitch` | рішення | |
| `lendynh` | лендинг | |
| service command "card" | картка | AGENTS.md |
| service command "commands" | команди | AGENTS.md |
| service command "probe" | проба | AGENTS.md |
| card-mode / tab-review mode (dopyt) | режим картки / режим розбору вкладки | |
| copywriting (shared file) | копірайтинг | `spilne/kopiraityng.md` |
| design (shared file) | дизайн | `spilne/dyzain.md` |
| calculation script | файл розрахунку | `spilne/rozrakhunok.py` |

## 5. Workbook tabs and columns (verbatim from `../ZOSHYT.md`)

Tab names and column headers stay in Ukrainian in both builds. The English column is a reading gloss only.

| Tab (English gloss) | Tab (Ukrainian, verbatim) |
|---|---|
| Start | Старт |
| Business profile | 1 Профіль бізнесу |
| Idea of the direction | 2 Ідея напряму |
| Networking | 3 Нетворкінг |
| World café | 4 Світове кафе |
| Choice of the project | 5 Вибір проєкту |
| Lean Canvas | 6 Lean Canvas |
| Assumption map | 7 Карта припущень |
| Financial model | 8 Фінансова модель |
| Risk map | 9 Карта ризиків |
| Research with AI | 10 Дослідження з ШІ |
| Product map | 11 Карта продуктів |
| My focus | 12 Мій фокус |
| Check cards | 13 Картки перевірки |
| Focus group | 14 Фокус-група |
| Conclusion cards | 15 Картки висновку |
| Brand | 16 Бренд |
| Channels and revenue | 17 Канали і доходи |
| Action Plan 90 days | 18 Action Plan 90 днів |
| Presentation | 19 Презентація |
| Scoring of presentations | 20 Оцінка презентацій |
| For your own business | 21 На свій бізнес |
| Meeting a month later | 22 Зустріч через місяць |

Allowed values read from the workbook V2.0 (data validation and formulas):

| Tab, column | Values (verbatim) |
|---|---|
| 7, Тип | Попит, Ресурси, Гроші |
| 7, Що робимо (formula) | Перевіряємо першим, Є сильні докази, Уточнити докази, Перевірити пізніше, Не критично |
| 9, Сила | Держава і війна, Економіка, Люди і звички, Технології, Інфраструктура і екологія, Закони |
| 9, Рівень (formula) | Високий, Середній, Низький |
| 11, Група 80/20 (formula) | A, B, C |
| 11, Група продукту (formula) | Зірка, Дійна корова, Знак питання, Баласт |
| 11, Рішення | Посилюємо, Тримаємо, Тестуємо, Оптимізуємо, Скорочуємо, Прибираємо |
| 14, Про минуле? / Залишив контакт | Так, Ні |
| 15, Рішення | Підтверджено, Потребує уточнення, Не підтверджено, Не перевірено |
| 15, Рішення щодо напряму | Go, Pivot, Stop, Потрібні додаткові перевірки |
| 16, name criteria | Так, Ні |
| 17, Онлайн / офлайн | Онлайн, Офлайн |
| 17, Етап | Залучення, Продаж, Повторна покупка |
| 17, Тип (Джерела доходу) | Разовий продаж, Підписка, Пакет послуг, Додаткові товари, Оренда, Навчання, Франшиза або ліцензія, Комісія |

Columns and labels that a skill fills (owner as in ZOSHYT.md):

| Tab | Column (English gloss) | Column (Ukrainian, verbatim) |
|---|---|---|
| 1 Профіль бізнесу | Industry | Галузь |
| 1 Профіль бізнесу | City | Місто |
| 1 Профіль бізнесу | Years in business | Скільки років бізнесу |
| 1 Профіль бізнесу | People in the team | Скільки людей у команді |
| 1 Профіль бізнесу | Annual turnover (range) | Річний оборот (діапазон) |
| 1 Профіль бізнесу | Main products or services | Головні продукти або послуги |
| 1 Профіль бізнесу | Who my main customers are | Хто мої головні клієнти |
| 1 Профіль бізнесу | Main business challenge now | Головний виклик бізнесу зараз |
| 2 Ідея напряму | Idea name (working) | Назва ідеї (робоча) |
| 2 Ідея напряму | For whom: who the customer is | Для кого — хто клієнт |
| 2 Ідея напряму | Which customer problem we solve | Яку проблему клієнта розв'язуємо |
| 2 Ідея напряму | What we offer | Що пропонуємо |
| 2 Ідея напряму | Why now | Чому саме зараз |
| 2 Ідея напряму | What is already there for the start (people, equipment, customers, knowledge) | Що вже є для старту (люди, обладнання, клієнти, знання) |
| 2 Ідея напряму | How much I am ready to invest in the check, UAH | Скільки готовий вкласти в перевірку, грн |
| 2 Ідея напряму | In how many months I want the first money | Через скільки місяців хочу перші гроші |
| 6 Lean Canvas | 1. Problem | 1. Проблема |
| 6 Lean Canvas | 3. Solution | 3. Рішення |
| 6 Lean Canvas | 4. Unique value proposition | 4. Унікальна ціннісна пропозиція |
| 6 Lean Canvas | 9. Hard-to-copy advantage | 9. Важкокопійована перевага |
| 6 Lean Canvas | 2. Customer segments | 2. Сегменти клієнтів |
| 6 Lean Canvas | 8. Key metrics | 8. Ключові метрики |
| 6 Lean Canvas | 5. Channels | 5. Канали |
| 6 Lean Canvas | 7. Cost structure | 7. Структура витрат |
| 6 Lean Canvas | 6. Revenue streams | 6. Потоки доходів |
| 6 Lean Canvas | What was confirmed? | Що підтвердилося? |
| 6 Lean Canvas | What changed and why? | Що змінили та чому? |
| 6 Lean Canvas | What else to check? | Що ще перевірити? |
| 7 Карта припущень | Hypothesis: what must be true | Припущення: що має бути правдою |
| 7 Карта припущень | Type | Тип |
| 7 Карта припущень | Importance (1–5) | Важливість (1–5) |
| 7 Карта припущень | Evidence (1 nothing, 5 facts) | Докази (1 — нічого, 5 — факти) |
| 7 Карта припущень | Priority | Пріоритет |
| 7 Карта припущень | What we do | Що робимо |
| 7 Карта припущень | Hypotheses we check first | Припущень, які перевіряємо першими |
| 7 Карта припущень | TOP-3: candidates for the check (final choice by the team) | ТОП-3 · кандидати на перевірку (остаточний вибір за командою) |
| 8 Фінансова модель | Tax, % of revenue | Податок, % від виручки |
| 8 Фінансова модель | Revenue source / product | Джерело доходу / продукт |
| 8 Фінансова модель | Price per unit, UAH | Ціна за одиницю, грн |
| 8 Фінансова модель | Cost per unit, UAH | Витрати на одиницю, грн |
| 8 Фінансова модель | Sales earnings, UAH | Заробіток з продажу, грн |
| 8 Фінансова модель | Earnings after tax, UAH | Заробіток після податку, грн |
| 8 Фінансова модель | Sales M1, pcs | Продажі М1, шт |
| 8 Фінансова модель | M2, pcs | М2, шт |
| 8 Фінансова модель | M3, pcs | М3, шт |
| 8 Фінансова модель | M4, pcs | М4, шт |
| 8 Фінансова модель | M5, pcs | М5, шт |
| 8 Фінансова модель | M6, pcs | М6, шт |
| 8 Фінансова модель | Total, pcs | Разом, шт |
| 8 Фінансова модель | Fixed costs per month | Постійні витрати на місяць |
| 8 Фінансова модель | Sum, UAH | Сума, грн |
| 8 Фінансова модель | Startup investment | Стартові вкладення |
| 8 Фінансова модель | Rent | Оренда |
| 8 Фінансова модель | Equipment | Обладнання |
| 8 Фінансова модель | Team salaries | Зарплата команди |
| 8 Фінансова модель | Repair and fit-out | Ремонт і облаштування |
| 8 Фінансова модель | Owner pay | Зарплата власника |
| 8 Фінансова модель | First batch of goods | Перша партія товару |
| 8 Фінансова модель | Advertising | Реклама |
| 8 Фінансова модель | Brand and site | Бренд і сайт |
| 8 Фінансова модель | Communications and software | Зв'язок і програми |
| 8 Фінансова модель | Advertising at launch | Реклама на старті |
| 8 Фінансова модель | Delivery and logistics | Доставка і логістика |
| 8 Фінансова модель | Other | Інше |
| 8 Фінансова модель | Accounting | Бухгалтерія |
| 8 Фінансова модель | Total fixed costs | Разом постійні витрати |
| 8 Фінансова модель | Total investment | Разом вкладення |
| 8 Фінансова модель | M1 | М1 |
| 8 Фінансова модель | M2 | М2 |
| 8 Фінансова модель | M3 | М3 |
| 8 Фінансова модель | M4 | М4 |
| 8 Фінансова модель | M5 | М5 |
| 8 Фінансова модель | M6 | М6 |
| 8 Фінансова модель | Total for 6 months | Разом за 6 міс |
| 8 Фінансова модель | Revenue | Виручка |
| 8 Фінансова модель | Product costs | Витрати на продукти |
| 8 Фінансова модель | Earnings from sales | Заробіток з продажів |
| 8 Фінансова модель | Tax | Податок |
| 8 Фінансова модель | Fixed costs | Постійні витрати |
| 8 Фінансова модель | Profit for the month | Прибуток за місяць |
| 8 Фінансова модель | Accumulated result (including investment) | Накопичений результат (з урахуванням вкладень) |
| 8 Фінансова модель | How much to sell per month to break even, pcs | Скільки треба продавати на місяць, щоб вийти в нуль, шт |
| 8 Фінансова модель | That is about per working day (22 days a month), pcs | Це приблизно на робочий день (22 дні на місяць), шт |
| 8 Фінансова модель | Startup investment, UAH | Стартові вкладення, грн |
| 8 Фінансова модель | Month when the investment returns | Місяць, коли вкладення повернуться |
| 8 Фінансова модель | Profit for 6 months, UAH | Прибуток за 6 місяців, грн |
| 8 Фінансова модель | If sales are half as high: profit for 6 months, UAH | Якщо продажі будуть удвічі меншими: прибуток за 6 місяців, грн |
| 9 Карта ризиків | Threats to our direction | Загрози для нашого напряму |
| 9 Карта ризиків | Opportunities for our direction | Можливості для нашого напряму |
| 9 Карта ризиків | Risk: what may happen | Ризик: що може статися |
| 9 Карта ризиків | Force | Сила |
| 9 Карта ризиків | Probability (1–5) | Ймовірність (1–5) |
| 9 Карта ризиків | Impact (1–5) | Сила удару (1–5) |
| 9 Карта ризиків | Score | Оцінка |
| 9 Карта ризиків | Level | Рівень |
| 9 Карта ризиків | How to reduce the risk | Як знизити ризик |
| 9 Карта ризиків | Early signal | Ранній сигнал |
| 9 Карта ризиків | Who is responsible | Хто відповідає |
| 9 Карта ризиків | High risks | Високих ризиків |
| 9 Карта ризиків | Medium risks | Середніх ризиків |
| 10 Дослідження з ШІ | Product or service | Продукт або послуга |
| 10 Дослідження з ШІ | City or region | Місто або регіон |
| 10 Дослідження з ШІ | Industry | Галузь |
| 10 Дослідження з ШІ | Who the customer is | Хто клієнт |
| 10 Дослідження з ШІ | Competitors | Конкуренти |
| 10 Дослідження з ШІ | Trends | Тренди |
| 10 Дослідження з ШІ | Audience size | Розмір аудиторії |
| 10 Дослідження з ШІ | Customer complaints | Скарги клієнтів |
| 10 Дослідження з ШІ | Suppliers | Постачальники |
| 10 Дослідження з ШІ | Research question | Питання дослідження |
| 10 Дослідження з ШІ | What we found | Що знайшли |
| 10 Дослідження з ШІ | Source (link) | Джерело (посилання) |
| 10 Дослідження з ШІ | How it changes our decision | Як це змінює наше рішення |
| 10 Дослідження з ШІ | Checked | Перевірено |
| 10 Дослідження з ШІ | Competitor | Конкурент |
| 10 Дослідження з ШІ | Site or page | Сайт або сторінка |
| 10 Дослідження з ШІ | How it differs | Чим відрізняється |
| 10 Дослідження з ШІ | Price, UAH | Ціна, грн |
| 10 Дослідження з ШІ | Weak spot | Слабке місце |
| 10 Дослідження з ШІ | Average competitor price, UAH | Середня ціна конкурентів, грн |
| 11 Карта продуктів | Growth of own sales per year from: | Зростання власних продажів за рік від: |
| 11 Карта продуктів | "We are strong" if the score against competitors (1–10) is not below: | «Ми сильні», якщо оцінка проти конкурентів (1–10) не нижча за: |
| 11 Карта продуктів | Product or service | Продукт або послуга |
| 11 Карта продуктів | Revenue for 12 months, UAH | Виручка за 12 місяців, грн |
| 11 Карта продуктів | Margin, % | Маржинальність, % |
| 11 Карта продуктів | Margin profit, UAH | Маржинальний прибуток, грн |
| 11 Карта продуктів | Share of positive profit | Частка позитивного прибутку |
| 11 Карта продуктів | Cumulative share | Накопичена частка |
| 11 Карта продуктів | 80/20 group | Група 80/20 |
| 11 Карта продуктів | Change of sales against last year, % | Зміна продажів до минулого року, % |
| 11 Карта продуктів | Strength against competitors (1–10) | Сила проти конкурентів (1–10) |
| 11 Карта продуктів | Product group | Група продукту |
| 11 Карта продуктів | Decision | Рішення |
| 11 Карта продуктів | Resource intensity (1–5) | Ресурсомісткість (1–5) |
| 11 Карта продуктів | Count | Кількість |
| 11 Карта продуктів | Share of profit | Частка прибутку |
| 11 Карта продуктів | Star | Зірка |
| 11 Карта продуктів | Cash cow | Дійна корова |
| 11 Карта продуктів | Question mark | Знак питання |
| 11 Карта продуктів | Ballast | Баласт |
| 11 Карта продуктів | Products that make about 80% of positive profit (A) | Продукти, що формують близько 80% позитивного прибутку (А) |
| 11 Карта продуктів | Products in the map, total | Усього продуктів у карті |
| 12 Мій фокус | Main star by profit (hint from the product map) | Головна зірка за прибутком (підказка з карти продуктів) |
| 12 Мій фокус | Share of profit the stars give | Частка прибутку, яку дають зірки |
| 12 Мій фокус | My focus for 90 days, in one sentence | Мій фокус на 90 днів — одним реченням |
| 12 Мій фокус | Product | Продукт |
| 12 Мій фокус | What exactly we do | Що саме робимо |
| 12 Мій фокус | Expected result | Очікуваний результат |
| 12 Мій фокус | What we do | Що робимо |
| 12 Мій фокус | What we free: time, people, money | Що звільнимо: час, люди, гроші |
| 13 Картки перевірки | We believe that… | Ми віримо, що… |
| 13 Картки перевірки | To check it, we… | Щоб перевірити, ми… |
| 13 Картки перевірки | We measure… | Вимірюємо… |
| 13 Картки перевірки | We are right if… | Ми праві, якщо… |
| 13 Картки перевірки | Check method | Спосіб перевірки |
| 13 Картки перевірки | Deadline | Термін |
| 13 Картки перевірки | Budget, UAH | Бюджет, грн |
| 13 Картки перевірки | Responsible | Відповідальний |
| 13 Картки перевірки | Total budget of the checks, UAH | Загальний бюджет перевірок, грн |
| 13 Картки перевірки | TOP-3: a hint, not an automatic replacement of the cards | ТОП-3 · підказка, не автоматична заміна карток |
| 14 Фокус-група | Host | Ведучий |
| 14 Фокус-група | Note-taker 1 | Нотатор 1 |
| 14 Фокус-група | Note-taker 2 | Нотатор 2 |
| 14 Фокус-група | Observer | Спостерігач |
| 14 Фокус-група | Question | Питання |
| 14 Фокус-група | About the past? | Про минуле? |
| 14 Фокус-група | Tell me how you solved [the problem] the last time? | Розкажіть, як ви розв'язували [проблему] останній раз? |
| 14 Фокус-група | What was the most inconvenient in it? | Що в цьому було найнезручніше? |
| 14 Фокус-група | How much money and time did you spend on it last month? | Скільки грошей і часу ви на це витратили минулого місяця? |
| 14 Фокус-група | What have you already tried instead? Why did it not fit? | Що ви вже пробували замість цього? Чому не підійшло? |
| 14 Фокус-група | Who decides on such a purchase for you? | Хто у вас приймає рішення про таку покупку? |
| 14 Фокус-група | Where did you look for a solution the last time? | Де ви шукали рішення востаннє? |
| 14 Фокус-група | (We show the idea) What is clear here and what is not? | (Показуємо ідею) Що тут зрозуміло, а що ні? |
| 14 Фокус-група | Who is ready to leave a contact to get the first offer? | Хто готовий залишити контакт, щоб отримати першу пропозицію? |
| 14 Фокус-група | Respondent | Респондент |
| 14 Фокус-група | Who they are, what experience | Хто він, який досвід |
| 14 Фокус-група | How they solve the problem now | Як розв'язує проблему зараз |
| 14 Фокус-група | Pain (quote) | Біль (цитата) |
| 14 Фокус-група | How much they pay now, UAH/month | Скільки платить зараз, грн/міс |
| 14 Фокус-група | Reaction to the idea | Реакція на ідею |
| 14 Фокус-група | Left a contact | Залишив контакт |
| 14 Фокус-група | People asked | Опитано людей |
| 14 Фокус-група | Left a contact (count) | Залишили контакт |
| 14 Фокус-група | Share of those who left a contact | Частка тих, хто залишив контакт |
| 14 Фокус-група | How much they pay now on average, UAH/month | Скільки в середньому платять зараз, грн/міс |
| 15 Картки висновку | We believed that… (from the check card) | Ми вірили, що… (з картки перевірки) |
| 15 Картки висновку | We are right if… (criterion) | Ми праві, якщо… (критерій) |
| 15 Картки висновку | We saw that… (actual result and data source) | Ми побачили, що… (фактичний результат та джерело даних) |
| 15 Картки висновку | Conclusion | Висновок |
| 15 Картки висновку | Decision | Рішення |
| 15 Картки висновку | Next step | Наступний крок |
| 15 Картки висновку | Decision on the direction | Рішення щодо напряму |
| 15 Картки висновку | Why this decision was taken | Чому прийняли таке рішення |
| 16 Бренд | For whom (customer) | Для кого (клієнт) |
| 16 Бренд | What problem they have (who…) | Яка в нього проблема (який…) |
| 16 Бренд | What we do | Що ми робимо |
| 16 Бренд | Unlike (alternative, competitors) | На відміну від (альтернатива, конкуренти) |
| 16 Бренд | Description of the business in one sentence | Опис бізнесу одним реченням |
| 16 Бренд | Our promise | Наша обіцянка |
| 16 Бренд | AI request for names | Запит до ШІ для назв |
| 16 Бренд | Name variant | Варіант назви |
| 16 Бренд | Easy to say | Легко вимовити |
| 16 Бренд | Easy to write down by ear | Легко записати на слух |
| 16 Бренд | Not like competitors | Не схожа на конкурентів |
| 16 Бренд | Total "Yes" | Сума «Так» |
| 16 Бренд | Chosen name | Обрана назва |
| 16 Бренд | Colour 1 (code, e.g. #273A8A) | Колір 1 (код, напр. #273A8A) |
| 16 Бренд | Colour 2 | Колір 2 |
| 16 Бренд | Colour 3 | Колір 3 |
| 16 Бренд | Font | Шрифт |
| 16 Бренд | Mood (3 words) | Настрій (3 слова) |
| 16 Бренд | Tone of voice: how we speak to the customer | Тон голосу: як ми говоримо з клієнтом |
| 16 Бренд | AI request for the brand style | Запит до ШІ для фірмового стилю |
| 16 Бренд | AI request for the logo | Запит до ШІ для логотипа |
| 16 Бренд | Description of the chosen logo variant | Опис обраного варіанту логотипа |
| 17 Канали і доходи | Channel | Канал |
| 17 Канали і доходи | Online / offline | Онлайн / офлайн |
| 17 Канали і доходи | Stage | Етап |
| 17 Канали і доходи | Budget per month, UAH | Бюджет на місяць, грн |
| 17 Канали і доходи | Expected requests per month | Очікувані заявки на місяць |
| 17 Канали і доходи | Share of requests that become sales, % | Частка заявок у продаж, % |
| 17 Канали і доходи | Sales per month | Продажі на місяць |
| 17 Канали і доходи | Cost of one customer, UAH | Вартість одного клієнта, грн |
| 17 Канали і доходи | Responsible | Відповідальний |
| 17 Канали і доходи | Total | Разом |
| 17 Канали і доходи | Source | Джерело |
| 17 Канали і доходи | Type | Тип |
| 17 Канали і доходи | Description | Опис |
| 17 Канали і доходи | Price, UAH | Ціна, грн |
| 17 Канали і доходи | Share of revenue, % | Частка в доході, % |
| 18 Action Plan 90 днів | Start | Старт |
| 18 Action Plan 90 днів | Finish | Фініш |
| 18 Action Plan 90 днів | Goal: what we achieve | Ціль: що досягаємо |
| 18 Action Plan 90 днів | Indicator | Показник |
| 18 Action Plan 90 днів | Now | Зараз |
| 18 Action Plan 90 днів | In 90 days | Через 90 днів |
| 18 Action Plan 90 днів | Tasks | Задач |
| 18 Action Plan 90 днів | Tasks done | Зроблено задач |
| 18 Action Plan 90 днів | Task completion | Виконання задач |
| 18 Action Plan 90 днів | Goal | Ціль |
| 18 Action Plan 90 днів | Task | Задача |
| 18 Action Plan 90 днів | Responsible | Відповідальний |
| 18 Action Plan 90 днів | Deadline | Дедлайн |
| 18 Action Plan 90 днів | Budget, UAH | Бюджет, грн |
| 18 Action Plan 90 днів | Result: how we will check | Результат: як перевіримо |
| 18 Action Plan 90 днів | Status | Статус |
| 18 Action Plan 90 днів | Reminder | Нагадування |
| 18 Action Plan 90 днів | Tasks in total | Усього задач |
| 18 Action Plan 90 днів | Done | Зроблено |
| 18 Action Plan 90 днів | Plan completion | Виконання плану |
| 18 Action Plan 90 днів | Plan budget, UAH | Бюджет плану, грн |
| 19 Презентація | Ready | Готово |
| 19 Презентація | Slides ready | Готово слайдів |
| 22 Зустріч через місяць | Meeting date | Дата зустрічі |
| 22 Зустріч через місяць | Goal | Ціль |
| 22 Зустріч через місяць | Indicator | Показник |
| 22 Зустріч через місяць | Was | Було |
| 22 Зустріч через місяць | Plan in 90 days | План через 90 днів |
| 22 Зустріч через місяць | Fact in a month | Факт через місяць |
| 22 Зустріч через місяць | Share of the way done | Пройдено шляху |
| 22 Зустріч через місяць | Comment | Коментар |
| 22 Зустріч через місяць | Tasks done from the Action Plan | Виконано задач з Action Plan |
| 22 Зустріч через місяць | What I did in a month | Що я зробив за місяць |
| 22 Зустріч через місяць | What the checks of the new direction showed | Що показали перевірки нового напряму |
| 22 Зустріч через місяць | Where I got stuck and what I did not do | Де застряг і чого не зробив |
| 22 Зустріч через місяць | Plan correction for the next 60 days | Корекція плану на наступні 60 днів |
