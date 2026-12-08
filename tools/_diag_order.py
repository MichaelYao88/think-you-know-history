from pathlib import Path
import subprocess

cur = Path('facts/ORDER.md').read_text(encoding='utf-8').splitlines()
old = subprocess.check_output(['git', 'show', 'HEAD:facts/ORDER.md'], text=True, encoding='utf-8').splitlines()
cur_codes = [l.split('. ')[1].split(' —')[0] for l in cur if l and l[0].isdigit()]
old_codes = [l.split('. ')[1].split(' —')[0] for l in old if l and l[0].isdigit()]
print('cur', len(cur_codes), 'old', len(old_codes))
print('new codes', set(cur_codes) - set(old_codes))
print('removed codes', set(old_codes) - set(cur_codes))
