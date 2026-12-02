---
name: test-popytu
description: Runs the demand test on the owner's direction. Sets the success criterion, builds the offer with a test price, sets up a social page, writes 10 personal messages, prepares a request intake form and starts a test log. Use when the owner wants to know whether anyone will actually ask or pay before building more. Trigger words - тест, test the demand, offer, social page, first requests, "will anyone want this".
---

# Demand test

## When to use

Command "тест". The direction has a value proposition and a segment, and the owner wants real reactions and requests before spending more. The owner gets an offer with a test price, a social page, 10 personal messages, a request intake and a log that counts reactions and requests against a success criterion.

## What you need to know

- Card fields: working_name, what_we_offer, one_liner, customer, customer_job, problem, use_situations, test_budget, assets_on_hand; Tone of voice fields (mood_3_words, voice_words_use, voice_words_avoid) only if already filled; web_addresses if filled. Card: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/kartky/BUSINESS.md
- Earlier results: value_proposition, chosen_segment, riskiest_hypotheses, prices. In the recommended order `ціна` runs before this command: take its price. If `ціна` has not run, set a test price marked as an assumption. The offer carries the test price; `prices` is written later by `produkt-i-tsina`.
- Shared files: spilne/kopiraityng.md at steps 2, 3 and 4 (write, check against the pre-delivery check (kopiraityng.md, section "Check before delivering"), then against ai-tells.md, then deliver).
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Set the success criterion before anything is published: one XYZ hypothesis ("At least X% of Y will do Z") and 2-3 low-effort experiments, each with hypothesis, method, metric and success threshold. Take the hypothesis from `riskiest_hypotheses` when it exists. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/test-popytu/references/success-criterion.md (section "Design Lean Startup Experiments (New Product)").
2. Build the offer from the value proposition and the segment. Start with "Step 0: Pick a Starving Crowd", the six components of "The Anatomy of a Complete Offer" and "The 6-Step Process"; use the "Assistant Behavior", "Offer-Building Framework" and "Output File Format" of the OFFER template to run the conversation and to write the file; run "The Diagnostic Loop" on an offer that already exists; end with "The Test" and "Banned Vocabulary". Use the test price. Check the text against https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md before showing it. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/test-popytu/references/offer.md
3. Set up the social page in the priority network: avatar, profile header, highlights, 3 first posts or a reel, the test offer with a call to leave a request. Use "Before Creating Content", "Platform Quick Reference", "Content Pillars Framework", "Hook Formulas" and "Short-Form Video". Check every text against kopiraityng.md before showing it. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/test-popytu/references/social-page.md
4. Write 10 personal messages to people from the segment, each one different. Use "Writing Principles", "Structure", "Follow-Up Sequences", "Before You Send", "Quality Check", "What to Avoid". Check every text against kopiraityng.md before showing it. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/test-popytu/references/outreach.md
5. Prepare the request intake: up to three fields, what the person sees after sending, how requests are counted. Use "Core Principles", "Field-by-Field Optimization", "Post-Submit Experience", "Measurement", "Common Signup Flow Patterns" (waitlist / early access). Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/test-popytu/references/intake.md
6. Start the test log and give the owner the counters to fill. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/test-popytu/references/test-log.md
7. Money: the test price is stated, not computed. Any number built from it (margin, share of requests that pay) comes from `spilne/rozrakhunok.py`; show input, formula, result. No code tool: do not compute; point to the "ШІ-команди" sheet.

## Output

- Conclusion in 1-2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Several outputs, one per message, in this order: (1) success criterion; (2) offer with the test price; (3) social page: avatar and header, highlights, 3 posts (up to 60 words each), test offer; (4) personal messages, 10 in two messages of five; (5) request intake; (6) test log.
- The test log is not a workbook tab. Requests go to tab "15 Картки висновку", column "Ми побачили, що… (фактичний результат та джерело даних)".

## Check yourself

- Readiness (component 10, social page): "The page is published before the gala presentation; at the pitch the team shows the first reactions and requests." Source: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md. "Reactions" here is the sprint's word; this set counts requests only (test-log.md).
- Donor checks: "The Test" and "The Diagnostic Loop" in offer.md; "Quality Check" and "Before You Send" in outreach.md.
- The success criterion was set before publishing; the offer has a price, a time limit that is real, and one action to take; no number in the log is invented.

## Lines for the card

```
Decision → offer: <value>
Decision → test_counters: requests <n>
```

Card fields this skill also fills: target_action; Proof (numbers, customers, testimonials); web_addresses (the address of the social page).

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
