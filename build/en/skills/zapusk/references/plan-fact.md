# Plan and fact

Read at step 7 of SKILL.md.

## Meeting in a month: plan against fact [NO DONOR]

Source: workbook tab "22 Зустріч через місяць" (ZOSHYT.md). Owner of every input column: `zapusk`. Goals and indicators come from tab 18 (see https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/zapusk/references/roadmap.md).

Entered by the owner: «Дата зустрічі»; «Факт через місяць»; «Коментар»; and four conclusions: «Що я зробив за місяць», «Що показали перевірки нового напряму», «Де застряг і чого не зробив», «Корекція плану на наступні 60 днів».

Formula columns: «Ціль», «Показник», «Було», «План через 90 днів», «Пройдено шляху», «Виконано задач з Action Plan».

Rule of the tab: «Виконання рахується, якщо «Було», «План» і «Факт» — числа.»

«Пройдено шляху»: run `spilne/rozrakhunok.py` → `proideno_shliakhu(bulo, plan, fakt)`; show input, formula `(факт − було) / (план − було) × 100`, result. No code tool: do not compute; point to the "ШІ-команди" sheet.

## Maintaining Learnings

The plan/fact table records the numbers. **Learnings** records what the team found out by shipping: which angles won, which offers flopped, which decisions were made and why. Drafting skills read it before writing so the next brief starts from what's already known.

**Entry format:** one row per learning.
- **Learning:** one sentence, specific enough to change a draft. "Price-anchored headlines beat outcome headlines on the pricing page" works. "Be clearer" doesn't.
- **Evidence:** the test, campaign, or source, with the number and sample size. "Variant B +18% requests, 2,400 visitors per arm, 3 weeks."
- **Applies to:** the channels, segments, or skills it affects.
- **Status:** `active`, `watch` (one data point, worth retesting), or `retired`.

**What earns a place:**
- A test result that reached its planned sample, or the same pattern seen in two or more campaigns
- A decision the user made with a reason (positioning, pricing, a channel cut) that future drafts must respect
- A correction the user gave more than once ("never call it a platform")

**What doesn't:** single-run anecdotes (log those as `watch` or leave them out), task notes, and anything that belongs in another section. A new objection goes in Objections; a new customer phrase goes in Customer Language.

**When to retire an entry:** a later test contradicts it, the product or market changed underneath it (new pricing, new ICP), or it hasn't been relevant for two quarters. Change the status to `retired` and add a line saying why, rather than deleting it, so nobody re-tests a settled question. Move retired rows to the bottom, and archive them once the table passes about 20 active rows.

**Who writes it:** any skill that finishes a test, campaign, or postmortem may propose a row. Show the proposed row to the user and add it on approval.

Source: mk/product-marketing — https://github.com/coreyhaines31/marketingskills/blob/HEAD/skills/product-marketing/SKILL.md
