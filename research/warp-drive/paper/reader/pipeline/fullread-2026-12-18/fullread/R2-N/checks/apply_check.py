#!/usr/bin/env python3
"""With --only-final, apply only ours (for the assemble and lint runs).
Apply RR18/patches.final.json to a temporary copy of the paper (never to the paper itself), check that every old
text occurs exactly once at its turn, that the neighbouring units' patches (RR19, RR15 final, RR32, RR23) still apply
after ours, that no new line exceeds 120 characters, that every [[label]] in a new text resolves, and that no file or
program name appears in a new text.  Then print the patched lines for reading."""
import json, os, re, shutil, sys
S = '/tmp/claude-0/s/973586964190/scratchpad/fullread'
P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
W = os.path.join(S, 'R2-N/work/P')
if os.path.exists(W):
    shutil.rmtree(W)
os.makedirs(W)
shutil.copytree(os.path.join(P, 'chapters'), os.path.join(W, 'chapters'))
for f in ['assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md']:
    shutil.copy(os.path.join(P, f), W)
labels = set()
for fn in os.listdir(os.path.join(W, 'chapters')):
    labels |= set(re.findall(r'\{#([^}\s]+)\}', open(os.path.join(W, 'chapters', fn), encoding='utf-8').read()))
bad = 0
def apply(plist, tag):
    global bad
    for p in plist:
        fn = os.path.join(W, 'chapters', p['file'].split('/')[-1])
        t = open(fn, encoding='utf-8').read()
        n = t.count(p['old'])
        if n != 1:
            print(f'{tag} {p["id"]}: old occurs {n} times  BAD'); bad += 1; continue
        t2 = t.replace(p['old'], p['new'])
        open(fn, 'w', encoding='utf-8').write(t2)
        if tag == 'final':
            long = [len(l) for l in p['new'].split('\n') if len(l) > 120]
            i = t2.index(p['new']); a = t2.rfind('\n', 0, i) + 1; b = t2.find('\n', i + len(p['new']))
            seg = t2[a:b]
            long += [len(l) for l in seg.split('\n') if len(l) > 120]
            refs = re.findall(r'\[\[([^\]]+)\]\]', p['new'])
            unres = [x for x in refs if x not in labels]
            names = re.findall(r'\b\w+\.(py|md|json|tsv|txt|sh)\b', p['new'])
            okp = not long and not unres and not names
            bad += not okp
            print(f'{tag} {p["id"]:10} {p["file"]:30} long={long} unresolved={unres} names={names} '
                  f'{"OK" if okp else "BAD"}')
            for k, line in enumerate(seg.split('\n')):
                print(f'      |{line}|  ({len(line)})')
        else:
            print(f'{tag} {p["id"]}: applies after ours  OK')
final = json.load(open(os.path.join(S, 'RR18/patches.final.json'), encoding='utf-8'))
apply(final, 'final')
for u in ([] if '--only-final' in sys.argv else ['RR19/patches.json', 'RR15/patches.final.json', 'RR32/patches.json', 'RR23/patches.json', 'RR38/patches.json', 'RR05/patches.final.json']):
    try:
        apply(json.load(open(os.path.join(S, u), encoding='utf-8')), u.split('/')[0])
    except FileNotFoundError:
        print(u, 'absent')
print('BAD:', bad)
sys.exit(1 if bad else 0)
