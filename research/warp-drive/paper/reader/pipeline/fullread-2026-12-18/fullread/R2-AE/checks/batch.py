#!/usr/bin/env python3
"""Exact (300-bit interval, thin x) recomputation of the entries whose value in the referee's float64 run lies just
above an integer, i.e. the entries where an inflated enclosure could have hidden a printed integer one unit above the
smallest.  Also re-does (3, 9, 27).  Reads the referee's saved output only to choose the entries; every value printed
here is computed by entry.py's rules.

Usage: python3.13 batch.py   (needs numpy for the referee pickle; mpmath)
"""
import sys, os, pickle, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from mpmath import mp
import entry

TAB = entry.TAB
RR = '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR67/work/points_out.pkl'
OUT = '/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AE/work/batch_out.tsv'


def printed():
    L = open(TAB, encoding='utf-8').read().split('\n')
    i1 = L.index('*First kind (u = 10⁻⁵).*')
    i2 = L.index('*Second kind (u = 10⁻⁷).*')
    out = {}
    for kind, start in ((1, i1), (2, i2)):
        A = np.zeros((24, 24, 28), dtype=int)
        k = start + 1
        n = 0
        while n < 576:
            s = L[k]
            k += 1
            if not s.strip():
                continue
            head, rest = s.split(':')
            p, q = map(int, head.split())
            vals = list(map(int, rest.split()))
            assert len(vals) == 28 and (p, q) == divmod(n, 24), (p, q, n)
            A[p, q] = vals
            n += 1
        out[kind] = A
    return out


def main():
    PR = printed()
    P = pickle.load(open(RR, 'rb'))['out']
    U = {1: 1e-5, 2: 1e-7}
    TH = {1: 1e-3, 2: 5e-3}
    cand = []
    for kind in (1, 2):
        mag = np.maximum(np.abs(P[kind]['lo']), np.abs(P[kind]['hi'])).max(axis=0) / U[kind]
        frac = mag - np.floor(mag)
        for p, q, r in np.argwhere(frac < TH[kind]):
            cand.append((kind, int(p), int(q), int(r), float(mag[p, q, r])))
    Z = {}
    for kind in (1, 2):
        cache = '/tmp/claude-0/s/973586964190/scratchpad/fullread/R2-AE/work/Z%d.pkl' % kind
        if os.path.exists(cache):
            Z[kind] = pickle.load(open(cache, 'rb'))
        else:
            Z[kind] = entry.parse(kind)
            pickle.dump(Z[kind], open(cache, 'wb'))
    rows = []
    bad = 0
    with open(OUT, 'w') as fo:
        fo.write('kind\tp\tq\tr\tfloat_ratio\texact_ratio\texact_smallest\tprinted\tagree\n')
        for kind, p, q, r, fr in cand:
            t, sg, x = entry.point(p, q, r)
            J = entry.enclosures(Z[kind], t, sg, x)
            f, _ = entry.evaluate(J, t, x)
            ex = max(max(abs(entry.lo_(I)), abs(entry.hi_(I))) for I in f.values()) / U[kind]
            v = int(mp.ceil(ex))
            ok = (v == PR[kind][p, q, r])
            bad += (not ok)
            line = '%d\t%d\t%d\t%d\t%.7f\t%s\t%d\t%d\t%s' % (kind, p, q, r, fr, mp.nstr(ex, 10), v, PR[kind][p, q, r], ok)
            print(line, flush=True)
            fo.write(line + '\n')
    print('candidates', len(cand), 'disagreements with the printed table', bad)


if __name__ == '__main__':
    main()
