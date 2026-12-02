---
name: dopyt
description: Interviews the owner in rounds of questions, each with a recommended answer, until nothing is left unknown, and fills the missing fields of the business card (BUSINESS.md) with up to 12 questions. Also completes pasted rows of workbook tab 9 (external forces and risks), tab 11 (product map) or tab 12 (my focus) in the same columns. Use after the draft of the card, when the owner types "допит" or "загриль", asks to stress-test a plan, or pastes tab 9, 11 or 12 to be filled.
---

# Dopyt

## When to use

Command "допит". The card has empty or "ask" fields, or the owner pastes tab 9, 11 or 12 of the workbook. The owner gets the missing card fields filled from their own answers (up to 12 questions), or the completed rows of the tab with the same columns.

## What you need to know

- Card fields read: all of `kartky/BUSINESS.md`, to find what is empty or marked "ask".
- Card fields written: mode, main_challenge, annual_turnover; Product: working_name, what_we_offer, one_liner, category, revenue_model; Segment: customer, customer_job, use_situations, buyer; Problem: problem, why_solutions_fail, problem_cost; Why now: why_now, months_to_first_money; Resources: assets_on_hand, test_budget, risk_budget; Goals: business_goal.
- Earlier results: the draft of the card from `rozvidka`, if there is one; for tab 12, the result of tab 11.
- Shared files: `spilne/rozrakhunok.py` → `karta_produktiv()` at step 5 (tab 11); `ZOSHYT.md` at step 5 for the column headers of the tabs.
- The card is the best source, not a precondition: an empty field never stops the skill.

## Steps

1. Choose the mode. The owner pasted rows of tab 9, 11 or 12: tab-review mode (step 5). Otherwise: card mode. Then check the limiter: is grilling needed at all? Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/grilling-laws.md (section "When to RUN grilling, and when not").
2. Card mode: read the card and find the empty fields and the fields marked "ask". If the card has content, take the return-session path (show it, ask what changed, update only that). Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/card-mode.md (sections "Workflow (product marketing context)", "Quick start", "Workflow (SMB onboard)").
3. Grill: put the questions in rounds, by the text below, one recommended answer to each. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/grilling-laws.md (sections "Working method: rounds", "Laws").
4. Card mode, close: show the full profile before writing, wait for approval, write only the changed fields. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/card-mode.md (sections "Step 4: Confirm and save", "Tips", "The interview questions").
5. Tab-review mode: take the column headers from `ZOSHYT.md`, complete the rows in the same columns, one tab at a time. Tab 9 — Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/tab9-risks.md. Tab 11 — Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/tab11-products.md; run `spilne/rozrakhunok.py` → `karta_produktiv()`; show input, formula, result; no code tool: do not compute, point to the "ШІ-команди" sheet. Tab 12 — Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/tab12-focus.md (needs the result of tab 11).
6. Confirm the shared understanding in one paragraph (what we build, what we deliberately do not, by which criterion it is done), then hand on the lines. Read: https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/grilling-laws.md (sections "Laws", "Leaving the skill").

### The grilling text

Interview the user relentlessly until you reach a shared understanding. Map this as a **design tree**: every decision branches into the decisions that hang off it.

Work the tree in **rounds**. The **frontier** is every decision whose prerequisites are already settled: the questions you can ask _now_ without guessing at answers you haven't heard yet. Ask the whole frontier in one round: number each question and give your recommended answer. Then wait for the user's answers before the next round.

Format a round like so:

```
❓ **Q1** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>

---

❓ **Q2** - **<question title>**: <question body, might be multiple paragraphs, including multiple choices>

➡️ <your recommended answer>
```

Word each question so "yes" accepts your recommended answer.

Each round the user answers reshapes the tree: settled decisions push the frontier outward and unblock questions that depended on them. Recompute the frontier and ask the next round. A question whose answer depends on another question still open in this round belongs to a _later_ round, not this one.

Finding _facts_ is your job, never the user's. When a frontier question needs a fact from the environment (filesystem, tools, etc.), dispatch a sub-agent with a fresh context window to find it; don't ask the user for anything you could look up yourself. Don't block on it: a running exploration is an unsettled prerequisite, so only the questions downstream of it wait for the sub-agent to report; ask the rest of the frontier now. The _decisions_ are the user's: put each to them and wait.

In a chat without sub-agents, do the lookup yourself: from the card, from earlier results, or from the open web with a source.

The session is done when the frontier is empty: every branch of the design tree visited, nothing left silently assumed. Do not act on it until the user confirms you have reached a shared understanding.

### Card mode limit [NO DONOR]

Source: INTERFACES.md section 1 (command "допит": missing card fields, up to 12 questions).

- Ask at most 12 questions in total for the whole card, however many rounds it takes. Group related fields into one question (for example `customer`, `customer_job`, `use_situations` and `buyer` in one question about the customer) so that the fields listed under "What you need to know" fit into the limit.
- Skip a field that is already filled in the card or by `rozvidka` with a source; show it as a recommended answer to confirm instead of asking it open.
- Fields left without an answer after the last question: fill them from the conversation, by search with a source, or by an honest assumption marked as such.

### Tab-review mode [NO DONOR]

Source: INTERFACES.md section 1; ZOSHYT.md (tabs 9, 11, 12).

- The owner pastes tab 9, 11 or 12 (the rows as copied from the workbook). Return the completed rows in the same columns and the same order, with the headers verbatim in Ukrainian.
- Fill the columns whose owner in `ZOSHYT.md` is `dopyt`. Where the owner's input is missing, ask it by the grilling rounds with a recommended answer, or mark an honest assumption. Formula columns: give the same number with the formula.
- Do not touch the columns that belong to other skills or to the person. Do not change the pasted values of the owner.

## Output

- Conclusion in 1–2 sentences; one table (up to 7 rows, cell up to 12 words); "check yourself" up to 3 points; lines for the card.
- One screen: up to 40 lines, up to 150 words outside the table. No intro, no method explanation, at most 3 options.
- Card mode, several outputs, one per message: each round of questions in the format of the grilling text; at the end, the table of the filled fields (field, value, mark: owner's answer or assumption), then the lines for the card.
- Tab-review mode: the completed rows in the columns of the tab, verbatim headers from `ZOSHYT.md`; a tab with more than 7 rows goes in parts of up to 7 rows, one per message. Tabs 9 (up to 12 risk rows) and 11 (up to 15 product rows) are not among the 7-row exceptions, so they go in parts.

## Check yourself

- Readiness: no sprint component covers this skill, so readiness.md has no line for it (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/rishennia-i-pitch/references/readiness.md); the checks below are the criterion.
- The donor's own checks: the frontier is empty and the shared understanding is confirmed (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/grilling-laws.md, "Laws"); BCG "Gates" (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/tab11-products.md); "Common pitfalls" of the six-force scan (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/tab9-risks.md); "Tips" (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/dopyt/references/card-mode.md).
- No question was asked whose answer lies in the card or on the open web; every recommended answer is worded so that "yes" accepts it; every assumption is marked as such.

## Lines for the card

```
Card → Mode: mode; Business: main_challenge, annual_turnover; Product: working_name, what_we_offer, one_liner, category, revenue_model; Segment: customer, customer_job, use_situations, buyer; Problem: problem, why_solutions_fail, problem_cost; Why now: why_now, months_to_first_money; Resources: assets_on_hand, test_budget, risk_budget; Goals: business_goal
```

dopyt writes card sections, not Decisions (INTERFACES.md section 3). In tab-review mode the result is the completed rows of the tab.

What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.
