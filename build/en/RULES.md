# RULES — for the per-target combine agents

You build ONE target (a skill folder, a card, a shared file family, or AGENTS.md/README.md) in English. Translation into Ukrainian is a later, separate stage. Read this file first, then `INTERFACES.md`, then your rows in `MAP.md`, then every donor block those rows name, in full, from `build/donors/` (aliases resolve through `en/donors.tsv`).

## 1. The rule: combine, do not rewrite

The previous build was rejected because builders compressed and re-wrote donors until about 10–20% survived and the result read as generic AI text. This build keeps donor text.

- Copy each `KEEP` block's text as it is: same sentences, same lists, same tables, same examples, same order inside the block. You are assembling, not authoring.
- `PART nn%` rows: keep about nn% of the block. The MAP note says what goes; everything else stays verbatim.
- `MERGED` rows: do not copy. Write one line pointing to the home file (raw URL, section 5).
- `DROP` rows: do not copy. They are already justified in MAP.md.
- Coverage target: your English output keeps at least 70–80% of the words of your `KEEP`/`PART` blocks. `python3 build/coverage.py --out <your output root>` checks it and fails below 70%. It also prints `overlap` (share of donor 3-word sequences present verbatim): below about 60% means you rewrote instead of combining; fix it before handing in.

## 2. Edits you MAY make (and nothing else)

1. **Drop service material** inside a kept block: versions, metadata, frontmatter of the donor; links to the donor's other skills or files ("see the `ads` skill", "[references/x.md]"); vendor-specific tool names, commands and paths (`AskUserQuestion`, `allowed-tools`, `.agents/`, `.claude/`, `${...}`, MCP, Firecrawl, DataForSEO, DocuSign, `firecrawl_scrape`, script names, CLI flags); evals and tests; affiliate or promo blocks; "you are a world-class expert" personas.
2. **Generalise IT/SaaS-only examples** with the minimal change that keeps the point: "trial signups" → "requests", "feature page" → "product or service page", "Calendly vs SavvyCal" → two neutral competitors. Never add an industry or a business size (spec principle 3). If an example cannot be generalised without losing its point, keep it and add one line saying what it illustrates.
3. **Merge duplicates** named in MAP.md "Duplicates": keep the strongest wording once in the home file; in other files write one pointer line.
4. **Order blocks** in the sequence the work is actually done. Record any reorder in `losses.md`.
5. **Connective lines**: at most one short line between blocks to say what the next block is for. No summaries of what you just copied.
6. **Language of local donors**: `loc/*` donors are Ukrainian. Render them in English, sentence by sentence, as close as possible; do not condense.

Not allowed: new methodology, new steps, new frameworks, new fields, new terms, re-phrasing donor sentences "for style", shortening lists, merging two donor steps into one, turning tables into prose or prose into bullets.

## 3. `[NO DONOR]`

Where MAP.md lists a `[NO DONOR]` row, write that section from the named source only: the sprint spec (`build/donors/local__sprint/sprint-spec.md`), `ZOSHYT.md` (tab and column names verbatim, in Ukrainian), or the spec section named. Put `[NO DONOR]` at the end of that section's heading, e.g. `## Test log [NO DONOR]`. Keep it short and factual. If the source does not answer something, write `[NEEDS DECISION: <question>]` and move on. coverage.py does not count `[NO DONOR]` sections.

## 4. Layout of a skill folder

Write into `build/out/` with repo-relative paths (`build/out/skills/<name>/...`, `build/out/spilne/...`, `build/out/kartky/...`, `build/out/AGENTS.md`). That is coverage.py's default `--out`.

```
skills/<name>/
  SKILL.md                 router: short, under 500 lines (Agent Skills standard)
  references/<topic>.md    method: the donor text, one file per topic, names as in MAP.md
  references/losses.md     loss register (section 7)
```

Reference files: start with `# <Topic>` and one line "Read at step N of SKILL.md". Then the donor blocks in MAP order. Put the donor's attribution as a last line: `Source: <donor alias> — <repo URL from donors.tsv>` (one line per donor; DZHERELA.md is built from these).

Shared families follow the same pattern: `spilne/kopiraityng.md` (entry) + `spilne/kopiraityng/*.md`; `spilne/dyzain.md` + `spilne/dyzain/*.md`. Cards (`kartky/*.md`) are templates with smart blanks `{{field: hint}}`.

## 5. Pointing to other files

Always a direct raw URL, never a GitHub page and never a relative path:

`https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/<path>`

Examples: `https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/spilne/kopiraityng.md`, `https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/skills/brend/references/logo.md`. Pointer line form: `Rules for <topic>: <raw URL> (section "<heading>").`

## 6. Router format: `SKILL.md`

Copy `en/_skeleton/SKILL.md` and fill it. Frontmatter:

- `name`: folder name, lowercase Latin and hyphens, up to 64 characters.
- `description`: up to 1024 characters. Two parts: what it does; when to use it (trigger words the owner would type, including the Ukrainian command word from INTERFACES.md). In English for this stage.

Sections, in this order and with these names:

1. **When to use** — the command, the situation, what the owner gets.
2. **What you need to know** — card fields read (English working names from INTERFACES.md, exactly), results of earlier commands it uses, shared files it reads at which step.
3. **Steps** — numbered. Each step names the reference file to read (raw URL) and the donor block it applies. Steps follow the donor's own steps; do not invent new ones. The grilling text in `skills/dopyt/SKILL.md` is the exception: it lives in the router itself, verbatim.
4. **Output** — what the chat shows the owner, within the limits of section 8, one part per message where there are several.
5. **Check yourself** — the readiness criterion for this skill quoted from `skills/rishennia-i-pitch/references/readiness.md`, plus the donor's own pre-delivery checks (point to them; do not repeat long lists).
6. **Lines for the card** — the exact `Decision → <field>: <value>` lines this skill hands on (INTERFACES.md section 3).
7. Final line, verbatim: `What is missing, fill in yourself: from the conversation, by search with a source, or by an honest assumption marked as such. Ask only what only the owner knows.`

The 80-line limit of the old spec is cancelled. The router stays short because method lives in `references/`.

## 7. Loss register: `references/losses.md`

One table per target, every MAP row for your target, nothing skipped:

| Donor | Block | Outcome | Where | Reason / what was cut |
|---|---|---|---|---|
| `mk/offers` | The Value Equation | kept | references/offer.md | — |
| `fp/100m-offers` | The Value Equation | merged | references/offer.md (home) | duplicate of mk/offers |
| `mk/ads` | Platform Selection Guide | partly kept, ~40% | references/ads.md | LinkedIn/Google rows OFF-SPEC |
| `mk/ads` | Tool Integrations | dropped | — | S-TOOLS |

Outcome is one of: `kept`, `partly kept, ~nn%`, `merged`, `dropped`. Add any block you reordered and any example you generalised (old → new, one line each). For shared families and cards, put the register in `build/out/losses/<target path with / replaced by __>.md`.

## 8. Output limits (what the chat shows the owner)

These limit the chat's answer, NOT the length of the instructions. Put them in the **Output** section of each router.

- One screen: up to 40 lines and up to 150 words outside the table.
- Order: conclusion in 1–2 sentences; one table; "check yourself" up to 3 points; lines for the card.
- Table up to 7 rows, cell up to 12 words.
- No intro, no explanation of the method; at most 3 options.
- Brand ideology up to 200 words; a post up to 60 words; a slide is a headline and 3 points.
- A skill with several outputs gives them in parts, one per message.
- Exceptions to 7 rows (the sprint requires them), each as its own message: hypotheses up to 15, Lean Canvas 9 blocks, names up to 15, slides 12, months 12.
- Tables meant for the workbook use the tab's column headers verbatim and in order from `ZOSHYT.md` (Ukrainian, even in the English build).
- Every number about money comes from `spilne/rozrakhunok.py` with input, formula and result shown. No code tool: do not compute in the head; point to the "ШІ-команди" sheet.

## 9. Words and examples

- One thing, one name: use the English working names in INTERFACES.md (they map 1:1 to the Ukrainian dictionary of spec section 10). Do not introduce a synonym.
- No industry names, no "SaaS", no "startup", no mention of the camp or any event in the text you write. Donor text that names an industry only as an example: generalise per rule 2.2.
- Do not invent numbers, reviews or sources.

## 10. Boundaries

- Write only your target's files (and its loss register). Do not touch other targets, `docs/`, the donors cache, or the frame files.
- Do not commit, push, install packages, or fetch anything beyond the cached donors.
- Unclear scope: stop, ask one batched question.

## 11. Hand-in (one message)

```
Target: <path>
Files: <paths>
Coverage: <coverage.py rows for your target: donor, ours, ratio, overlap>
Card fields read / written: <English names>
Sprint sub-items and workbook tabs closed: <from spec 6 and 7>
[NO DONOR] sections: <list>
[NEEDS DECISION]: <list>
Requests to the frame: <new field or term, if any>
```
