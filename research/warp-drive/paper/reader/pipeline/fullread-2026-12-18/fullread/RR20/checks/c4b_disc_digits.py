#!/usr/bin/env python3
"""RR20 check 4b: leading digits of D(n), D(n+1) and the four positive roots of D to the printed digits (mpmath 80
digits, bisection on the exact integer polynomial)."""
import re
import mpmath as mp
mp.mp.dps = 80
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
txt = open(TAB, encoding='utf-8').read().split('\n')
co = {}; cur = None
for ln in txt[2268:2286]:
    m = re.match(r'^𝔡_(\d) = ([−0-9 ]+)$', ln.strip())
    if m:
        cur = m.group(1); co[cur] = m.group(2)
    elif cur:
        co[cur] += ln.strip()
D = [int(co[str(j)].replace(' ', '').replace('−', '-')) for j in range(10)]
ev = lambda t: sum(D[j]*t**j for j in range(10))
for n in (18656, 214373184, 2354423533873, 24600231683951):
    a, b = ev(n), ev(n + 1)
    print(n, mp.nstr(mp.mpf(a), 8), mp.nstr(mp.mpf(b), 8))
    lo, hi = mp.mpf(n), mp.mpf(n + 1)
    evm = lambda t: sum(D[j]*t**j for j in range(10))
    for _ in range(200):
        mid = (lo + hi)/2
        if (evm(mid) > 0) == (evm(lo) > 0):
            lo = mid
        else:
            hi = mid
    print('   root', mp.nstr(lo, 25))
