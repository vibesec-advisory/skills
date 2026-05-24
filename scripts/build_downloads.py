#!/usr/bin/env python3
from pathlib import Path
import zipfile, shutil
root = Path(__file__).resolve().parents[1]
dist = root/'dist'
if dist.exists():
    shutil.rmtree(dist)
dist.mkdir()
skills = sorted([p for p in (root/'skills').iterdir() if p.is_dir()])
for skill in skills:
    zpath = dist/f'{skill.name}.zip'
    with zipfile.ZipFile(zpath, 'w', zipfile.ZIP_DEFLATED) as z:
        for file in skill.rglob('*'):
            if file.is_file():
                z.write(file, file.relative_to(skill.parent))
all_zip = dist/'ai-governance-skills.zip'
with zipfile.ZipFile(all_zip, 'w', zipfile.ZIP_DEFLATED) as z:
    for skill in skills:
        for file in skill.rglob('*'):
            if file.is_file():
                z.write(file, file.relative_to(root))
print(f'built_skill_zips={len(skills)}')
print(f'built_all_zip={all_zip.name}')
