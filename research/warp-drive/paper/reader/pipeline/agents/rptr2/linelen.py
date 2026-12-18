import sys, os
sys.path.insert(0, '.')
import assemble as a
ch = a.load()
n, l, p1 = a.number(ch)
f, c, o, p2 = a.resolve(n, l)
src = []
for fname, lines in ch:
    for i, ln in enumerate(lines, 1):
        src.append((fname, i, ln))
assert len(src) == len(f)
tr = open('proofs/P-TR.md', encoding='utf-8').read().split('\n')
trset = set(x for x in tr if x.strip())
long = [(s, r) for s, r in zip(src, f) if len(r) > 121]
print('lines >121 after resolution:', len(long))
for (fn, i, ln), r in long:
    print(fn, i, len(r), 'FROM-P-TR' if ln in trset else '', r[:80])
# max length among lines originating from P-TR
mx = max((len(r), fn, i) for (fn, i, ln), r in zip(src, f) if ln in trset)
print('max resolved length of P-TR lines:', mx)
# where is sec:tr numbered
for k in ['sec:tr','thm:tr-transfer','eq:tr-split','prop:tr-mu-small','rem:tr-scope','def:tr-excess']:
    print(k, l[k])
