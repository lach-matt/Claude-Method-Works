import sys, os, shutil, subprocess, hashlib
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from texts import ENTRIES, D3
REPO = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader'
SCR = os.path.dirname(os.path.abspath(__file__))
ch = {}
def lines(f):
    if f not in ch:
        ch[f] = open(os.path.join(REPO, 'chapters', f), encoding='utf-8').read().split('\n')
    return ch[f]
L71 = lines('71-explicit-constants.md')
# assemble T3
head, tail = D3.split('*The part Λ_ℬ.* As in [[thm:is-gap]], the targets are\n')
retyped = tail.rstrip('\n').split('\n')
# retyped: lines 3732..3735 (HEAD) verbatim, then new 3736
for k, ln in enumerate(retyped[:4]):
    assert ln == L71[3731 + k], (k, ln, L71[3731 + k])
new3 = head + '*The part Λ_ℬ.* As in [[thm:is-gap]], the targets are\n' + '\n'.join(retyped) + '\n' + '\n'.join(L71[3736:3749])
# review n1: the order of the two sums
n1o = 'the sums with and without λ_♯ + 1 + δ′₁ and λ_♯ + 1 + δ₂ give'
assert new3.count(n1o) == 1
new3 = new3.replace(n1o, 'the sums without and with λ_♯ + 1 + δ′₁ and λ_♯ + 1 + δ₂ give')
out = []
for (tid, title, f, a, b, new) in ENTRIES:
    if new is None:
        new = new3
    old = '\n'.join(lines(f)[a-1:b])
    out.append((tid, title, f, a, b, old, new.rstrip('\n')))
# checks
bad = []
for (tid, title, f, a, b, old, new) in out:
    for i, ln in enumerate(new.split('\n')):
        if len(ln) > 121: bad.append((tid, i, len(ln), ln[:60]))
        if i > 0 and ln[:2] in ('+ ', '- ', '* ', '> ') or ln.startswith('#') or ln.startswith('=') or ln.startswith('|'):
            bad.append((tid, i, 'start', ln[:40]))
print('line problems:', bad)
# apply to scratch copy (from the bottom up per file)
dst = os.path.join(SCR, 'repo')
if os.path.exists(dst): shutil.rmtree(dst)
shutil.copytree(REPO, dst, ignore=shutil.ignore_patterns('PAPER.md', 'build', 'render', '__pycache__'))
for f in set(e[2] for e in out):
    L = list(lines(f))
    for (tid, title, ff, a, b, old, new) in sorted([e for e in out if e[2] == f], key=lambda e: -e[3]):
        assert '\n'.join(L[a-1:b]) == old
        L[a-1:b] = new.split('\n')
    open(os.path.join(dst, 'chapters', f), 'w', encoding='utf-8').write('\n'.join(L))
import pickle
pickle.dump(out, open(os.path.join(SCR, 'entries.pkl'), 'wb'))
