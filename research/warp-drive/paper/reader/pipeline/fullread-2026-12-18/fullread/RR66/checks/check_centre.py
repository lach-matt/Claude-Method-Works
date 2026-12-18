"""Parts (a) and (c) of sec:tab-d-worked (96-tables.md): the intervals J^F_gamma(c), |gamma| <= 6, at the centre
c = (-63/128, -1/128, 1/256), first kind, and the enlargements of lem:tl5-field-box for |gamma| <= 5 on the box with
half-widths h = (1/128, 1/128, 1/256). Exact rational arithmetic throughout.

Run: python3 check_centre.py     (writes cache_centre.pkl used by box.py)
"""
import os, pickle, re
from fractions import Fraction as Fr
import core, parse

C = (Fr(-63, 128), Fr(-1, 128), Fr(1, 256))
H = (Fr(1, 128), Fr(1, 128), Fr(1, 256))
KIND = 1

D = core.load(7)
lam = core.lambdas(D)
g6 = core.multis(0, 6)
g5 = core.multis(0, 5)
assert len(g6) == 84 and len(g5) == 56

Fc = {}
rad = {g: core.radius(C, g) for g in g6}
for F in core.FIELDS:
    vals = core.centre_values(D[(KIND, F)], C, g6)
    for g in g6:
        Fc[(F, g)] = vals[g]


def maxabsJ(F, g):
    return abs(Fc[(F, g)]) + rad[g]


def enlargement(F, g):
    e = Fr(0)
    for d in range(3):
        gd = list(g); gd[d] += 1
        e += (g[d] + 1) * maxabsJ(F, tuple(gd)) * H[d]
    for d in range(3):
        for d2 in range(3):
            gg = list(g); gg[d] += 1; gg[d2] += 1
            e += Fr(1, 2) * (g[d] + 1) * (g[d2] + (1 if d == d2 else 0) + 1) * lam[(KIND, F, tuple(gg))][1] * H[d] * H[d2]
    return e


enl = {(F, g): enlargement(F, g) for F in core.FIELDS for g in g5}

# ---- parse the printed (a) and (c)
L = parse.lines()
ia = next(i for i, s in enumerate(L) if s.startswith('*(a) The fields at c:*'))
ib = next(i for i, s in enumerate(L) if s.startswith('*(b) The constants'))
ic = next(i for i, s in enumerate(L) if s.startswith('*(c) The fields on'))
idd = next(i for i, s in enumerate(L) if s.startswith('*(d) The jets of f_ll'))


def blocks(i0, i1):
    out = {}
    F = None
    for s in L[i0:i1]:
        s = s.strip()
        if not s or s.startswith('*'):
            continue
        if s[:2] in ('R:', 'm:', 'n:', 'W:', 's:'):
            F = s[0]
            out[F] = s[2:]
        elif F:
            out[F] += ' ' + s
    return out


pa = blocks(ia + 1, ib)
pc = blocks(ic + 2, idd)
bad = 0
worst = []
for F in core.FIELDS:
    pairs = re.findall(r'(\S+) ± (\S+)', pa[F])
    assert len(pairs) == 84, (F, len(pairs))
    for g, (v, r) in zip(g6, pairs):
        v = parse.num(v); r = parse.num(r)
        lo = Fc[(F, g)] - rad[g]; hi = Fc[(F, g)] + rad[g]
        ok = (v - r <= lo) and (hi <= v + r)
        slack = min(lo - (v - r), (v + r) - hi)
        worst.append((float(slack / r) if r else 0, F, g))
        if not ok:
            bad += 1
            print('(a) NOT CONTAINED', F, g, 'printed', float(v), float(r), 'exact', float(Fc[(F, g)]), float(rad[g]))
print('(a): 420 intervals J^F_gamma(c) checked, not contained:', bad)
worst.sort()
print('   smallest slack/printed radius:', worst[:3])
print('   largest r_gamma(c):', float(max(rad.values())), ' at', max(rad, key=rad.get))

bad = 0
ratios = []
for F in core.FIELDS:
    toks = pc[F].split()
    assert len(toks) == 56, (F, len(toks))
    for g, t in zip(g5, toks):
        p = parse.num(t)
        e = enl[(F, g)]
        r2 = core.round_up_sig(e, 2)
        ratios.append((float(p / e), F, g))
        if p != r2:
            bad += 1
            print('(c) printed', t, 'exact enlargement', float(e), 'rounded up to two digits', float(r2), F, g)
print('(c): 280 enlargements checked, printed != exact rounded up to 2 digits:', bad)
ratios.sort()
print('   printed/exact ratio min, max:', ratios[0], ratios[-1])

pickle.dump({'Fc': Fc, 'rad': rad, 'enl': enl, 'lam': {k: v[1] for k, v in lam.items() if k[0] == KIND}},
            open(os.path.join(core.HERE, 'cache_centre.pkl'), 'wb'))
