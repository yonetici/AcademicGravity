#!/usr/bin/env python3
"""Validation suite for the Antigravity distribution of Academic Research Skills.

Hard checks per skill (fail the build):
  1. Frontmatter schema — Agent Skills standard as adopted by Antigravity:
     valid YAML, name == folder (^[a-z0-9][a-z0-9-]{0,63}$), description
     present, <= 1024 code points, contains negative triggers and Turkish
     triggers, license field, provenance metadata, metadata values are
     strings (related_skills collapsed), no stray top-level keys.
  2. Port notice — exactly once, after the H1, carries commit + version,
     documents /ars-* inactivity and the MODE_REGISTRY pointer.
  3. Reference closure — every path-shaped reference in bundled operational
     files resolves inside the skill folder; no references escape.
  4. Python integrity — every bundled .py byte-compiles.
  5. IPI probe readiness — when the prompt-injection probe ships, its
     evals/heldout fixtures ship too (audit red-team finding 8-F2).
  6. Mode registry — MODE_REGISTRY.md bundled; declares the 35-mode suite.
  7. Upstream parity — byte-identical to upstream EXCEPT files recorded in
     manifest.patches.json (patched variant): those must match the recorded
     patched md5 exactly (drift guard).
  8. Body budget — SKILL.md body word count reported; hard-fails above 5,000
     words (progressive-disclosure guard).
  9. Distribution completeness — dist-root product files present.

Exit code 0 = all green. Run: python tools/validate_package.py [--root DIR]
"""
from __future__ import annotations

import hashlib
import json
import py_compile
import re
import sys
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parents[1]
DIST = Path(sys.argv[sys.argv.index("--root") + 1]) if "--root" in sys.argv else ROOT / "antigravity"
REPO = ROOT / "upstream"
MANIFEST = DIST / "manifest.json"
PATCHES = DIST / "manifest.patches.json"

SKILLS = ("academic-paper", "academic-paper-reviewer", "academic-pipeline", "deep-research", "sr-screener")
NAME_RE = re.compile(r"^[a-z0-9][a-z0-9-]{0,63}$")
MAX_DESC = 1024
BODY_HARD_LIMIT = 5000
TR_MARKERS = ("araştırma", "makale", "tez", "tarama", "değerlendirme", "hakem", "özet", "atıf", "eleme", "brif")
NEGATIVE_MARKER = "Don't use"
SCAN_SUFFIXES = {".md", ".py", ".sh", ".json", ".yaml", ".yml", ".toml", ".txt", ".tex"}

_SKILL_ALT = "|".join(sorted(SKILLS, key=len, reverse=True))
REF_RE = re.compile(
    r"(?<![\w./-])"
    rf"((?:{_SKILL_ALT}|scripts|shared|agents|references|examples|templates|docs|tests|evals|audits|commands|hooks|tools)"
    r"/[A-Za-z0-9][A-Za-z0-9_./-]*)"
)
MODE_REGISTRY_RE = re.compile(r"(?<![\w./-])(MODE_REGISTRY\.md)(?![\w./-])")

BENIGN = (
    "scripts/test_", "scripts/no", "scripts/plot_fig3.py", "scripts/fixtures/...",
    "scripts/client.py", "scripts/check_invariants.py", "shared/agents/x.md",
    ".claude/", "agents/compliance_agent.md", "agents/sub/", "agents/x.md",
    "deep-research/agents/x.md", "docs/superpowers", "references/invariants.md",
    "references/claims", "references/data",
    "scripts/adapters/tests/",
    "docs/standards/",
)
SKIP_PREFIXES = ("tests/", "evals/", "audits/", "commands/", "hooks/", "tools/", "pi/", ".claude", ".github")


class Reporter:
    def __init__(self) -> None:
        self.passed = 0
        self.failed = 0

    def ok(self, msg: str) -> None:
        self.passed += 1
        print(f"  PASS  {msg}")

    def fail(self, msg: str) -> None:
        self.failed += 1
        print(f"  FAIL  {msg}")

    def check(self, cond: bool, msg: str) -> bool:
        (self.ok if cond else self.fail)(msg)
        return cond

    def summary(self) -> int:
        total = self.passed + self.failed
        print(f"\n===== {self.passed}/{total} checks passed, {self.failed} failed =====")
        return 1 if self.failed else 0


def clean_ref(ref: str) -> str:
    ref = ref.strip().strip("`\"'()[]<>").rstrip(".,;:!?)")
    while ref.endswith("/"):
        ref = ref[:-1]
    return ref


def ref_wanted(ref: str) -> bool:
    if not ref or ref.startswith(SKIP_PREFIXES) or ref.startswith(BENIGN):
        return False
    if ref.endswith(".git") or "/.git" in ref or ".." in ref:
        return False
    return True


def refs_in(text: str) -> set[str]:
    found = {clean_ref(m.group(1)) for m in REF_RE.finditer(text)}
    found |= set(MODE_REGISTRY_RE.findall(text))
    return {r for r in found if ref_wanted(r)}


def resolvable(ref: str, skill_dir: Path, referring: Path, skill: str) -> bool:
    candidates = [skill_dir / ref, referring.parent / ref, referring.parent.parent / ref]
    if ref.startswith(f"{skill}/"):
        candidates.append(skill_dir / ref[len(skill) + 1 :])
    for t in SKILLS:
        candidates.append(skill_dir / t / ref)
    try:
        rel = referring.relative_to(skill_dir)
        if len(rel.parts) > 1:
            candidates.append(skill_dir / rel.parts[0] / ref)
            candidates.append(skill_dir / Path(*rel.parts[:-1]) / ref)
    except ValueError:
        pass
    return any(p.exists() for p in candidates)


def is_prose_mention(ref: str, skill_dir: Path, skill: str) -> bool:
    if "." in Path(ref).name:
        return False
    bases = [skill_dir, skill_dir / skill] + [skill_dir / t for t in SKILLS]
    return not any((b / ref).is_dir() for b in bases)


def frontmatter_text(skill_dir: Path) -> tuple[dict, str]:
    text = (skill_dir / "SKILL.md").read_text(encoding="utf-8")
    lines = text.splitlines(keepends=True)
    assert lines and lines[0].strip() == "---", "missing opening fence"
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    fm = yaml.safe_load("".join(lines[1:end]))
    return fm, "".join(lines[end + 1 :])


def main() -> int:
    rep = Reporter()
    print(f"Validating Antigravity distribution at {DIST}\n")

    # ---------- 0. manifests ----------
    print("[0] Build manifests")
    manifest, patch_manifest = {}, {"files": {}}
    if rep.check(MANIFEST.is_file(), "manifest.json present"):
        manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
        env = {}
        for line in (ROOT / "tools" / "version.env").read_text(encoding="utf-8").splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, _, v = line.partition("=")
                env[k.strip()] = v.strip()
        rep.check(manifest.get("upstream_version") == env.get("UPSTREAM_VERSION"), "upstream version == version.env")
        rep.check(manifest.get("port_version") == env.get("PORT_VERSION"), "port version == version.env (single source)")
        rep.check(bool(re.fullmatch(r"[0-9a-f]{40}", manifest.get("upstream_commit", ""))), "upstream commit is a full SHA")
        rep.check(sorted(manifest.get("skills", {}).keys()) == sorted(SKILLS), "manifest lists exactly the 5 skills")
    else:
        rep.fail("manifest.json missing — run tools/build_antigravity.py first")
        return rep.summary()
    if PATCHES.is_file():
        patch_manifest = json.loads(PATCHES.read_text(encoding="utf-8"))
        rep.ok(f"patch manifest present (variant={patch_manifest.get('variant')}, patched files={len(patch_manifest.get('files', {}))})")
    else:
        rep.fail("manifest.patches.json missing")
        return rep.summary()
    variant = manifest.get("variant", "patched")
    port_version = manifest.get("port_version", "")

    # ---------- 0b. distribution completeness ----------
    print("[0b] Distribution completeness")
    for req in ("README.md", "INSTALL.md", "PORT_NOTES.md", "PORT_PATCHES.md", "install.sh",
                "LICENSE", "NOTICE.md", "QUICKSTART.md", "EXAMPLES-PROMPTS.md", "CHANGELOG-port.md"):
        rep.check((DIST / req).is_file(), f"dist root has {req}")
    rep.check((DIST / "hooks" / "antigravity-hooks.json").is_file(), "Antigravity hooks add-on bundled")

    for skill in SKILLS:
        sdir = DIST / skill
        print(f"\n[{skill}]")
        if not rep.check((sdir / "SKILL.md").is_file(), "SKILL.md present"):
            continue

        # ---------- 1. frontmatter ----------
        try:
            fm, body = frontmatter_text(sdir)
        except Exception as exc:  # noqa: BLE001
            rep.fail(f"frontmatter parseable: {exc}")
            continue
        rep.ok("frontmatter parses as YAML")
        rep.check(fm.get("name") == skill and bool(NAME_RE.fullmatch(str(fm.get("name")))), f"name is '{skill}' (standard-safe)")
        desc = fm.get("description")
        rep.check(isinstance(desc, str) and desc.strip() != "", "description present and non-empty")
        if isinstance(desc, str):
            rep.check(len(desc) <= MAX_DESC, f"description <= {MAX_DESC} code points (len={len(desc)})")
            tr_hits = [m for m in TR_MARKERS if m in desc.lower()]
            rep.check(len(tr_hits) >= 3, f"Turkish triggers present ({tr_hits[:4]})")
            rep.check(NEGATIVE_MARKER in desc, "negative trigger present (routing disambiguation)")
        rep.check(fm.get("license") == "CC-BY-NC-4.0", "license field = CC-BY-NC-4.0")
        meta = fm.get("metadata")
        rep.check(isinstance(meta, dict), "custom keys live under metadata:")
        if isinstance(meta, dict):
            rep.check(meta.get("port") == "antigravity" and meta.get("port_version") == port_version, "provenance metadata present")
            rep.check(bool(re.fullmatch(r"[0-9a-f]{40}", str(meta.get("port_source_commit", "")))), "provenance commit recorded")
            rep.check(all(isinstance(v, str) for v in meta.values()), "metadata values are all strings (agentskills standard)")
        stray = set(fm.keys()) - {"name", "description", "license", "metadata", "allowed-tools"}
        rep.check(not stray, f"no stray top-level frontmatter keys {sorted(stray) or ''}")

        # ---------- 2. notice ----------
        notice_count = body.count(f"Antigravity build (port v{port_version}")
        rep.check(notice_count == 1, "port notice appears exactly once")
        bl = body.splitlines()
        h1 = next((i for i, line in enumerate(bl) if line.startswith("# ")), None)
        first_notice = next((i for i, line in enumerate(bl) if "Antigravity build" in line), None)
        rep.check(h1 is not None and first_notice is not None and first_notice - h1 in (1, 2), "notice sits directly after the H1")
        rep.check(manifest["upstream_commit"][:12] in body, "notice carries the upstream commit")
        rep.check("MODE_REGISTRY.md" in body, "notice points to MODE_REGISTRY.md")
        rep.check("/ars-*" in body, "notice documents inactive /ars-* surfaces")
        rep.check("../shared/" not in body, "no broken ../shared/ paths (patched)")

        # ---------- 3+4. reference closure / boundary ----------
        broken: list[str] = []
        escaped: list[str] = []
        scanned = 0
        skipped_docs = 0
        for f in sorted(sdir.rglob("*")):
            if not (f.is_file() and f.suffix in SCAN_SUFFIXES):
                continue
            rel = f.relative_to(sdir)
            if rel.parts[0] in ("docs", "evals"):
                skipped_docs += 1
                continue
            scanned += 1
            text = f.read_text(encoding="utf-8", errors="replace")
            for ref in sorted(refs_in(text)):
                if ref.startswith("../") or "/../" in ref:
                    escaped.append(f"{rel}: {ref}")
                    continue
                if is_prose_mention(ref, sdir, skill):
                    continue
                if not resolvable(ref, sdir, f, skill):
                    broken.append(f"{rel}: {ref}")
        rep.ok(f"scanned {scanned} operational files for path references ({skipped_docs} docs/evals leaves skipped)")
        rep.check(not escaped, f"no out-of-skill references ({len(escaped)})")
        rep.check(not broken, f"all references resolve inside the skill folder ({len(broken)} broken)")
        for b in broken[:15]:
            print(f"        ! {b}")

        # ---------- 5. python integrity ----------
        py_fail: list[str] = []
        n_py = 0
        for f in sorted(sdir.rglob("*.py")):
            n_py += 1
            try:
                py_compile.compile(str(f), doraise=True, cfile=str(f.with_suffix(".pyc").absolute()) + ".tmp")
            except py_compile.PyCompileError as exc:
                py_fail.append(f"{f.relative_to(sdir)}: {exc.msg}")
            finally:
                Path(str(f.with_suffix(".pyc").absolute()) + ".tmp").unlink(missing_ok=True)
        rep.check(not py_fail, f"all {n_py} bundled Python files byte-compile")
        for m in py_fail[:10]:
            print(f"        ! {m}")

        # ---------- 5b. IPI probe readiness ----------
        probe = sdir / "scripts" / "run_indirect_prompt_injection_probe.py"
        if probe.is_file():
            rep.check((sdir / "evals" / "heldout" / "indirect_prompt_injection_behavior" / "heldout_set.json").is_file(),
                      "IPI probe fixtures bundled (probe runnable)")

        # ---------- 6. mode registry ----------
        mr = sdir / "MODE_REGISTRY.md"
        rep.check(mr.is_file(), "MODE_REGISTRY.md bundled")
        if mr.is_file():
            mtext = mr.read_text(encoding="utf-8")
            rep.check("35 modes" in mtext and "across 5 skills" in mtext, "mode registry declares the 35-mode suite")

        # ---------- 7. upstream parity (patch-aware) ----------
        mism: list[str] = []
        bundled = [f for f in sorted(sdir.rglob("*")) if f.is_file()]
        n_patched = 0
        for f in bundled:
            rel = f.relative_to(sdir)
            if rel == Path("SKILL.md"):
                continue
            dist_rel = str((sdir / rel).relative_to(DIST))
            src = REPO / rel
            if not src.is_file():
                src = REPO / skill / rel
            rec = patch_manifest.get("files", {}).get(dist_rel)
            if rec is not None:
                n_patched += 1
                if hashlib.md5(f.read_bytes()).hexdigest() != rec["patched_md5"]:
                    mism.append(f"{rel}: drifted from recorded patch state")
                continue
            if not src.is_file():
                mism.append(f"{rel}: no upstream source (unexpected extra file)")
                continue
            if f.read_bytes() != src.read_bytes():
                mism.append(f"{rel}: differs from upstream (not in patch manifest)")
        rep.check(not mism, f"parity vs upstream holds ({n_patched} patched files verified by manifest)")
        for m in mism[:10]:
            print(f"        ! {m}")

        # ---------- 8. body budget ----------
        rep.check(len(body.encode()) <= 24000, f"body {len(body.encode())} bytes <= 24000")
        rep.check(len(body.splitlines()) < 500, "body < 500 lines")
        rep.check("- " not in desc.replace(" - ", " "), "no split hyphenated triggers")
        body_words = len(body.split())
        if body_words > BODY_HARD_LIMIT:
            rep.fail(f"SKILL.md body {body_words} words > {BODY_HARD_LIMIT} hard limit (progressive disclosure)")
        else:
            rep.ok(f"SKILL.md body {body_words} words (limit {BODY_HARD_LIMIT})")

    return rep.summary()


if __name__ == "__main__":
    sys.exit(main())
