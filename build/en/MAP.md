<!-- generated from the block inventory of build/donors by the frame agent; coverage.py parses the tables below -->

# MAP — content map for the English combine build

Read with `RULES.md` (how to combine) and `INTERFACES.md` (how the pack holds together). Donor aliases resolve to files in `build/donors/` through `en/donors.tsv`.

## How to read this file

- One `### <target path>` heading per output file, in the order the work is done. Paths are relative to the repo root.
- Each row is one donor block: an H1 or H2 section of the donor file (with all its H3+ children). `(preamble)` is text before the first heading; `(whole file)` is a donor with no headings.
- Rows are listed in the order the block should appear in the target, frame donor first. The combine agent may reorder blocks inside the file to follow the work sequence and must say so in `losses.md`.
- Status: `KEEP` the whole block; `PART nn%` keep about nn% of the block, the note says what goes; `MERGED` the block is a duplicate, its content lives in the named home file and the other files point there; `DROP` excluded, reason given.
- `[NO DONOR]` rows: content the spec needs and no donor has. Write it from the named source (sprint spec, ZOSHYT.md, spec section) and put `[NO DONOR]` in the heading of that section.
- Words: donor block size; `≈kept` is what coverage.py expects to survive for that row.
- Drop reason codes: `S-META` version/metadata/disclaimer; `S-LINKS` links to donor's other skills or files; `S-TOOLS` vendor tools, paths, scripts, connectors, CLI flags; `S-INSTALL` install/license; `S-BIB` bibliography; `S-EVENT` event-only material (spec principle 2); `OFF-SPEC` outside the spec's scope (flagged for the operator).

### `AGENTS.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `kw/smb-onboard` | the business diagnostic | PART 30% | 276 | 83 | 'diagnose, then recommend a starting stack of 3-5 commands, not the full catalog' -> service command 'команди'; plugin skill names are S-LINKS |
| 2 | `kw/smb-onboard` | closing offer | PART 70% | 82 | 57 | next step with exact trigger, max three, never re-offer declined |
| 3 | `pl/agents` | lazy senior dev | PART 70% | 417 | 292 | keep the ladder (generalised from code to answers: 'least that works'), rules, 'ship lazy version and say what you skipped', 'when not to be lazy'; the bug-fix/grep-callers paragraph is code-only (OFF-SPEC) |

- [NO DONOR] Behaviour lines 1-12 (spec 11); command table with raw URLs; service commands 'картка' and 'команди'

### `README.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pl/readme` | (preamble) | PART 60% | 98 | 59 | sample of a short entry; drop logo/picture markup |
| 2 | `pl/readme` | install | PART 40% | 143 | 57 | 'copy one file / one link' entry pattern; per-agent path table is S-TOOLS |
| 3 | `pl/readme` | what it does | KEEP | 62 | 62 |  |
| 4 | `loc/sprint` | що отримує власник проєкту | PART 70% | 67 | 47 | what the whole set produces; drop 'jury' and event words |

### `kartky/BUSINESS.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/product-marketing` | sections to capture | PART 85% | 603 | 513 | drop '3. Personas (B2B only)' per spec 5 and '13. Paid Ads' (OFF-SPEC: ad-account context); keep the rest as card sections |
| 2 | `mk/product-marketing` | step 3: create the document | PART 70% | 307 | 215 | the template body; drop version/changelog/paid-ads blocks (S-META) |
| 3 | `kw/onboard-checklist` | owner profile — storage format | PART 45% | 323 | 145 | fields business, size, headaches, country, currency, website, brand colors, logo; drop connected tools, cadence, Notion/Canva, memory directory |
| 4 | `mk/brand-voice` | tone by context | KEEP | 166 | 166 | section 'Tone of voice' template |
| 5 | `mk/brand-voice` | before and after | KEEP | 213 | 213 | 'yes / not like this' examples |
| 6 | `mk/brand-voice` | words | KEEP | 133 | 133 | words we use / avoid |

- [NO DONOR] Sections 'Режим', 'Ресурси', 'Чому зараз', 'Рішення' and workbook tab links (spec 5) — field list from spec, not from a donor

### `kartky/DESIGN.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `logo/guidelines-template` | <brand> — logo guidelines (compact) | KEEP | 23 | 23 |  |
| 2 | `logo/guidelines-template` | 1. the logo | KEEP | 42 | 42 |  |
| 3 | `logo/guidelines-template` | 2. clear space | KEEP | 48 | 48 |  |
| 4 | `logo/guidelines-template` | 3. minimum size | KEEP | 28 | 28 |  |
| 5 | `logo/guidelines-template` | 4. colour | KEEP | 50 | 50 |  |
| 6 | `logo/guidelines-template` | 5. typography | KEEP | 19 | 19 |  |
| 7 | `logo/guidelines-template` | 6. don'ts | KEEP | 44 | 44 |  |

### `kartky/LANDING.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `fp/storybrand-examples` | examples - storybrand | KEEP | 3 | 3 |  |
| 2 | `fp/storybrand-examples` | brandscript worksheet | KEEP | 185 | 185 |  |
| 3 | `fp/storybrand-examples` | one-liner worksheet | KEEP | 162 | 162 |  |
| 4 | `fp/storybrand-examples` | website wireframe template | KEEP | 180 | 180 |  |

- [NO DONOR] Three screen sets (service, product, event), one job per screen; page requirements (spec 5). Section order per Shapiro and Dry: reference-only, see 'Not cached'

### `spilne/kopiraityng.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/brand-voice` | how other skills apply it | KEEP | 171 | 171 | every writing skill reads Tone of voice |
| 2 | `mk/copywriting` | copywriting | KEEP | 21 | 21 |  |
| 3 | `mk/copywriting` | before writing | KEEP | 193 | 193 |  |
| 4 | `mk/copywriting` | diagnose the situation first | KEEP | 293 | 293 |  |
| 5 | `mk/copywriting` | drafting protocol | KEEP | 244 | 244 |  |
| 6 | `mk/copywriting` | copywriting principles | KEEP | 245 | 245 |  |
| 7 | `mk/copywriting` | writing style rules | KEEP | 118 | 118 |  |
| 8 | `mk/copywriting` | no ai tells | KEEP | 410 | 410 | short pre-delivery check; full catalog lives in ai-tells.md |
| 9 | `mk/copywriting` | best practices | KEEP | 134 | 134 |  |
| 10 | `mk/copywriting` | cta copy guidelines | KEEP | 68 | 68 |  |
| 11 | `mk/copywriting` | voice and tone | KEEP | 54 | 54 |  |
| 12 | `mk/copywriting` | output format | KEEP | 98 | 98 |  |

### `spilne/kopiraityng/frameworks.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/copywriting` | page-specific guidance | KEEP | 108 | 108 | generalise SaaS page names (feature page -> product/service page) |
| 2 | `mk/copy-frameworks` | copy frameworks reference | KEEP | 11 | 11 |  |
| 3 | `mk/copy-frameworks` | headline formulas | KEEP | 343 | 343 |  |
| 4 | `mk/copy-frameworks` | landing page section types | KEEP | 380 | 380 |  |
| 5 | `mk/copy-frameworks` | page structure templates | KEEP | 229 | 229 |  |
| 6 | `mk/copy-frameworks` | section writing tips | KEEP | 169 | 169 |  |
| 7 | `mk/copy-frameworks` | clarity & message-market fit | KEEP | 943 | 943 |  |

Merged duplicates whose home is this file: `mk/copywriting` › page structure framework.

### `spilne/kopiraityng/ai-tells.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/ai-tells` | ai tells: the copy blacklist | KEEP | 197 | 197 |  |
| 2 | `mk/ai-tells` | structural patterns | KEEP | 985 | 985 |  |
| 3 | `mk/ai-tells` | openers, closers, and setups (ban) | KEEP | 161 | 161 |  |
| 4 | `mk/ai-tells` | marketing phrases (ban) | KEEP | 170 | 170 |  |
| 5 | `mk/ai-tells` | vocabulary | KEEP | 159 | 159 |  |
| 6 | `mk/ai-tells` | hedges, puffery, and weasels | KEEP | 83 | 83 |  |
| 7 | `mk/ai-tells` | tone | KEEP | 65 | 65 |  |
| 8 | `mk/ai-tells` | formatting | KEEP | 90 | 90 |  |
| 9 | `mk/ai-tells` | second-generation tells | KEEP | 348 | 348 |  |
| 10 | `mk/ai-tells` | build a writer | KEEP | 415 | 415 |  |
| 11 | `mk/ai-tells` | rewrite rules | KEEP | 213 | 213 |  |
| 12 | `mk/ai-tells` | the self-check | KEEP | 156 | 156 |  |
| 13 | `hum/humanizer` | humanizer: make text sound like a human wrote it | KEEP | 52 | 52 |  |
| 14 | `hum/humanizer` | quick reference | KEEP | 266 | 266 |  |
| 15 | `hum/humanizer` | when to use this skill | PART 60% | 101 | 61 | drop CLI invocation lines |
| 16 | `hum/humanizer` | guardrails: what not to flag, and what to preserve | KEEP | 521 | 521 |  |
| 17 | `hum/humanizer` | step 2: detect ai patterns | PART 70% | 2567 | 1797 | keep every named pattern not already in mk/ai-tells (home); for overlaps keep the mk/ai-tells entry and add humanizer's extra examples to it |
| 18 | `mk/natural-transitions` | transitions to avoid (ai tells) | KEEP | 66 | 66 | moves to the catalog of tells |

- [NO DONOR] Ukrainian list of AI stamps — translation stage, not this English build (spec 8 'no donor')

### `spilne/kopiraityng/editing.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/copy-editing` | copy editing | KEEP | 31 | 31 |  |
| 2 | `mk/copy-editing` | core philosophy | KEEP | 189 | 189 |  |
| 3 | `mk/copy-editing` | the seven sweeps framework | KEEP | 995 | 995 |  |
| 4 | `mk/copy-editing` | expert panel scoring | KEEP | 290 | 290 |  |
| 5 | `mk/copy-editing` | quick-pass editing checks | PART 85% | 536 | 456 | the 'AI-Tell Check' H3 is MERGED into spilne/kopiraityng/ai-tells.md (point there) |
| 6 | `mk/copy-editing` | copy editing checklist | KEEP | 33 | 33 |  |
| 7 | `mk/copy-editing` | common copy problems & fixes | PART 90% | 210 | 189 | 'Problem: Reads as AI-Written' MERGED into ai-tells.md |
| 8 | `mk/copy-editing` | working with copy sweeps | KEEP | 92 | 92 |  |
| 9 | `mk/copy-editing` | content refresh editing | KEEP | 64 | 64 |  |
| 10 | `mk/copy-editing` | task-specific questions | KEEP | 46 | 46 |  |
| 11 | `hum/humanizer` | operating principles | KEEP | 165 | 165 |  |
| 12 | `hum/humanizer` | step 3: rewrite craft | KEEP | 640 | 640 |  |
| 13 | `hum/humanizer` | step 4: execute based on mode | PART 50% | 427 | 214 | keep detect -> rewrite -> edit logic; drop flags and file output |
| 14 | `hum/humanizer` | step 5: final quality check | PART 70% | 453 | 317 | keep draft/self-audit/final and scoring rubric; drop --iterate flag mechanics |

### `spilne/kopiraityng/transitions.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/natural-transitions` | natural transitions | KEEP | 39 | 39 |  |
| 2 | `mk/natural-transitions` | previewing content structure | KEEP | 53 | 53 |  |
| 3 | `mk/natural-transitions` | introducing a new topic | KEEP | 29 | 29 |  |
| 4 | `mk/natural-transitions` | referring back | KEEP | 41 | 41 |  |
| 5 | `mk/natural-transitions` | moving between sections | KEEP | 36 | 36 |  |
| 6 | `mk/natural-transitions` | indicating addition | KEEP | 40 | 40 |  |
| 7 | `mk/natural-transitions` | indicating contrast | KEEP | 31 | 31 |  |
| 8 | `mk/natural-transitions` | indicating similarity | KEEP | 26 | 26 |  |
| 9 | `mk/natural-transitions` | indicating cause and effect | KEEP | 25 | 25 |  |
| 10 | `mk/natural-transitions` | giving examples | KEEP | 37 | 37 |  |
| 11 | `mk/natural-transitions` | emphasising key points | KEEP | 23 | 23 |  |
| 12 | `mk/natural-transitions` | providing evidence | KEEP | 76 | 76 |  |
| 13 | `mk/natural-transitions` | summarising sections | KEEP | 12 | 12 |  |
| 14 | `mk/natural-transitions` | concluding content | KEEP | 50 | 50 |  |
| 15 | `mk/natural-transitions` | question-based transitions | KEEP | 71 | 71 |  |
| 16 | `mk/natural-transitions` | list introductions | KEEP | 41 | 41 |  |
| 17 | `mk/natural-transitions` | hedging language | KEEP | 38 | 38 |  |
| 18 | `mk/natural-transitions` | best practice guidelines | KEEP | 86 | 86 |  |

### `spilne/dyzain.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `an/frontend-design` | frontend design | KEEP | 69 | 69 |  |
| 2 | `an/frontend-design` | ground your designs in the subject matter | KEEP | 117 | 117 |  |
| 3 | `an/frontend-design` | design principles | KEEP | 424 | 424 |  |
| 4 | `an/frontend-design` | process: plan, review against the brief, build, critique | KEEP | 469 | 469 |  |
| 5 | `an/frontend-design` | restraint and self-critique | KEEP | 128 | 128 |  |
| 6 | `an/frontend-design` | more on writing in design | PART 80% | 260 | 208 | UI microcopy parts point to spilne/kopiraityng.md for shared text rules |

### `spilne/dyzain/antislop.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `as/antislop-web` | anti-slop web — so nothing you ship looks ai-generated | KEEP | 89 | 89 |  |
| 2 | `as/antislop-web` | when to use it | KEEP | 51 | 51 |  |
| 3 | `as/antislop-web` | when not to use it | KEEP | 61 | 61 |  |
| 4 | `as/antislop-web` | part a — design.md generator (per-project source of truth) | KEEP | 36 | 36 |  |
| 5 | `as/antislop-web` | a.1 dials (translate "make it nice" into rules) | KEEP | 96 | 96 |  |
| 6 | `as/antislop-web` | a.2 palette (color bans) | KEEP | 61 | 61 |  |
| 7 | `as/antislop-web` | a.3 typography (font bans) | KEEP | 81 | 81 |  |
| 8 | `as/antislop-web` | a.4 components (states and materiality) | KEEP | 99 | 99 |  |
| 9 | `as/antislop-web` | a.5 layout | KEEP | 76 | 76 |  |
| 10 | `as/antislop-web` | a.6 responsive (non-negotiable) | KEEP | 37 | 37 |  |
| 11 | `as/antislop-web` | a.7 motion (under the right tier) | KEEP | 71 | 71 |  |
| 12 | `as/antislop-web` | a.8 anti-patterns (the ai tells — encode as "never" in design.md) | KEEP | 92 | 92 |  |
| 13 | `as/antislop-web` | a.9 signature element (the one affirmative rule — mandatory) | KEEP | 273 | 273 |  |
| 14 | `as/antislop-web` | a.10 output template (design.md) | KEEP | 167 | 167 |  |
| 15 | `as/antislop-web` | part b — engineering directives (bias correction while generating code) | KEEP | 256 | 256 |  |
| 16 | `as/antislop-web` | part c — pre-flight (hooks into your quality/a11y gate before commit) | PART 60% | 143 | 86 | keep the pre-flight checklist; drop commit hooks |
| 17 | `as/antislop-web` | limitations | KEEP | 51 | 51 |  |

### `skills/rozvidka/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/rozvidka/references/where-to-look.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `loc/researcher` | ресерчер | PART 70% | 26 | 18 | drop 'brief of a quote' context; keep 'each value has a source or an honest ask; do not invent' |
| 2 | `loc/researcher` | що робиш | PART 40% | 313 | 125 | keep: only fields of your type; chat first, then open sources; one of five answers; two sources differ -> variants; site did not open -> ask with reason. Drop catalog keys, Playwright, product pages |
| 3 | `loc/researcher` | де шукати | KEEP | 114 | 114 |  |
| 4 | `loc/researcher` | що шукати за типом | PART 35% | 332 | 116 | keep client, brand, media; order/people/prices are merch-quote specific (OFF-SPEC) |
| 5 | `loc/researcher` | вихід | PART 30% | 453 | 136 | keep the five marks found/ask/not-in-list/variants/note with source kind, ref and short quote; JSON schemas for order/prices are OFF-SPEC |
| 6 | `loc/researcher` | межі | PART 60% | 97 | 58 | keep no-invention, public pages only, no login; drop fabric/catalog lines |

### `skills/rozvidka/references/evidence.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `kw/smb-onboard` | approval gates | PART 60% | 160 | 96 | keep untrusted-content rule, show-before-write, never overwrite silently; drop connector gates |
| 2 | `vx/business-context-builder` | business context builder | KEEP | 3 | 3 |  |
| 3 | `vx/business-context-builder` | role | KEEP | 44 | 44 |  |
| 4 | `vx/business-context-builder` | setup: ask the user first | KEEP | 64 | 64 |  |
| 5 | `vx/business-context-builder` | the one rule | KEEP | 33 | 33 |  |
| 6 | `vx/business-context-builder` | evidence levels | KEEP | 42 | 42 |  |
| 7 | `vx/business-context-builder` | steps | PART 60% | 427 | 256 | drop the folder tree (S-TOOLS); keep read sources -> interview at most six -> write -> score coverage |
| 8 | `vx/business-context-builder` | rules | KEEP | 106 | 106 |  |
| 9 | `vx/business-context-builder` | output format | KEEP | 61 | 61 |  |

### `skills/dopyt/SKILL.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mp/grilling` | (whole file) | KEEP | 297 | 297 |  |

- [NO DONOR] Card mode limit: up to 12 questions (spec 4)
- [NO DONOR] Tab-review mode: owner pastes tab 9, 11 or 12, skill returns completed rows in the same columns (spec 4, ZOSHYT.md)

Merged duplicates whose home is this file: `loc/grilling` › модель: дерево рішень і фронтир.

### `skills/dopyt/references/grilling-laws.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `loc/grilling` | grilling — інтервʼю до порожнього фронтиру | PART 50% | 30 | 15 | keep the opening idea ('opposite of guess and go'); drop 'midos' framing |
| 2 | `loc/grilling` | коли запускати, а коли ні (обмежувач — перше, що читаєш) | PART 70% | 90 | 63 | generalise repo/ADR cases to 'already in the card or results' |
| 3 | `loc/grilling` | робочий метод: раунди | PART 40% | 81 | 32 | keep only 'recommendation is mandatory; recommend what you would do, not the safest'; round format MERGED into mp/grilling format |
| 4 | `loc/grilling` | закони | PART 70% | 135 | 94 | drop codegraph/git/subagent tooling; keep 'confirm shared understanding in one paragraph: what we build, what we do not, the done criterion' |
| 5 | `loc/grilling` | вихід зі скіла | PART 25% | 91 | 23 | routing table to midos skills is S-LINKS; keep 'do not leave the result in chat' -> Lines for the card |

### `skills/dopyt/references/card-mode.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/product-marketing` | product marketing context | PART 60% | 39 | 23 | drop .agents/ path |
| 2 | `mk/product-marketing` | workflow | PART 80% | 337 | 270 | drop file paths; 'auto-draft from codebase' becomes 'draft from open sources' (rozvidka points here) |
| 3 | `mk/product-marketing` | step 4: confirm, version, and save | PART 35% | 245 | 86 | keep 'show the completed document, ask what to adjust'; versioning is S-META |
| 4 | `mk/product-marketing` | tips | KEEP | 78 | 78 |  |
| 5 | `kw/smb-onboard` | smb onboard | KEEP | 2 | 2 |  |
| 6 | `kw/smb-onboard` | quick start | PART 40% | 97 | 39 | connector steps are S-TOOLS; keep the arc: capture context -> one useful result -> next step |
| 7 | `kw/smb-onboard` | workflow | PART 30% | 790 | 237 | keep return-session path (show profile, ask what changed, update only changed fields), one question at a time, show full profile before writing, compress-to-three; connectors/memory dirs/artifact style are S-TOOLS |
| 8 | `kw/onboard-checklist` | onboard checklist | KEEP | 2 | 2 |  |
| 9 | `kw/onboard-checklist` | the seven interview questions | PART 55% | 264 | 145 | keep Q1 business, Q2 team size, Q3 three headaches, Q6 website and brand look; Q4 tools, Q5 cadence, Q7 output format are plugin-specific (S-TOOLS) |

### `skills/dopyt/references/tab9-risks.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `dp/pestel` | purpose | KEEP | 69 | 69 |  |
| 2 | `dp/pestel` | input | KEEP | 103 | 103 |  |
| 3 | `dp/pestel` | key concepts | KEEP | 228 | 228 |  |
| 4 | `dp/pestel` | application | KEEP | 1003 | 1003 |  |
| 5 | `dp/pestel` | examples | KEEP | 37 | 37 |  |
| 6 | `dp/pestel` | common pitfalls | KEEP | 165 | 165 |  |
| 7 | `kw/risk-assessment` | risk assessment | KEEP | 11 | 11 |  |
| 8 | `kw/risk-assessment` | risk assessment matrix | KEEP | 28 | 28 |  |
| 9 | `kw/risk-assessment` | risk categories | KEEP | 52 | 52 |  |
| 10 | `kw/risk-assessment` | risk register format | KEEP | 54 | 54 |  |
| 11 | `kw/risk-assessment` | output | KEEP | 18 | 18 |  |

### `skills/dopyt/references/tab11-products.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `zm/bcg` | bcg growth-share matrix | KEEP | 26 | 26 |  |
| 2 | `zm/bcg` | when to use | KEEP | 32 | 32 |  |
| 3 | `zm/bcg` | workflow | KEEP | 82 | 82 |  |
| 4 | `zm/bcg` | the matrix | KEEP | 179 | 179 |  |
| 5 | `zm/bcg` | assessment template | KEEP | 80 | 80 |  |
| 6 | `zm/bcg` | rules | KEEP | 78 | 78 |  |
| 7 | `zm/bcg` | output | KEEP | 75 | 75 |  |
| 8 | `zm/bcg` | gates | KEEP | 42 | 42 |  |

### `skills/dopyt/references/tab12-focus.md`

- [NO DONOR] Tab 12 'Мій фокус': focus in one sentence, products, what we do, expected result, what we free up (time, people, money). Source: ZOSHYT.md tab 12; BCG portfolio balance via pointer to produkt-i-tsina/references/assortment.md

### `skills/hipotezy/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/hipotezy/references/build-measure-learn.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `fp/lean-startup` | the lean startup | KEEP | 25 | 25 |  |
| 2 | `fp/lean-startup` | should you use this skill? | PART 50% | 107 | 54 | decision tree points to other books (S-LINKS); keep the uncertainty test |
| 3 | `fp/lean-startup` | the core insight | KEEP | 158 | 158 |  |
| 4 | `fp/lean-startup` | build-measure-learn | KEEP | 147 | 147 |  |
| 5 | `fp/lean-startup` | minimum viable product (mvp) | KEEP | 243 | 243 |  |
| 6 | `fp/lean-startup` | innovation accounting | KEEP | 200 | 200 |  |
| 7 | `fp/lean-startup` | pivot or persevere | KEEP | 211 | 211 |  |
| 8 | `fp/lean-startup` | small batches | KEEP | 147 | 147 |  |
| 9 | `fp/lean-startup` | five whys | KEEP | 124 | 124 |  |
| 10 | `fp/lean-startup` | decision trees | KEEP | 231 | 231 |  |
| 11 | `fp/lean-startup` | critical numbers & rules of thumb | KEEP | 74 | 74 |  |
| 12 | `fp/lean-startup` | common failure patterns | KEEP | 151 | 151 |  |
| 13 | `fp/lean-startup` | modern relevance (2011 --> 2026) | PART 60% | 181 | 109 | keep what still applies and what Ries got right; drop dated tech anecdotes |
| 14 | `loc/sprint` | методологічна рамка | KEEP | 145 | 145 | the Lean Startup frame of the whole set: hypothesis -> cheapest test -> persevere/pivot/scale |

### `skills/hipotezy/references/lean-canvas.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/lean-canvas` | lean canvas | KEEP | 2 | 2 |  |
| 2 | `pm/lean-canvas` | instructions | KEEP | 35 | 35 |  |
| 3 | `pm/lean-canvas` | input requirements | KEEP | 25 | 25 |  |
| 4 | `pm/lean-canvas` | lean canvas template | KEEP | 237 | 237 |  |
| 5 | `pm/lean-canvas` | output process | KEEP | 274 | 274 |  |
| 6 | `pm/lean-canvas` | notes | PART 60% | 70 | 42 | drop further-reading links |

### `skills/hipotezy/references/assumptions.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `dp/assumption-mapping` | assumption mapping | KEEP | 2 | 2 |  |
| 2 | `dp/assumption-mapping` | purpose | KEEP | 159 | 159 |  |
| 3 | `dp/assumption-mapping` | input | KEEP | 154 | 154 |  |
| 4 | `dp/assumption-mapping` | key concepts | KEEP | 690 | 690 |  |
| 5 | `dp/assumption-mapping` | application | KEEP | 266 | 266 |  |
| 6 | `dp/assumption-mapping` | examples | KEEP | 33 | 33 |  |
| 7 | `dp/assumption-mapping` | common pitfalls | KEEP | 197 | 197 |  |
| 8 | `pm/prioritize-assumptions` | prioritize assumptions | KEEP | 277 | 277 |  |

### `skills/hipotezy/references/experiment-card.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `gc/experiment-card` | experiment card | KEEP | 134 | 134 |  |
| 2 | `gc/experiment-card` | principles | KEEP | 194 | 194 |  |
| 3 | `gc/experiment-card` | design mode | KEEP | 1021 | 1021 |  |

### `skills/rynok-i-konkurenty/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/rynok-i-konkurenty/references/market-size.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/market-sizing` | estimate market size (tam, sam, som) | KEEP | 6 | 6 |  |
| 2 | `pm/market-sizing` | purpose | KEEP | 33 | 33 |  |
| 3 | `pm/market-sizing` | instructions | KEEP | 362 | 362 |  |
| 4 | `pm/market-sizing` | best practices | KEEP | 137 | 137 |  |

### `skills/rynok-i-konkurenty/references/competitors.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/competitor-analysis` | competitor analysis | KEEP | 2 | 2 |  |
| 2 | `pm/competitor-analysis` | purpose | KEEP | 34 | 34 |  |
| 3 | `pm/competitor-analysis` | instructions | KEEP | 440 | 440 |  |
| 4 | `pm/competitor-analysis` | best practices | KEEP | 111 | 111 |  |
| 5 | `mk/competitor-profiling` | competitor profiling | KEEP | 36 | 36 |  |
| 6 | `mk/competitor-profiling` | initial assessment | KEEP | 110 | 110 |  |
| 7 | `mk/competitor-profiling` | core principles | KEEP | 291 | 291 |  |
| 8 | `mk/competitor-profiling` | research process | PART 60% | 591 | 355 | keep page-by-page extraction tables and review scraping; drop tool calls and save paths |
| 9 | `mk/competitor-profiling` | output format | PART 80% | 526 | 421 | drop file paths; keep profile and summary structure |
| 10 | `mk/competitor-profiling` | quick scan vs. deep profile | KEEP | 96 | 96 |  |
| 11 | `mk/competitor-profiling` | handling multiple competitors | KEEP | 72 | 72 |  |
| 12 | `mk/competitor-profiling` | updating profiles | KEEP | 50 | 50 |  |
| 13 | `mk/competitor-profiling` | task-specific questions | KEEP | 43 | 43 |  |

### `skills/rynok-i-konkurenty/references/reviews.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/customer-research` | customer research | KEEP | 66 | 66 |  |
| 2 | `mk/customer-research` | before starting | KEEP | 40 | 40 |  |
| 3 | `mk/customer-research` | three modes of research | KEEP | 139 | 139 |  |
| 4 | `mk/customer-research` | mode 1: analyzing existing research assets | KEEP | 564 | 564 |  |
| 5 | `mk/customer-research` | mode 2: digital watering hole research | KEEP | 313 | 313 |  |
| 6 | `mk/customer-research` | deliverable formats | KEEP | 87 | 87 |  |
| 7 | `mk/customer-research` | questions to ask before proceeding | KEEP | 93 | 93 |  |

### `skills/rynok-i-konkurenty/references/positioning.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `fp/obviously-awesome` | obviously awesome | KEEP | 28 | 28 |  |
| 2 | `fp/obviously-awesome` | when to use | KEEP | 75 | 75 |  |
| 3 | `fp/obviously-awesome` | the core insight | KEEP | 101 | 101 |  |
| 4 | `fp/obviously-awesome` | the 5+1 components | KEEP | 164 | 164 |  |
| 5 | `fp/obviously-awesome` | the 10-step process (high level) | KEEP | 98 | 98 |  |
| 6 | `fp/obviously-awesome` | the circular dependency (why step 1 matters) | KEEP | 85 | 85 |  |
| 7 | `fp/obviously-awesome` | the three positioning styles (step 8 - the core step) | KEEP | 476 | 476 |  |
| 8 | `fp/obviously-awesome` | decision trees | KEEP | 124 | 124 |  |
| 9 | `fp/obviously-awesome` | critical caveats and soft heuristics | KEEP | 119 | 119 |  |
| 10 | `fp/obviously-awesome` | customer sales story (after positioning locked) | KEEP | 107 | 107 |  |
| 11 | `fp/obviously-awesome` | positioning ≠ messaging ≠ branding | KEEP | 168 | 168 |  |
| 12 | `fp/obviously-awesome` | critical numbers | KEEP | 57 | 57 |  |
| 13 | `fp/obviously-awesome` | when not to use this skill | KEEP | 58 | 58 |  |
| 14 | `fp/obviously-awesome` | where positioning is less critical | KEEP | 66 | 66 |  |
| 15 | `fp/obviously-awesome` | the big idea | KEEP | 78 | 78 |  |

### `skills/kliient/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/kliient/references/segments.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/customer-research` | persona generation | KEEP | 401 | 401 | personas from reviews feed segments |
| 2 | `pm/user-segmentation` | user segmentation | KEEP | 2 | 2 |  |
| 3 | `pm/user-segmentation` | purpose | KEEP | 36 | 36 |  |
| 4 | `pm/user-segmentation` | instructions | KEEP | 363 | 363 |  |
| 5 | `pm/user-segmentation` | best practices | KEEP | 117 | 117 |  |

### `skills/kliient/references/jobs-pains-gains.md`

- [NO DONOR] Template 0-10: jobs, pains, gains with 0-10 hierarchy; add / improve / remove (sprint component 3, Big Mama segmentation template)

### `skills/kliient/references/value-proposition.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/value-proposition` | value proposition | KEEP | 2 | 2 |  |
| 2 | `pm/value-proposition` | instructions | KEEP | 31 | 31 |  |
| 3 | `pm/value-proposition` | input requirements | KEEP | 26 | 26 |  |
| 4 | `pm/value-proposition` | value proposition template | KEEP | 166 | 166 |  |
| 5 | `pm/value-proposition` | example: canva | KEEP | 76 | 76 | generalise the SaaS example (minimal change) |
| 6 | `pm/value-proposition` | output process | KEEP | 284 | 284 |  |
| 7 | `pm/value-proposition` | notes | PART 70% | 163 | 114 | drop further-reading links |

### `skills/perevirka-popytu/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/perevirka-popytu/references/recruiting.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/interviews-and-surveys` | customer research — interviews & surveys (primary research) | KEEP | 75 | 75 |  |
| 2 | `mk/interviews-and-surveys` | the first rule of customer research | KEEP | 182 | 182 |  |
| 3 | `mk/interviews-and-surveys` | sales safari (amy hoy) | KEEP | 124 | 124 |  |
| 4 | `mk/interviews-and-surveys` | customer interviews (video calls) | KEEP | 309 | 309 | generalise 'video calls' to any live conversation |
| 5 | `mk/interviews-and-surveys` | keep asking why (5-why laddering) | KEEP | 279 | 279 |  |
| 6 | `mk/interviews-and-surveys` | surveys | KEEP | 230 | 230 |  |
| 7 | `mk/interviews-and-surveys` | case anchors | KEEP | 83 | 83 |  |
| 8 | `mk/interviews-and-surveys` | where this fits | KEEP | 59 | 59 |  |
| 9 | `mk/local-prospecting` | local smb prospecting reference | KEEP | 43 | 43 |  |
| 10 | `mk/local-prospecting` | icp signals that matter (local smb branch) | KEEP | 222 | 222 |  |
| 11 | `mk/local-prospecting` | discovery sources (local smb branch) | KEEP | 94 | 94 |  |
| 12 | `mk/local-prospecting` | browser research workflow | PART 60% | 221 | 133 | drop Firecrawl/Browserbase; keep the manual search workflow |
| 13 | `mk/local-prospecting` | qualification checklist (local smb branch) | KEEP | 64 | 64 |  |
| 14 | `mk/local-prospecting` | lead scoring (local smb) | KEEP | 59 | 59 |  |
| 15 | `mk/local-prospecting` | output columns (local smb branch) | KEEP | 99 | 99 |  |
| 16 | `mk/local-prospecting` | top outreach targets selection (local smb) | KEEP | 85 | 85 |  |
| 17 | `mk/local-prospecting` | compliance notes (local smb-specific) | KEEP | 98 | 98 |  |
| 18 | `mk/local-prospecting` | common mistakes (local smb) | KEEP | 128 | 128 |  |

Merged duplicates whose home is this file: `mk/customer-research` › mode 3: interviews & surveys (primary research).

### `skills/perevirka-popytu/references/interview-guide.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/interview-script` | customer interview script | KEEP | 659 | 659 |  |

### `skills/perevirka-popytu/references/focus-group.md`

- [NO DONOR] Focus-group guide and protocol (sprint component 4; ZOSHYT.md tab 14 columns)

### `skills/perevirka-popytu/references/analysis.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mt/analyze-interviews` | analyze ideation interviews | KEEP | 3 | 3 |  |
| 2 | `mt/analyze-interviews` | scope and evidence discipline | KEEP | 87 | 87 |  |
| 3 | `mt/analyze-interviews` | workflow | KEEP | 360 | 360 |  |
| 4 | `mt/analyze-interviews` | output | KEEP | 57 | 57 |  |
| 5 | `mt/analyze-interviews` | review before handing off | KEEP | 64 | 64 |  |
| 6 | `pm/summarize-interview` | summarize customer interview | KEEP | 235 | 235 |  |

### `skills/perevirka-popytu/references/conclusion-cards.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `gc/experiment-card` | learning mode | KEEP | 193 | 193 | conclusion cards for tab 15 |

### `skills/perevirka-popytu/references/canvas-v2.md`

- [NO DONOR] Lean Canvas version 2: what was confirmed, what changed and why, what to test next (ZOSHYT.md tab 6, v2 columns)

### `skills/test-popytu/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/test-popytu/references/success-criterion.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/brainstorm-experiments-new` | design lean startup experiments (new product) | KEEP | 311 | 311 |  |

### `skills/test-popytu/references/offer.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/offers` | offer design | KEEP | 35 | 35 |  |
| 2 | `mk/offers` | before starting | KEEP | 48 | 48 |  |
| 3 | `mk/offers` | core philosophy | KEEP | 201 | 201 |  |
| 4 | `mk/offers` | the value equation | KEEP | 172 | 172 |  |
| 5 | `mk/offers` | the anatomy of a complete offer | KEEP | 122 | 122 |  |
| 6 | `mk/offers` | reference library | PART 30% | 139 | 42 | links to donor references are S-LINKS; keep the inline one-line descriptions of each lever |
| 7 | `mk/offers` | the diagnostic loop | KEEP | 190 | 190 |  |
| 8 | `mk/offers` | when not to use offer-design tactics | KEEP | 168 | 168 |  |
| 9 | `mk/offers` | banned vocabulary | KEEP | 75 | 75 |  |
| 10 | `hz/hormozi-offer` | skill: build a grand slam offer → offer.md | KEEP | 8 | 8 |  |
| 11 | `hz/hormozi-offer` | purpose | KEEP | 87 | 87 |  |
| 12 | `hz/hormozi-offer` | core outcome | KEEP | 60 | 60 |  |
| 13 | `hz/hormozi-offer` | inputs | KEEP | 91 | 91 |  |
| 14 | `hz/hormozi-offer` | assistant behavior | KEEP | 579 | 579 |  |
| 15 | `hz/hormozi-offer` | offer-building framework | KEEP | 302 | 302 |  |
| 16 | `hz/hormozi-offer` | brainstorming rules | KEEP | 104 | 104 |  |
| 17 | `hz/hormozi-offer` | clarifying questions library | KEEP | 162 | 162 |  |
| 18 | `hz/hormozi-offer` | decision heuristics | KEEP | 134 | 134 |  |
| 19 | `hz/hormozi-offer` | output file format: offer.md | KEEP | 428 | 428 |  |
| 20 | `fp/100m-offers` | $100m offers | KEEP | 14 | 14 |  |
| 21 | `fp/100m-offers` | the core insight | KEEP | 33 | 33 |  |
| 22 | `fp/100m-offers` | decision tree | KEEP | 57 | 57 |  |
| 23 | `fp/100m-offers` | step 0: pick a starving crowd | KEEP | 213 | 213 |  |
| 24 | `fp/100m-offers` | what makes a grand slam offer | KEEP | 60 | 60 |  |
| 25 | `fp/100m-offers` | the 6-step process | KEEP | 251 | 251 |  |
| 26 | `fp/100m-offers` | the stacking principle | KEEP | 87 | 87 |  |
| 27 | `fp/100m-offers` | critical warning: validate market first | KEEP | 85 | 85 |  |
| 28 | `fp/100m-offers` | common mistakes | KEEP | 45 | 45 |  |
| 29 | `fp/100m-offers` | success signals | KEEP | 49 | 49 |  |
| 30 | `fp/100m-offers` | rules of thumb | KEEP | 76 | 76 |  |
| 31 | `fp/100m-offers` | when this doesn't apply | KEEP | 52 | 52 |  |
| 32 | `fp/100m-offers` | the order | KEEP | 54 | 54 |  |
| 33 | `fp/100m-offers` | the test | KEEP | 40 | 40 |  |

Merged duplicates whose home is this file: `fp/100m-offers` › the value equation.

### `skills/test-popytu/references/social-page.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/social` | social content | KEEP | 73 | 73 |  |
| 2 | `mk/social` | before creating content | KEEP | 205 | 205 |  |
| 3 | `mk/social` | platform quick reference | KEEP | 182 | 182 |  |
| 4 | `mk/social` | content pillars framework | KEEP | 99 | 99 | generalise 'Example for a SaaS Founder' |
| 5 | `mk/social` | hook formulas | PART 85% | 480 | 408 | 'No AI Tells' H3 MERGED into spilne/kopiraityng/ai-tells.md |
| 6 | `mk/social` | content repurposing system | KEEP | 437 | 437 |  |
| 7 | `mk/social` | content calendar structure | KEEP | 77 | 77 |  |
| 8 | `mk/social` | engagement strategy | KEEP | 152 | 152 |  |
| 9 | `mk/social` | analytics & optimization | KEEP | 114 | 114 |  |
| 10 | `mk/social` | content ideas by situation | KEEP | 58 | 58 |  |
| 11 | `mk/social` | scheduling best practices | PART 40% | 245 | 98 | drop 'publishing from your agent' tooling |
| 12 | `mk/social` | reverse engineering viral content | KEEP | 72 | 72 |  |
| 13 | `mk/social` | short-form video (tiktok, reels, shorts) | KEEP | 355 | 355 |  |
| 14 | `mk/social` | task-specific questions | KEEP | 52 | 52 |  |

### `skills/test-popytu/references/outreach.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/cold-email` | cold email writing | KEEP | 51 | 51 |  |
| 2 | `mk/cold-email` | before writing | KEEP | 152 | 152 |  |
| 3 | `mk/cold-email` | writing principles | KEEP | 185 | 185 |  |
| 4 | `mk/cold-email` | voice & tone | KEEP | 103 | 103 |  |
| 5 | `mk/cold-email` | structure | KEEP | 113 | 113 |  |
| 6 | `mk/cold-email` | subject lines | KEEP | 61 | 61 |  |
| 7 | `mk/cold-email` | follow-up sequences | KEEP | 73 | 73 |  |
| 8 | `mk/cold-email` | before you send | KEEP | 147 | 147 |  |
| 9 | `mk/cold-email` | beyond email | KEEP | 98 | 98 |  |
| 10 | `mk/cold-email` | when they reply | KEEP | 50 | 50 |  |
| 11 | `mk/cold-email` | quality check | KEEP | 60 | 60 |  |
| 12 | `mk/cold-email` | what to avoid | KEEP | 175 | 175 |  |
| 13 | `mk/cold-email` | data & benchmarks | KEEP | 156 | 156 |  |

### `skills/test-popytu/references/intake.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/signup` | signup flow cro | KEEP | 29 | 29 |  |
| 2 | `mk/signup` | initial assessment | KEEP | 123 | 123 |  |
| 3 | `mk/signup` | core principles | KEEP | 143 | 143 |  |
| 4 | `mk/signup` | field-by-field optimization | PART 65% | 221 | 144 | password, social auth, company fields are SaaS account fields (OFF-SPEC: form is up to three fields) |
| 5 | `mk/signup` | single-step vs. multi-step | KEEP | 103 | 103 |  |
| 6 | `mk/signup` | trust and friction reduction | KEEP | 109 | 109 |  |
| 7 | `mk/signup` | mobile signup optimization | KEEP | 39 | 39 |  |
| 8 | `mk/signup` | post-submit experience | KEEP | 65 | 65 |  |
| 9 | `mk/signup` | measurement | KEEP | 64 | 64 |  |
| 10 | `mk/signup` | output format | KEEP | 78 | 78 |  |
| 11 | `mk/signup` | common signup flow patterns | PART 50% | 71 | 36 | keep waitlist/early access and e-commerce; B2B SaaS trial and B2C app OFF-SPEC |
| 12 | `mk/signup` | experiment ideas | KEEP | 342 | 342 |  |
| 13 | `mk/signup` | task-specific questions | KEEP | 43 | 43 |  |

### `skills/test-popytu/references/test-log.md`

- [NO DONOR] Test log: date, channel, reactions, requests, against the success criterion (sprint component 10; ZOSHYT.md tabs 13, 15)

### `skills/brend/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/brend/references/platform.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `ecc/brand-discovery` | brand discovery | KEEP | 71 | 71 |  |
| 2 | `ecc/brand-discovery` | when to activate | KEEP | 71 | 71 |  |
| 3 | `ecc/brand-discovery` | session start protocol | PART 50% | 110 | 55 | drop state.json; keep 'report where we are, continue or switch module' |
| 4 | `ecc/brand-discovery` | interview discipline | KEEP | 230 | 230 |  |
| 5 | `ecc/brand-discovery` | module sequence | KEEP | 100 | 100 | module order with named frameworks; file names dropped |
| 6 | `ecc/brand-discovery` | state write protocol | PART 30% | 126 | 38 | file writes are S-TOOLS; keep 'record verbatim raw answers separately from synthesis' |
| 7 | `ecc/brand-discovery` | multi-founder mode | KEEP | 105 | 105 |  |
| 8 | `ecc/brand-discovery` | anti-patterns | KEEP | 120 | 120 |  |
| 9 | `ecc/purpose-why` | module 10 — purpose / why | KEEP | 40 | 40 |  |
| 10 | `ecc/purpose-why` | raw | KEEP | 59 | 59 |  |
| 11 | `ecc/purpose-why` | synthesis | KEEP | 57 | 57 |  |
| 12 | `ecc/personality-archetype` | module 40 — personality & archetype | KEEP | 57 | 57 |  |
| 13 | `ecc/personality-archetype` | raw | KEEP | 98 | 98 |  |
| 14 | `ecc/personality-archetype` | synthesis | KEEP | 87 | 87 |  |
| 15 | `ecc/synthesis` | module 90 — master brandbook (synthesis) | KEEP | 61 | 61 |  |
| 16 | `ecc/synthesis` | raw | KEEP | 32 | 32 |  |
| 17 | `ecc/synthesis` | synthesis | KEEP | 306 | 306 |  |

### `skills/brend/references/manifesto.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `bb/brand-manifesto` | brand manifesto | KEEP | 44 | 44 |  |
| 2 | `bb/brand-manifesto` | before you start | KEEP | 44 | 44 |  |
| 3 | `bb/brand-manifesto` | what a manifesto is (and isn't) | KEEP | 127 | 127 |  |
| 4 | `bb/brand-manifesto` | information to gather | KEEP | 110 | 110 |  |
| 5 | `bb/brand-manifesto` | output: brand manifesto | KEEP | 253 | 253 |  |
| 6 | `bb/brand-manifesto` | writing rules | KEEP | 115 | 115 |  |
| 7 | `bb/brand-manifesto` | tone variations | KEEP | 55 | 55 |  |
| 8 | `ecc/narrative-story` | module 60 — narrative / story | KEEP | 64 | 64 |  |
| 9 | `ecc/narrative-story` | raw | KEEP | 79 | 79 |  |
| 10 | `ecc/narrative-story` | synthesis | KEEP | 78 | 78 |  |

### `skills/brend/references/naming.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `cv/brand-naming` | brand naming strategies | KEEP | 46 | 46 |  |
| 2 | `cv/brand-naming` | key statistics | KEEP | 41 | 41 |  |
| 3 | `cv/brand-naming` | the smile & scratch framework (alexandra watkins) | KEEP | 158 | 158 |  |
| 4 | `cv/brand-naming` | sound symbolism quick guide (lexicon/placek) | KEEP | 49 | 49 |  |
| 5 | `cv/brand-naming` | the naming matrix | KEEP | 76 | 76 |  |
| 6 | `cv/brand-naming` | marty neumeier's 8 criteria | KEEP | 63 | 63 |  |
| 7 | `cv/brand-naming` | catchword's 10 touchstones | KEEP | 73 | 73 |  |
| 8 | `cv/brand-naming` | name generation techniques (quick reference) | KEEP | 91 | 91 |  |
| 9 | `cv/brand-naming` | the naming funnel | KEEP | 31 | 31 |  |
| 10 | `cv/brand-naming` | domain strategy | KEEP | 58 | 58 |  |
| 11 | `cv/brand-naming` | common naming mistakes | KEEP | 58 | 58 |  |
| 12 | `cv/brand-naming` | key principles | KEEP | 123 | 123 |  |
| 13 | `cv/brand-naming` | templates | KEEP | 90 | 90 |  |
| 14 | `cv/brand-naming` | when to apply this knowledge | KEEP | 89 | 89 |  |

### `skills/brend/references/tone-of-voice.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/brand-voice` | brand voice | KEEP | 79 | 79 |  |
| 2 | `mk/brand-voice` | build the profile from evidence | KEEP | 460 | 460 |  |
| 3 | `mk/brand-voice` | personal voice | KEEP | 111 | 111 |  |

Merged duplicates whose home is this file: `gl/design-spec` › voice & content strategy.

### `skills/brend/references/logo.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `logo/logo-design` | logo design | KEEP | 79 | 79 |  |
| 2 | `logo/logo-design` | pick the mode | PART 80% | 235 | 188 | drop script names; keep the Fast track and the concept checkpoint |
| 3 | `logo/logo-design` | design workflow | KEEP | 1065 | 1065 |  |
| 4 | `logo/logo-design` | principles to hold onto | KEEP | 181 | 181 |  |
| 5 | `logo/logo-design` | red flags — fix before showing anything | KEEP | 125 | 125 |  |
| 6 | `logo/logo-design` | presenting concepts in chat (the checkpoint message) | KEEP | 95 | 95 |  |
| 7 | `logo/logo-design` | honesty and limits | KEEP | 66 | 66 |  |
| 8 | `loc/logo-maker` | лого-мейкер | PART 60% | 56 | 34 | '1:1 with the original' applies when the business already has a logo |
| 9 | `loc/logo-maker` | вихід | PART 30% | 51 | 15 |  |
| 10 | `loc/logo-maker` | як робиш | PART 35% | 670 | 234 | keep: look at the original; never redraw a client vector; colours from the original; redraw geometry and text by font where tracing fails; self-check. Drop magick/rsvg/logo.py commands |
| 11 | `loc/logo-maker` | фінальний svg | PART 60% | 122 | 73 | transparent, no raster, no live text, tight viewBox, closed solid fills; DTF norms are OFF-SPEC |
| 12 | `loc/logo-maker` | межі | PART 50% | 41 | 20 |  |
| 13 | `loc/logo-checker` | чекер лого | PART 60% | 36 | 22 |  |
| 14 | `loc/logo-checker` | вхід | PART 20% | 184 | 37 | keep 'compare against the original on light and dark backgrounds'; tool output fields dropped |
| 15 | `loc/logo-checker` | що робиш | PART 55% | 259 | 142 | compare 3-5 detail areas; dark background check; letter gaps open; visible difference is not doubt |
| 16 | `loc/logo-checker` | вихід | PART 30% | 100 | 30 | one concrete sentence: what is wrong and where |
| 17 | `loc/logo-checker` | межі | PART 50% | 41 | 20 |  |

### `skills/brend/references/design-md-format.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `gl/design-spec` | (preamble) | KEEP | 23 | 23 |  |
| 2 | `gl/design-spec` | design.md format | KEEP | 125 | 125 |  |
| 3 | `gl/design-spec` | design tokens | KEEP | 321 | 321 |  |
| 4 | `gl/design-spec` | schema | KEEP | 640 | 640 |  |
| 5 | `gl/design-spec` | external references | KEEP | 324 | 324 |  |
| 6 | `gl/design-spec` | sections | KEEP | 94 | 94 |  |
| 7 | `gl/design-spec` | overview | KEEP | 66 | 66 |  |
| 8 | `gl/design-spec` | colors | KEEP | 305 | 305 |  |
| 9 | `gl/design-spec` | typography | KEEP | 283 | 283 |  |
| 10 | `gl/design-spec` | layout | KEEP | 236 | 236 |  |
| 11 | `gl/design-spec` | elevation & depth | KEEP | 82 | 82 |  |
| 12 | `gl/design-spec` | shapes | KEEP | 87 | 87 |  |
| 13 | `gl/design-spec` | motion & micro-interaction | KEEP | 218 | 218 |  |
| 14 | `gl/design-spec` | components | KEEP | 362 | 362 |  |
| 15 | `gl/design-spec` | do's and don'ts | KEEP | 73 | 73 |  |
| 16 | `gl/design-spec` | recommended token names (non-normative) | KEEP | 69 | 69 |  |

### `skills/brend/references/carriers.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `uu/cip-prompts` | cip mockup prompt engineering | KEEP | 4 | 4 |  |
| 2 | `uu/cip-prompts` | base prompt structure | KEEP | 48 | 48 |  |
| 3 | `uu/cip-prompts` | deliverable-specific modifiers | KEEP | 91 | 91 |  |
| 4 | `uu/cip-prompts` | style modifiers | KEEP | 47 | 47 |  |
| 5 | `uu/cip-prompts` | lighting modifiers | KEEP | 33 | 33 |  |
| 6 | `uu/cip-prompts` | context modifiers | KEEP | 39 | 39 |  |
| 7 | `uu/cip-prompts` | quality modifiers | KEEP | 14 | 14 |  |
| 8 | `uu/cip-prompts` | negative prompts (what to avoid) | KEEP | 16 | 16 |  |

### `skills/produkt-i-tsina/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/produkt-i-tsina/references/three-approaches.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `vx/pricing-strategy-advisor` | pricing strategy advisor | KEEP | 21 | 21 |  |
| 2 | `vx/pricing-strategy-advisor` | the problem | KEEP | 81 | 81 |  |
| 3 | `vx/pricing-strategy-advisor` | the prompt | KEEP | 429 | 429 |  |
| 4 | `vx/pricing-strategy-advisor` | how to use it | KEEP | 132 | 132 |  |
| 5 | `vx/pricing-strategy-advisor` | example | KEEP | 159 | 159 |  |
| 6 | `vx/pricing-strategy-advisor` | pro tip | KEEP | 84 | 84 |  |

### `skills/produkt-i-tsina/references/pricing.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/pricing` | pricing strategy | KEEP | 31 | 31 |  |
| 2 | `mk/pricing` | before starting | KEEP | 150 | 150 |  |
| 3 | `mk/pricing` | pricing fundamentals | KEEP | 163 | 163 |  |
| 4 | `mk/pricing` | initial pricing — "pick a price you can learn from" | KEEP | 305 | 305 |  |
| 5 | `mk/pricing` | value metrics | KEEP | 162 | 162 |  |
| 6 | `mk/pricing` | tier structure overview | KEEP | 75 | 75 |  |
| 7 | `mk/pricing` | pricing research | KEEP | 109 | 109 |  |
| 8 | `mk/pricing` | when to raise prices | KEEP | 330 | 330 |  |
| 9 | `mk/pricing` | pricing page best practices | KEEP | 88 | 88 |  |
| 10 | `mk/pricing` | pricing page teardown | PART 60% | 236 | 142 | price presentation on the landing/soc page; SaaS-only bits generalised |
| 11 | `mk/pricing` | pricing checklist | KEEP | 57 | 57 |  |
| 12 | `mk/pricing` | task-specific questions | KEEP | 45 | 45 |  |
| 13 | `fp/100m-offers` | pricing psychology | KEEP | 136 | 136 | price anchoring sits with price |

### `skills/produkt-i-tsina/references/monetizing.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `fp/monetizing-innovation` | monetizing innovation | KEEP | 11 | 11 |  |
| 2 | `fp/monetizing-innovation` | core insight | KEEP | 101 | 101 |  |
| 3 | `fp/monetizing-innovation` | the 4 failure types (diagnose before fixing) | KEEP | 121 | 121 |  |
| 4 | `fp/monetizing-innovation` | the 5 pricing myths (counter these) | KEEP | 70 | 70 |  |
| 5 | `fp/monetizing-innovation` | the 9 rules (summary) | KEEP | 129 | 129 |  |
| 6 | `fp/monetizing-innovation` | critical frameworks (at-a-glance) | KEEP | 304 | 304 |  |
| 7 | `fp/monetizing-innovation` | decision trees | KEEP | 140 | 140 |  |
| 8 | `fp/monetizing-innovation` | critical numbers | KEEP | 133 | 133 |  |
| 9 | `fp/monetizing-innovation` | the "because" test | KEEP | 67 | 67 |  |
| 10 | `fp/monetizing-innovation` | quick reference checklist | KEEP | 94 | 94 |  |
| 11 | `fp/monetizing-innovation` | critical quotes | KEEP | 72 | 72 |  |
| 12 | `fp/monetizing-innovation` | when this doesn't apply | KEEP | 45 | 45 |  |
| 13 | `fp/monetizing-innovation` | caveat on wtp research | KEEP | 46 | 46 |  |

### `skills/produkt-i-tsina/references/assortment.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `zm/bcg` | portfolio balance assessment | KEEP | 63 | 63 | product roles by BCG logic; dopyt tab 12 points here |

- [NO DONOR] Assortment with roles: entry, core, margin, premium; discount policy (sprint component 8)

### `skills/prodazhi-i-reklama/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/prodazhi-i-reklama/references/channels.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `fp/lean-startup` | three engines of growth | KEEP | 148 | 148 | growth engines sit with channel choice |
| 2 | `fp/traction` | traction | KEEP | 19 | 19 |  |
| 3 | `fp/traction` | should you use this skill? | KEEP | 99 | 99 |  |
| 4 | `fp/traction` | the core insight | KEEP | 166 | 166 |  |
| 5 | `fp/traction` | the 19 traction channels | KEEP | 212 | 212 |  |
| 6 | `fp/traction` | the bullseye framework | KEEP | 339 | 339 |  |
| 7 | `fp/traction` | three product phases | KEEP | 135 | 135 |  |
| 8 | `fp/traction` | critical path | KEEP | 83 | 83 |  |
| 9 | `fp/traction` | channel summaries | KEEP | 650 | 650 |  |
| 10 | `fp/traction` | testing principles | KEEP | 156 | 156 |  |
| 11 | `fp/traction` | decision trees | KEEP | 196 | 196 |  |
| 12 | `fp/traction` | critical numbers & rules of thumb | KEEP | 104 | 104 |  |
| 13 | `fp/traction` | common failure patterns | KEEP | 136 | 136 |  |
| 14 | `fp/traction` | modern relevance (2014 --> 2026) | KEEP | 209 | 209 |  |

### `skills/prodazhi-i-reklama/references/funnel.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/marketing-plan` | marketing plan | KEEP | 117 | 117 |  |
| 2 | `mk/marketing-plan` | when to use | KEEP | 142 | 142 |  |
| 3 | `mk/marketing-plan` | the 13-section plan structure | PART 60% | 227 | 136 | keep the sections that a small business plan needs; mark the rest |
| 4 | `mk/marketing-plan` | the aarrr framing | KEEP | 136 | 136 |  |
| 5 | `mk/marketing-plan` | marketing as investing — the north-star framing | KEEP | 464 | 464 |  |
| 6 | `mk/marketing-plan` | the current-state rubric | KEEP | 80 | 80 |  |
| 7 | `mk/marketing-plan` | setting the budget scientifically | KEEP | 131 | 131 |  |
| 8 | `mk/marketing-plan` | what every plan must customize | KEEP | 256 | 256 |  |
| 9 | `mk/marketing-plan` | common client-type variations | KEEP | 135 | 135 |  |
| 10 | `mk/marketing-plan` | quality bar | KEEP | 199 | 199 |  |
| 11 | `mk/marketing-plan` | output format | PART 50% | 90 | 45 |  |
| 12 | `mk/marketing-plan` | task-specific questions (used during init) | KEEP | 180 | 180 |  |
| 13 | `mk/marketing-plan` | how exhaustive should the plan be? | KEEP | 82 | 82 |  |
| 14 | `mk/marketing-plan` | a note on tone | KEEP | 64 | 64 |  |
| 15 | `fp/storybrand-examples` | email drip campaign template | KEEP | 260 | 260 | nurture after a request |

### `skills/prodazhi-i-reklama/references/leads-math.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `fp/storybrand-examples` | lead generator title formulas | KEEP | 105 | 105 | next to lead magnets |
| 2 | `fp/100m-leads` | $100m leads | KEEP | 15 | 15 |  |
| 3 | `fp/100m-leads` | the core four framework | KEEP | 47 | 47 |  |
| 4 | `fp/100m-leads` | decision tree | KEEP | 71 | 71 |  |
| 5 | `fp/100m-leads` | lead definitions | KEEP | 42 | 42 |  |
| 6 | `fp/100m-leads` | lead magnets | KEEP | 179 | 179 |  |
| 7 | `fp/100m-leads` | the core four channels (summary) | KEEP | 107 | 107 |  |
| 8 | `fp/100m-leads` | the money math: ltgp:cac | KEEP | 120 | 120 |  |
| 9 | `fp/100m-leads` | rule of 100 | KEEP | 77 | 77 |  |
| 10 | `fp/100m-leads` | more better new (scaling) | KEEP | 82 | 82 |  |
| 11 | `fp/100m-leads` | lead getters (others get leads for you) | KEEP | 54 | 54 |  |
| 12 | `fp/100m-leads` | warning signs | KEEP | 103 | 103 |  |
| 13 | `fp/100m-leads` | rules of thumb | KEEP | 95 | 95 |  |
| 14 | `fp/100m-leads` | the order | KEEP | 61 | 61 |  |
| 15 | `fp/100m-leads` | when this doesn't apply | KEEP | 50 | 50 |  |
| 16 | `fp/100m-leads` | the mindset (many-sided die) | KEEP | 62 | 62 |  |

### `skills/prodazhi-i-reklama/references/marketing-calc.md`

- [NO DONOR] Marketing calculation chain of spec 8a via spilne/rozrakhunok.py functions kanal() and kanal_bez_pokaziv(); tab 17 columns
- [NO DONOR] Sales scenarios and communication codes for generations (sprint component 9)

### `skills/prodazhi-i-reklama/references/sales-scripts.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/sales-enablement` | sales enablement | KEEP | 33 | 33 |  |
| 2 | `mk/sales-enablement` | before starting | KEEP | 204 | 204 |  |
| 3 | `mk/sales-enablement` | core principles | KEEP | 277 | 277 |  |
| 4 | `mk/sales-enablement` | one-pagers / leave-behinds | KEEP | 139 | 139 |  |
| 5 | `mk/sales-enablement` | objection handling docs | KEEP | 421 | 421 |  |
| 6 | `mk/sales-enablement` | battle cards | KEEP | 258 | 258 | sales vs named competitors |
| 7 | `mk/sales-enablement` | win-loss analysis | KEEP | 256 | 256 |  |
| 8 | `mk/sales-enablement` | roi calculators & value props | PART 60% | 181 | 109 | calculator implementation options are S-TOOLS |
| 9 | `mk/sales-enablement` | demo scripts & talk tracks | KEEP | 192 | 192 |  |
| 10 | `mk/sales-enablement` | case study briefs (sales format) | KEEP | 124 | 124 |  |
| 11 | `mk/sales-enablement` | proposal templates | KEEP | 127 | 127 |  |
| 12 | `mk/sales-enablement` | sales playbooks | KEEP | 129 | 129 |  |
| 13 | `mk/sales-enablement` | buyer persona cards | KEEP | 120 | 120 |  |
| 14 | `mk/sales-enablement` | output format | KEEP | 113 | 113 |  |
| 15 | `mk/sales-enablement` | task-specific questions | KEEP | 59 | 59 |  |
| 16 | `fp/storybrand-examples` | transformation testimonial collection template | KEEP | 147 | 147 | collecting proof after first sales |

### `skills/prodazhi-i-reklama/references/ads.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/ads` | paid ads | KEEP | 32 | 32 |  |
| 2 | `mk/ads` | before starting | KEEP | 212 | 212 |  |
| 3 | `mk/ads` | platform selection guide | PART 40% | 67 | 27 | keep Meta row and the selection logic; other platforms OFF-SPEC |
| 4 | `mk/ads` | campaign structure best practices | KEEP | 108 | 108 |  |
| 5 | `mk/ads` | ad copy frameworks | KEEP | 51 | 51 |  |
| 6 | `mk/ads` | audience understanding & targeting | PART 70% | 558 | 391 | keep Meta and general parts; LinkedIn/Google/TikTok rows OFF-SPEC |
| 7 | `mk/ads` | modern meta playbook (andromeda era — 2026+) | KEEP | 79 | 79 |  |
| 8 | `mk/ads` | creative best practices | KEEP | 138 | 138 |  |
| 9 | `mk/ads` | campaign optimization | KEEP | 182 | 182 |  |
| 10 | `mk/ads` | retargeting strategies | KEEP | 368 | 368 |  |
| 11 | `mk/ads` | landing page alignment (the headline-mirror trick) | KEEP | 354 | 354 | lendynh points here |
| 12 | `mk/ads` | reporting & analysis | PART 80% | 648 | 518 | attribution tools specifics dropped |
| 13 | `mk/ads` | platform setup | KEEP | 70 | 70 |  |
| 14 | `mk/ads` | audit & recommendation guardrails | KEEP | 193 | 193 |  |
| 15 | `mk/ads` | common mistakes to avoid | KEEP | 85 | 85 |  |
| 16 | `mk/ads` | task-specific questions | KEEP | 63 | 63 |  |

### `skills/prodazhi-i-reklama/references/ad-creative.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/ad-creative` | ad creative | KEEP | 36 | 36 |  |
| 2 | `mk/ad-creative` | before starting | KEEP | 276 | 276 |  |
| 3 | `mk/ad-creative` | how this skill works | KEEP | 289 | 289 |  |
| 4 | `mk/ad-creative` | grounded inputs | KEEP | 230 | 230 |  |
| 5 | `mk/ad-creative` | platform specs | PART 25% | 236 | 59 | keep Meta (Facebook/Instagram) specs only; Google, LinkedIn, TikTok, X OFF-SPEC |
| 6 | `mk/ad-creative` | generating ad visuals | PART 30% | 700 | 210 | mostly links to donor references and vendor generator names (S-TOOLS); keep the format-choice idea and the scaled-production workflow in tool-neutral words |
| 7 | `mk/ad-creative` | generating ad copy | KEEP | 175 | 175 |  |
| 8 | `mk/ad-creative` | iterating from performance data | KEEP | 193 | 193 |  |
| 9 | `mk/ad-creative` | writing quality standards | PART 85% | 535 | 455 | 'No AI Tells' H3 MERGED into spilne/kopiraityng/ai-tells.md |
| 10 | `mk/ad-creative` | output formats | PART 50% | 403 | 202 | bulk CSV and review-page formats are S-TOOLS |
| 11 | `mk/ad-creative` | batch generation workflow | KEEP | 103 | 103 |  |
| 12 | `mk/ad-creative` | common mistakes | KEEP | 138 | 138 |  |

### `skills/hroshi/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/hroshi/references/finmodel.md`

- [NO DONOR] Inputs, 12-month result, three scenarios, payback, risk budget check via spilne/rozrakhunok.py (spec 8a; ZOSHYT.md tab 8)

### `skills/hroshi/references/break-even.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `vx/break-even-analyzer` | break-even analyzer | KEEP | 21 | 21 |  |
| 2 | `vx/break-even-analyzer` | the problem | KEEP | 105 | 105 |  |
| 3 | `vx/break-even-analyzer` | the prompt | KEEP | 501 | 501 |  |
| 4 | `vx/break-even-analyzer` | how to use it | KEEP | 127 | 127 |  |
| 5 | `vx/break-even-analyzer` | example | KEEP | 180 | 180 |  |
| 6 | `vx/break-even-analyzer` | pro tip | KEEP | 89 | 89 |  |

### `skills/hroshi/references/metrics.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/metrics-dashboard` | product metrics dashboard | KEEP | 594 | 594 |  |

### `skills/hroshi/references/stop-signals.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `pm/pre-mortem` | pre-mortem: risk analysis for product launch | KEEP | 6 | 6 |  |
| 2 | `pm/pre-mortem` | purpose | KEEP | 38 | 38 |  |
| 3 | `pm/pre-mortem` | context | KEEP | 41 | 41 |  |
| 4 | `pm/pre-mortem` | instructions | KEEP | 353 | 353 |  |
| 5 | `pm/pre-mortem` | notes | KEEP | 132 | 132 |  |

### `skills/zapusk/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/zapusk/references/team.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `loc/sprint` | ролі в команді | PART 70% | 101 | 71 | launch-team roles (market analyst, finance, brand, sales); drop moderator/pitch-speaker event roles |

### `skills/zapusk/references/processes.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `kw/process-doc` | /process-doc | KEEP | 30 | 30 |  |
| 2 | `kw/process-doc` | how it works | KEEP | 30 | 30 |  |
| 3 | `kw/process-doc` | output | KEEP | 126 | 126 |  |
| 4 | `kw/process-doc` | tips | KEEP | 56 | 56 |  |

### `skills/zapusk/references/hiring.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `kw/job-post-builder` | job post builder | KEEP | 33 | 33 |  |
| 2 | `kw/job-post-builder` | quick start | KEEP | 35 | 35 |  |
| 3 | `kw/job-post-builder` | workflow | KEEP | 56 | 56 |  |
| 4 | `kw/job-post-builder` | approval gates | PART 50% | 153 | 76 |  |
| 5 | `kw/job-post-builder` | phase 1 — understand the role | KEEP | 66 | 66 |  |
| 6 | `kw/job-post-builder` | phase 2 — research comparable posts | PART 70% | 202 | 141 | drop job-board vendor names |
| 7 | `kw/job-post-builder` | phase 3 — write the job post | KEEP | 163 | 163 |  |
| 8 | `kw/job-post-builder` | phase 4 — draft interview questions and rubrics | KEEP | 211 | 211 |  |
| 9 | `kw/job-post-builder` | phase 5 — assemble the offer letter | PART 50% | 109 | 54 | keep what an offer contains; legal-template mechanics point to 'ask a specialist' (AGENTS line 3) |
| 10 | `kw/job-post-builder` | delivering the packet | PART 40% | 187 | 75 |  |
| 11 | `kw/job-post-builder` | closing offer | PART 30% | 69 | 21 |  |

### `skills/zapusk/references/legal-and-suppliers.md`

- [NO DONOR] Legal form and permits (ask a specialist, AGENTS line 3); supplier and partner search (ZOSHYT.md tab 10 'Постачальники')
- [NO DONOR] Retaining key people (sprint component 12)

### `skills/zapusk/references/roadmap.md`

- [NO DONOR] Roadmap 90 days: stages, Q1 KPIs, first demand tests, decision points; personal Action Plan; plan/fact meeting (sprint component 13; ZOSHYT.md tabs 18, 22)

### `skills/zapusk/references/plan-fact.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/product-marketing` | maintaining learnings | KEEP | 339 | 339 | learnings log = plan/fact reconciliation |

### `skills/rishennia-i-pitch/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/rishennia-i-pitch/references/filters.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `loc/sprint` | фреймворк «право на життя» | KEEP | 208 | 208 |  |

### `skills/rishennia-i-pitch/references/readiness.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `loc/sprint` | технічне завдання: що має розробити команда | PART 50% | 27 | 14 |  |
| 2 | `loc/sprint` | блок а. валідація ринку | KEEP | 153 | 153 | home of readiness criteria; each skill's 'Check yourself' quotes its own line |
| 3 | `loc/sprint` | блок б. ідеологія і бренд | KEEP | 110 | 110 | home of readiness criteria; each skill's 'Check yourself' quotes its own line |
| 4 | `loc/sprint` | блок в. продукт, ціни і продажі | KEEP | 125 | 125 | home of readiness criteria; each skill's 'Check yourself' quotes its own line |
| 5 | `loc/sprint` | блок г. економіка | KEEP | 49 | 49 | home of readiness criteria; each skill's 'Check yourself' quotes its own line |
| 6 | `loc/sprint` | блок д. запуск | KEEP | 94 | 94 | home of readiness criteria; each skill's 'Check yourself' quotes its own line |

### `skills/rishennia-i-pitch/references/minto.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `wt/minto` | minto pyramid principle | KEEP | 78 | 78 |  |
| 2 | `wt/minto` | router | PART 70% | 173 | 121 | keep mode choice; drop explicit-argument syntax |
| 3 | `wt/minto` | core loop (all modes) | KEEP | 1094 | 1094 |  |
| 4 | `wt/minto` | mode 1 — intent | KEEP | 231 | 231 |  |
| 5 | `wt/minto` | mode 2 — audit | KEEP | 335 | 335 |  |
| 6 | `wt/minto` | mode 3 — write / rewrite | KEEP | 281 | 281 |  |
| 7 | `wt/minto` | mode 4 — digest | KEEP | 341 | 341 |  |
| 8 | `wt/minto` | mode 5 — viz | PART 60% | 138 | 83 | mermaid rendering is environment-specific; keep the text skeleton |
| 9 | `wt/minto` | markers | KEEP | 96 | 96 |  |
| 10 | `wt/minto` | limits — do not turn this into dogma | KEEP | 127 | 127 |  |

### `skills/rishennia-i-pitch/references/pitch.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/sales-enablement` | sales deck / pitch deck | KEEP | 222 | 222 | 10-12 slide deck framework supports the 12-slide pitch |
| 2 | `loc/sprint` | структура пітчу | KEEP | 93 | 93 |  |
| 3 | `loc/sprint` | критерії оцінки журі | KEEP | 77 | 77 |  |

### `skills/lendynh/SKILL.md`

Router file: no donor block of its own; it routes to the references below and quotes from them (see RULES.md 'Router format').

### `skills/lendynh/references/screens-copy.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `hz/landing-page-copy` | skill: landing page builder (hormozi-style) | KEEP | 5 | 5 |  |
| 2 | `hz/landing-page-copy` | purpose | KEEP | 49 | 49 |  |
| 3 | `hz/landing-page-copy` | when to use | KEEP | 41 | 41 |  |
| 4 | `hz/landing-page-copy` | inputs | KEEP | 22 | 22 |  |
| 5 | `hz/landing-page-copy` | core outcome | KEEP | 37 | 37 |  |
| 6 | `hz/landing-page-copy` | core principles (hormozi style) | KEEP | 38 | 38 |  |
| 7 | `hz/landing-page-copy` | landing page structure | KEEP | 289 | 289 |  |
| 8 | `hz/landing-page-copy` | assistant behavior | KEEP | 168 | 168 |  |
| 9 | `hz/landing-page-copy` | output format | KEEP | 195 | 195 |  |

### `skills/lendynh/references/storybrand.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `fp/storybrand-examples` | worked example: saas project management tool | KEEP | 237 | 237 | generalise the SaaS example to a neutral business |
| 2 | `fp/storybrand-examples` | quick diagnostic: is your messaging working? | KEEP | 143 | 143 |  |

### `skills/lendynh/references/cro-check.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/cro` | conversion rate optimization (cro) | KEEP | 26 | 26 |  |
| 2 | `mk/cro` | initial assessment | KEEP | 88 | 88 |  |
| 3 | `mk/cro` | cro analysis framework | KEEP | 359 | 359 |  |
| 4 | `mk/cro` | output format | KEEP | 53 | 53 |  |
| 5 | `mk/cro` | page-specific frameworks | PART 60% | 104 | 62 | keep landing page and homepage; pricing/feature/blog are SaaS-site pages (generalise or drop) |
| 6 | `mk/cro` | experiment ideas | KEEP | 46 | 46 |  |
| 7 | `mk/cro` | task-specific questions | KEEP | 45 | 45 |  |
| 8 | `mk/cro` | form optimization | KEEP | 67 | 67 |  |

### `skills/lendynh/references/event.md`

| # | Donor | Block | Status | Words | ≈kept | Note |
|---|---|---|---|---|---|---|
| 1 | `mk/events` | event marketing | KEEP | 35 | 35 |  |
| 2 | `mk/events` | before starting | KEEP | 121 | 121 |  |
| 3 | `mk/events` | pick your role | KEEP | 105 | 105 |  |
| 4 | `mk/events` | which events to invest in (portfolio first) | KEEP | 217 | 217 |  |
| 5 | `mk/events` | the universal arc: 20% event, 80% before-and-after | KEEP | 291 | 291 |  |
| 6 | `mk/events` | hosting: choose the format for the job | KEEP | 195 | 195 |  |
| 7 | `mk/events` | attending (no booth, no stage) | KEEP | 125 | 125 |  |
| 8 | `mk/events` | the content arc: every event is a content engine | KEEP | 127 | 127 |  |
| 9 | `mk/events` | measurement: pipeline, not applause | KEEP | 132 | 132 |  |
| 10 | `mk/events` | common mistakes | KEEP | 155 | 155 |  |

### `skills/lendynh/references/html-build.md`

- [NO DONOR] One-file HTML landing: phone and desktop, inline styles, fonts only external, colours/fonts/logo only from DESIGN.md, one target action, form up to three fields (spec 5 LANDING)
- [NO DONOR] Screen sets for service and product (spec 8 'no donor')

## Duplicates (one home, others point)

Block-level duplicates are excluded from coverage (credit through the pointer). Sub-block duplicates are inside `PART` rows; their notes name the home.

### MERGED

| # | Donor | Block | Status | Words | Home | Who points |
|---|---|---|---|---|---|---|
| 1 | `mk/copywriting` | page structure framework | MERGED | 194 | `spilne/kopiraityng/frameworks.md` | spilne/kopiraityng.md, kartky/LANDING.md, lendynh. same content as copy-frameworks 'Landing Page Section Types' (home) |
| 2 | `mk/customer-research` | mode 3: interviews & surveys (primary research) | MERGED | 216 | `skills/perevirka-popytu/references/recruiting.md` | rynok-i-konkurenty references/reviews.md. summary of the interviews-and-surveys reference, which is home |
| 3 | `gl/design-spec` | voice & content strategy | MERGED | 304 | `skills/brend/references/tone-of-voice.md` | kartky/DESIGN.md, brend references/design-md-format.md. one home for tone of voice: BUSINESS card 'Tone of voice', filled by brend; DESIGN.md keeps only a pointer |
| 4 | `loc/grilling` | модель: дерево рішень і фронтир | MERGED | 51 | `skills/dopyt/SKILL.md` | dopyt references/grilling-laws.md. same as mp/grilling design tree + frontier; original wording wins |
| 5 | `fp/100m-offers` | the value equation | MERGED | 73 | `skills/test-popytu/references/offer.md` | —. mk/offers 'The Value Equation' is home |

Sub-block and concept duplicates (home → pointers):

- **AI tells / stamps.** Home: spilne/kopiraityng/ai-tells.md (mk/ai-tells entries first, humanizer adds the rest). Point from: copywriting 'No AI Tells' (short pre-delivery check kept in spilne/kopiraityng.md), copy-editing 'AI-Tell Check' and 'Reads as AI-Written', social 'No AI Tells', ad-creative 'No AI Tells', natural-transitions 'Transitions to avoid', cold-email 'What to avoid' (keeps only email-specific items).
- **Value equation.** Home: test-popytu/references/offer.md from mk/offers. Point from: fp/100m-offers (MERGED), hz/hormozi-offer value stack (keeps its steps, points for the equation).
- **Landing page section order.** Home: kartky/LANDING.md (StoryBrand wireframe + spec screen sets). Point from: copy-frameworks 'Landing Page Section Types' stays in frameworks.md as copy guidance; hz/landing-page-copy keeps its 11 sections as the writing order and points to the card for the screen list; cro 'Landing Page CRO' points to the card.
- **Form / request intake.** Home: test-popytu/references/intake.md (mk/signup). Point from: kartky/LANDING.md (form up to three fields), lendynh cro-check 'Form Optimization' keeps the CRO checks and points for field rules.
- **Tone of voice.** Home: kartky/BUSINESS.md section 'Tone of voice' (fields) + brend/references/tone-of-voice.md (method). Point from: mk/product-marketing '10. Brand Voice' (card fields only), gl/design-spec 'Voice & Content Strategy' (MERGED), spilne/kopiraityng.md 'how other skills apply it'.
- **Objections.** Home: prodazhi-i-reklama/references/sales-scripts.md (mk/sales-enablement 'Objection Handling Docs'). Point from: BUSINESS card 'Objections' (fields), hz/landing-page-copy objection section (writing), test-popytu outreach 'When they reply'.
- **Good-Better-Best tiers.** Home: produkt-i-tsina/references/pricing.md (mk/pricing 'Tier Structure Overview'). Point from: fp/monetizing-innovation 'Critical Frameworks' keeps Leaders/Fillers/Killers and models, points for GBB.
- **Interview recruiting.** Home: perevirka-popytu/references/recruiting.md (mk/interviews-and-surveys). Point from: mk/customer-research Mode 3 (MERGED).
- **Positioning statement.** Home: rynok-i-konkurenty/references/positioning.md (fp/obviously-awesome). Point from: ecc/synthesis '2. Positioning' points there; kliient value proposition points there for 'unlike alternatives'.
- **Pitch structure.** Home: rishennia-i-pitch/references/pitch.md (sprint 12 slides). Point from: mk/sales-enablement '10-12 Slide Framework' kept as supporting guidance below the sprint list.
- **Product roles (BCG).** Home: dopyt/references/tab11-products.md (matrix, quadrants). Point from: produkt-i-tsina/references/assortment.md keeps 'Portfolio Balance' and points for quadrant definitions; dopyt tab12-focus points to assortment.md.
- **Grilling round format.** Home: dopyt/SKILL.md (mp/grilling verbatim). Point from: loc/grilling round format and tree model (MERGED).
- **Evidence / source tags.** Home: rozvidka/references/evidence.md (vx/business-context-builder evidence levels). Point from: loc/researcher marks found/ask/variants/note (kept as the answer format, points for tag names); AGENTS line 4.

## Dropped, per donor

### DROPPED

| # | Donor | Block | Status | Words | Reason |
|---|---|---|---|---|---|
| 1 | `mk/copywriting` | related skills | DROP | 69 | S-LINKS: links to the donor's other skills |
| 2 | `mk/copy-frameworks` | contents | DROP | 73 | S-META: table of contents |
| 3 | `mk/natural-transitions` | contents | DROP | 72 | S-META: table of contents |
| 4 | `mk/ai-tells` | contents | DROP | 42 | S-META: table of contents |
| 5 | `mk/ai-tells` | sources | DROP | 192 | S-BIB: bibliography; goes to DZHERELA.md |
| 6 | `mk/copy-editing` | references | DROP | 51 | S-LINKS: links, provenance, further reading |
| 7 | `mk/copy-editing` | related skills | DROP | 45 | S-LINKS: links to the donor's other skills |
| 8 | `mk/copy-editing` | when to use each skill | DROP | 40 | S-LINKS: routing between donor skills |
| 9 | `mk/cro` | reference routing | DROP | 91 | S-LINKS: routing table to donor reference files not in the pack |
| 10 | `mk/cro` | related skills | DROP | 41 | S-LINKS: links to the donor's other skills |
| 11 | `mk/signup` | enrichment and sales-assisted routing | DROP | 52 | OFF-SPEC: B2B SaaS lead enrichment tooling |
| 12 | `mk/signup` | related skills | DROP | 34 | S-LINKS: links to the donor's other skills |
| 13 | `mk/events` | related skills | DROP | 85 | S-LINKS: links to the donor's other skills |
| 14 | `mk/competitor-profiling` | tool stack selection | DROP | 133 | S-TOOLS: Firecrawl / DataForSEO / Ubersuggest selection |
| 15 | `mk/competitor-profiling` | saving raw data | DROP | 188 | S-TOOLS: file layout for raw scrapes |
| 16 | `mk/competitor-profiling` | related skills | DROP | 141 | S-LINKS: links to the donor's other skills |
| 17 | `mk/customer-research` | related skills | DROP | 89 | S-LINKS: links to the donor's other skills |
| 18 | `mk/offers` | related skills | DROP | 89 | S-LINKS: links to the donor's other skills |
| 19 | `mk/social` | related skills | DROP | 76 | S-LINKS: links to the donor's other skills |
| 20 | `mk/cold-email` | tool integrations | DROP | 232 | S-TOOLS: vendor tools and connectors |
| 21 | `mk/cold-email` | related skills | DROP | 93 | S-LINKS: links to the donor's other skills |
| 22 | `mk/pricing` | related skills | DROP | 85 | S-LINKS: links to the donor's other skills |
| 23 | `mk/marketing-plan` | how this skill is invoked | DROP | 120 | S-TOOLS/S-LINKS: the donor's plan-building process, files and skill cross-references |
| 24 | `mk/marketing-plan` | the three phases | DROP | 280 | S-TOOLS/S-LINKS: the donor's plan-building process, files and skill cross-references |
| 25 | `mk/marketing-plan` | cross-references — skills this plan integrates with | DROP | 89 | S-TOOLS/S-LINKS: the donor's plan-building process, files and skill cross-references |
| 26 | `mk/marketing-plan` | the marketing operations stack | DROP | 70 | S-TOOLS/S-LINKS: the donor's plan-building process, files and skill cross-references |
| 27 | `mk/marketing-plan` | funding-stage capability unlocks | DROP | 129 | OFF-SPEC: venture-stage SaaS growth and agency staffing, not generalisable |
| 28 | `mk/marketing-plan` | growth patterns — the real shape of saas growth | DROP | 193 | OFF-SPEC: venture-stage SaaS growth and agency staffing, not generalisable |
| 29 | `mk/marketing-plan` | team and agency model | DROP | 120 | OFF-SPEC: venture-stage SaaS growth and agency staffing, not generalisable |
| 30 | `mk/marketing-plan` | file layout per plan | DROP | 78 | S-TOOLS/S-LINKS: the donor's plan-building process, files and skill cross-references |
| 31 | `mk/marketing-plan` | related skills | DROP | 126 | S-LINKS: links to the donor's other skills |
| 32 | `mk/sales-enablement` | tool integrations | DROP | 51 | S-TOOLS: vendor tools and connectors |
| 33 | `mk/sales-enablement` | related skills | DROP | 97 | S-LINKS: links to the donor's other skills |
| 34 | `mk/ads` | reference routing | DROP | 490 | S-LINKS: routing table to donor reference files not in the pack |
| 35 | `mk/ads` | google rsa output spec (mandatory when generating rsas) | DROP | 56 | OFF-SPEC: Google RSA; spec 4 limits ads to Facebook and Instagram |
| 36 | `mk/ads` | tool integrations | DROP | 257 | S-TOOLS: vendor tools and connectors |
| 37 | `mk/ads` | related skills | DROP | 142 | S-LINKS: links to the donor's other skills |
| 38 | `mk/ad-creative` | tool integrations | DROP | 294 | S-TOOLS: vendor tools and connectors |
| 39 | `mk/ad-creative` | related skills | DROP | 111 | S-LINKS: links to the donor's other skills |
| 40 | `kw/smb-onboard` | using a tool that isn't listed | DROP | 107 | S-TOOLS: connector building |
| 41 | `kw/smb-onboard` | reference | DROP | 52 | S-LINKS: donor reference files |
| 42 | `kw/onboard-checklist` | connector priority matrix | DROP | 353 | S-TOOLS: connector categories and recipes |
| 43 | `kw/onboard-checklist` | recipe selection | DROP | 505 | S-TOOLS: vendor connector calls (QuickBooks, HubSpot, Xero...) |
| 44 | `kw/process-doc` | usage | DROP | 3 | S-TOOLS: slash-command usage line |
| 45 | `kw/process-doc` | if connectors available | DROP | 49 | S-TOOLS: connectors |
| 46 | `kw/job-post-builder` | phase 6 — route the offer letter to docusign | DROP | 52 | S-TOOLS: DocuSign routing |
| 47 | `kw/job-post-builder` | reference files | DROP | 100 | S-LINKS: donor reference files |
| 48 | `kw/job-post-builder` | using a tool that isn't listed | DROP | 72 | S-TOOLS: connector building |
| 49 | `gl/design-spec` | consumer behavior for unknown content | DROP | 178 | S-TOOLS: parser/linter behaviour, not authoring |
| 50 | `logo/guidelines-template` | 7. contact | DROP | 10 | S-META: agency contact line |
| 51 | `logo/logo-design` | tools in this skill | DROP | 391 | S-TOOLS: donor Python scripts |
| 52 | `logo/logo-design` | reference map | DROP | 156 | S-LINKS: map of donor files and scripts |
| 53 | `hum/humanizer` | step 1: parse arguments | DROP | 342 | S-TOOLS: CLI flags and arguments |
| 54 | `hum/humanizer` | always-on mode | DROP | 68 | S-TOOLS: CLI always-on toggle |
| 55 | `as/antislop-web` | stack integration (how it runs) | DROP | 153 | S-TOOLS: how the donor hooks into its build stack |
| 56 | `pl/readme` | the joke | DROP | 53 | S-META: donor backstory |
| 57 | `pl/readme` | why this exists | DROP | 53 | S-META: donor backstory |
| 58 | `pl/readme` | uninstall | DROP | 35 | S-INSTALL |
| 59 | `pl/readme` | license | DROP | 2 | S-INSTALL: license line; goes to DZHERELA.md |
| 60 | `fp/lean-startup` | (preamble) | DROP | 48 | S-META: 'independent analysis' disclaimer; author credit goes to DZHERELA.md |
| 61 | `fp/lean-startup` | supporting files | DROP | 160 | S-LINKS: list of donor files not in the pack |
| 62 | `fp/lean-startup` | honest scope of the book | DROP | 141 | S-BIB: publication data and book scope; author credit goes to DZHERELA.md |
| 63 | `fp/obviously-awesome` | (preamble) | DROP | 48 | S-META: 'independent analysis' disclaimer; author credit goes to DZHERELA.md |
| 64 | `fp/obviously-awesome` | supporting files | DROP | 89 | S-LINKS: list of donor files not in the pack |
| 65 | `fp/100m-offers` | (preamble) | DROP | 48 | S-META: 'independent analysis' disclaimer; author credit goes to DZHERELA.md |
| 66 | `fp/100m-offers` | supporting files | DROP | 81 | S-LINKS: list of donor files not in the pack |
| 67 | `fp/monetizing-innovation` | (preamble) | DROP | 48 | S-META: 'independent analysis' disclaimer; author credit goes to DZHERELA.md |
| 68 | `fp/monetizing-innovation` | supporting files | DROP | 99 | S-LINKS: list of donor files not in the pack |
| 69 | `fp/traction` | (preamble) | DROP | 48 | S-META: 'independent analysis' disclaimer; author credit goes to DZHERELA.md |
| 70 | `fp/traction` | supporting files | DROP | 148 | S-LINKS: list of donor files not in the pack |
| 71 | `fp/traction` | honest scope of the book | DROP | 130 | S-BIB: publication data and book scope; author credit goes to DZHERELA.md |
| 72 | `fp/100m-leads` | (preamble) | DROP | 48 | S-META: 'independent analysis' disclaimer; author credit goes to DZHERELA.md |
| 73 | `fp/100m-leads` | supporting files | DROP | 100 | S-LINKS: list of donor files not in the pack |
| 74 | `vx/business-context-builder` | install | DROP | 123 | S-INSTALL: per-tool install paths |
| 75 | `pm/lean-canvas` | metadata | DROP | 38 | S-META: version and metadata |
| 76 | `pm/value-proposition` | metadata | DROP | 38 | S-META: version and metadata |
| 77 | `dp/assumption-mapping` | references | DROP | 213 | S-LINKS: links, provenance, further reading |
| 78 | `dp/pestel` | references | DROP | 120 | S-LINKS: links, provenance, further reading |
| 79 | `gc/experiment-card` | handoffs | DROP | 70 | S-LINKS: handoffs to donor's other skills |
| 80 | `gc/experiment-card` | files | DROP | 48 | S-TOOLS: donor file layout |
| 81 | `mt/analyze-interviews` | required shared resources | DROP | 84 | S-LINKS: donor shared files |
| 82 | `ecc/brand-discovery` | related skills | DROP | 33 | S-LINKS: links to the donor's other skills |
| 83 | `bb/brand-manifesto` | related skills | DROP | 50 | S-LINKS: links to the donor's other skills |
| 84 | `cv/brand-naming` | deep methodology | DROP | 25 | S-LINKS: pointer to donor's longer files |
| 85 | `loc/researcher` | вхід | DROP | 108 | S-TOOLS: repo paths of the donor project (catalog/, chat/, memory.json) |
| 86 | `loc/logo-maker` | вхід | DROP | 62 | S-TOOLS: donor brief.json, harness paths |
| 87 | `loc/logo-maker` | відповідь головній сесії | DROP | 35 | S-TOOLS: reply protocol to the donor's main session |
| 88 | `loc/sprint` | концепт-спринт 72 (derived from sprint-spec.txt; only '## ' heading lines added, text unchanged) | DROP | 28 | S-EVENT: title line with event dates |
| 89 | `loc/sprint` | суть продукту | DROP | 167 | S-EVENT: event format (spec principle 2: results live without the event) |
| 90 | `loc/sprint` | відбір проєктів і формування команд | DROP | 141 | S-EVENT: event format (spec principle 2: results live without the event) |
| 91 | `loc/sprint` | чекпойнти по днях | DROP | 126 | S-EVENT: event format (spec principle 2: results live without the event) |
| 92 | `loc/sprint` | як упакувати трек як окремий продукт | DROP | 109 | S-EVENT: event format (spec principle 2: results live without the event) |

## Not cached (reference-only)

- Julian Shapiro, *Landing pages* (julian.com/guide/startup/landing-pages) and Harry Dry, *Landing page guide* (marketingexamples.com/landing-page/guide): web guides, not repos; no licence for text reuse. The spec takes only the section order from them. `kartky/LANDING.md` cites them as the source of the order and carries no text from them. Excluded from coverage.

## Totals

- Donor files: 78; blocks: 729; words: 111833.
- Dropped: 10304 words; merged duplicates: 838 words; mapped to targets: 100691 words, of which ≈91982 expected to survive after PART trims.
