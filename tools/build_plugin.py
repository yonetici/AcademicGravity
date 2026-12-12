#!/usr/bin/env python3
"""Build the Antigravity Marketplace plugin wrapper for Academic Research Skills.

Turns the flat Antigravity distribution (``antigravity/``, five skill folders at
the root — see tools/build_antigravity.py) into the plugin layout the
Antigravity Marketplace expects (audit/3-platform-specialist.md §6):

    academic-research-skills/
    ├── plugin.json           # name/displayName/version/author/license/...
    ├── README.md             # copy of antigravity/README.md (detail page text)
    ├── LICENSE, NOTICE.md    # attribution required by CC-BY-NC-4.0
    ├── assets/logo.svg       # 1:1, >=128px, book+pipeline motif
    ├── hooks.json            # write-scope guard + session announce (relative cmds)
    ├── hooks/
    │   ├── ars_guard.sh
    │   └── ars_announce.sh
    └── skills/
        ├── academic-paper/
        ├── academic-paper-reviewer/
        ├── academic-pipeline/
        ├── deep-research/
        └── sr-screener/

and zips it to <out-root>/academic-research-skills-plugin-v<PORT_VERSION>.zip.

The build is IDEMPOTENT: the plugin directory and the zip are removed and
regenerated from scratch on every run. The version comes from the single
version source tools/version.env (PORT_VERSION), like every other builder in
this repo (audit finding port-2).
"""
from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import zipfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
SKILLS = (
    "academic-paper",
    "academic-paper-reviewer",
    "academic-pipeline",
    "deep-research",
    "sr-screener",
)
NAME = "academic-research-skills"
NAME_RE = r"^[a-z0-9]+(-[a-z0-9]+)*$"          # build-plugins plugin.json rule
FORBIDDEN_DISPLAY_PREFIXES = ("Antigravity", "Gemini", "Claude", "Cursor")
LICENSE = "CC-BY-NC-4.0"
UPSTREAM_REPO = "https://github.com/Imbad0202/academic-research-skills"


def _load_versions() -> dict:
    """Single source of truth for versions (tools/version.env)."""
    env: dict = {}
    p = REPO / "tools" / "version.env"
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#") and "=" in line:
            k, _, v = line.partition("=")
            env[k.strip()] = v.strip()
    return env


VERSIONS = _load_versions()
PORT_VERSION = VERSIONS["PORT_VERSION"]
UPSTREAM_VERSION = VERSIONS["UPSTREAM_VERSION"]

DESCRIPTION = ("Five Antigravity skills for academic research, systematic screening, manuscript writing, "
               "simulated peer review and revision workflows.")
SUGGESTED_PROMPTS = [
    "Do a quick research brief on retrieval-augmented generation",
    "Review my paper draft with the five-person reviewer panel",
    "Screen these RIS records against my inclusion criteria",
]

KEYWORDS = [
    "academic",
    "research",
    "writing",
    "peer-review",
    "deep-research",
    "literature-review",
    "systematic-review",
    "pipeline",
    "prisma",
]

AUTHOR = {
    "name": "Cheng-I Wu (original work) · AcademicGravity port project (Antigravity port)",
    "url": UPSTREAM_REPO,
}

LOGO_SVG = """\
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 128 128" width="128" height="128" role="img" aria-label="Academic Research Skills">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="#1e2a5a"/>
      <stop offset="1" stop-color="#3c1f6e"/>
    </linearGradient>
    <linearGradient id="pipe" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0" stop-color="#7ee0ff"/>
      <stop offset="1" stop-color="#b39dff"/>
    </linearGradient>
  </defs>
  <rect x="4" y="4" width="120" height="120" rx="26" fill="url(#bg)"/>
  <line x1="28" y1="27" x2="100" y2="27" stroke="url(#pipe)" stroke-width="5" stroke-linecap="round"/>
  <circle cx="28" cy="27" r="7.5" fill="#7ee0ff"/>
  <circle cx="64" cy="27" r="7.5" fill="#9cc8ff"/>
  <circle cx="100" cy="27" r="7.5" fill="#b39dff"/>
  <path d="M64 45 C52 37 38 37 24 45 L24 86 C38 78 52 78 64 86 C76 78 90 78 104 86 L104 45 C90 37 76 37 64 45 Z" fill="#f7f5ef"/>
  <path d="M64 45 L64 86" stroke="#d8d2c2" stroke-width="2.5"/>
  <path d="M31 52 C40 47.5 49 47.5 57 51 M31 62 C40 57.5 49 57.5 57 61" stroke="#b9b2a0" stroke-width="2.5" fill="none" stroke-linecap="round"/>
  <path d="M71 51 C79 47.5 88 47.5 97 52 M71 61 C79 57.5 88 57.5 97 62" stroke="#b9b2a0" stroke-width="2.5" fill="none" stroke-linecap="round"/>
</svg>
"""


def build(dist: Path, out_root: Path) -> int:
    if not (dist / "README.md").is_file():
        print(f"ERROR: dist not found or incomplete: {dist}", file=sys.stderr)
        return 1
    for skill in SKILLS:
        if not (dist / skill / "SKILL.md").is_file():
            print(f"ERROR: {skill}/SKILL.md missing in dist", file=sys.stderr)
            return 1

    plugin_dir = out_root / "plugin-build" / NAME
    zip_path = out_root / f"{NAME}-plugin-v{PORT_VERSION}.zip"

    # --- idempotent: regenerate from scratch -------------------------------
    shutil.rmtree(plugin_dir, ignore_errors=True)
    zip_path.unlink(missing_ok=True)
    (plugin_dir / "skills").mkdir(parents=True)
    (plugin_dir / "assets").mkdir(parents=True)
    (plugin_dir / "hooks").mkdir(parents=True)

    # --- skills/, README, attribution --------------------------------------
    for skill in SKILLS:
        shutil.copytree(dist / skill, plugin_dir / "skills" / skill)
    shutil.copy2(dist / "README.md", plugin_dir / "README.md")
    for f in ("LICENSE", "NOTICE.md", "GOVERNANCE.md", "QUICKSTART.md", "EXAMPLES-PROMPTS.md", "PORT_PATCHES.md", "CHANGELOG-port.md", "INSTALL.md", "PORT_NOTES.md"):
        if (dist / f).is_file():
            shutil.copy2(dist / f, plugin_dir / f)

    for name in ("README.md", "INSTALL.md", "QUICKSTART.md"):
        target = plugin_dir / name
        original = target.read_text()
        intro = ("# AcademicGravity · Antigravity Plugin\n\n"
                 "ZIP’i açın. Üst dizinde aşağıdaki komutları çalıştırın. "
                 "Ayrıca install.sh çalıştırmayın. İki hook içerir.\n\n"
                 "```bash\nagy plugin validate --strict ./academic-research-skills\n"
                 "agy plugin install ./academic-research-skills\n```\n\n")
        if name == "README.md":
            intro += original.split("## Kurulum / Install")[0] + "## Kullanım / Usage" + original.split("## Kullanım / Usage")[1]
        else:
            intro += "Yeni oturumda /skills ile beş beceriyi kontrol edin. İlk deneme için EXAMPLES-PROMPTS.md içinden sentetik bir örnek seçin.\n"
        target.write_text(intro)

    # --- logo ---------------------------------------------------------------
    (plugin_dir / "assets" / "logo.svg").write_text(LOGO_SVG, encoding="utf-8")

    # --- hooks: scripts + rewritten hooks.json ------------------------------
    src_hooks = dist / "hooks"
    for f in ("ars_guard.sh", "ars_announce.sh"):
        shutil.copy2(src_hooks / f, plugin_dir / "hooks" / f)
        (plugin_dir / "hooks" / f).chmod(0o755)
    hooks_spec = json.loads((src_hooks / "antigravity-hooks.json").read_text(encoding="utf-8"))
    n_rewritten = json.dumps(hooks_spec).count("__ARS_HOOKS_DIR__")
    hooks_text = (src_hooks / "antigravity-hooks.json").read_text(encoding="utf-8")
    hooks_text = hooks_text.replace("__ARS_HOOKS_DIR__", "./hooks")
    (plugin_dir / "hooks.json").write_text(hooks_text, encoding="utf-8")

    # --- plugin.json ---------------------------------------------------------
    plugin = {
        "name": NAME,
        "displayName": "Academic Research Skills",
        "version": PORT_VERSION,
        "description": DESCRIPTION,
        "author": AUTHOR,
        "license": LICENSE,
        "keywords": KEYWORDS,
        "logo": "assets/logo.svg",
        "suggestedPrompts": SUGGESTED_PROMPTS,
        "repository": UPSTREAM_REPO,
    }
    (plugin_dir / "plugin.json").write_text(
        json.dumps(plugin, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    # --- zip (archive root = the plugin folder) ------------------------------
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as zf:
        for p in sorted(plugin_dir.rglob("*")):
            if p.is_file():
                rel = p.relative_to(plugin_dir)
                arcname = f"{NAME}/{rel.as_posix()}"
                zi = zipfile.ZipInfo(arcname)
                mode = 0o755 if p.suffix == ".sh" else 0o644
                zi.external_attr = (mode << 16) | 0o100600
                zi.compress_type = zipfile.ZIP_DEFLATED
                zi.date_time = (2026, 1, 1, 0, 0, 0)  # deterministic zip
                zf.writestr(zi, p.read_bytes())

    # --- verify ---------------------------------------------------------------
    errors: list[str] = []
    n_skillmd = sum(1 for s in SKILLS if (plugin_dir / "skills" / s / "SKILL.md").is_file())
    if n_skillmd != 5:
        errors.append(f"expected 5 SKILL.md, found {n_skillmd}")
    try:
        pj = json.loads((plugin_dir / "plugin.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        pj = {}
        errors.append(f"plugin.json not parseable: {e}")
    if not re.match(NAME_RE, pj.get("name", "")):
        errors.append(f"plugin name violates {NAME_RE!r}: {pj.get('name')!r}")
    dp = pj.get("displayName", "")
    if any(dp.startswith(pre) for pre in FORBIDDEN_DISPLAY_PREFIXES):
        errors.append(f"displayName starts with a forbidden prefix: {dp!r}")
    if pj.get("version") != PORT_VERSION:
        errors.append(f"version != PORT_VERSION ({PORT_VERSION})")
    if len(pj.get("suggestedPrompts", [])) > 3:
        errors.append("suggestedPrompts > 3")
    logo = plugin_dir / pj.get("logo", "")
    if not logo.is_file():
        errors.append(f"logo missing: {pj.get('logo')!r}")
    else:
        head = logo.read_text(encoding="utf-8")
        m = re.search(r'viewBox="0 0 (\d+) (\d+)"', head)
        if not m or m.group(1) != m.group(2) or int(m.group(1)) < 128:
            errors.append("logo.svg is not 1:1 or smaller than 128px")
    try:
        hj = json.loads((plugin_dir / "hooks.json").read_text(encoding="utf-8"))
    except json.JSONDecodeError as e:
        hj = {}
        errors.append(f"hooks.json not parseable: {e}")
    cmds: list[str] = []
    for g in hj.values():
        for ev in g.values():
            if not isinstance(ev, list):
                continue
            for item in ev:
                handlers = item.get("hooks", [item]) if isinstance(item, dict) else []
                cmds += [h.get("command", "") for h in handlers if isinstance(h, dict)]
    if len(cmds) != 2 or not all(c.startswith("bash ./hooks/") for c in cmds):
        errors.append(f"hooks.json commands not rewritten to ./hooks/: {cmds}")
    if "__ARS_HOOKS_DIR__" in (plugin_dir / "hooks.json").read_text(encoding="utf-8"):
        errors.append("hooks.json still contains the __ARS_HOOKS_DIR__ placeholder")

    size_kb = plugin_dir_size_kb = sum(
        f.stat().st_size for f in plugin_dir.rglob("*") if f.is_file()
    ) / 1024
    print(f"plugin dir : {plugin_dir}")
    print(f"skills     : {n_skillmd}/5 SKILL.md")
    print(f"hooks.json : {len(cmds)} command(s) rewritten ({n_rewritten} placeholder(s) resolved)")
    print(f"zip        : {zip_path} ({zip_path.stat().st_size / 1024:.1f} KB)")
    print(f"unzipped   : {size_kb:.1f} KB")
    if errors:
        print("\nVERIFICATION FAILED:")
        for e in errors:
            print("  - " + e)
        return 1
    print("verification: OK (5 SKILL.md, plugin.json valid, logo 1:1 >=128px, hooks rewritten)")
    return 0


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--dist", type=Path, default=REPO / "antigravity",
                    help="Antigravity distribution root (default: <repo>/antigravity)")
    ap.add_argument("--out-root", type=Path, default=REPO,
                    help="output root for plugin-build/ and the zip (default: repo root)")
    args = ap.parse_args()
    dist = args.dist if args.dist.is_absolute() else (Path.cwd() / args.dist)
    out_root = args.out_root if args.out_root.is_absolute() else (Path.cwd() / args.out_root)
    return build(dist, out_root)


if __name__ == "__main__":
    sys.exit(main())
