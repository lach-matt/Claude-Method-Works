"""Spot check, on boxes of the second kind in Pi_1 and Pi_4 (rational boxes), of the preamble's statement that the
printed integers of sec:tab-d-boxes (ii) are the smallest v with kappa(b) <= v 1e-6 (rules of Chapter 57).

Run after check_lambda.py: nice -n 19 python3 spot_boxes.py
"""
import math, re
from fractions import Fraction as Fr
from mpmath import iv, mpf, mp
import core, parse, box

iv.prec = 200; mp.prec = 200
D = core.load(7)
lam = core.lambdas(D)
g6 = core.multis(0, 6); g5 = core.multis(0, 5)
L = parse.lines()
I, lo, hi = box.I, box.lo, box.hi


def kappa(kind, C, H):
    Fc = {}
    rad = {g: core.radius(C, g) for g in g6}
    for F in core.FIELDS:
        vals = core.centre_values(D[(kind, F)], C, g6)
        for g in g6:
            Fc[(F, g)] = vals[g]
    mJ = lambda F, g: abs(Fc[(F, g)]) + rad[g]
    def enl(F, g):
        e = Fr(0)
        for dd in range(3):
            gd = list(g); gd[dd] += 1
            e += (g[dd] + 1) * mJ(F, tuple(gd)) * H[dd]
        for dd in range(3):
            for d2 in range(3):
                gg = list(g); gg[dd] += 1; gg[d2] += 1
                e += Fr(1, 2) * (g[dd] + 1) * (g[d2] + (dd == d2) + 1) * lam[(kind, F, tuple(gg))][1] * H[dd] * H[d2]
        return e
    E = {(F, g): enl(F, g) for F in core.FIELDS for g in g5}
    at_c = lambda F, g: iv.mpf([lo(I(Fc[(F, g)] - rad[g])), hi(I(Fc[(F, g)] + rad[g]))])
    on_b = lambda F, g: iv.mpf([lo(I(Fc[(F, g)] - rad[g] - E[(F, g)])), hi(I(Fc[(F, g)] + rad[g] + E[(F, g)]))])
    Qc = box.evaluate(at_c, I(C[2]), I(C[0]))
    Qb = box.evaluate(on_b, iv.mpf([lo(I(C[2] - H[2])), hi(I(C[2] + H[2]))]),
                      iv.mpf([lo(I(C[0] - H[0])), hi(I(C[0] + H[0]))]))
    best = (mpf(0), None)
    for ab in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22'):
        s = mpf(0)
        for a in box.MI:
            hq = H[0] ** a[0] * H[1] ** a[1] * H[2] ** a[2]
            v = (Qc if sum(a) <= 2 else Qb)['f_' + ab].c[box.IDX[a]]
            s += max(abs(lo(v)), abs(hi(v))) * mpf(hq.numerator) / hq.denominator
        if s > best[0]:
            best = (s, ab)
    return best, lo(on_b('R', (0, 0, 0)))


def table_ii():
    i0 = next(i for i in range(15700, 16116) if L[i - 1].strip() == '(ii) The boxes Π₁, …, Π₄.')
    out = {}
    cur = None
    for i in range(i0 + 1, 16116):
        s = L[i - 1]
        m = re.match(r'^Π(.), (\d+)³ sub-boxes:$', s.strip())
        if m:
            cur = {'₁': 1, '₂': 2, '₃': 3, '₄': 4}[m.group(1)]
            out[cur] = {}
            continue
        m = re.match(r'^\s*(\d+)\s+(\d+):\s+(.*)$', s)
        if m and cur:
            out[cur][(int(m.group(1)), int(m.group(2)))] = [int(t) for t in m.group(3).split()]
    return out


T = table_ii()
for P, n in ((1, 8), (2, 4), (3, 4), (4, 16)):
    assert len(T[P]) == n * n and all(len(v) == n for v in T[P].values())
    vals = [(v, i, j, k) for (i, j), row in T[P].items() for k, v in enumerate(row)]
    print('Pi_%d: %d boxes, max entry %s' % (P, len(vals), max(vals)))


def geo(P, i, j, k):
    if P == 1:
        lo3 = (Fr(-31, 32), Fr(15, 16), Fr(-21, 32)); w = (Fr(1, 256), Fr(1, 256), Fr(1, 512))
    else:
        lo3 = (Fr(-1, 2), Fr(3, 8), Fr(5, 8)); w = (Fr(1, 128), Fr(1, 128), Fr(1, 256))
    C = tuple(lo3[dd] + (idx + Fr(1, 2)) * w[dd] for dd, idx in enumerate((i, j, k)))
    H = tuple(x / 2 for x in w)
    return C, H


sel = {1: [None, (0, 0, 0), (7, 7, 7), (3, 5, 2)], 4: [None, (0, 0, 0), (15, 15, 15), (8, 3, 12)]}
for P, lst in sel.items():
    for b in lst:
        if b is None:
            vals = [(v, i, j, k) for (i, j), row in T[P].items() for k, v in enumerate(row)]
            b = max(vals)[1:]
        C, H = geo(P, *b)
        (kv, ab), Rlo = kappa(2, C, H)
        sm = int(mp.ceil(kv * 10 ** 6))
        pr = T[P][(b[0], b[1])][b[2]]
        print('Pi_%d box %-12s kappa %.5e (f_%s) smallest %d printed %d %s  R on box >= %.4f' % (
            P, b, float(kv), ab, sm, pr, 'OK' if sm == pr else 'DIFF', float(Rlo)), flush=True)
