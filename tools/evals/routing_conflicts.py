#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""routing_conflicts.py — Academic Research Skills (Antigravity Edition) trigger conflict analysis.

What it does?
  1. Extracts the 'Triggers on:' / 'Triggers:' lists from the descriptions in the
     antigravity/<skill>/SKILL.md frontmatter.
  2. Produces a trigger-phrase conflict matrix:
       - identical triggers (>1 skill)
       - substring containment (skill A's trigger is a substring of skill B's trigger)
     and scores the 10 riskiest conflicts.
  3. Parses the mode-based triggers in MODE_REGISTRY.md and finds cross-skill
     mode-trigger conflicts.
  4. Validates tools/evals/trigger-set.json (counts, id uniqueness,
     expected_skill/expected_mode agreement with the registry).
  5. Static simulation: for each prompt, which skill's description triggers produce
     a substring match (DOES NOT REPLACE live behavior; see RUNBOOK.md).

Usage:
  python3 routing_conflicts.py                 # full report (stdout)
  python3 routing_conflicts.py --json out.json # machine-readable summary + full report text
  python3 routing_conflicts.py --validate-only # trigger-set.json validation only

Uses the standard library and PyYAML. A read-only analysis tool:
it writes to no file (except the --json output).
"""
from __future__ import annotations

import argparse
import csv
import yaml
import json
import re
import sys
import unicodedata
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]          # .../AcademicGravity
ANTIGRAVITY = ROOT / "antigravity"
EVALS_DIR = Path(__file__).resolve().parent
TRIGGER_SET = EVALS_DIR / "trigger-set.json"

SKILLS = ["academic-paper", "academic-paper-reviewer", "academic-pipeline",
          "deep-research", "sr-screener"]

# Turkish-specific letters (for trigger language detection)
TR_CHARS = set("ığşçöİĞŞÇÖıüÜ")
ARABIC = re.compile(r"[\u0600-\u06FF]")
HANGUL = re.compile(r"[\uAC00-\uD7AF\u1100-\u11FF]")
HIRAGANA_KATAKANA = re.compile(r"[\u3040-\u30FF]")
CJK = re.compile(r"[\u4E00-\u9FFF]")

COMMON_WORDS = {"research", "review", "paper", "screen", "screening", "pipeline",
                "literature", "abstract", "citations", "prisma", "meta-analysis"}


# ---------------------------------------------------------------- frontmatter
def load_description(skill: str) -> tuple[str, str]:
    """Returns (description, raw_frontmatter)."""
    path = ANTIGRAVITY / skill / "SKILL.md"
    text = path.read_text(encoding="utf-8")
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    if not m:
        raise SystemExit(f"ERROR: no frontmatter: {path}")
    fm = m.group(1)
    description = yaml.safe_load(fm).get("description")
    if not isinstance(description, str) or not description.strip():
        raise SystemExit(f"ERROR: description line could not be resolved: {path}")
    return description, fm


def extract_triggers(description: str) -> list[str]:
    """Extracts the 'Triggers on:' / 'Triggers:' list at the end of the description."""
    m = None
    for m in re.finditer(r"Triggers(?: on)?:\s*(.+)$", description):
        pass  # take the last match
    if not m:
        return []
    tail = m.group(1).partition(". Don't use")[0].rstrip(".")
    triggers = [t.strip() for t in tail.split(",") if t.strip()]
    return triggers


def lang_of(text: str) -> str:
    if ARABIC.search(text):
        return "fa"
    if HANGUL.search(text):
        return "ko"
    if HIRAGANA_KATAKANA.search(text):
        return "ja"
    if CJK.search(text):
        return "zh-TW"  # traditional/simplified split is narrowed below
    if any(ch in TR_CHARS for ch in text):
        return "tr"
    if re.search(r"[áéíóúñ¿¡]", text):
        return "es"
    return "en"


def zh_variant(text: str) -> str:
    # Traditional-specific characters: 寫 學 術 導 審 見 修 訂 評 估 檢 獻 顧 後 設 歷 ...
    trad = set("寫學術導審見修訂評估檢獻顧後設歷擬題")
    simp = set("写学术导审见修订评估检献顾后设历拟题")
    has_trad = any(ch in trad for ch in text)
    has_simp = any(ch in simp for ch in text)
    if has_trad and not has_simp:
        return "zh-TW"
    if has_simp and not has_trad:
        return "zh-CN"
    return "zh-?"


# ---------------------------------------------------------------- registry
def parse_mode_registry() -> dict:
    """Parses MODE_REGISTRY.md tables: skill -> [(mode, [triggers])]."""
    path = ANTIGRAVITY / "deep-research" / "MODE_REGISTRY.md"
    text = path.read_text(encoding="utf-8")
    registry: dict[str, list[dict]] = {}
    current = None
    for line in text.splitlines():
        hs = re.match(r"^##\s+([a-z-]+)(?:\s*\(.*)?$", line)
        if hs:
            name = hs.group(1).strip()
            current = name if name in SKILLS else None
            if current:
                registry.setdefault(current, [])
            continue
        if current and (line.startswith("| `") or line.startswith("| (")):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) >= 5:
                mode = cells[0].strip("`")
                if mode.startswith("(") and mode.endswith(")"):
                    mode = mode[1:-1]          # "(pipeline)" -> "pipeline"
                raw = cells[4].strip()
                if raw.startswith('"'):
                    raw = raw[1:]
                if raw.endswith('"'):
                    raw = raw[:-1]
                trig = [t.strip() for t in raw.split('", "') if t.strip()]
                registry[current].append({"mode": mode, "triggers": trig})
    return registry


def mode_names(registry: dict) -> dict[str, set[str]]:
    out: dict[str, set[str]] = {}
    for skill, rows in registry.items():
        names = {r["mode"] for r in rows}
        if skill == "academic-pipeline":
            if "resume_from_passport=<hash>" in names:
                names.remove("resume_from_passport=<hash>")
                names.add("resume_from_passport")
        out[skill] = names
    return out


# ---------------------------------------------------------------- conflicts
def containment_conflicts(trig: dict[str, list[str]]):
    """(a_skill, a, b_skill, b) — a ⊂ b, different skills, case-insensitive."""
    pairs = []
    items = [(s, t.lower(), t) for s, lst in trig.items() for t in lst]
    for sa, la, ta in items:
        for sb, lb, tb in items:
            if sa == sb or la == lb:
                continue
            if la in lb and la != lb:
                pairs.append((sa, ta, sb, tb))
    return pairs


def risk_score(short: str, long: str, exact: bool) -> tuple[int, str]:
    """Deterministic risk score with an explanation."""
    if exact:
        return 6, "identical trigger in two skills"
    s = short.lower()
    score = 0
    reasons = []
    if len(s) <= 12:
        score += 2
        reasons.append(f"short/generic ({len(s)} characters)")
    else:
        score += 1
    if s in COMMON_WORDS or s.rstrip("s") in COMMON_WORDS:
        score += 2
        reasons.append("common academic term")
    if " " not in s:
        score += 1
        reasons.append("single word")
    return score, ", ".join(reasons) if reasons else "substring containment"


def top_conflicts(trig: dict[str, list[str]], n: int = 10):
    exact = []
    seen = set()
    all_items = [(s, t) for s, lst in trig.items() for t in lst]
    for i, (sa, ta) in enumerate(all_items):
        for sb, tb in all_items[i + 1:]:
            if sa != sb and ta.lower() == tb.lower() and (sa, ta, sb) not in seen:
                seen.add((sa, ta, sb))
                seen.add((sb, tb, sa))
                exact.append((sa, ta, sb, tb))
    contains = containment_conflicts(trig)
    ranked = []
    for sa, ta, sb, tb in exact:
        ranked.append({"kind": "exact", "a_skill": sa, "a": ta, "b_skill": sb, "b": tb,
                       "score": 6, "why": "identical trigger in two skills"})
    for sa, ta, sb, tb in contains:
        sc, why = risk_score(ta, tb, exact=False)
        ranked.append({"kind": "substring", "a_skill": sa, "a": ta, "b_skill": sb, "b": tb,
                       "score": sc, "why": why})
    ranked.sort(key=lambda r: (-r["score"], r["a"], r["b"]))
    return ranked[:n], exact, contains


def registry_cross_conflicts(registry: dict):
    """The exact/substring intersections between different skills' mode triggers
    in MODE_REGISTRY (with the mode label)."""
    out = []
    rows = [(sk, r["mode"], t) for sk, rs in registry.items() for r in rs for t in r["triggers"]]
    for i, (sa, ma, ta) in enumerate(rows):
        for sb, mb, tb in rows[i + 1:]:
            if sa == sb:
                continue
            a, b = ta.lower(), tb.lower()
            if a == b:
                out.append({"kind": "exact", "a_skill": sa, "a_mode": ma, "a": ta,
                            "b_skill": sb, "b_mode": mb, "b": tb})
            elif a in b and len(a) >= 4:
                out.append({"kind": "substring", "a_skill": sa, "a_mode": ma, "a": ta,
                            "b_skill": sb, "b_mode": mb, "b": tb})
            elif b in a and len(b) >= 4:
                out.append({"kind": "substring", "a_skill": sb, "a_mode": mb, "a": tb,
                            "b_skill": sa, "b_mode": ma, "b": ta})
    out.sort(key=lambda r: (r["kind"] != "exact", r["a"], r["b"]))
    return out


# ---------------------------------------------------------------- trigger set
def validate_trigger_set(registry: dict) -> tuple[list[str], dict]:
    errs, info = [], {}
    if not TRIGGER_SET.exists():
        return [f"ERROR: {TRIGGER_SET} missing"], info
    data = json.loads(TRIGGER_SET.read_text(encoding="utf-8"))
    recs = data["records"]
    info["total"] = len(recs)
    ids = [r["id"] for r in recs]
    if len(ids) != len(set(ids)):
        errs.append("duplicate id")
    info["by_lang"] = {}
    info["by_skill"] = {}
    info["distractors"] = 0
    mn = mode_names(registry)
    for r in recs:
        lang = r["lang"]
        info["by_lang"][lang] = info["by_lang"].get(lang, 0) + 1
        es, em = r["expected_skill"], r["expected_mode"]
        if es is None:
            info["distractors"] += 1
            if em is not None:
                errs.append(f"{r['id']}: expected_mode must be null in a distractor")
            continue
        info["by_skill"][es] = info["by_skill"].get(es, 0) + 1
        if es not in SKILLS:
            errs.append(f"{r['id']}: unknown expected_skill {es!r}")
        elif em not in mn.get(es, set()):
            errs.append(f"{r['id']}: expected_mode {em!r} not in MODE_REGISTRY.{es}")
    required = {(skill, mode) for skill, modes in mn.items() for mode in modes}
    actual = {(r["expected_skill"], r["expected_mode"]) for r in recs}
    info["covered_modes"] = len(required & actual)
    if len(required) != 35:
        errs.append(f"MODE_REGISTRY: expected 35 modes, found {len(required)}")
    for skill, mode in sorted(required - actual):
        errs.append(f"missing mode test: {skill}/{mode}")
    if len({r["text"].strip() for r in recs}) != len(recs) or any(not r["text"].strip() for r in recs):
        errs.append("empty or duplicate prompt")
    if data["schema"]["extension_ids"] != ids[48:]:
        errs.append("extra mode test ids do not match the last 10 records")
    with (EVALS_DIR / "results.template.csv").open(encoding="utf-8", newline="") as stream:
        header, *rows = csv.reader(stream)
    expected = [[r["id"], r["lang"], r["expected_skill"] or "", r["expected_mode"] or ""] for r in recs]
    if [row[:4] for row in rows[:-3]] != expected or any(len(row) != len(header) for row in rows):
        errs.append("results.template.csv rows do not match the test set or the column count")
    for skill in SKILLS:
        desc, _ = load_description(skill)
        if not extract_triggers(desc):
            errs.append(f"{skill}: empty trigger list")
    exp = {"en": 25, "tr": 25, "zh-TW": 2, "ko": 2, "es": 2, "fa": 2}
    for k, v in exp.items():
        got = info["by_lang"].get(k, 0)
        if got != v:
            errs.append(f"language count {k}: expected {v}, found {got}")
    if info["distractors"] != 8:
        errs.append(f"distractor count: expected 8, found {info['distractors']}")
    if len(recs) != 58:
        errs.append(f"total records: expected 58, found {len(recs)}")
    return errs, info


def simulate(trig: dict[str, list[str]], recs: list[dict]):
    """Case-insensitive substring match of the description triggers for each prompt."""
    out = []
    for r in recs:
        hits = []
        low = r["text"].lower()
        for s, lst in trig.items():
            for t in lst:
                if t.lower() in low:
                    hits.append((s, t))
        out.append({"id": r["id"], "lang": r["lang"],
                    "expected_skill": r["expected_skill"],
                    "hits": hits})
    return out


def simulate_registry(registry: dict, recs: list[dict]):
    """MODE_REGISTRY trigger fallback for prompts that do not match a description."""
    reg_trig = {sk: [(r["mode"], t) for r in rows for t in r["triggers"]]
                for sk, rows in registry.items()}
    out = []
    for r in recs:
        low = r["text"].lower()
        hits = [(sk, m, t) for sk, lst in reg_trig.items() for m, t in lst
                if t.lower() in low]
        out.append({"id": r["id"], "expected_skill": r["expected_skill"], "hits": hits})
    return out


# ---------------------------------------------------------------- report
def build_report() -> dict:
    trig: dict[str, list[str]] = {}
    descs: dict[str, str] = {}
    for s in SKILLS:
        d, _ = load_description(s)
        descs[s] = d
        trig[s] = extract_triggers(d)

    registry = parse_mode_registry()
    top, exact, contains = top_conflicts(trig)
    reg_conf = registry_cross_conflicts(registry)
    # Combined pool: description + registry conflicts; the riskiest 10
    combined = list(top)
    seen_pairs = {(c["a"].lower(), c["b"].lower()) for c in combined}
    for c in reg_conf:
        key = (c["a"].lower(), c["b"].lower())
        if key in seen_pairs:
            continue
        sc, why = risk_score(c["a"], c["b"], c["kind"] == "exact")
        combined.append({"kind": f"registry/{c['kind']}", "a_skill": c["a_skill"],
                         "a": c["a"], "b_skill": c["b_skill"], "b": c["b"],
                         "score": sc, "why": why})
    combined.sort(key=lambda r: (-r["score"], r["a"], r["b"]))
    combined = combined[:10]

    trig_lang = {s: sorted({(lang_of(t), zh_variant(t) if lang_of(t) == "zh-TW" else "")
                            for t in lst}) for s, lst in trig.items()}
    tr_triggers = {s: [t for t in lst if lang_of(t) == "tr"] for s, lst in trig.items()}

    lines: list[str] = []
    add = lines.append
    add("ARS Antigravity — Trigger Conflict Analysis (static)")
    add("=" * 70)
    add("")
    add("[1] Description trigger inventory")
    for s in SKILLS:
        add(f"  {s:26s} {len(trig[s]):2d} triggers; languages: "
            f"{sorted({l for l, _ in trig_lang[s]})}")
    add("")
    add("[2] Identical triggers (in two skills)")
    if exact:
        for sa, ta, sb, tb in exact:
            add(f"  '{ta}'  ({sa})  ==  '{tb}'  ({sb})")
    else:
        add("  (none)")
    add("")
    add(f"[3] Substring containment conflicts: {len(contains)} pairs")
    for sa, ta, sb, tb in contains:
        add(f"  '{ta}' ({sa})  ⊂  '{tb}' ({sb})")
    add("")
    add(f"[4] RISKIEST CONFLICTS (at most 10 from the combined description + registry pool)")
    for i, c in enumerate(combined, 1):
        add(f"  {i:2d}. [{c['kind']}] '{c['a']}' ({c['a_skill']}) vs '{c['b']}' "
            f"({c['b_skill']}) — score {c['score']}: {c['why']}")
    add("")
    add("[5] MODE_REGISTRY mode-trigger conflicts (cross-skill)")
    for c in reg_conf:
        add(f"  [{c['kind']}] '{c['a']}' ({c['a_skill']}.{c['a_mode']})  vs  "
            f"'{c['b']}' ({c['b_skill']}.{c['b_mode']})")
    if not reg_conf:
        add("  (none)")
    add("")
    add("[6] Language coverage gaps")
    for s in SKILLS:
        add(f"  {s:26s} TR trigger count: {len(tr_triggers[s])}")
    add("")
    add("[7] trigger-set.json validation")
    errs, info = validate_trigger_set(registry)
    add(f"  total={info.get('total')}  language distribution={info.get('by_lang')}  "
        f"skill distribution={info.get('by_skill')}  distractors={info.get('distractors')}")
    if errs:
        for e in errs:
            add(f"  ERROR: {e}")
    else:
        add("  RESULT: PASS")
    add("")
    add("[8] Static trigger simulation (58 prompts)")
    data = json.loads(TRIGGER_SET.read_text(encoding="utf-8")) if TRIGGER_SET.exists() else {"records": []}
    sim = simulate(trig, data.get("records", []))
    hit1 = miss = multi = 0
    for r in sim:
        skill_hits = sorted({s for s, _ in r["hits"]})
        tags = ", ".join(f"{s}'{t}'" for s, t in r["hits"]) or "—"
        add(f"  {r['id']:11s} expected={str(r['expected_skill']):24s} "
            f"match: {tags}")
        if len(skill_hits) == 0:
            miss += 1
        elif len(skill_hits) == 1:
            hit1 += 1
        else:
            multi += 1
    add("")
    add(f"  summary: single-skill match={hit1}, multi-skill (ambiguous)={multi}, "
        f"no match={miss} (of {len(sim)})")
    wrong = [r for r in sim if r["expected_skill"] and
             {s for s, _ in r["hits"]} and r["expected_skill"] not in {s for s, _ in r["hits"]}]
    ds_fire = [r for r in sim if r["expected_skill"] is None and r["hits"]]
    add(f"  warning: {len(wrong)} prompts whose expected skill gets no trigger hit: "
        f"{[r['id'] for r in wrong]}")
    add(f"  warning: {len(ds_fire)} distractor prompts with a firing trigger: "
        f"{[(r['id'], r['hits']) for r in ds_fire]}")
    add("")
    add("[9] MODE_REGISTRY fallback for positive prompts unmatched in the description")
    no_desc = [r for r in sim if not r["hits"] and r["expected_skill"]]
    no_desc_ids = {r["id"] for r in no_desc}
    no_desc_orig = [x for x in data.get("records", []) if x["id"] in no_desc_ids]
    reg_result = simulate_registry(registry, no_desc_orig)
    expected_modes = {r["id"]: r["expected_mode"] for r in no_desc_orig}
    reg_pass = [r for r in reg_result if any(
        sk == r["expected_skill"] and m.split("=")[0] == expected_modes[r["id"]]
        for sk, m, _ in r["hits"])]
    mismatched = [r["id"] for r in reg_result if r["hits"] and r not in reg_pass]
    add(f"  matches to a different skill/mode only: {mismatched}")
    reg_fail = [r["id"] for r in reg_result if not r["hits"]]
    for r in reg_pass:
        add(f"  {r['id']:11s} registry matched: {r['hits']}")
    add(f"  summary: {len(reg_pass)} matched the registry target; {len(reg_fail)} prompts "
        f"triggerless at both levels: {reg_fail}")

    json_out = {
        "triggers": trig,
        "trigger_languages": {s: [{"lang": l, "zh_variant": z} for l, z in v]
                              for s, v in trig_lang.items()},
        "exact_duplicates": [list(e) for e in exact],
        "substring_pairs": [list(c) for c in contains],
        "top_conflicts": combined,
        "registry_conflicts": reg_conf,
        "trigger_set_validation": {"errors": errs, "info": info},
        "simulation_summary": {"single": hit1, "ambiguous": multi, "no_hit": miss,
                               "wrong_skill_only": [r["id"] for r in wrong],
                               "distractor_fired": [r["id"] for r in ds_fire],
                               "registry_mismatch": mismatched, "registry_rescue": [r["id"] for r in reg_pass],
                               "no_trigger_anywhere": reg_fail},
        "report_text": "\n".join(lines),
    }
    return json_out


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--json", metavar="PATH", help="write the machine-readable summary to this file")
    ap.add_argument("--validate-only", action="store_true",
                    help="validate trigger-set.json only")
    args = ap.parse_args()

    registry = parse_mode_registry()
    if args.validate_only:
        errs, info = validate_trigger_set(registry)
        print(json.dumps({"errors": errs, "info": info}, ensure_ascii=False, indent=2))
        return 1 if errs else 0

    out = build_report()
    print(out["report_text"])
    if args.json:
        Path(args.json).write_text(
            json.dumps(out, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"\n[machine-readable summary written: {args.json}]")
    return 1 if out["trigger_set_validation"]["errors"] else 0


if __name__ == "__main__":
    sys.exit(main())
