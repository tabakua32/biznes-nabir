# Focus group

Read at steps 3 and 4 of SKILL.md.

## Focus-group guide and protocol [NO DONOR]

Source: sprint spec, component 4 "Validation with visionary customers": run one focus group and 3–5 in-depth interviews; record facts, not opinions. Method named by the spec: Customer Development, focus group, in-depth interview. Table texts are from ZOSHYT.md, tab "14 Фокус-група", verbatim.

### Roles

| Ведучий | Нотатор 1 | Нотатор 2 | Спостерігач |
|---|---|---|---|

The host asks, the note-takers write, the observer watches and does not speak. The questions are about the past; the interview guide (interview-guide.md) supplies the probing techniques and the Mom Test rules.

### Guide: focus-group questions (can be edited)

| № | Питання | Про минуле? |
|---|---|---|
| 1 | Розкажіть, як ви розв'язували [проблему] останній раз? | |
| 2 | Що в цьому було найнезручніше? | |
| 3 | Скільки грошей і часу ви на це витратили минулого місяця? | |
| 4 | Що ви вже пробували замість цього? Чому не підійшло? | |
| 5 | Хто у вас приймає рішення про таку покупку? | |
| 6 | Де ви шукали рішення востаннє? | |
| 7 | (Показуємо ідею) Що тут зрозуміло, а що ні? | |
| 8 | Хто готовий залишити контакт, щоб отримати першу пропозицію? | |

Fill "[проблему]" from the card field `problem`. Mark in the third column which questions are about the past.

### Protocol: what respondents said (write facts and quotes, not your own conclusions)

| Респондент | Хто він, який досвід | Як розв'язує проблему зараз | Біль (цитата) | Скільки платить зараз, грн/міс | Реакція на ідею | Залишив контакт |
|---|---|---|---|---|---|---|

### Counters of the tab (formulas)

| Опитано людей | Залишили контакт | Частка тих, хто залишив контакт | Скільки в середньому платять зараз, грн/міс |
|---|---|---|---|

Count with `spilne/rozrakhunok.py`: `chastka` for the share, `serednie` for the average. Show input, formula and result. No code tool: do not compute in the head; point to the "ШІ-команди" sheet.

The same counters feed the line `Decision → test_counters`: how many of those asked confirmed the problem from their own experience.

The workbook has no separate tab for in-depth interviews: enter each interview as one more row of this protocol (12 rows in all).
