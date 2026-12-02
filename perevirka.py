#!/usr/bin/env python3
"""Перевірка дисципліни «Бізнес-набору».

Запуск з кореня репозиторію:  python3 perevirka.py
Червоне (помилка) повертає код 1. Жовте (попередження) не блокує.
"""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
RAW = "https://raw.githubusercontent.com/tabakua32/biznes-nabir/main/"
SECTIONS = ["Коли брати", "Що потрібно знати", "Кроки", "Результат", "Перевір сам", "Рядки для картки"]
AUTONOMY = "Чого бракує, добирай сам"
HARD_BANNED = ["saas", "стартап", "кемп"]
FILTER_NAMES = ["конкурентна перевага", "ризик для ядра"]
SKIP_DIRS = {"_skelet", "proba-vkhodu"}

errors, warnings = [], []


def err(where, msg):
    errors.append(f"{where}: {msg}")


def warn(where, msg):
    warnings.append(f"{where}: {msg}")


def norm(s):
    s = s.lower().replace("’", "ʼ").replace("'", "ʼ").replace("`", "")
    s = re.sub(r"[«»\"*]", "", s)
    return re.sub(r"\s+", " ", s).strip()


def skill_dirs():
    return sorted(d for d in (ROOT / "skills").iterdir() if d.is_dir() and d.name not in SKIP_DIRS)


def skill_text(d):
    return "\n".join(p.read_text(encoding="utf-8") for p in sorted(d.rglob("*.md")))


# ---------- словник ----------
def load_slovnyk():
    banned, used = [], set()
    for line in (ROOT / "SLOVNYK.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] in ("Вживаємо", "") or set(cells[0]) <= set("-"):
            continue
        src = re.sub(r"\([^)]*\)", "", cells[1])
        quoted = re.findall(r"«([^»]+)»", src)
        src = re.sub(r"«[^»]+»", "", src)
        for item in re.split(r",", src) + quoted:
            item = norm(item)
            if item and item != "—":
                banned.append(item)
        used.add(norm(cells[0]))
    return [b for b in banned if b not in used and len(b.split()) > 1 or (b not in used and len(b) > 3)]


# ---------- зошит ----------
def load_zoshyt():
    labels, owned, tab = set(), [], None
    for line in (ROOT / "ZOSHYT.md").read_text(encoding="utf-8").splitlines():
        if line.startswith("## "):
            tab = line[3:].strip()
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if tab and len(cells) == 3 and cells[1] in ("вводить людина", "формула", "довідник", "службове"):
            labels.add(norm(cells[0]))
            owner = cells[2].strip("`")
            if cells[1] == "вводить людина" and owner not in ("людина", "—", ""):
                owned.append((tab, cells[0], owner))
    return labels, owned


# ---------- картка ----------
def load_card_fields():
    t = (ROOT / "kartky" / "BUSINESS.md").read_text(encoding="utf-8")
    fields = {norm(m) for m in re.findall(r"\*\*([^*]+?):\*\*", t)}
    fields |= {norm(re.sub(r"\(.*?\)", "", m)) for m in re.findall(r"^## (.+)$", t, re.M)}
    fields |= {norm(m) for m in re.findall(r"\{\{([^:}]+)[:}]", t)}
    return fields


def check_skill(d, card, banned, zlabels):
    p = d / "SKILL.md"
    where = f"skills/{d.name}"
    if not p.exists():
        err(where, "немає SKILL.md")
        return
    t = p.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", t, re.S)
    if not m:
        err(where, "немає frontmatter")
        return
    fm, body = m.group(1), m.group(2)
    name = re.search(r"^name:\s*(.+)$", fm, re.M)
    desc = re.search(r"^description:\s*(.+)$", fm, re.M)
    if not name or name.group(1).strip() != d.name:
        err(where, "name не збігається з текою")
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", d.name) or len(d.name) > 64:
        err(where, "назва теки не за стандартом")
    if not desc:
        err(where, "немає description")
    else:
        dl = len(desc.group(1).strip().strip('"'))
        if dl > 300:
            err(where, f"description {dl} символів, ліміт 300")
        if not re.search(r"[а-яіїєґ]", desc.group(1), re.I):
            err(where, "description не українською")
    lines = body.strip("\n").splitlines()
    if len(lines) > 80:
        err(where, f"тіло {len(lines)} рядків, ліміт 80")
    heads = [h.strip() for h in re.findall(r"^## (.+)$", body, re.M)]
    if heads != SECTIONS:
        err(where, f"розділи {heads} замість {SECTIONS}")
    if AUTONOMY not in lines[-1] if lines else True:
        err(where, "останній рядок не правило автономності")

    # поля картки
    sec = re.search(r"^## Що потрібно знати\n(.*?)^## ", body, re.S | re.M)
    if sec:
        for ln in sec.group(1).splitlines():
            ln = ln.strip()
            if not ln.startswith("- "):
                continue
            field = norm(re.split(r"[:—(]", re.sub(r"^\s*`?рішення`?\s*→\s*", "", ln[2:], flags=re.I))[0])
            if field and field not in card:
                err(where, f"поле «{field}» не знайдено в kartky/BUSINESS.md")

    # слова
    full = skill_text(d)
    for i, ln in enumerate(full.splitlines(), 1):
        low = norm(ln)
        cells = [norm(c) for c in ln.strip().strip("|").split("|")] if ln.strip().startswith("|") else []
        is_zoshyt_header = cells and all(c in zlabels or not c or set(c) <= set("-: ") for c in cells)
        for b in HARD_BANNED:
            if re.search(rf"(?<![а-яіїєґa-z]){b}", low):
                err(where, f"заборонене «{b}»: {ln.strip()[:70]}")
        if is_zoshyt_header or "вкладк" in low or "фільтр" in low:
            continue
        inline = {z for z in zlabels if len(z) > 6 and z in low}
        for b in banned:
            if b in FILTER_NAMES and d.name == "rishennia-i-pitch":
                continue
            if any(b in z for z in inline):
                continue
            if re.search(rf"(?<![а-яіїєґa-zʼ]){re.escape(b)}(?![а-яіїєґa-zʼ])", low):
                (err if " " in b else warn)(where, f"«{b}» поза словником: {ln.strip()[:70]}")


def check_links():
    for p in list(ROOT.rglob("*.md")) + list(ROOT.rglob("*.py")):
        if ".git" in p.parts:
            continue
        for url in re.findall(re.escape(RAW) + r"([^\s)`'\"»>]+)", p.read_text(encoding="utf-8")):
            if not (ROOT / url).exists():
                err(str(p.relative_to(ROOT)), f"посилання веде на неіснуючий файл: {url}")


def check_agents(skills):
    t = (ROOT / "AGENTS.md").read_text(encoding="utf-8")
    for d in skills:
        if f"skills/{d.name}/SKILL.md" not in t:
            err("AGENTS.md", f"немає команди для {d.name}")


def check_zoshyt_owners(owned, skills):
    names = {d.name: norm(skill_text(d)) for d in skills}
    missed = {}
    for tab, label, owner in owned:
        if owner not in names:
            err("ZOSHYT.md", f"власник `{owner}` не існує ({tab} → {label})")
            continue
        if norm(label) not in names[owner]:
            missed.setdefault(owner, []).append(f"{tab} → {label}")
    for owner, items in missed.items():
        for it in items:
            err(f"skills/{owner}", f"поле зошита не згадане: {it}")
    return len(owned), sum(len(v) for v in missed.values())


def main():
    skills = skill_dirs()
    banned = load_slovnyk()
    zlabels, owned = load_zoshyt()
    card = load_card_fields()
    for d in skills:
        check_skill(d, card, banned, zlabels)
    check_links()
    check_agents(skills)
    total, missed = check_zoshyt_owners(owned, skills)
    print(f"Скілів: {len(skills)}. Полів зошита з власником: {total}, не згадано: {missed}.")
    for w in warnings:
        print("ЖОВТЕ ", w)
    for e in errors:
        print("ЧЕРВОНЕ", e)
    print(f"Підсумок: {len(errors)} помилок, {len(warnings)} попереджень.")
    sys.exit(1 if errors else 0)


if __name__ == "__main__":
    main()
