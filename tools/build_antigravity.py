#!/usr/bin/env python3
"""Build the Google Antigravity distribution of Academic Research Skills (ARS).

Reads the upstream Claude Code plugin repository and emits one self-contained
Antigravity skill folder (Agent Skills standard: SKILL.md + bundled assets)
per upstream skill.

Packaging model
---------------
Antigravity loads skills per folder and resolves resource paths inside
SKILL.md relative to the skill folder. The upstream repo is plugin-shaped:
skills live at the repo root and reference repo-root resources (scripts/,
shared/) plus sibling skills. For each skill this builder therefore bundles:

  * the skill's own folder, verbatim (SKILL.md, agents/, references/, ...);
  * the transitive closure of every repo resource its instructions mention
    (agents/*.md -> shared/... -> scripts/...), copied under the SAME
    repo-relative subpath inside the skill folder, so historical path
    references keep resolving (now from the skill folder root);
  * cross-skill references (e.g. `academic-pipeline/references/x.md` inside
    deep-research) under the same prefixed subpath;
  * MODE_REGISTRY.md (the mode source of truth) into every skill.

Resolution rule for a reference R found in skill S's material:
  1. upstream/S/R       (skill-relative; e.g. sr-screener/scripts/...)
  2. upstream/R         (repo-root relative; e.g. scripts/, shared/, agents/)
  3. otherwise MISS (reported; build fails if unresolved at fixpoint)

docs/** files are bundled as leaves: design documents reference each other
endlessly and are background reading, not operational instructions.

SKILL.md is otherwise kept byte-identical except:
  * `depends_on` (academic-pipeline) moves under `metadata:` (standard-safe);
  * `license: CC-BY-NC-4.0` added to frontmatter (Agent Skills license field);
  * `metadata.port` provenance block added;
  * a short "Antigravity build" notice inserted after the H1.
"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
import sys
from pathlib import Path

REPO = Path(__file__).resolve().parents[1] / "upstream"
DIST = Path(__file__).resolve().parents[1] / "antigravity"

# --- single-source versioning (tools/version.env; audit finding port-2) ---
def _load_versions() -> dict:
    env = {}
    p = Path(__file__).resolve().parents[1] / "tools" / "version.env"
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    return env

VERSIONS = _load_versions()
PORT_VERSION = VERSIONS["PORT_VERSION"]
UPSTREAM_VERSION = VERSIONS["UPSTREAM_VERSION"]
VARIANT = VERSIONS["VARIANT_DEFAULT"]  # faithful = strict upstream byte-parity (kept via git history)


SKILLS = (
    "academic-paper",
    "academic-paper-reviewer",
    "academic-pipeline",
    "deep-research",
    "sr-screener",
)

# Path-shaped references to upstream resources (longest skill names first so
# `academic-paper-reviewer/...` wins over `academic-paper/...` alternation).
_SKILL_ALT = "|".join(sorted(SKILLS, key=len, reverse=True))
REF_RE = re.compile(
    r"(?<![\w./-])"
    rf"((?:{_SKILL_ALT}|scripts|shared|agents|references|examples|templates|docs|tests|evals|audits|commands|hooks|tools)"
    r"/[A-Za-z0-9][A-Za-z0-9_./-]*)"
)
MODE_REGISTRY_RE = re.compile(r"(?<![\w./-])(MODE_REGISTRY\.md)(?![\w./-])")

# References that must NOT be followed (metadata-only, Claude-Code-specific).
SKIP_PREFIXES = ("tests/", "evals/", "audits/", "commands/", "hooks/", "tools/", "pi/", ".claude", ".github")

LEAF_UNDER = ("docs/", "evals/")  # bundled but not expanded

# References that always pull the upstream IPI evaluation fixtures so the
# bundled indirect-prompt-injection probe is runnable in the package
# (audit red-team finding 8-F2: previously the probe shipped "blind").
IPI_ASSETS = "evals/heldout/indirect_prompt_injection_behavior"

# --- surgical prompt fixes (patched variant; audit 5-methodology-reviewer) ---
# Literature-backed corrections applied to every bundled copy; each touch is
# recorded in manifest.patches.json and verified by the validator.
CONTENT_PATCHES = [
    {
        "id": "M1-robins-i-overall",
        "justification": "ROBINS-I overall judgment must follow the official Table 3 threshold rules "
        "across all domains (Sterne 2016, BMJ i4919), not a mechanical 'most severe domain' rule.",
        "old": (
            "The overall judgment equals the most severe domain judgment. A single \"Critical Risk\" "
            "domain makes the overall assessment \"Critical Risk.\""
        ),
        "new": (
            "The overall judgment follows the ROBINS-I Table 3 threshold rules across ALL domains, then "
            "judgment: **Low** = all domains Low; **Moderate** = all domains Low or Moderate; **Serious** = "
            "at least one Serious and no Critical; **Critical** = at least one Critical. A \"No "
            "Information\" domain does not automatically set the overall rating — weigh it explicitly and "
            "record the reasoning for that domain."
        ),
    },
    {
        "id": "M2-few-studies-model",
        "justification": "Few-study meta-analyses should use random-effects (REML/PM) with Hartung-Knapp "
        "intervals; M8 refines model selection by estimand and assumptions (IntHout 2014; "
        "Cochrane Handbook 10.10.4).",
        "old": "- Use fixed-effect model (random-effects estimates tau² poorly with few studies)",
        "new": (
            "- Prefer random-effects (REML or Paule-Mandel) with a Hartung-Knapp (or Kenward-Roger) "
            "confidence interval; use fixed-effect ONLY with a documented justification that between-study "
            "variance is truly zero (IntHout 2014; Cochrane Handbook 10.10.4)"
        ),
    },
    {
        "id": "M3-zero-cell-correction",
        "justification": "Unconditional 0.5 continuity correction biases sparse-data ORs toward the null "
        "(BMJ EBM 2018;21:72; Tsujimoto 2024); prefer correction-free methods.",
        "old": "- Add continuity correction (0.5) for studies with zero events in one arm",
        "new": (
            "- Prefer zero-cell methods without correction (uncorrected Mantel-Haenszel, Peto for rare "
            "events, or GLMM); if a correction is unavoidable use a treatment-arm correction (Sweeting "
            "2004), never an unconditional fixed 0.5, and report a sensitivity analysis — fixed 0.5 ORs "
            "bias effects toward the null (BMJ EBM 2018;21:72; Tsujimoto 2024)"
        ),
    },
    {
        "id": "M5-grade-rate-up-scope",
        "justification": "GRADE rate-up reasons apply to observational evidence only; RCT evidence starts "
        "at HIGH and can only be rated down (GRADE; suite's own systematic_review_toolkit.md).",
        "old": (
            "For each outcome, start at HIGH (if RCTs) or LOW (if observational) and rate down or up:"
        ),
        "new": (
            "For each outcome, start at HIGH (if RCTs) or LOW (if observational) and rate down or up. "
            "Rate-up reasons (large effect, dose-response, plausible confounding) apply to OBSERVATIONAL "
            "evidence only — RCT evidence starts at HIGH and can only be rated down:"
        ),
    },
]

# --- description rewrites (patched variant; audit P-6 + evals 7-F2 + UX) ---
# Goals: shorter (less preload), decisive triggers, negative triggers, Turkish
# triggers (README promises TR examples), keep key multilingual triggers.
DESCRIPTION_REWRITES = {
    "deep-research": (
        "Universal deep-research agent team. 13-agent pipeline, 8 modes: full research, quick brief, "
        "paper review, lit-review (standalone annotated bibliography), three-way scan, fact-check, "
        "Socratic guidance, systematic review with optional meta-analysis (PRISMA 2020). Use for research "
        "questions, methodology design, source verification, evidence synthesis and research planning. "
        "Triggers: research question, deep research, quick brief, üç yönlü, مرور جامع ادبیات, conduct a literature review, annotated bibliography, systematic review, meta-analysis, "
        "fact-check, guide my research, araştırma yap, araştırma konu, araştırma brifi, literatür taraması, sistematik derleme, "
        "metaanaliz, 研究, 深度研究, 文獻回顧, 심층 연구, 문헌 조사, revisión de literatura, مرور ادبیات. "
        "Don't use for writing or revising the paper itself (use academic-paper) or for protocol-driven "
        "title/abstract screening (use sr-screener)."
    ),
    "academic-paper": (
        "12-agent academic paper writing pipeline. 11 modes: full draft, plan, outline-only, revision with "
        "point-by-point responses, revision-coach, abstract-only (bilingual), lit-review chapter, "
        "format-convert (LaTeX/DOCX-via-Pandoc/PDF), citation-check, AI disclosure, rebuttal-audit. 6 paper "
        "types, 5 citation styles, style calibration, writing-quality checks. Triggers: write paper, academic "
        "paper, thesis outline, literature review chapter, paper outline, revise paper, reviewer comments, revision roadmap, write abstract, "
        "check citations, verify references, convert to LaTeX, makale yaz, tez yaz, makale revizyonu, özet "
        "yaz, atıf kontrolü, makalemi revize, cevap mektubunu, atıfları kontrol, çift dilli özet, bölüm bölüm plan, AI usage disclosure, manuscript to LaTeX, 學術論文, 논문 작성, 초록, escribir artículo, redactar "
        "artículo. Don't use for standalone annotated bibliographies (deep-research) or simulated peer "
        "review (academic-paper-reviewer)."
    ),
    "academic-paper-reviewer": (
        "Multi-perspective academic peer-review simulation. 5-seat role-separated panel (Journal-Fit + 3 "
        "field reviewers + Devil's Advocate) with editorial decision and revision roadmap; role separation "
        "is not a claim of independent error processes. 6 modes: full review, re-review (verification of "
        "revisions), quick assessment, methodology focus, Socratic guided, reviewer calibration. Triggers: "
        "review paper, peer review, manuscript review, referee report, critique paper, check revisions, "
        "check my methodology, calibrate reviewer, hakem değerlendirmesi, makale değerlendirme, revizyon "
        "kontrolü, metodoloji incelemesi, hakem olarak, revizyonlarımı kontrol, 審這篇論文, revisión entre pares, quick review, calibrate my reviewers, 논문 심사, 동료 심사, revisar artículo. Don't use for writing or "
        "fixing the draft (academic-paper) or literature search (deep-research)."
    ),
    "academic-pipeline": (
        "Orchestrator for the full academic research pipeline: research → write → integrity check → review "
        "→ revise → re-review → finalize. 10-stage workflow coordinating deep-research, academic-paper and "
        "academic-paper-reviewer with mandatory, coverage-bounded integrity checks and auditable QA "
        "artifacts. Triggers: academic pipeline, research to paper, full paper workflow, end-to-end paper, "
        "research-to-publication, pipeline status, araştırmadan makaleye, tez süreci, uçtan uca makale, "
        "makale hattı, akademik pipeline, resume from passport, flujo de trabajo académico, 연구부터 논문까지, de la investigación a artículo. Don't use it as the writing or "
        "reviewing engine itself — it dispatches academic-paper, academic-paper-reviewer and deep-research."
    ),
    "sr-screener": (
        "Protocol-driven study screening for systematic, scoping and rapid reviews. Turns a proposal or "
        "PROSPERO protocol into confirmed eligibility rules, then screens titles/abstracts and full texts "
        "with two blinded AI reviewers and third-reviewer adjudication: ordered exclusion codes, no silent "
        "defaults, resumable batches, QC (kappa/PABAK, seed studies), PRISMA 2020 counts, RIS/PubMed/WoS/CSV "
        "input, dedup, Excel log, literature_corpus handoff. 8 modes: protocol, quick, pilot, ta-screen, "
        "ft-screen, adjudicate, audit, report. Triggers: screen these papers, title/abstract screening, "
        "full-text screening, inclusion criteria, PRISMA flow, screening conflicts, makale tarama, tarama "
        "çatışması, eleme kriterleri, PRISMA akış, screening protocol, pilot the screening, dahil etme ve dışlama, dışladığım kayıtları, hızlı ön eleme, 스크리닝, اسکرینینگ, غربالگری مقالات. Don't use for narrative literature "
        "reviews or the meta-analysis itself (deep-research)."
    ),
}

MAX_FIXPOINT_ROUNDS = 25


def clean_ref(ref: str) -> str:
    ref = ref.strip().strip("`\"'()[]<>")
    ref = ref.rstrip(".,;:!?)")
    while ref.endswith("/"):
        ref = ref[:-1]
    return ref


def wanted(ref: str) -> bool:
    if ref.startswith(SKIP_PREFIXES) or ref.startswith(BENIGN_UNRESOLVED):
        return False
    if ref.endswith(".git") or "/.git" in ref or ".." in ref:
        return False
    return True


TEST_FILE_RE = re.compile(r"(^|/)(test_[^/]*\.py|conftest\.py|\.pytest_cache)$")


def bundle_wanted(p: Path) -> bool:
    """Runtime bundle excludes upstream CI test files."""
    if "__pycache__" in p.parts or ".pytest_cache" in p.parts:
        return False
    if TEST_FILE_RE.search(p.as_posix()):
        return False
    return True


def exists(p: Path) -> bool:
    return p.is_file() or p.is_dir()


# References that are known to be non-operational or absent upstream
# (doc placeholders, truncated test names, ellipsised fixtures). Documented
# so a genuinely missing operational file still fails the build.
BENIGN_UNRESOLVED = (
    "scripts/test_",
    "scripts/no",
    "scripts/plot_fig3.py",
    "scripts/fixtures/...",
    "scripts/client.py",
    "scripts/check_invariants.py",
    "shared/agents/x.md",
    ".claude/",
    "agents/compliance_agent.md",
    "agents/sub/",
    "agents/x.md",
    "deep-research/agents/x.md",
    "docs/superpowers",
    "references/invariants.md",
    "references/claims",
    "references/data",
    # provenance paths inside shared/review_criteria_sources/*.json pointing
    # into the external SIGSOFT standards source repo (pinned commits), not
    # files of this repository
    "docs/standards/",
)


def resolve(ref: str, skill: str) -> list[Path] | None:
    """Return the list of upstream files a reference denotes (dirs expand).

    Anchors, in order: the skill's own folder, the repo root, shared/
    (sibling references inside shared/*.md), then every other skill's
    folder (cross-skill unprefixed references such as `templates/x.md`
    found inside transitively bundled files).
    """
    hits: list[Path] = []
    anchors = (
        [REPO / skill, REPO, REPO / "shared"]
        + [REPO / s for s in SKILLS if s != skill]
    )
    for base in anchors:
        p = base / ref
        if exists(p):
            if p.is_dir():
                # docs/** directories are never expanded (only explicitly
                # referenced files ship): the old full-dir pull bundled 108
                # design files per skill (~4.7 MB x5) nobody opens.
                if ref.startswith("docs/"):
                    return []
                hits.extend(sorted(q for q in p.rglob("*") if q.is_file() and bundle_wanted(q)))
            else:
                hits.append(p)
            return hits
    return None


def scan_text(text: str) -> set[str]:
    refs = {clean_ref(m.group(1)) for m in REF_RE.finditer(text)}
    refs |= set(MODE_REGISTRY_RE.findall(text))
    return {r for r in refs if r and wanted(r)}


def scan_py(text: str, known_scripts: set[str]) -> set[str]:
    refs = scan_text(text)
    # sibling imports: `from srlib import ...` / `import srlib`
    for m in re.finditer(r"^\s*(?:from|import)\s+([A-Za-z_][\w]*)", text, re.M):
        mod = m.group(1)
        for cand in (f"scripts/{mod}.py",):
            if (REPO / cand).is_file():
                refs.add(cand)
    # fixtures/string path references relative to scripts/
    for m in re.finditer(r"(?<![\w./-])(fixtures/[A-Za-z0-9][A-Za-z0-9_./-]*)", text):
        refs.add("scripts/" + clean_ref(m.group(1)))
    # bare sibling filenames mentioned in code (e.g. Path("file_lock.py"))
    for m in re.finditer(r"[A-Za-z_][\w-]*\.(?:py|sh|json|yaml|yml|toml)", text):
        name = m.group(0)
        if name in known_scripts:
            refs.add("scripts/" + name)
    return {r for r in refs if wanted(r)}


def load_known_scripts() -> set[str]:
    return {p.name for p in (REPO / "scripts").glob("*.py")} | {p.name for p in (REPO / "scripts").glob("*.sh")}


def parse_frontmatter(text: str) -> tuple[list[str], str, int]:
    """Return (frontmatter lines, body, body start index)."""
    lines = text.splitlines(keepends=True)
    if not lines or lines[0].strip() != "---":
        raise ValueError("missing opening frontmatter fence")
    end = next(i for i in range(1, len(lines)) if lines[i].strip() == "---")
    return lines[1:end], "".join(lines[end + 1 :]), end + 1


def rewrite_skill_md(skill: str, source: Path, dest: Path, commit: str, manifest: dict) -> None:
    text = source.read_text(encoding="utf-8")
    fm_lines, body, _ = parse_frontmatter(text)

    desc = DESCRIPTION_REWRITES.get(skill)
    out_fm: list[str] = []
    in_metadata = False
    for line in fm_lines:
        stripped = line.strip()
        if stripped and not line[0].isspace() and not stripped.startswith("#"):
            in_metadata = stripped.startswith("metadata:")
        if not in_metadata and stripped.startswith("description:") and desc:
            out_fm.append("description: >-\n")
            for word_line in _wrap_desc(desc):
                out_fm.append(word_line + "\n")
            continue
        # move stray top-level keys into metadata (standard-safe frontmatter)
        if not in_metadata and re.match(r"^[a-z_]+:", stripped) and not stripped.startswith(
            ("name:", "description:", "license:", "metadata:", "allowed-tools:")
        ):
            key, _, val = stripped.partition(":")
            out_fm.append(f"  {key}: {val.strip()}\n")
            continue
        if line.rstrip("\n") == "metadata:":
            out_fm.append(line)
            out_fm.append(f"  port: antigravity\n")
            out_fm.append(f"  port_version: {PORT_VERSION}\n")
            out_fm.append(f"  port_variant: {VARIANT}\n")
            out_fm.append(f"  port_source: https://github.com/Imbad0202/academic-research-skills\n")
            out_fm.append(f"  port_source_commit: {commit}\n")
            continue
        out_fm.append(line)
    fm = "".join(out_fm)
    # agentskills.io metadata values must be strings: collapse the
    # related_skills YAML list into a single comma-joined string.
    fm = re.sub(
        r"  related_skills:\n(?:    - [^\n]+\n)+",
        lambda m: "  related_skills: \""
        + ", ".join(ln.strip()[2:].strip() for ln in m.group(0).splitlines()[1:])
        + "\"\n",
        fm,
    )
    if "license:" not in fm:
        fm = fm.rstrip("\n") + "\nlicense: CC-BY-NC-4.0\n"

    notice = (
        "\n"
        f"> **Antigravity build (port v{PORT_VERSION}, {VARIANT} variant; upstream v{UPSTREAM_VERSION}).**\n"
        "> Self-contained Antigravity port of the upstream Claude Code plugin [academic-research-skills]\n"
        f"> (commit `{commit[:12]}`), CC-BY-NC-4.0 — upstream author: Cheng-I Wu. All resource paths\n"
        "> (`agents/`, `references/`, `scripts/`, `shared/`, `examples/`, `templates/`) resolve **relative\n"
        "> to this skill's own folder**; the required files are bundled inside it. The authoritative mode &\n"
        "> trigger list is `MODE_REGISTRY.md` in this same folder. Upstream Claude Code surfaces (`/ars-*`\n"
        "> slash commands, `AskUserQuestion`, model pins) are inactive here — use the mode names below.\n"
        "> Nested `<other-skill>/` folders are upstream reference copies: only the top-level 5 folders are\n"
        "> skills. Python is optional; bundled verification scripts degrade gracefully without `python3`.\n"
        f"> Patched relative to upstream — see distribution changelog (port v{PORT_VERSION}).\n"
    )
    body = body.replace("../shared/", "shared/")
    lines = body.splitlines(keepends=True)
    for i, line in enumerate(lines):
        if line.startswith("# "):
            lines.insert(i + 1, notice)
            break
    else:
        lines.insert(0, notice)

    dest.write_text("---\n" + fm + "---\n" + "".join(lines), encoding="utf-8")


def _wrap_desc(desc: str, width: int = 96) -> list[str]:
    """Fold a rewritten description into a folded YAML block scalar."""
    import textwrap

    return ["  " + ln for ln in textwrap.wrap(desc, width=width, break_on_hyphens=False, break_long_words=False)]


def build() -> int:
    # manage ONLY the skill folders + manifest; docs placed at the dist root
    # (README, INSTALL, PORT_NOTES, install.sh, LICENSE...) must survive a
    # rebuild. Attribution files are (re)copied from upstream below.
    DIST.mkdir(parents=True, exist_ok=True)
    for skill in SKILLS:
        shutil.rmtree(DIST / skill, ignore_errors=True)
    (DIST / "manifest.json").unlink(missing_ok=True)
    for f in ("LICENSE", "NOTICE.md", "GOVERNANCE.md"):
        src = REPO / f
        if src.is_file():
            shutil.copy2(src, DIST / f)

    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=REPO, capture_output=True, text=True, check=True
    ).stdout.strip()
    known_scripts = load_known_scripts()

    build_manifest: dict = {
        "generator": "tools/build_antigravity.py",
        "upstream_commit": commit,
        "upstream_repo": "https://github.com/Imbad0202/academic-research-skills",
        "upstream_version": UPSTREAM_VERSION,
        "port_version": PORT_VERSION,
        "variant": VARIANT,
        "built_utc": subprocess.run(
            ["git", "log", "-1", "--format=%cI"], cwd=REPO, capture_output=True, text=True
        ).stdout.strip(),
        "license": "CC-BY-NC-4.0",
        "skills": {},
    }

    failures: list[str] = []
    patched_files: dict = {}

    def apply_content_patches() -> None:
        """Surgical, literature-backed prompt fixes (patched variant).

        Applied to EVERY bundled copy (own + nested) by content match; every
        touched file is recorded in manifest.patches.json so the validator
        verifies patched md5 instead of upstream byte-parity.
        """
        for dist_file in sorted(p for p in DIST.rglob("*") if p.is_file() and p.suffix == ".md"):
            text = dist_file.read_text(encoding="utf-8")
            original = text
            hit_ids = []
            for patch in CONTENT_PATCHES:
                if patch["old"] in text:
                    text = text.replace(patch["old"], patch["new"])
                    hit_ids.append(patch["id"])
            if hit_ids and text != original:
                dist_file.write_text(text, encoding="utf-8")
                rel = str(dist_file.relative_to(DIST))
                up_rel = rel
                # nested cross-skill copies keep the repo-relative subpath
                src_up = REPO / rel
                up_md5 = hashlib.md5(src_up.read_bytes()).hexdigest() if src_up.is_file() else None
                patched_files[rel] = {
                    "upstream_md5": up_md5,
                    "patched_md5": hashlib.md5(dist_file.read_bytes()).hexdigest(),
                    "patches": hit_ids,
                }

    for skill in SKILLS:
        skill_dir = REPO / skill
        if not (skill_dir / "SKILL.md").is_file():
            failures.append(f"{skill}: SKILL.md missing upstream")
            continue

        out_dir = DIST / skill
        manifest: dict = {"files": {}}
        pending: set[Path] = set()
        included: set[Path] = set()
        included_nested: set[tuple[Path, str]] = set()

        def bundle_rel(src: Path) -> Path:
            """Path inside the skill folder: own files go top-level, others
            keep their repo-relative subpath (cross-skill prefixed refs)."""
            rel = src.relative_to(REPO)
            if rel.parts[0] == skill:
                return Path(*rel.parts[1:])
            return rel

        def include(src: Path, nested: bool = False) -> None:
            if not bundle_wanted(src):
                return
            rel = bundle_rel(src)
            if nested:
                key = (src, str(rel))
                if key in included_nested:
                    return
                included_nested.add(key)
                dest_rel = Path(src.relative_to(REPO))  # self-prefixed refs keep full subpath
            else:
                if src in included:
                    return
                included.add(src)
                dest_rel = rel
            dest = out_dir / dest_rel
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, dest)
            manifest["files"][str(src.relative_to(REPO))] = str(dest.relative_to(DIST))
            # registry JSON/YAML files map capabilities to verifying scripts,
            # so they participate in the closure too
            if src.suffix in {".md", ".py", ".sh", ".json", ".yaml", ".yml", ".toml"}:
                pending.add(src)

        # 1) the skill's own folder, verbatim
        for p in sorted(skill_dir.rglob("*")):
            if p.is_file():
                include(p)

        # 2) MODE_REGISTRY.md into every skill (mode source of truth)
        include(REPO / "MODE_REGISTRY.md")

        # 3) transitive closure of referenced resources
        rounds = 0
        while pending and rounds < MAX_FIXPOINT_ROUNDS:
            rounds += 1
            current, pending = pending, set()
            for src in sorted(current):
                rel = src.relative_to(REPO)
                if rel.as_posix().startswith(LEAF_UNDER):
                    continue  # docs are leaves
                text = src.read_text(encoding="utf-8", errors="replace")
                refs = (
                    scan_py(text, known_scripts)
                    if src.suffix in {".py", ".sh"}
                    else scan_text(text)
                )
                for ref in sorted(refs):
                    hits = resolve(ref, skill)
                    if hits is None:
                        # prose role mentions without a file extension that do
                        # not resolve as directories are informational, not
                        # operational (e.g. `deep-research/report_compiler_agent`)
                        if "." not in Path(ref).name and not any(
                            (a / ref).is_dir() for a in (REPO / skill, REPO)
                        ):
                            continue
                        failures.append(f"{skill}: unresolved reference '{ref}' (from {rel})")
                        continue
                    for h in hits:
                        include(h)
                        # self-prefixed references (e.g. `academic-paper/agents/x.md`
                        # inside academic-paper) need the nested copy too
                        if h.relative_to(REPO).parts[0] == skill and ref.startswith(f"{skill}/"):
                            include(h, nested=True)

        # 4) IPI evaluation fixtures: the bundled prompt-injection probe reads
        #    them from <skill>/evals/heldout/... (red-team finding 8-F2)
        if any(p.name in {"run_indirect_prompt_injection_probe.py", "run_indirect_prompt_injection_no_call.py"} for p in included):
            ipi_dir = REPO / IPI_ASSETS
            if ipi_dir.is_dir():
                for q in sorted(ipi_dir.rglob("*")):
                    if q.is_file():
                        include(q)

        # 5) rewrite SKILL.md for Antigravity
        rewrite_skill_md(skill, skill_dir / "SKILL.md", out_dir / "SKILL.md", commit, manifest)

        size = sum(f.stat().st_size for f in out_dir.rglob("*") if f.is_file())
        n_files = sum(1 for f in out_dir.rglob("*") if f.is_file())
        build_manifest["skills"][skill] = {
            "files": n_files,
            "bytes": size,
            "bundled_repo_paths": sorted(manifest["files"].keys()),
        }
        print(f"{skill}: {n_files} files, {size/1024:.0f} KB")

    apply_content_patches()
    (DIST / "manifest.json").write_text(json.dumps(build_manifest, indent=2) + "\n", encoding="utf-8")
    (DIST / "manifest.patches.json").write_text(
        json.dumps(
            {
                "variant": VARIANT,
                "port_version": PORT_VERSION,
                "upstream_version": UPSTREAM_VERSION,
                "note": "files here intentionally differ from upstream; validator checks patched_md5",
                "patches": {p["id"]: p["justification"] for p in CONTENT_PATCHES},
                "files": patched_files,
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    if failures:
        print("\nUNRESOLVED REFERENCES:")
        for f in sorted(set(failures)):
            print("  " + f)
        return 1
    print(f"\nAll references resolved. variant={VARIANT} port={PORT_VERSION} patched_files={len(patched_files)}")
    return 0


if __name__ == "__main__":
    sys.exit(build())
