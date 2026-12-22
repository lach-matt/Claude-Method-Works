"""RR22 checks: the window table (def:iii-g2-table-1-1) against the root ranges and class ranges (exact rationals).
Run: python3 table.py"""
from fractions import Fraction as Fr

# Ranges (lem:iii-d-4-1, 0 < z <= 1/2): iota_(sl,l+j) in (l+j, l+j+1/4); iota_(s0,2) in (2, 2+z/3]
z = Fr(1, 2)
def rng_cls(l, j):           # L-hat root 2 - iota_(sl,l+j)
    return (2 - (l + j) - Fr(1, 4), 2 - (l + j))
rows = {
    1: dict(mu=(0, 0), m0=3, k=2, kind='int'),
    2: dict(mu=(0, 0), m0=3, k=2, kind='int', K=('sl', 2)),
    3: dict(mu=(-1, -1), m0=4, k=3, kind='s1'),
    4: dict(mu=(-1, -1), m0=3, k=2, kind='v1'),
    5: dict(mu=(-1, -1), m0=2, k=1, kind='int', K=[('sl', 3), ('vl', 2)]),
    6: dict(mu=(-2, -2), m0=1, k=0, kind='int', K=[('sl', 4), ('vl', 3)]),
    7: dict(mu=(-2, -2), m0=0, k=0, kind='int'),
    8: dict(mu=(-z/3, 0), m0=2, k=2, kind='cls'),
    9: dict(mu=rng_cls(1, 1), m0=2, k=2, kind='cls'),
    10: dict(mu=rng_cls(2, 1), m0=2, k=1, kind='cls'),
    11: dict(mu=rng_cls(2, 2), m0=2, k=0, kind='cls'),
}
assert rng_cls(1, 1) == (Fr(-1, 4), 0)
assert rng_cls(2, 1) == (Fr(-5, 4), -1) and rng_cls(1, 2) == (Fr(-5, 4), -1)
assert rng_cls(2, 2) == (Fr(-9, 4), -2) and rng_cls(3, 1) == (Fr(-9, 4), -2)
print('OK  class-root ranges (-1/4,0), (-5/4,-1), (-9/4,-2) and s0 root in [-z/3, 0)')

# class ranges K of prop:np-10-30 (iv): mu_s0 K=2; mu_(l,0), mu_(l,1), l=1,2,3: K=2; 1-l (sl, 2<=l<=5): K=5-l; -l (vl, 2<=l<=4): K=4-l
def K_cls(t, l):
    return {'sl': 5 - l, 'vl': 4 - l}[t]
assert K_cls('sl', 2) == rows[2]['m0']
assert K_cls('sl', 3) == rows[5]['m0'] and K_cls('vl', 2) == rows[5]['m0']
assert K_cls('sl', 4) == rows[6]['m0'] and K_cls('vl', 3) == rows[6]['m0']
assert all(rows[r]['m0'] == 2 for r in (8, 9, 10, 11))
print('OK  m_0 of rows 2, 5, 6, 8-11 equal the class ranges K of the no-resonance proposition')

# k_mu >= 2 + mu (upper end of the mu-range), k_mu <= m_0
for r, d in rows.items():
    lo, hi = d['mu']
    if d['kind'] in ('s1', 'v1'):
        continue
    assert d['k'] >= 2 + hi, r
    assert d['k'] <= d['m0'], r
# s1: order kappa + k with k = 3; v1: kappa + k + 1 with k = 2: both kappa + 3
assert rows[3]['k'] == 3 and rows[4]['k'] + 1 == 3
assert rows[3]['k'] <= rows[3]['m0'] and rows[4]['k'] <= rows[4]['m0']
print('OK  k_mu >= 2 + mu, k_mu <= m_0 in every row; s1/v1 reach kappa + 3')
# -mu + k_mu - 1 >= 1 > ell_K - 2 (ell_K < 3)
for r, d in rows.items():
    if d['kind'] in ('s1', 'v1'):
        continue
    assert -d['mu'][1] + d['k'] - 1 >= 1
print('OK  -mu + k_mu - 1 >= 1 > ell_K - 2')

# window arithmetic: ell_K(k0) <= 4 + eps_K - kappa_sharp < 3 when eps_K < delta_sharp = kappa_sharp - 3/2
for ds in (Fr(1, 100), Fr(1, 5), Fr(1, 4)):
    ks = Fr(3, 2) + ds
    eK = ds - Fr(1, 10**6)
    assert 4 + eK - ks < 3
# Without (C5): ell_K <= 4 + eps_K - Re k0 < 2 + 2 gamma_C v_C iff Re k0 > 2 - 2 gamma_C v_C + eps_K
print('OK  window arithmetic 4 + eps_K - kappa_sharp < 3')
# z_Upsilon/3 <= 1/6 < 1/4: row 8 inside (-1/4, 0)
assert z/3 < Fr(1, 4)
print('OK  row 8 range [-z/3, 0) inside (-1/4, 0) for z <= 1/2')
