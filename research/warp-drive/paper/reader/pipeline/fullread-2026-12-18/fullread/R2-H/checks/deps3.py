#!/usr/bin/env python3
"""R2-H: transitive closure, inside Ch 32 (40-s21) and the earlier chapters back to Ch 30 (38a), of the results that
the given blocks cite; prints every reference met to Ch 30 (38a) or Ch 36 (44) and every mention of (P1)-(P6).
Item-level granularity is lost (a citation of (a) pulls in the whole block), so hits are candidates to read by hand.
Usage: python3 deps3.py label ..."""
import sys, re
sys.path.insert(0, '.')
from deps import block, where, order
C = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
U = '40-s21-parameters.md'
S30, S36 = '38a-s25a-base-points.md', '44-s25-base-points.md'
seen, todo = set(), list(sys.argv[1:])
while todo:
    lab = todo.pop()
    if lab in seen or lab not in block:
        continue
    seen.add(lab)
    f, a, b, refs = block[lab]
    for n, r in refs:
        if r in where and where[r][0] == U and r not in seen:
            todo.append(r)
hits = {}
for lab in sorted(seen, key=lambda k: block[k][1]):
    f, a, b, refs = block[lab]
    L = open(f'{C}/{f}', encoding='utf-8').read().split('\n')
    out = [f'line {n}: {r} ({where[r][0]})' for n, r in refs if r in where and where[r][0] in (S30, S36)]
    out += [f'line {j+1}: {m.group(0)}' for j in range(a - 1, b) for m in re.finditer(r'\(P[1-6]\)', L[j])]
    if out:
        hits[lab] = sorted(set(out))
print('closure size (Ch 32 blocks reached):', len(seen))
for lab, o in hits.items():
    print('==', lab, block[lab][1], '-', block[lab][2]); [print('   ', x) for x in o]
