"""RR53 check c02: the one-harmonic rows of Q and q used in lem:edge-next-family, step (3).

Derives, from the seed metric g0 = -F dv^2 + 2 dv dr + r^2 gamma (F = 1 - mu0/r^2, gamma the unit S^3 in
Hopf coordinates), the operators R_X(h) = -(1/2) box h + W(h), W(h)_mn = -R_m^a_n^b h_ab, and
D_X(h) = div h - (1/2) d tr h on a v-independent tensor of the one-harmonic form
[f_vv, f_vr, f_rr; f_v, f_r; f_P, f_S], and compares with the rows printed in the chapter (mu0 = 1).
Also checks the curvature components listed in step (2).  Writes the general rows (mu0 = m^2) to
c02_rows.txt for use by c03.  Runs with sympy 1.14.
"""
import sympy as sp
import pickle, os

def simp(e):
    return sp.simplify(sp.expand_trig(sp.simplify(e)))


v, r, th, p1, p2 = sp.symbols('v r theta phi1 phi2')
m = sp.symbols('m', positive=True)   # mu0 = m^2
k = sp.symbols('k')
X = [v, r, th, p1, p2]
mu0 = m**2
F = 1 - mu0/r**2
c, s = sp.cos(th), sp.sin(th)
g = sp.zeros(5, 5)
g[0, 0] = -F; g[0, 1] = g[1, 0] = 1
g[2, 2] = r**2; g[3, 3] = r**2*c**2; g[4, 4] = r**2*s**2
gi = simp(g.inv())

Gam = [[[simp(sum(gi[a, d]*(sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
                       for d in range(5))/2) for cc in range(5)] for b in range(5)] for a in range(5)]
# Gam[a][b][c] = Gamma^a_bc

# Riemann R^a_bcd = d_c Gam^a_db - d_d Gam^a_cb + Gam^a_ce Gam^e_db - Gam^a_de Gam^e_cb
def Riem_up(a, b, cc, d):
    e = sp.diff(Gam[a][d][b], X[cc]) - sp.diff(Gam[a][cc][b], X[d])
    e += sum(Gam[a][cc][x]*Gam[x][d][b] - Gam[a][d][x]*Gam[x][cc][b] for x in range(5))
    return e
Rdn = {}
for a in range(5):
    for b in range(5):
        for cc in range(5):
            for d in range(5):
                Rdn[(a, b, cc, d)] = simp(sum(g[a, x]*Riem_up(x, b, cc, d) for x in range(5)))

gam = sp.diag(1, c**2, s**2)
print('curvature checks (mu0 = m^2):')
print('  R_vrvr + 3 mu0/r^4 =', simp(Rdn[(0, 1, 0, 1)] + 3*mu0/r**4))
ok = True
# printed list (mu0 = 1): R_vAvB = F gamma_AB / r^2, R_vArB = -gamma_AB / r^2, R_ABCD = gamma gamma - gamma gamma
for A in range(3):
    for B in range(3):
        d1 = simp((Rdn[(0, A+2, 0, B+2)] - F*gam[A, B]/r**2).subs(m, 1))
        d2 = simp((Rdn[(0, A+2, 1, B+2)] + gam[A, B]/r**2).subs(m, 1))
        if d1 != 0 or d2 != 0:
            ok = False; print('  mismatch at', A, B, d1, d2)
for A in range(3):
    for B in range(3):
        for C in range(3):
            for D in range(3):
                d3 = simp((Rdn[(A+2, B+2, C+2, D+2)] - (gam[A, C]*gam[B, D] - gam[A, D]*gam[B, C])).subs(m, 1))
                if d3 != 0:
                    ok = False; print('  R_ABCD mismatch', A, B, C, D, d3)
# other components with mixed indices should vanish except the listed ones and symmetries
print('  vAvB, vArB, ABCD as printed (mu0=1):', ok)

# the one-harmonic tensor
Y = sp.Function('Y')(th)
fvv, fvr, frr, fv, fr, fP, fS = [sp.Function(n)(r) for n in ('fvv', 'fvr', 'frr', 'fv', 'fr', 'fP', 'fS')]
Yp = sp.diff(Y, th)
Ypp = sp.diff(Y, th, 2)
SS = sp.diag(Ypp + k*Y/3, -c*s*Yp + c**2*k*Y/3, c*s*Yp + s**2*k*Y/3)
h = sp.zeros(5, 5)
h[0, 0] = fvv*Y; h[0, 1] = h[1, 0] = fvr*Y; h[1, 1] = frr*Y
h[0, 2] = h[2, 0] = fv*Yp; h[1, 2] = h[2, 1] = fr*Yp
for A in range(3):
    for B in range(3):
        h[A+2, B+2] = fP*gam[A, B]*Y + fS*SS[A, B]

# nabla h: Dh[cc][a][b] = d_c h_ab - Gam^d_ca h_db - Gam^d_cb h_ad
Dh = [[[sp.diff(h[a, b], X[cc]) - sum(Gam[d][cc][a]*h[d, b] + Gam[d][cc][b]*h[a, d] for d in range(5))
        for b in range(5)] for a in range(5)] for cc in range(5)]
pairs = [(i, j) for i in range(5) for j in range(5) if gi[i, j] != 0]

def DDh(d, cc, a, b):
    e = sp.diff(Dh[cc][a][b], X[d])
    e -= sum(Gam[x][d][cc]*Dh[x][a][b] + Gam[x][d][a]*Dh[cc][x][b] + Gam[x][d][b]*Dh[cc][a][x] for x in range(5))
    return e

def box(a, b):
    return sum(gi[d, cc]*DDh(d, cc, a, b) for (d, cc) in pairs)

def W(mm, n):
    tot = 0
    for a in range(5):
        for b in range(5):
            if h[a, b] == 0:
                continue
            Rup = sum(gi[a, x]*gi[b, y]*Rdn[(mm, x, n, y)] for x in range(5) for y in range(5))
            tot += -Rup*h[a, b]
    return tot

def reduce_Y(e):
    """replace Y'''' , Y''', Y'' using Y'' = -k Y - 2 cot(2 th) Y'."""
    Y2 = -k*Y - 2*sp.cot(2*th)*Yp
    Y3 = sp.diff(Y2, th).subs(Ypp, Y2)
    Y4 = sp.diff(Y3, th).subs(Ypp, Y2)
    e = e.subs(sp.diff(Y, th, 4), Y4).subs(sp.diff(Y, th, 3), Y3).subs(Ypp, Y2)
    return sp.expand(e)

def coeff_of(e, basis):
    """write e = a*Y + b*Y' and return (a, b), simplified."""
    e = reduce_Y(e)
    a = simp(e.coeff(Y)) if True else None
    e2 = sp.expand(e)
    a = simp(e2.subs(Yp, 0).subs(Y, 1))
    b = simp(sp.diff(e2, Yp))
    return a, b

Q = {}
names = ['v', 'r', 'th', 'p1', 'p2']
idx = {'vv': (0, 0), 'vr': (0, 1), 'rr': (1, 1), 'v': (0, 2), 'r': (1, 2), 'thth': (2, 2), 'p1p1': (3, 3),
       'p2p2': (4, 4)}
for key, (a, b) in idx.items():
    e = -sp.Rational(1, 2)*box(a, b) + W(a, b)
    Q[key] = reduce_Y(e)
    print('computed Q', key, flush=True)

# scalar rows: coefficient of Y must be th-independent and Y' coefficient zero
rows = {}
for key in ('vv', 'vr', 'rr'):
    a_, b_ = coeff_of(Q[key], None)
    assert simp(b_) == 0, (key, b_)
    assert simp(sp.diff(a_, th)) == 0, key
    rows['Q'+key] = simp(a_)
for key in ('v', 'r'):
    a_, b_ = coeff_of(Q[key], None)
    assert simp(a_) == 0, (key, a_)
    assert simp(sp.diff(b_, th)) == 0, key
    rows['Q'+key] = simp(b_)
# angular: Q_AB = P gamma_AB Y + S SS_AB ; from th th: P Y + S (Y'' + kY/3) -> after reduction
# P Y + S(-2k/3 Y - 2 cot2th Y')
a_, b_ = coeff_of(Q['thth'], None)
Sq = simp(b_/(-2*sp.cot(2*th)))
Pq = simp(a_ + 2*k*Sq/3)
assert simp(sp.diff(Sq, th)) == 0 and simp(sp.diff(Pq, th)) == 0
# consistency on the other two angular diagonal entries
for key, (A, B) in (('p1p1', (1, 1)), ('p2p2', (2, 2))):
    chk = simp(reduce_Y(Q[key] - (Pq*gam[A, B]*Y + Sq*reduce_Y(SS[A, B]))))
    assert chk == 0, (key, chk)
rows['QP'] = Pq; rows['QS'] = Sq

# D_X h = div h - (1/2) d tr h
trh = simp(sum(gi[a, b]*h[a, b] for a in range(5) for b in range(5)))
def Dx(b):
    return sum(gi[a, cc]*Dh[a][cc][b] for (a, cc) in pairs) - sp.diff(trh, X[b])/2
for key, b in (('v', 0), ('r', 1)):
    a_, b_ = coeff_of(Dx(b), None)
    assert simp(b_) == 0
    rows['q'+key] = simp(a_)
a_, b_ = coeff_of(Dx(2), None)
assert simp(a_) == 0
rows['qt'] = simp(b_)

# printed rows, mu0 = 1
P_ = sp.Rational
d = lambda f, n=1: sp.diff(f, r, n)
printed = {
 'Qvv': (r**-2-1)*d(fvv,2)/2 + (P_(5,2)/r**3 - P_(3,2)/r)*d(fvv) + (k/(2*r**2) + 3/r**4)*fvv + (6/r**4 - 4/r**6)*fvr
        + (3/r**4 - 5/r**6 + 2/r**8)*frr + (3/r**8 - 3/r**6)*fP,
 'Qvr': (r**-2-1)*d(fvr,2)/2 + (P_(1,2)/r**3 - P_(3,2)/r)*d(fvr) + ((k+3)/(2*r**2) - P_(9,2)/r**4)*fvr + 3*fvv/(2*r**2)
        + (2/r**6 - 3/r**4)*frr + 3*fP/r**6 - k*fv/r**3,
 'Qrr': (r**-2-1)*d(frr,2)/2 - (P_(3,2)/r + P_(3,2)/r**3)*d(frr) + (k/(2*r**2) + 3/r**2)*frr + 3*fvr/r**2
        - 3*fP/r**4 - 2*k*fr/r**3,
 'Qv': (r**-2-1)*d(fv,2)/2 + (P_(1,2)/r**3 - P_(1,2)/r)*d(fv) + (k/(2*r**2) - 2/r**4)*fv + (1/r**3 - 1/r)*fvr - fvv/r,
 'QS': (r**-2-1)*d(fS,2)/2 + (P_(1,2)/r - P_(3,2)/r**3)*d(fS) + ((k-4)/(2*r**2) + 2/r**4)*fS + (2/r**3 - 2/r)*fr
       - 2*fv/r,
 'qr': (1 - r**-2)*d(frr)/2 + (3/r - 1/r**3)*frr + 3*fvr/r - 3*d(fP)/(2*r**2) - k*fr/r**2,
 'qt': (1 - r**-2)*d(fr) + (3/r - 1/r**3)*fr + d(fv) + 3*fv/r - fvr - (1 - r**-2)*frr/2 - fP/(2*r**2)
       + 2*(3-k)*fS/(3*r**2),
}
print('\nprinted rows against the derived ones (mu0 = 1):')
for key, e in printed.items():
    diff = simp(sp.expand(rows[key].subs(m, 1) - e))
    print(f'  {key:4s}', 'agree' if diff == 0 else f'DIFFER: {diff}')

with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'c02_rows.pkl'), 'wb') as fh:
    pickle.dump({kk: sp.srepr(vv) for kk, vv in rows.items()}, fh)
print('\nrows saved (general mu0 = m^2):')
for kk, vv in rows.items():
    print(' ', kk, '=', vv)
