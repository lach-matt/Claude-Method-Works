#!/usr/bin/env python3
"""R2-H: for given labels, print every reference inside their blocks to labels of chapters 30 (38a) and later,
and mentions of (P1)-(P6). Usage: python3 deps2.py label ..."""
import sys, re
sys.path.insert(0, '.')
from deps import block, where, order, files
REF = re.compile(r'\[\[([a-z]+:[a-z0-9_\-]+)\]\]')
C = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters'
o38a = order['38a-s25a-base-points.md']
for lab in sys.argv[1:]:
    f, a, b, refs = block[lab]
    L = open(f'{C}/{f}', encoding='utf-8').read().split('\n')
    print(f'== {lab} [{f}:{a}-{b}]')
    for n, r in refs:
        if r in where and order[where[r][0]] >= o38a and where[r][0] != f:
            print(f'   line {n}: {r} -> {where[r][0]}:{where[r][1]}')
        elif r in where and where[r][0] == f and r != lab:
            pass
    for j in range(a - 1, b):
        for m in re.finditer(r'\(P[1-6]\)', L[j]):
            print(f'   line {j+1}: mentions {m.group(0)}')
