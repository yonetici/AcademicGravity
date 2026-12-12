"""Static routing regressions and synthetic hook events. No model calls."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parents[1]
with tempfile.TemporaryDirectory() as work:
    report = Path(work) / 'routing.json'
    subprocess.run([sys.executable, str(root / 'tools/evals/routing_conflicts.py'),
                    '--json', str(report)], check=True, stdout=subprocess.DEVNULL)
    data = json.loads(report.read_text())
    summary = data['simulation_summary']
    info = data['trigger_set_validation']['info']
    if (summary['ambiguous'] or summary['wrong_skill_only'] or summary['distractor_fired']
            or summary['no_hit'] != info['distractors'] or info['covered_modes'] != 35):
        raise SystemExit(summary)
    print('Static routing:', summary)

hooks = root / 'plugin-build/academic-research-skills/hooks'
announcement = json.loads(subprocess.check_output(['bash', str(hooks / 'ars_announce.sh')]))
if not announcement.get('injectSteps'):
    raise SystemExit('Missing session announcement')
for name, args, expected in [
    ('write_file', {'Path': '/work/paper.md'}, 'allow'),
    ('edit_file', {'Path': '/work/.agents/skills/academic-paper/SKILL.md'}, 'deny'),
    ('run_command', {'CommandLine': 'touch /work/.agents/skills/academic-paper/test'}, 'ask'),
]:
    payload = json.dumps({'toolCall': {'name': name, 'args': args}})
    response = subprocess.check_output(['bash', str(hooks / 'ars_guard.sh')], input=payload, text=True)
    if json.loads(response)['decision'] != expected:
        raise SystemExit(f'{name}: expected {expected}, got {response}')
print('Session announcement and three write guard events passed')
