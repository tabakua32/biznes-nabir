#!/usr/bin/env python3
"""Перевірка цілісності «Бізнес-набору».

Запуск з кореня репозиторію:  python3 perevirka.py
Червоне повертає код 1. Жовте не блокує.

Перевіряє: стандарт SKILL.md, поля «Рішення», посилання на файли й розділи,
поля зошита, словник, службові позначки.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/"
SECTIONS = ["Коли брати", "Що потрібно знати", "Кроки", "Результат", "Перевір сам", "Рядки для картки"]
DEC = re.compile(r"Рішення\s*→\s*([^:<`\n]+?)\s*:")
MARK = re.compile(r"\[ПОТРІБНЕ РІШЕННЯ")
SKIP = {"proba-vkhodu", "_skelet"}

errors, warnings = [], []
def err(w, m): errors.append(f"{w}: {m}")
def warn(w, m): warnings.append(f"{w}: {m}")
def norm(s): return re.sub(r"\s+", " ", s.replace("’", "ʼ").replace("'", "ʼ").replace("`", "").strip().lower())
def md_files(): return [p for p in ROOT.rglob("*.md") if "build" not in p.parts and ".git" not in p.parts]


def card_decisions():
    t = (ROOT / "kartky" / "BUSINESS.md").read_text(encoding="utf-8")
    return {norm(m) for m in DEC.findall(t)}


def zoshyt_owned():
    owned, tab = [], None
    for line in (ROOT / "ZOSHYT.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            tab = line[3:].strip(); continue
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if tab and len(c) == 3 and c[1] == "вводить людина" and c[2].strip("`") not in ("людина", "—", ""):
            owned.append((tab, c[0], c[2].strip("`")))
    return owned


def check_skill(d):
    w = f"skills/{d.name}"
    p = d / "SKILL.md"
    if not p.exists():
        err(w, "немає SKILL.md"); return
    t = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    if not m:
        err(w, "немає frontmatter"); return
    fm, body = m.groups()
    name = re.search(r"^name:\s*(\S+)", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or name.group(1) != d.name:
        err(w, "name не збігається з текою")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d.name) or len(d.name) > 64:
        err(w, "назва теки не за стандартом")
    if not desc:
        err(w, "немає description")
    else:
        s = desc.group(1).strip().strip('"')
        if len(s) > 1024: err(w, f"description {len(s)} символів, ліміт 1024")
        if not re.search(r"[а-яіїєґ]", s, re.I): err(w, "description не українською")
    if len(body.splitlines()) > 500:
        err(w, f"SKILL.md {len(body.splitlines())} рядків, ліміт стандарту 500")
    heads = [h.strip() for h in re.findall(r"^## (.+)$", body, re.M)]
    pos = [heads.index(s) if s in heads else -1 for s in SECTIONS]
    if -1 in pos:
        err(w, f"немає розділів: {[s for s, i in zip(SECTIONS, pos) if i < 0]}")
    elif pos != sorted(pos):
        err(w, "розділи не в порядку скелета")


def zlabels():
    out = set()
    for line in (ROOT / "ZOSHYT.md").read_text(encoding="utf-8").splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) == 3 and c[1] in ("вводить людина", "формула", "довідник", "службове"):
            out.add(norm(c[0]))
        if line.startswith("## "):
            out.add(norm(line[3:]))
    return out


def slovnyk():
    banned, used, allowed = set(), set(), set()
    text = (ROOT / "SLOVNYK.md").read_text(encoding="utf-8")
    exc = text.split("## Винятки")[1] if "## Винятки" in text else ""
    allowed = {norm(x) for x in re.findall(r"«([^»]+)»", exc)}
    for line in text.split("## Винятки")[0].splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) < 3 or c[0] in ("Вживаємо", "") or set(c[0]) <= set("-: "):
            continue
        used.add(norm(c[0]))
        src = re.sub(r"\([^)]*\)", "", c[1])
        for it in re.findall(r"«([^»]+)»", src) + re.split(r",", re.sub(r"«[^»]+»", "", src)):
            it = norm(it)
            if it and it != "—" and (len(it) > 3 or " " in it):
                banned.add(it)
    return banned - used, allowed


SERVICE = re.compile(r"\[(БЕЗ ДОНОРА|ПОТРІБНЕ|NO DONOR|NEEDS DECISION)|^\s*>?\s*Джерело:|losses\.md|OPEN-QUESTIONS|github\.com/(?!tabakua32)")


def discipline(files, heads):
    banned, allowed = slovnyk()
    zl = zlabels()
    for p in files:
        rel = str(p.relative_to(ROOT))
        if rel in ("SLOVNYK.md", "DZHERELA.md"):
            continue
        code = False
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if line.strip().startswith("```"):
                code = not code; continue
            if code:
                continue
            if SERVICE.search(line):
                err(rel, f"службовий рядок {n}: {line.strip()[:70]}")
            for m in re.finditer(r"розділ[іуом]*\s+«([^»]+)»", line):
                x = norm(m.group(1))
                if not any(x == h or x in h for h in heads):
                    err(rel, f"рядок {n}: розділу «{m.group(1)}» немає")
            low = norm(line)
            inline = [z for z in zl if len(z) > 5 and z in low]
            if line.lstrip().startswith("|") and inline:
                continue
            for b in banned:
                if not re.search(r"(?<![а-яіїєґa-zʼ])" + re.escape(b) + r"(?![а-яіїєґa-zʼ])", low):
                    continue
                if any(b in z for z in inline) or any(b in a and a in low for a in allowed):
                    continue
                err(rel, f"рядок {n}: «{b}» поза словником")


def main():
    decisions = card_decisions()
    skills = sorted(x for x in (ROOT / "skills").iterdir() if x.is_dir() and x.name not in SKIP)
    for d in skills:
        check_skill(d)

    agents = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for d in skills:
        if f"skills/{d.name}/SKILL.md" not in agents:
            err("AGENTS.md", f"немає команди для {d.name}")

    marked = 0
    for p in md_files():
        rel = str(p.relative_to(ROOT))
        t = p.read_text(encoding="utf-8")
        for url in re.findall(re.escape(RAW) + r"([^\s)`'\"»>\]]+)", t):
            url = url.split("#")[0].rstrip(".,;")
            if not (ROOT / url).exists():
                err(rel, f"посилання на неіснуючий файл: {url}")
        service = rel in ("SLOVNYK.md", "DZHERELA.md")
        if not service:
            for f in DEC.findall(t):
                if "назва поля" in f or "<" in f:
                    continue
                if norm(f) not in decisions:
                    err(rel, f"поле «Рішення → {f.strip()}» не знайдено в kartky/BUSINESS.md")

    files = [p for p in md_files()]
    heads = {norm(re.sub(r"[*`]", "", h)) for p in files for h in re.findall(r"^#{1,6}\s+(.+)$", p.read_text(encoding="utf-8"), re.M)}
    discipline(files, heads)

    texts = {d.name: norm("\n".join(p.read_text(encoding="utf-8") for p in d.rglob("*.md"))) for d in skills}
    owned = zoshyt_owned()
    missed = 0
    for tab, label, owner in owned:
        if owner not in texts:
            err("ZOSHYT.md", f"власник `{owner}` не існує ({tab} → {label})"); continue
        if norm(label) not in texts[owner]:
            missed += 1
            err(f"skills/{owner}", f"поле зошита не згадане: {tab} → {label}")

    print(f"Скілів: {len(skills)}. Полів «Рішення» в картці: {len(decisions)}. "
          f"Полів зошита з власником: {len(owned)}, не згадано: {missed}. ")
    for w_ in warnings: print("ЖОВТЕ ", w_)
    for e in errors: print("ЧЕРВОНЕ", e)
    print(f"Підсумок: {len(errors)} помилок, {len(warnings)} попереджень.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
