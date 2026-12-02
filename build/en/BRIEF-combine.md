# Brief for a combine agent

You are a COMBINE agent. Work and write in English. Reply in Ukrainian, short.

Root: /Users/God_Yurii/Downloads/PROGECT/biznes_kemp_olga/biznes-nabir/build

Read fully, in this order:
1. en/RULES.md — your rules. Combine, do not rewrite.
2. en/INTERFACES.md — how the pack holds together; card field names you must use.
3. en/MAP.md — only the sections for YOUR targets (named in your task), plus the "How to read this file" section.
4. Every donor file your targets list, in full, from donors/ (local cache).
5. en/_skeleton/SKILL.md if you build a skill.

Decisions made by the operator after the frame (apply them):
- A chat opens at most three files per STEP (not per command).
- Card fields added: `Web addresses` (site, socials, map listings) in Business; `Channels and customer cost` and `Landing` in Decisions.
- Command order: price comes before demand test. The test uses the price from `ціна`; if it was not run, a test price marked as an assumption.
- Blocks marked OFF-SPEC in MAP.md are dropped.

Write ONLY your target files, under en/ at the same relative path as in MAP.md (for example en/skills/hipotezy/SKILL.md, en/skills/hipotezy/references/lean-canvas.md, en/skills/hipotezy/references/losses.md). Do not touch other targets, donors/, or anything outside build/en/. Do not commit. Do not translate.

Keep donor wording. Your job is selection, order, de-duplication by pointer, and removal of service material — not paraphrase. Where the spec needs content no donor has, write it from the sprint spec (`textutil -convert txt -stdout "/Users/God_Yurii/Downloads/PROGECT/biznes_kemp_olga/docs/Бізнес_Кемп_Pro_Концепт_спринт_72_завдання_для_команд.docx"`) or the workbook registry (../ZOSHYT.md) and mark it `[NO DONOR]`.

Before you finish, run: `cd /Users/God_Yurii/Downloads/PROGECT/biznes_kemp_olga/biznes-nabir/build && python3 coverage.py --out en` and fix your targets until each is at least 70% words with a high trigram overlap.

Report (Ukrainian, up to 150 words): files written; coverage % and overlap % per target from the script; every `[NO DONOR]` block; every block you dropped beyond MAP.md with the reason; anything in MAP.md you could not follow.
