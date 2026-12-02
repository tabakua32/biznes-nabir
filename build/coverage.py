#!/usr/bin/env python3
"""Coverage check for the "combine, do not rewrite" rebuild.

For every target in en/MAP.md:
    ours   = words in our English output for that target (sections marked
             [NO DONOR] and references/losses.md are not counted)
    donor  = words in the donor blocks MAP.md assigns to that target with
             status KEEP (PART NN% counts NN% of the block)
    ratio  = ours / donor
Also prints 'overlap': the share of donor word 3-grams (English donors only)
that appear verbatim in our output. Low overlap with a good ratio means the
text was rewritten, not combined.

Targets are grouped by skill folder (skills/<name>/), card, shared file
family (spilne/<name>.md + spilne/<name>/), AGENTS.md, README.md. The check
FAILS (exit 1) when a group ratio is below --min (default 0.70). Per-file
rows are printed for information.

Usage:
    python3 build/coverage.py                       # check build/out/ (default)
    python3 build/coverage.py --out ../             # check another output root
    python3 build/coverage.py --inventory           # list every donor block with words
    python3 build/coverage.py --unmapped            # donor blocks missing from MAP.md
Pure Python 3, no dependencies.
"""
import argparse
import csv
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DONORS_DIR = os.path.join(HERE, "donors")
DONORS_TSV = os.path.join(HERE, "en", "donors.tsv")
MAP_MD = os.path.join(HERE, "en", "MAP.md")

WORD = re.compile(r"[\w’'-]+", re.UNICODE)
HEAD = re.compile(r"^(#{1,2})\s+(.*?)\s*#*\s*$")


def words(text):
    return WORD.findall(text)


def strip_frontmatter(text):
    if text.startswith("---"):
        end = text.find("\n---", 3)
        if end != -1:
            return text[end + 4:]
    return text


def split_blocks(text):
    """Split markdown into blocks at H1/H2 headings outside code fences.
    Returns list of (heading, body_text). Text before the first heading is
    '(preamble)'. A file with no H1/H2 is a single '(whole file)' block."""
    text = strip_frontmatter(text)
    blocks, cur_head, cur = [], "(preamble)", []
    fence = False
    found_heading = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```") or line.lstrip().startswith("~~~"):
            fence = not fence
        m = None if fence else HEAD.match(line)
        if m:
            if cur_head != "(preamble)" or "".join(cur).strip():
                blocks.append((cur_head, "\n".join(cur)))
            cur_head, cur = m.group(2).strip(), [line]
            found_heading = True
            continue
        cur.append(line)
    if cur_head != "(preamble)" or "".join(cur).strip():
        blocks.append((cur_head, "\n".join(cur)))
    if not found_heading:
        return [("(whole file)", "\n".join(c for _, c in blocks))]
    return blocks


def norm(h):
    h = re.sub(r"[`*_]", "", h)
    return re.sub(r"\s+", " ", h).strip().lower()


def load_donors():
    donors = {}
    with open(DONORS_TSV, encoding="utf-8") as f:
        for row in csv.DictReader(f, delimiter="\t"):
            path = os.path.join(DONORS_DIR, row["path"])
            if not os.path.exists(path):
                print(f"MISSING donor file: {row['alias']} -> {path}", file=sys.stderr)
                continue
            text = open(path, encoding="utf-8").read()
            blocks = {}
            order = []
            for head, body in split_blocks(text):
                key = norm(head)
                if key in blocks:  # repeated heading: keep both, number the second
                    i = 2
                    while f"{key} #{i}" in blocks:
                        i += 1
                    key = f"{key} #{i}"
                blocks[key] = body
                order.append(key)
            donors[row["alias"]] = {"lang": row["lang"], "blocks": blocks, "order": order}
    return donors


STATUS = re.compile(r"^(KEEP|PART\s+(\d+)\s*%|MERGED|DROP)", re.I)


def load_map():
    """Parse MAP.md. A target starts at a line '### `<path>`' or '### <path>'.
    Rows: | # | donor alias | block heading | status | note |
    Rows under '### DROPPED' or '### MERGED' targets are exclusions."""
    rows = []
    target = None
    for line in open(MAP_MD, encoding="utf-8"):
        line = line.rstrip("\n")
        if line.startswith("### "):
            target = line[4:].strip().strip("`").split(" ")[0].strip("`")
            continue
        if not line.startswith("|") or target is None:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 4:
            continue
        alias, block, status = cells[1].strip("`"), cells[2], cells[3]
        m = STATUS.match(status)
        if not m:
            continue
        kind = m.group(1).split()[0].upper()
        share = 1.0
        if kind == "PART":
            share = int(m.group(2)) / 100.0
        rows.append({"target": target, "alias": alias, "block": norm(block.strip("`")),
                     "kind": kind, "share": share, "raw": line})
    return rows


def group_of(target):
    p = target.split("/")
    if p[0] == "skills" and len(p) > 1:
        return "skills/" + p[1]
    if p[0] == "spilne":
        return "spilne/" + p[1].replace(".md", "")
    return target


def strip_no_donor(text):
    """Drop sections whose heading contains [NO DONOR] (up to the next heading
    of the same or higher level) and lines that carry the marker inline."""
    out, skip_level = [], None
    fence = False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        m = None if fence else re.match(r"^(#{1,6})\s", line)
        if m:
            lvl = len(m.group(1))
            if skip_level is not None and lvl <= skip_level:
                skip_level = None
            if "[NO DONOR]" in line:
                skip_level = lvl
                continue
        if skip_level is not None:
            continue
        if "[NO DONOR]" in line:
            continue
        out.append(line)
    return "\n".join(out)


def ngrams(ws, n=3):
    ws = [w.lower() for w in ws]
    return set(tuple(ws[i:i + n]) for i in range(len(ws) - n + 1))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=os.path.join(HERE, "out"),
                    help="root of the English output tree (has skills/, spilne/, kartky/)")
    ap.add_argument("--min", type=float, default=0.70)
    ap.add_argument("--inventory", action="store_true")
    ap.add_argument("--unmapped", action="store_true")
    a = ap.parse_args()

    donors = load_donors()

    if a.inventory:
        total = 0
        for alias, d in donors.items():
            for key in d["order"]:
                n = len(words(d["blocks"][key]))
                total += n
                print(f"{alias}\t{key}\t{n}")
        print(f"TOTAL\t\t{total}")
        return 0

    rows = load_map()
    errors = 0
    seen = {}
    for r in rows:
        if r["alias"] not in donors:
            print(f"MAP: unknown donor alias {r['alias']!r}: {r['raw']}")
            errors += 1
            continue
        if r["block"] not in donors[r["alias"]]["blocks"]:
            print(f"MAP: unknown block {r['alias']} :: {r['block']!r}")
            errors += 1
            continue
        k = (r["alias"], r["block"])
        if r["kind"] in ("KEEP", "PART"):
            seen.setdefault(k, 0.0)
            seen[k] += r["share"]
        else:
            seen.setdefault(k, 0.0)
            seen[k] += 0.0 if r["kind"] == "MERGED" else 0.0
            seen[k] = max(seen[k], 0.0)
        r["words"] = len(words(donors[r["alias"]]["blocks"][r["block"]]))

    mapped = {(r["alias"], r["block"]) for r in rows}
    unmapped = [(al, key) for al, d in donors.items() for key in d["order"] if (al, key) not in mapped]
    if a.unmapped or unmapped:
        for al, key in unmapped:
            print(f"UNMAPPED: {al} :: {key} ({len(words(donors[al]['blocks'][key]))} words)")
        if a.unmapped:
            return 1 if unmapped else 0
        errors += len(unmapped)

    # donor words per target / group
    tgt_donor, tgt_text = {}, {}
    for r in rows:
        if r["kind"] not in ("KEEP", "PART") or "words" not in r:
            continue
        tgt_donor[r["target"]] = tgt_donor.get(r["target"], 0) + r["words"] * r["share"]
        if donors[r["alias"]]["lang"] == "en":
            tgt_text.setdefault(r["target"], []).append(donors[r["alias"]]["blocks"][r["block"]])

    print(f"{'target':62} {'donor':>7} {'ours':>7} {'ratio':>6} {'overlap':>7}")
    groups = {}
    for t in sorted(tgt_donor):
        p = os.path.join(a.out, t)
        ours_text = strip_no_donor(open(p, encoding="utf-8").read()) if os.path.exists(p) else ""
        ours = len(words(strip_frontmatter(ours_text)))
        dn = tgt_donor[t]
        ov = "-"
        if t in tgt_text and ours_text:
            dg = ngrams(words("\n".join(tgt_text[t])))
            og = ngrams(words(ours_text))
            ov = f"{(len(dg & og) / len(dg)):.0%}" if dg else "-"
        ratio = ours / dn if dn else 0
        flag = "" if os.path.exists(p) else "  (missing)"
        print(f"{t:62} {dn:7.0f} {ours:7d} {ratio:6.0%} {ov:>7}{flag}")
        g = groups.setdefault(group_of(t), [0, 0])
        g[0] += dn
        g[1] += ours

    print()
    print(f"{'group':40} {'donor':>7} {'ours':>7} {'ratio':>6}")
    fail = 0
    for g, (dn, ours) in sorted(groups.items()):
        ratio = ours / dn if dn else 0
        bad = ratio < a.min
        fail += bad
        print(f"{g:40} {dn:7.0f} {ours:7d} {ratio:6.0%}{'  FAIL' if bad else ''}")
    if errors:
        print(f"\nMAP errors: {errors}")
    if fail or errors:
        print(f"\nFAILED: {fail} group(s) below {a.min:.0%}, {errors} map error(s)")
        return 1
    print("\nOK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
