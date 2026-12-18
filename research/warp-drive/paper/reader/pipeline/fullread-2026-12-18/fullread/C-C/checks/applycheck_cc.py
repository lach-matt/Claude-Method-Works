#!/usr/bin/env python3
"""C-C (copied from R2-C applycheck_c.py, md5 be1d5814, unchanged logic): check a unit's patch list and apply it to a temporary copy of the reader's edition (never to P itself).

usage: applycheck_c.py PATCHES.json TMPDIR
Per patch: the file field is normalised (a leading 'chapters/' is dropped); old occurs exactly once in the chapter as it
stands in P; every new line is at most 120 characters; new carries no file name, extension, path, backtick or
program-like token; every [[label]] in new is defined by some {#label} in the chapters.
Then copies assemble.py, lint.py, OUTLINE.md, STYLE.md and chapters/ into TMPDIR and applies the patches in order
(each old must still occur exactly once when applied), and prints every line of the result that is not in the
original file, with its length. The caller then runs assemble.py --check and lint.py --chapters inside TMPDIR.
Exit 1 on any failure."""
import json, os, re, shutil, sys

P = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
pf, tmp = sys.argv[1], sys.argv[2]
ps = json.load(open(pf, encoding='utf-8'))
ch = os.path.join(P, 'chapters')
alltext = {f: open(os.path.join(ch, f), encoding='utf-8').read() for f in os.listdir(ch) if f.endswith('.md')}
labels = set()
for t in alltext.values():
    labels |= set(re.findall(r'\{#([a-z]+:[a-z0-9\-]+)\}', t))
FN = re.compile(r'[A-Za-z0-9_\-]+\.(py|md|tsv|csv|json|out|txt|sh|mjs|html|pdf|tgz|zip)\b|`|\\|/[A-Za-z]+/|'
                r'\b(def|import|print|lambda|return)\b|==|\(\)')
bad = 0
for p in ps:
    f = p['file'][len('chapters/'):] if p['file'].startswith('chapters/') else p['file']
    t = alltext[f]
    n = t.count(p['old'])
    lens = [len(l) for l in p['new'].split('\n')]
    refs = re.findall(r'\[\[([a-zA-Z]+:[a-z0-9_\-]+)\]\]', p['new'])
    unres = [r for r in refs if r not in labels]
    fn = [m.group(0) for m in FN.finditer(re.sub(r'\[\[[^\]]*\]\]', '', p['new']))]  # labels are not code
    ok = n == 1 and max(lens) <= 120 and not unres and not fn
    bad += not ok
    print(f"{p['id']:11} {f:26} occ={n} maxlen={max(lens)} refs={refs} unresolved={unres} names={fn} "
          f"{'OK' if ok else 'BAD'}")
if os.path.exists(tmp):
    shutil.rmtree(tmp)
os.makedirs(tmp)
for f in ('assemble.py', 'lint.py', 'OUTLINE.md', 'STYLE.md'):
    shutil.copy(os.path.join(P, f), tmp)
shutil.copytree(ch, os.path.join(tmp, 'chapters'), ignore=shutil.ignore_patterns('__pycache__'))
new = dict(alltext)
for p in ps:
    f = p['file'][len('chapters/'):] if p['file'].startswith('chapters/') else p['file']
    n = new[f].count(p['old'])
    if n != 1:
        print('APPLY FAIL', p['id'], 'occurrences at application time:', n)
        bad += 1
        continue
    new[f] = new[f].replace(p['old'], p['new'], 1)
for f, t in sorted(new.items()):
    if t != alltext[f]:
        open(os.path.join(tmp, 'chapters', f), 'w', encoding='utf-8').write(t)
        old_lines = set(alltext[f].split('\n'))
        print(f'--- {f}: lines of the patched file not in the original')
        for i, l in enumerate(t.split('\n'), 1):
            if l not in old_lines:
                flag = '' if len(l) <= 120 else '  OVER 120'
                print(f'{i:5d} {len(l):4d} {l}{flag}')
                bad += len(l) > 120
print(f'{pf}: {len(ps)} patches, {bad} bad')
sys.exit(1 if bad else 0)
