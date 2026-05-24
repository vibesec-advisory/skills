#!/usr/bin/env python3
from pathlib import Path
import json, re, sys
root = Path(__file__).resolve().parents[1]
errors=[]
required = ['## When to use','## When not to use','## DO','## DON\'T','## Allowed data','## Off-limits data','## Workflow','## Human approval gates','## Output format','## Verification checklist','## Related skills']
name_rx = re.compile(r'^[a-z0-9-]+$')
secret_patterns = {
    'github_token': re.compile(r'gh[opsu]_[A-Za-z0-9_]{20,}'),
    'openai_key': re.compile(r'(?<![A-Za-z])sk-[A-Za-z0-9_-]{20,}'),
    'aws_key': re.compile(r'AKIA[0-9A-Z]{16}'),
    'private_key': re.compile(r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    'slack_token': re.compile(r'xox[baprs]-[A-Za-z0-9-]{10,}'),
}
skills_dir=root/'skills'
skill_dirs=sorted([p for p in skills_dir.iterdir() if p.is_dir()])
if len(skill_dirs)!=8:
    errors.append(f'expected exactly 8 skill directories, found {len(skill_dirs)}')
for d in skill_dirs:
    md=d/'SKILL.md'
    if not md.exists():
        errors.append(f'missing {md}')
        continue
    txt=md.read_text()
    if not txt.startswith('---\n') or '\n---\n' not in txt[4:]:
        errors.append(f'{md}: missing YAML frontmatter')
        continue
    fm=txt.split('---',2)[1]
    fields={}
    for line in fm.splitlines():
        if ':' in line:
            k,v=line.split(':',1)
            fields[k.strip()]=v.strip().strip('"')
    name=fields.get('name','')
    desc=fields.get('description','')
    if name != d.name: errors.append(f'{md}: name {name!r} does not match folder {d.name!r}')
    if not name_rx.match(name): errors.append(f'{md}: invalid name {name!r}')
    if not desc.startswith('Use when'): errors.append(f'{md}: description must start with Use when')
    if len(desc)>500: errors.append(f'{md}: description too long ({len(desc)})')
    for heading in required:
        if heading not in txt:
            errors.append(f'{md}: missing heading {heading}')
    if not (d/'references').is_dir(): errors.append(f'{d}: missing references directory')
    if not (d/'templates').is_dir(): errors.append(f'{d}: missing templates directory')
    if 'certified compliant' in txt.lower() or 'guaranteed secure' in txt.lower():
        errors.append(f'{md}: unsafe certification wording')
# manifest coverage
manifest=json.loads((root/'skills.sh.json').read_text())
listed=[]
for g in manifest.get('groupings',[]): listed += g.get('skills',[])
folder_names=[d.name for d in skill_dirs]
if sorted(listed)!=sorted(folder_names): errors.append('skills.sh.json skill list does not match skills/ folders')
# eval coverage
evals=json.loads((root/'evals/activation_behavior_evals.json').read_text())
by_skill={n:[] for n in folder_names}
for c in evals.get('cases',[]):
    if c.get('skill') in by_skill: by_skill[c['skill']].append(c)
for n,cs in by_skill.items():
    types={c.get('type') for c in cs}
    for t in ['natural-trigger','explicit-request','pressure','near-miss']:
        if t not in types: errors.append(f'evals missing {t} for {n}')
    if len(cs)<8: errors.append(f'evals too few for {n}: {len(cs)}')
# secret scan
for p in root.rglob('*'):
    if '.git' in p.parts or not p.is_file() or p.suffix == '.zip':
        continue
    txt=p.read_text(errors='ignore')
    for name,rx in secret_patterns.items():
        if rx.search(txt): errors.append(f'{p}: possible secret {name}')
if errors:
    print('FAIL')
    for e in errors: print('-', e)
    sys.exit(1)
print('PASS')
print(f'skills={len(skill_dirs)} eval_cases={len(evals.get("cases",[]))}')
