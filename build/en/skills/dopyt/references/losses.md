# Loss register: skills/dopyt

| Donor | Block | Outcome | Where | Reason / what was cut |
|---|---|---|---|---|
| `mp/grilling` | (whole file) | kept | SKILL.md, section "Steps", "The grilling text" | frontmatter dropped; text verbatim; one line added after the facts paragraph: "In a chat without sub-agents, do the lookup yourself…" (the chat has no sub-agents) |
| `loc/grilling` | grilling — інтервʼю до порожнього фронтиру | partly kept, ~100% of the idea | references/grilling-laws.md | "midos" framing and "language of rounds is Ukrainian" dropped; "first line of code" → "first line of work"; the sentence "keep the format verbatim, it makes the questions scannable" kept |
| `loc/grilling` | коли запускати, а коли ні (обмежувач — перше, що читаєш) | partly kept, ~85% | references/grilling-laws.md | "3+ files" item and "1-2 files with an obvious change" generalised to "several days" and "a small change with an obvious result"; `.planning/canon.md` or ADR → "the card or earlier results"; "answer lies in the repo" → "in the card or earlier results" |
| `loc/grilling` | модель: дерево рішень і фронтир | merged | SKILL.md, "The grilling text" (home); pointer line in references/grilling-laws.md | duplicate of mp/grilling |
| `loc/grilling` | робочий метод: раунди | partly kept, ~45% | references/grilling-laws.md | only "recommendation is mandatory; recommend what you would do, not the safest" kept; "take the frontier whole" paragraph and the round format merged into mp/grilling (pointer line) |
| `loc/grilling` | закони | partly kept, ~90% | references/grilling-laws.md | "codegraph → git log → official docs → sub-agent (delegation skill protocol)" → "card, earlier results, or the open web"; "sub-agent gathers facts" → "facts are being gathered" |
| `loc/grilling` | вихід зі скіла | partly kept, ~25% | references/grilling-laws.md | routing table to midos skills dropped (S-LINKS); Goal / Acceptance Criteria / Constraints / Non-Goals document and `file-placement.md` replaced by "lines for the card" |
| `mk/product-marketing` | product marketing context | partly kept, ~80% | references/card-mode.md | `.agents/product-marketing.md` path dropped; "users", "product marketing context document", "marketing skills" → "the owner", "the card", "skills" |
| `mk/product-marketing` | workflow | partly kept, ~75% | references/card-mode.md | legacy filenames and the paths dropped; "Document version" / "Changelog" and the bullet on version bump dropped (S-META), the clause "shared context every other skill reads" kept; "Auto-draft from codebase" → "Draft from open sources"; "the repo — README, … package.json" → "the open sources — site, social pages, map listings" (step 1) and "the codebase: README, …" → "the open sources: site, social pages, …" (step 2) |
| `mk/product-marketing` | step 4: confirm, version, and save | partly kept, ~25% | references/card-mode.md | "show the completed document", "ask if anything needs adjustment", the repositioning sentence kept; version, changelog, date, save path, `/product-marketing` dropped (S-META); the "Tell them" line cut to its first sentence |
| `mk/product-marketing` | tips | kept | references/card-mode.md | example "(e.g., Personas for B2C, Paid Ads if they don't run ads)" dropped: both sections are not in the card |
| `kw/smb-onboard` | smb onboard | dropped | — | title only, 2 words; no text to carry |
| `kw/smb-onboard` | quick start | partly kept, ~45% | references/card-mode.md | "Four moves: connect two tools → run one recipe → capture context → weekly rhythm" → "Three moves: capture business context → give one useful result → name the next step" (as MAP says: the arc); "15–20 minutes" dropped; connect/assess/weekly lines dropped (S-TOOLS) |
| `kw/smb-onboard` | workflow | partly kept, ~20% | references/card-mode.md | steps 2, 3, 6, 7 dropped (connectors, recipes, welcome page, cadence: S-TOOLS); step 1.2 dropped; step 1.1 cut at "Do not re-interview" (connector part dropped); steps 4 and 5 kept without the brand-style, locale, memory-directory and exact-format sentences; steps renumbered 1–3; "memory" → "the card"; "compress to three: industry, headaches, tools" → "…and the third question named in the checklist" (tools dropped) |
| `kw/onboard-checklist` | onboard checklist | dropped | — | title only, 2 words |
| `kw/onboard-checklist` | the seven interview questions | partly kept, ~55% | references/card-mode.md | questions 1, 2, 3, 6 kept with their numbers (renamed "The interview questions"); 4 tools, 5 cadence, 7 output format dropped (S-TOOLS); in 6 the `brand-style` skill and the welcome-page preview dropped; last line "questions 1, 3, and 4" → "questions 1, 3, and 2" (integration: team size is a required card field); "Skipped questions keep their defaults" dropped |
| `dp/pestel` | purpose | kept | references/tab9-risks.md | — |
| `dp/pestel` | input | kept | references/tab9-risks.md | — |
| `dp/pestel` | key concepts | kept | references/tab9-risks.md | — |
| `dp/pestel` | application | kept | references/tab9-risks.md | "Use `template.md`…" replaced by one line saying the examples come from one software product and show only the form of an answer; "AI-Powered Invoice Automation for SMBs" → "A new service for small businesses"; "SaaS" → "this product" (2 places); other software examples kept, one-line note added |
| `dp/pestel` | examples | kept | references/tab9-risks.md | line "See `examples/sample.md`…" dropped (S-LINKS) |
| `dp/pestel` | common pitfalls | kept | references/tab9-risks.md | "our SaaS product" → "our product" |
| `dp/pestel` | references | dropped | — | S-LINKS (not in MAP.md rows of this target, listed DROP in MAP.md) |
| `kw/risk-assessment` | risk assessment | kept | references/tab9-risks.md | — |
| `kw/risk-assessment` | risk assessment matrix | kept | references/tab9-risks.md | — |
| `kw/risk-assessment` | risk categories | kept | references/tab9-risks.md | — |
| `kw/risk-assessment` | risk register format | kept | references/tab9-risks.md | — |
| `kw/risk-assessment` | output | kept | references/tab9-risks.md | — |
| `zm/bcg` | bcg growth-share matrix | kept | references/tab11-products.md | "Version: 1.0.0" dropped (S-META); "Analyze portfolio for: $ARGUMENTS" → "…the owner's products and services." |
| `zm/bcg` | when to use | kept | references/tab11-products.md | — |
| `zm/bcg` | workflow | kept | references/tab11-products.md | step 7 "Save to deliverable or project context" → "Give the rows to the owner for the workbook" |
| `zm/bcg` | the matrix | kept | references/tab11-products.md | — |
| `zm/bcg` | assessment template | kept | references/tab11-products.md | — |
| `zm/bcg` | rules | kept | references/tab11-products.md | — |
| `zm/bcg` | output | kept | references/tab11-products.md | one line added after it: in tab-review mode the result is the tab's table |
| `zm/bcg` | gates | kept | references/tab11-products.md | — |
| `zm/bcg` | portfolio balance assessment (MAP.md: home is produkt-i-tsina) | merged | skills/produkt-i-tsina/references/assortment.md (home) | pointer line in references/tab11-products.md and references/tab12-focus.md |
| — | Card mode limit: up to 12 questions | [NO DONOR] | SKILL.md | written from INTERFACES.md section 1 and the card field list |
| — | Tab-review mode | [NO DONOR] | SKILL.md | written from INTERFACES.md and ZOSHYT.md |
| — | Tab 9, 11 columns (added sections) | [NO DONOR] | references/tab9-risks.md, references/tab11-products.md | column names verbatim from ZOSHYT.md; formulas and thresholds from the workbook cells (read from the workbook V2.0 cells at integration; `karta_produktiv()` fixed to the workbook 80/20 formula) |
| — | Tab 12 'Мій фокус' | [NO DONOR] | references/tab12-focus.md | ZOSHYT.md tab 12; BCG portfolio balance by pointer |

Reordered: in card-mode.md the product-marketing blocks come first (existing-card check, draft, confirm, tips), then the onboarding arc and the interview questions, as the card is read first and asked second. In grilling-laws.md the limiter comes before the working method.

Generalised: "first line of code" → "first line of work"; "3+ files" → "several days"; see the rows above for the rest.

Added connective lines (not donor text): one line at the top of references/card-mode.md saying that the round of the grilling text decides what is asked together where a donor says "one at a time"; one line in SKILL.md after the facts paragraph (no sub-agents in the chat); pointer lines in grilling-laws.md.
