# Brief for a translation agent

Translate the English build into Ukrainian. This is a TRANSLATION task, not editing: keep every sentence, list item, example, table row, heading level and order. Do not shorten, merge, summarise, add or "improve". Reply to me in Ukrainian, short.

Source root: /Users/God_Yurii/Downloads/PROGECT/biznes_kemp_olga/biznes-nabir/build/en
Target root: /Users/God_Yurii/Downloads/PROGECT/biznes_kemp_olga/biznes-nabir  (the published repo; write each file at the SAME relative path, e.g. build/en/skills/hipotezy/references/lean-canvas.md → skills/hipotezy/references/lean-canvas.md; build/en/losses/x.md → losses/x.md)

Read first, fully: en/GLOSSARY.md (mandatory terms: one Ukrainian word per concept, use it every time), ../ZOSHYT.md (workbook tab and column names — copy them exactly as written there).

Rules:
- Ukrainian only, plain and clear, short sentences where the English is short. Natural Ukrainian, no calques from English, no Russianisms, no officialese («здійснити», «в рамках», «даний», «наразі», «з метою»).
- Keep unchanged: YAML `name`, file paths, raw URLs, code, function names and arguments, `{{field: hint}}` placeholders' field keys if they are code-like (translate the hint text), method names (Lean Canvas, Mom Test, BCG, PESTEL, StoryBrand, Jobs To Be Done, Hormozi), brand and product names.
- Translate YAML `description` (stay under 1024 characters).
- Fixed SKILL.md section headings: When to use → «Коли брати»; What you need to know → «Що потрібно знати»; Steps → «Кроки»; Output → «Результат»; Check yourself → «Перевір сам»; Lines for the card → «Рядки для картки». Decision lines: `Decision → <field>: <value>` → `Рішення → <назва поля>: <значення>` with field names from GLOSSARY.
- Markers: `[NO DONOR]` → `[БЕЗ ДОНОРА]`, `[NEEDS DECISION: …]` → `[ПОТРІБНЕ РІШЕННЯ: …]`.
- Quoted English examples of bad AI phrasing (in copywriting/ai-tells files): translate the pattern into its Ukrainian equivalent and keep the English original in brackets once, so the pattern is still recognisable.
- Workbook names and column headers: exactly as in ZOSHYT.md, even if the glossary prefers another word.

Write only your files. Do not touch build/, other files, or git.

Self-check before finishing: for each file, count English vs Ukrainian list items / table rows / headings — they must match. Run `grep -c` for leftover English sentences in your outputs (only allowed: names, code, URLs, bracketed originals).

Report (Ukrainian, up to 100 words): files written; any term you needed that is not in GLOSSARY (with your choice); anything you could not translate faithfully.
