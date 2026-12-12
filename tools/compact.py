"""Final packaging pass after extract_modes. Run on a fresh build."""
import json
import re
from pathlib import Path
import extract_modes as pd
import method_patches

DIST = Path(__file__).resolve().parents[1] / 'antigravity'
KEEP = ('Quick Start', 'Pasted and retrieved', 'Trigger Conditions', 'Operational Modes',
        'Mode Selection Guide', 'Pipeline Stages', 'Pipeline State Machine', 'Output Language',
        'Decision Rules', 'Failure Paths', 'Error Recovery', 'Anti-Patterns')
POLICY = """
> **All modes, including direct and resume.** Before reading confidential submissions verify journal/editor permission for AI review, conflicts and approved processing. If uncertain, stop and offer a generic checklist. Minimize personal data in files, metadata, logs and searches. Pseudonymous data remains personal. Check applicable GDPR/KVKK grounds, sensitive data and transfer safeguards. No external sharing, cross-model review, calibration or delegation without authorization and approved tools. This overrides defaults below. Label simulated reviews and roles. Humans retain authorship and responsibility. Disclose actual AI use per venue. Never invent approvals, independent reviewers, tool runs or sources.
> **Execution:** Use native skill names and plain questions. After routing, read the workflow, invocation contract, applicable checkpoints and mode instructions indexed below before acting. Read other sections when needed. Paths inside them are skill-root relative. Stop if a required protocol is unavailable. Never claim a skipped check passed.
"""
def compact(skill):
    folder = DIST / skill
    entry = folder / 'SKILL.md'
    original = entry.read_text()
    parts = re.split(r'(?m)(?=^## [A-Z])', original)
    out = [parts[0].replace('> Patched relative', POLICY+'\n> Patched relative')]
    changes = {f'{skill}/SKILL.md': ['AG12']}
    for part in parts[1:]:
        title = part.splitlines()[0][3:]
        if title.startswith(KEEP):
            out.append(part)
            continue
        slug = re.sub('[^a-z0-9]+','-',title.lower()).strip('-')[:60]
        ref = f'references/ag-{slug}.md'
        dest = folder / ref
        if dest.exists() or part.count('\n```') % 2:
            raise ValueError((skill, title))
        dest.write_text(part)
        changes[f'{skill}/{ref}'] = ['AG12']
        out.append(f'- {title} → `{ref}`\n\n')
    entry.write_text(''.join(out))
    for name in ('LICENSE','NOTICE.md','GOVERNANCE.md'):
        dest = folder / name
        if not dest.exists():
            dest.write_bytes((DIST / name).read_bytes())
            changes[f'{skill}/{name}'] = ['AG12']
    return changes

if __name__ == '__main__':
    pd.PATCH_RATIONALES['AG12'] = 'Antigravity entry budget, ethics gates and local attribution'
    pd.PATCH_RATIONALES.update(method_patches.PATCH_RATIONALES)
    changes = method_patches.apply(DIST)
    for skill in pd.SKILLS:
        changes.update(compact(skill))
    old = json.loads((DIST / 'manifest.patches.json').read_text())['files']
    for path, ids in changes.items():
        ids.extend(old.get(path,{}).get('patches',[]))
    pd.update_manifest(DIST, changes, False)
