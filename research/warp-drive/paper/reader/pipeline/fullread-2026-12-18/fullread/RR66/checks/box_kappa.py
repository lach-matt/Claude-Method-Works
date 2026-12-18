"""kappa(b) by the rules (endpoint intervals, box.py's evaluate) for a few sub-boxes of Pi* (first kind), compared with
the integers of sec:tab-d-boxes (i), to test the preamble's statement that on the boxes of the first kind a printed
integer exceeds the smallest one by at most ten units.

Run after check_lambda.py (cache): nice -n 19 python3 box_kappa.py
"""
import re, sys, math
from fractions import Fraction as Fr
from mpmath import iv, mpf
import core, parse, box

KIND = 1
D = core.load(7)
lam = core.lambdas(D)
H = (Fr(1, 128), Fr(1, 128), Fr(1, 256))
g6 = core.multis(0, 6); g5 = core.multis(0, 5)


def table_i():
    L = parse.lines()
    start = next(i for i in range(13689, 16116) if L[i - 1].strip() == '(i) The box Π*.')
    rows = {}
    for i in range(start + 1, 16116):
        s = L[i - 1]
        m = re.match(r'^\s*(\d+)\s+(\d+):\s+(.*)$', s)
        if not m:
            if s.strip().startswith('(ii)'):
                break
            continue
        rows.setdefault((int(m.group(1)), int(m.group(2))), []).extend(int(t) for t in m.group(3).split())
    return rows


def kappa(ijk):
    i, j, k = ijk
    C = (Fr(-1, 2) + Fr(2 * i + 1, 128), Fr(-1, 2) + Fr(2 * j + 1, 128), Fr(2 * k + 1, 256))
    Fc = {}
    rad = {g: core.radius(C, g) for g in g6}
    for F in core.FIELDS:
        vals = core.centre_values(D[(KIND, F)], C, g6)
        for g in g6:
            Fc[(F, g)] = vals[g]
    def mJ(F, g):
        return abs(Fc[(F, g)]) + rad[g]
    def enl(F, g):
        e = Fr(0)
        for d in range(3):
            gd = list(g); gd[d] += 1
            e += (g[d] + 1) * mJ(F, tuple(gd)) * H[d]
        for d in range(3):
            for d2 in range(3):
                gg = list(g); gg[d] += 1; gg[d2] += 1
                e += Fr(1, 2) * (g[d] + 1) * (g[d2] + (d == d2) + 1) * lam[(KIND, F, tuple(gg))][1] * H[d] * H[d2]
        return e
    E = {(F, g): enl(F, g) for F in core.FIELDS for g in g5}
    I, lo, hi = box.I, box.lo, box.hi
    at_c = lambda F, g: iv.mpf([lo(I(Fc[(F, g)] - rad[g])), hi(I(Fc[(F, g)] + rad[g]))])
    on_b = lambda F, g: iv.mpf([lo(I(Fc[(F, g)] - rad[g] - E[(F, g)])), hi(I(Fc[(F, g)] + rad[g] + E[(F, g)]))])
    Qc = box.evaluate(at_c, I(C[2]), I(C[0]))
    Qb = box.evaluate(on_b, iv.mpf([lo(I(C[2] - H[2])), hi(I(C[2] + H[2]))]),
                      iv.mpf([lo(I(C[0] - H[0])), hi(I(C[0] + H[0]))]))
    out = {}
    for ab in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22'):
        s = mpf(0)
        for a in box.MI:
            hq = H[0] ** a[0] * H[1] ** a[1] * H[2] ** a[2]
            ha = mpf(hq.numerator) / hq.denominator
            v = (Qc if sum(a) <= 2 else Qb)['f_' + ab].c[box.IDX[a]]
            s += max(abs(lo(v)), abs(hi(v))) * ha
        out[ab] = s
    Rlo = lo(on_b('R', (0, 0, 0)))
    return out, Rlo


if __name__ == '__main__':
    rows = table_i()
    boxes = [(0, 31, 0), (0, 30, 0), (0, 31, 1), (1, 31, 0), (0, 0, 0), (31, 31, 31), (31, 0, 0), (0, 0, 31),
             (15, 15, 15), (31, 31, 0), (0, 31, 31), (31, 0, 31), (7, 23, 11), (24, 5, 20)]
    if len(sys.argv) > 1:
        boxes = [tuple(int(t) for t in a.split(',')) for a in sys.argv[1:]]
    for b in boxes:
        ks, Rlo = kappa(b)
        kab = max(ks, key=ks.get)
        kv = ks[kab]
        smallest = math.ceil(kv * 10 ** 6)
        printed = rows[(b[0], b[1])][b[2]]
        print('box %-12s kappa = %.5e (f_%s)  smallest %d  printed %d  excess %d   R on box >= %.4f' % (
            b, float(kv), kab, smallest, printed, printed - smallest, float(Rlo)), flush=True)
