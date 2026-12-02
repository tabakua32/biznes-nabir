# Реєстр втрат: skills/hroshi

| Донор | Блок | Результат | Де | Причина / що вирізано |
|---|---|---|---|---|
| `vx/break-even-analyzer` | аналізатор беззбитковості | частково збережено | references/break-even.md | вилучено рядок метаданих категорія/складність/працює з та рекламний рядок «Part of Vexlo Toolbox / free report» (S-META, promo); слоган збережено |
| `vx/break-even-analyzer` | проблема | збережено | references/break-even.md | — |
| `vx/break-even-analyzer` | промпт | збережено | references/break-even.md | — |
| `vx/break-even-analyzer` | як користуватися | збережено | references/break-even.md | — |
| `vx/break-even-analyzer` | приклад | збережено | references/break-even.md | узагальнено: «салон на 4 крісла в Баррі» → «бізнес із 4 робочими місцями»; «двоє стилістів на зарплаті» → «двоє працівників на зарплаті»; «товари й комісії за картки» → «матеріали й комісії за картки»; «на 4 крісла / на крісло» → «робочих місць / на робоче місце»; «Один стиліст» → «Один працівник» |
| `vx/break-even-analyzer` | порада наостанок | збережено | references/break-even.md | — |
| `pm/metrics-dashboard` | дашборд метрик продукту | частково збережено, ~85% | references/metrics.md | вирізано: `$ARGUMENTS` → «бізнес власника»; посилання productcompass і рядок «For case studies» (S-LINKS); Further Reading (S-LINKS); крок 6 «Recommend tools» з назвами вендорів (S-TOOLS); «Save ... as a markdown document» (S-TOOLS). Узагальнено: рядки розкладки «HEALTH: [Latency] [Error Rate] [NPS]» → «[Скарги] [Повернення] [Рейтинг]»; «BUSINESS: [MRR] [CAC] [LTV] [Churn]» → «[Виручка] [Вартість заявки] [Заробіток з продажу] [Повторні]». Заголовки зсунуто на один рівень вниз |
| `pm/pre-mortem` | pre-mortem: аналіз ризиків запуску продукту | збережено | references/stop-signals.md | — |
| `pm/pre-mortem` | мета | збережено | references/stop-signals.md | «on $ARGUMENTS» → «на плані власника» |
| `pm/pre-mortem` | контекст | збережено | references/stop-signals.md | — |
| `pm/pre-mortem` | інструкції | збережено | references/stop-signals.md | «PRD» → «план»; крок 7 «Save the Output» вилучено (S-TOOLS) |
| `pm/pre-mortem` | нотатки | збережено | references/stop-signals.md | «(the live-qa skill)» вилучено (S-LINKS); Further Reading вилучено (S-LINKS) |
| `[БЕЗ ДОНОРА]` | вхідні дані, розрахунок, перевірка бюджету ризику | написано | references/finmodel.md | з ZOSHYT.md, вкладка 8, rozrakhunok.py, складова 11 ТЗ спринту; 6 проти 12 місяців вирішив оператор: 12 місяців і 3 сценарії в чаті, М1–М6 у вкладці |

Додано сполучний рядок угорі stop-signals.md (як ризик стає стоп-сигналом): його немає в жодному донорі; єдиний місток між pre-mortem і полем «стоп-сигнали».

Порядок: файли беззбитковості / метрик / стоп-сигналів іде за порядком MAP; жоден блок не переставлено. У SKILL.md порядок роботи такий: вхідні дані → заробіток → беззбитковість → 12 місяців і сценарії → бюджет ризику → метрики → стоп-сигнали.
