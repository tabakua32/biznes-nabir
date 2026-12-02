# Test log

Read at step 6 of SKILL.md.

## Test log [NO DONOR]

Source: sprint spec component 10 (social page, "MVP для тесту попиту") and the filter "Попит"; ZOSHYT.md tabs 13 and 15.

What it is: one running record of what the test returned, kept against the success criterion set at step 1.

A request is a person who left their details or wrote to buy or ask. Likes, views and comments are not counted; "reaction" is not a separate counter.

| Date | Channel | Requests | Success criterion (threshold) | Result against the criterion |
|---|---|---|---|---|

- One row per day and channel (social page, personal messages, intake form).
- Requests are written as seen. No number is estimated or rounded up; an empty row stays empty.
- The criterion is the line "Ми праві, якщо…" of tab "13 Картки перевірки" (written by `hipotezy`) or the XYZ hypothesis from step 1.
- The total goes on as `test_counters` (requests). They read in the filter "Попит": "Реакції і заявки на соцсторінці або попередні домовленості з клієнтами".
- The requests are handed to `perevirka-popytu` for the column "Ми побачили, що… (фактичний результат та джерело даних)" of tab "15 Картки висновку". The decision on the direction stays with `rishennia-i-pitch`.

- The address of the social page goes to the card field `web_addresses`.
