---
name: lendynh
description: Turns the offer, the chosen segment, the brand style and the proof into landing page texts (screen by screen) and one finished single-file HTML landing page that works on a phone and on a desktop, with colours, fonts and logo taken only from DESIGN.md. Use when the owner wants a landing page, a one-page site, a sales page, or says "лендинг", "зроби сторінку", "landing", "сайт на одну сторінку", or when conversions on a page are low.
---

# Landing page

## When to use

Command "лендинг". Run after the offer, the name and the brand style exist (it also runs alone). The owner gets screen texts in `kartky/LANDING.md` and one HTML file.

## What you need to know

- Card fields: what_we_offer, one_liner, working_name, customer, customer_job, problem, problem_cost, objections, not_for_whom, customer_words, words_to_avoid, numbers / customers / testimonials (Proof), mood_3_words, tone_by_situation, voice_words_use, voice_words_avoid, voice_examples, target_action, business_goal; web_addresses (links for the footer).
- Earlier results: chosen_segment, value_proposition, offer, prices, name, verdict (only if Go).
- Shared files: `spilne/kopiraityng.md` at step 4; `kartky/DESIGN.md` at step 7 (the only source of colours, fonts, logo); `spilne/dyzain.md` at step 8.
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Collect the inputs from the card and the earlier results. Missing proof: use logic or demonstration, never invent numbers, reviews or names. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/lendynh/references/screens-copy.md (sections "Inputs", "Assistant Behavior", item 1 "Extract key elements").
2. Build the structure first, then write the copy section by section into `kartky/LANDING.md`. Screen list for service or product: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/lendynh/references/html-build.md (section "Screen sets"). Writing order and output format: screens-copy.md (sections "Landing Page Structure", "Assistant Behavior", "Output Format"). Page structure rules: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng/frameworks.md.
3. Score the messaging. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/lendynh/references/storybrand.md (section "Quick Diagnostic: Is Your Messaging Working?"; the worked example shows the filled shape). Fix the lowest items before going on.
4. Check the texts against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md (section "Check before delivering"), then https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng/ai-tells.md, before showing anything.
5. Check the texts for conversion. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/lendynh/references/cro-check.md (sections "Initial Assessment", "CRO Analysis Framework", "Landing Page CRO", "Form Optimization").
6. Only if the page promotes an event the owner runs, sponsors, speaks at or attends: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/lendynh/references/event.md (sections "Before Starting", "The Universal Arc", "Measurement").
7. Build the HTML file: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/lendynh/references/html-build.md (section "One-file HTML landing"). Open `kartky/DESIGN.md`; use colours, fonts and the logo only from it.
8. Last check before output: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/dyzain.md (and `dyzain/antislop.md`, pre-flight) against `kartky/DESIGN.md`; check the file at phone width and at desktop width.

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) the screen texts as a table, one row per screen: | Screen | Headline | Button |, up to 7 rows, the full text lives in `kartky/LANDING.md`; (2) the HTML file as a whole, in its own message, without the 40-line limit; (3) check yourself and lines for the card.

## Check yourself

- Readiness: no sprint component covers this skill, so readiness.md has no line for it (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md); the checks below are the criterion.
- Donor checks: the messaging score in storybrand.md (aim 40+ of 50); the CRO framework in cro-check.md; the pre-delivery check in `spilne/kopiraityng.md`; the pre-flight in `spilne/dyzain/antislop.md`.
- Owner can verify: a stranger names what you do in 5 seconds; one target action only; colours, fonts and logo match `DESIGN.md`.

## Lines for the card

```
Decision → landing: <screen set (service or product); target action; file name of the HTML>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
