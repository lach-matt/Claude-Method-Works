#!/usr/bin/env python3
"""R2-B: check a unit's patch list and apply it to a temporary copy of the reader's edition.

usage: applycheck.py PATCHES.json TMPDIR
For each patch: old occurs exactly once in the named chapter (as the file stands); every new line <= 120 chars;
no file name, program name, path or backtick in new; every [[label]] in new is defined somewhere in the chapters.
Then copies assemble.py, lint.py, OUTLINE.md and chapters/ into TMPDIR, applies all patches in order (each old must
still occur exactly once at the time it is applied), and reports the longest line of every touched line of the result.
The caller runs assemble.py --check and lint.py --chapters inside TMPDIR.
"""
import json, os, re, shutil, sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
pf, tmp = sys.argv[1], sys.argv[2]
ps = json.load(open(pf, encoding='utf-8'))
ch = os.path.join(P, 'chapters')
alltext = {f: open(os.path.join(ch, f), encoding='utf-8').read() for f in os.listdir(ch) if f.endswith('.md')}
labels = set()
for t in alltext.values():
    labels |= set(re.findall(r'\{#([a-z]+:[a-z0-9\-]+)\}', t))
FN = re.compile(r'[A-Za-z0-9_\-]+\.(py|md|tsv|csv|json|out|txt|sh|mjs|html|pdf|tgz|zip)\b|`|\\|/[A-Za-z]+/')
bad = 0
for p in ps:
    t = alltext[p['file']]
    n = t.count(p['old'])
    lens = [len(l) for l in p['new'].split('\n')]
    refs = re.findall(r'\[\[([a-zA-Z]+:[a-z0-9_\-]+)\]\]', p['new'])
    unres = [r for r in refs if r not in labels]
    fn = FN.findall(p['new'])
    ok = n == 1 and max(lens) <= 120 and not unres and not fn
    bad += not ok
    print(f"{p['id']:12} {p['file']:26} occ={n} maxlen={max(lens)} refs={len(refs)} unresolved={unres} "
          f"names={fn} {'OK' if ok else 'BAD'}")
if os.path.exists(tmp):
    shutil.rmtree(tmp)
os.makedirs(tmp)
for f in ('assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md'):
    shutil.copy(os.path.join(P, f), tmp)
shutil.copytree(ch, os.path.join(tmp, 'chapters'))
new = dict(alltext)
for p in ps:
    t = new[p['file']]
    n = t.count(p['old'])
    if n != 1:
        print('APPLY FAIL', p['id'], 'occurrences at application time:', n); bad += 1; continue
    new[p['file']] = t.replace(p['old'], p['new'], 1)
for f, t in new.items():
    if t != alltext[f]:
        open(os.path.join(tmp, 'chapters', f), 'w', encoding='utf-8').write(t)
        old_lines = set(alltext[f].split('\n'))
        long = [(i, len(l)) for i, l in enumerate(t.split('\n'), 1) if l not in old_lines and len(l) > 120]
        print(f'{f}: changed; touched lines over 120 chars: {long}')
print(f'{pf}: {len(ps)} patches, {bad} bad')
sys.exit(1 if bad else 0)
