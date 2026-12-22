"""Every [[label]] used in the unit's files resolves to exactly one {#label} among the chapters; writes refs.txt."""
import glob, os, re, sys
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
unit = ['00-front.md', '01-introduction.md', '02-setting.md', '03-theorems.md', '04-approximant.md',
        '05-inequalities.md', '06-uniform-existence.md']
defs = {}
for f in sorted(glob.glob(os.path.join(P, '*.md'))):
    for m in re.finditer(r'\{#([^}\s]+)\}', open(f, encoding='utf-8').read()):
        defs.setdefault(m.group(1), []).append(os.path.basename(f))
used = set()
for f in unit:
    used |= set(re.findall(r'\[\[([^\]]+)\]\]', open(os.path.join(P, f), encoding='utf-8').read()))
bad = [u for u in sorted(used) if len(defs.get(u, [])) != 1]
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'refs.txt'), 'w').write('\n'.join(sorted(used)) + '\n')
print(len(used), 'distinct references;', 'unresolved or multiply defined:', bad or 'none')
print('ALL OK' if not bad else 'FAILURE')
sys.exit(1 if bad else 0)
