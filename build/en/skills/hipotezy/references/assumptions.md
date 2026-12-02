# Assumptions

Read at steps 3 and 4 of SKILL.md.

## Assumption Mapping

## Purpose

Find the beliefs your idea silently depends on, rank them, and pick the few worth testing first.

Every plan is a stack of assumptions: *customers have this problem, they'll notice our solution,
they'll pay for it, we can build it, the channel will carry it.* Most are fine. A few can sink the
idea, and the dangerous ones are usually the ones nobody wrote down because they felt like facts.

The sentence to keep in your head: **you don't need to test everything, you need to test the
assumption that would hurt most if it were wrong and that you know least about.**

It sits between discovery and de-risking: discovery tells you what you've learned, this skill tells you what you're still taking on faith, and the experiment card (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/experiment-card.md) tests it.

## Input

**Works best with:** The idea or plan, and the decision it supports (build it, fund it, launch it).

**Also useful:** The business case, the research you have, the customer and segment, and who must
believe the plan for it to go ahead.

Anything already supplied (for example a pasted context dump) counts as answers already given. Use it and skip whatever it covers;
don't re-ask.

**Arriving empty-handed? That works too.** The skill opens by asking what the idea is and what has
to be true for it to work, and builds the list from your answers. Assumptions it adds itself are
tagged as suggestions for you to confirm.

## Key Concepts

### What an Assumption Is

A statement you believe that the plan needs to be true, and that you have not verified. **Written as
a testable claim**, not a worry: "Customers will try it without a training session,"
not "adoption might be hard."

### Five Kinds of Risk

Sort each assumption by the kind of way the idea could fail:

| Type | The question | Example |
|---|---|---|
| **Desirable** | Do customers want it, and does it solve a problem they feel? | Customers feel the rescheduling pain weekly |
| **Usable** | Can they actually use it without help? | A customer can plan a day in under five minutes |
| **Viable** | Does it work for the business: revenue, cost, channel, legal? | Resellers will sell it for a 15% margin |
| **Feasible** | Can we build and run it? | The service responds in under two seconds at peak load |
| **Ethical** | Could it cause harm or break trust? | Staff location data is acceptable to staff |

Four of these come from the common product-risk framing (value, usability, viability, feasibility).
The fifth is added here because AI and location-data products fail on it, and nobody writes it
down.

### Generating Them: Ask "What Would Have to Be True?"

Walk the idea as a story, from first contact to payment to long-term use, and at each step ask what
has to be true. Do it by role (the user, the buyer, the person who builds it, the partner who
sells it) because each sees different risks. Include the **boring** ones (a team will actually
have time to do this; legal will approve). Boring assumptions sink more ideas than clever ones.

### Importance by Evidence

Place each assumption on two axes:

- **Importance:** if this is wrong, does the idea fail? (high = it does)
- **Evidence:** what do we actually have? (strong = observed or measured; weak = opinion)

| | **Strong evidence** | **Weak evidence** |
|---|---|---|
| **High importance** | Monitor. You know enough. | **Test first.** This is the leap of faith. |
| **Low importance** | Ignore | Park it. Revisit if the idea changes. |

The top-right cell is the work. Everything else is either known or doesn't matter yet.

### Evidence Is What Happened, Not What Was Said

Rank evidence by how close it is to real behavior: observed behavior and paid usage beat stated
intent, which beats expert opinion, which beats your own conviction. "Everyone I talked to loved it"
is weak evidence unless they paid, scheduled, or did something that cost them. Label what you hold as
Fact, Inference, or Assumption.

### Pick the Few, and Name What Would Change Your Mind

For each top assumption, state the **kill condition**: what result would make you change or stop.
Without it, the test only reassures. Then hand the top two or three to a test: the experiment card, https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/experiment-card.md.

### Facilitation Source of Truth

Assumption mapping works well as a short team workshop: individuals
write assumptions alone first, then the group places them.

### Anti-Patterns (what this is NOT)
- **Not a risk register.** Risks are worries; assumptions are testable claims the plan needs.
- **Not a test plan.** It chooses what to test. The Define skills design the test.
- **Not a verdict on the idea.** It shows what's unproven, not that the idea is wrong.
- **Not a list of everything.** Thirty assumptions ranked is useful; a hundred is noise.

## Application

**Output convention.** Artifact first: the assumptions table, the map, the top three with kill
conditions. Commentary short, after. Tag each assumption `[FROM YOU]`, `[RESEARCH]`, or
`[AI-SUGGESTED, VALIDATE THIS]`, and record evidence only if you can name it. Evidence you can't
point to is "none."

**If the owner brings a list, critique first.** Are they testable claims or worries? Is every risk type
represented, or only desirability? Are the boring ones present? Is evidence behavior or opinion?
Name gaps; offer rewrites last.

### Step 1: Frame the Idea and the Decision
What the idea is, who it is for, and what decision it supports. The decision sets how much evidence
is enough.

### Step 2: Generate Assumptions
Walk the story by role, asking what must be true. Include boring ones. Write each as a testable
claim and tag its risk type.

### Step 3: Rate Importance and Evidence
For each, mark importance (does the idea fail if wrong?) and evidence (what do we actually hold,
named). Be harsh on evidence: opinion is weak.

### Step 4: Map and Choose
Place on the map. Pick the high-importance, weak-evidence assumptions. Choose the top two or three,
and write a kill condition for each.

### Step 5: Hand Off and Hand Back
Point each top assumption to the experiment card (https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/hipotezy/references/experiment-card.md). Close with a short summary (supplied, inferred,
unknown) and a numbered ladder, evidence-favored first, labeled `(Recommended)`: probe the top
assumption this week; gather evidence for two more before deciding; run the map as a team workshop;
or stop if a top assumption already looks fatal.

## Examples

Worked examples show the boring assumption being the one that matters.

## Common Pitfalls

### Pitfall 1: Only Desirability
**Symptom:** Every assumption is "customers will want it."
**Consequence:** The idea passes a demand test and dies on cost, channel, or legal.
**Fix:** Walk all five risk types by role.

### Pitfall 2: Worries Instead of Claims
**Symptom:** "Adoption might be hard."
**Consequence:** Nothing to test and no way to know when it's settled.
**Fix:** Restate as a testable claim with a threshold.

### Pitfall 3: Opinion Counted as Evidence
**Symptom:** "Strong evidence: the team is convinced."
**Consequence:** The riskiest belief looks safe.
**Fix:** Evidence is behavior or data you can name. Otherwise it's none.

### Pitfall 4: Testing What's Easy
**Symptom:** The team tests the cheap assumption, not the dangerous one.
**Consequence:** Progress that changes no decision.
**Fix:** Test the high-importance, weak-evidence one first.

### Pitfall 5: No Kill Condition
**Symptom:** The test has no result that would change the plan.
**Consequence:** It only ever reassures.
**Fix:** Write what result stops or changes the idea before running it.

### Pitfall 6: Skipping the Boring Ones
**Symptom:** No assumptions about capacity, legal, support, or sales readiness.
**Consequence:** The idea fails on the item nobody listed.
**Fix:** Ask each role what must be true for them.

## Prioritize Assumptions

Triage assumptions using an Impact × Risk matrix and suggest targeted experiments.

### Context

You are helping prioritize assumptions for this business.

If the user provides files with assumptions or research data, read them first.

### Domain Context

**ICE** works well for assumption prioritization: Impact (Opportunity Score × # Customers) × Confidence (1–10) × Ease (1–10). Opportunity Score = Importance × (1 − Satisfaction), normalized to 0–1 (Dan Olsen). **RICE** splits Impact into Reach × Impact separately: (R × I × C) / E.

### Instructions

The user will provide a list of assumptions to prioritize. Apply the following framework:

1. **For each assumption**, evaluate two dimensions:
   - **Impact**: The value created by validating this assumption AND the number of customers affected (in ICE: Impact = Opportunity Score × # Customers)
   - **Risk**: Defined as (1 - Confidence) × Effort

2. **Categorize each assumption** using the Impact × Risk matrix:
   - **Low Impact, Low Risk** → Defer testing until higher-priority assumptions are addressed
   - **High Impact, Low Risk** → Proceed to implementation (low risk, high reward)
   - **Low Impact, High Risk** → Reject the idea (not worth the investment)
   - **High Impact, High Risk** → Design an experiment to test it

3. **For each assumption requiring testing**, suggest an experiment that:
   - Maximizes validated learning with minimal effort
   - Measures actual behavior, not opinions
   - Has a clear success metric and threshold

4. **Present results** as a prioritized matrix or table.

Think step by step.

Source: dp/assumption-mapping — https://github.com/deanpeters/Product-Manager-Skills/blob/HEAD/plugins/pm-discover/skills/assumption-mapping/SKILL.md
Source: pm/prioritize-assumptions — https://github.com/phuryn/pm-skills/blob/HEAD/pm-product-discovery/skills/prioritize-assumptions/SKILL.md
