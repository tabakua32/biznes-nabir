---
name: prodazhi-i-reklama
description: Builds the sales side of a business direction: channels online and offline with a launch priority, the funnel, the marketing calculation per channel (impressions to cost of one customer and net earnings of an order), sales scripts and objection answers, and Facebook/Instagram ads with texts and visuals. Use when the owner asks where to find customers, which channel to start with, how much a customer costs, what to say to a buyer, how to answer "too expensive", how to run ads, or types the command "продажі". Also "канали", "воронка", "реклама", "скрипт продажу".
---

# Sales and advertising (prodazhi-i-reklama)

## When to use

Command "продажі". Prices and the offer are set; the owner needs to know where the customers will come from, what it costs to get one, and what to say and show them. The owner gets a channel map with a conversion forecast and a launch priority, the calculation per channel, sales scripts, and Facebook/Instagram ads.

## What you need to know

- Card fields: customer, customer_job, buyer, use_situations, one_liner, what_we_offer, direct_competitors, why_us, differentiators, objections, customer_words, words_to_avoid, geography, work_format, assets_on_hand, test_budget, months_to_first_money, target_action, web_addresses, numbers / customers / testimonials (Proof), Tone of voice fields (mood_3_words, tone_by_situation, voice_words_use, voice_words_avoid, voice_examples).
- Earlier results: Decisions → prices, offer, chosen_segment.
- Shared files: `spilne/rozrakhunok.py` at step 4 (`kanal`, `kanal_bez_pokaziv`); `spilne/kopiraityng.md` at steps 5 to 7 (scripts, ad texts); ZOSHYT.md tab "17 Канали і доходи" for column headers.
- The card is the best source, not a precondition: an empty field never stops the skill. No price yet: use a test price marked as an assumption.

## Steps

1. Choose the channels. Start from the engine of growth and the 19 channels; run the Bullseye: brainstorm, rank, prioritize three, test cheaply, focus on one. Mark each channel online or offline. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/channels.md (sections "Three Engines of Growth", "The Bullseye Framework", "Channel Summaries", "Testing Principles", "Decision Trees").
2. Lay out the funnel: stages, the budget rule, what must be customised, nurture after a request. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/funnel.md (sections "The AARRR framing", "What every plan must customize", "Setting the budget scientifically", "Email Drip Campaign Template").
3. Get leads: pick one of the Core Four, a lead magnet and its title, the order in which channels are added. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/leads-math.md (sections "The Core Four Framework", "Decision Tree", "Lead Magnets", "Rule of 100", "The Order").
4. Money step: for each channel run `spilne/rozrakhunok.py` → `kanal()` (with impressions) or `kanal_bez_pokaziv()` (partners, events, a point of sale); show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet. Fill tab 17. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/marketing-calc.md. Give the forecast conversion and the launch priority from the result; the priority channel is the cheapest customer that fits `test_budget`.
5. Write the sales scripts: one scenario per chosen segment and generation, objection answers, a one-pager, a battle card against the main competitor, a proof request after the first sales. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/sales-scripts.md (sections "Core Principles", "Objection Handling Docs", "Battle Cards", "Demo Scripts & Talk Tracks", "Transformation Testimonial Collection Template") and the section "Sales scenarios and communication codes for generations" of marketing-calc.md. Check the text against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md before showing it.
6. Plan the Facebook/Instagram campaign: goal, audience, structure, budget split, retargeting, landing page alignment, the weekly check. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/ads.md (sections "Before Starting", "Campaign Structure Best Practices", "Audience Understanding & Targeting", "Retargeting Strategies", "Landing Page Alignment", "Platform Setup").
7. Write the ad texts and name the visual format. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/ad-creative.md (sections "Generating Ad Copy", "Writing Quality Standards", "Platform Specs", "Generating Ad Visuals"). Check every text against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md, then https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng/ai-tells.md, then deliver.

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) channel map with the launch priority; (2) the calculation of the priority channel (impressions to net earnings of an order: input, formula, result); (3) the funnel in stages; (4) sales scripts per segment, one per message; (5) the ads: up to 3 texts, each up to 60 words, with the visual format.
- Workbook table: tab "17 Канали і доходи", columns verbatim from ZOSHYT.md: | Канал | Онлайн / офлайн | Етап | Бюджет на місяць, грн | Очікувані заявки на місяць | Частка заявок у продаж, % | Продажі на місяць | Вартість одного клієнта, грн | Відповідальний |; the row "Разом" is a formula of the tab
- Every number about money comes from `spilne/rozrakhunok.py` with input, formula and result shown.

## Check yourself

- Readiness: "A channel map with a conversion forecast and a launch priority" (component 9, https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md).
- Donor checks: "Universal Pre-Launch Checklist", "Audit & Recommendation Guardrails" and "Common Mistakes to Avoid" in https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/prodazhi-i-reklama/references/ads.md; "Quality bar" in funnel.md; "Common Mistakes" in ad-creative.md.
- Every channel row has its numbers from `spilne/rozrakhunok.py`; one priority channel is named and its budget fits `test_budget`; every claim in a script or an ad has proof from the card or is marked as an assumption.

## Lines for the card

```
Decision → channels_and_customer_cost: <priority channel; per channel: budget per month, requests, sales, cost of one customer, owner>
Card → objections: <three objections and the answer to each>
```

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
