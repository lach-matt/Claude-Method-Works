"""Check lem:vr-curvature and prop:vaidya (a), (b) of Chapter 2, the Hawking mass of g0 (Chapter 3),
and prop:boundary-spacelike's margin formula (Chapter 3), symbolically in the coordinates (v, r, th, p1, p2)."""
import sympy as sp


def Z(e):
    """Exact zero test: rational parametrisation of the angle, th = 2 atan(t)."""
    e = sp.simplify(e)
    if e == 0:
        return 0
    tt = sp.Symbol('t_par', positive=True)
    e2 = sp.expand_trig(e.subs(th, 2*sp.atan(tt)))
    e2 = sp.simplify(sp.together(sp.expand(e2)))
    return e2


v, r, th, p1, p2 = sp.symbols('v r vartheta p1 p2', real=True)
X = [v, r, th, p1, p2]
f = sp.Function('f')(v, r)
c, s = sp.cos(th), sp.sin(th)
gam = sp.diag(1, c**2, s**2)
g = sp.zeros(5, 5)
g[0, 0] = -f
g[0, 1] = g[1, 0] = 1
g[2:, 2:] = r**2*gam
gi = sp.simplify(g.inv())
n = 5
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[cc]) + sp.diff(g[d, cc], X[b]) - sp.diff(g[b, cc], X[d]))
                          for d in range(n))/2) for cc in range(n)] for b in range(n)] for a in range(n)]
ok = True
fr, fv, frr = sp.diff(f, r), sp.diff(f, v), sp.diff(f, r, 2)
expect = {(0, 0, 0): fr/2, (1, 0, 0): (f*fr - fv)/2, (1, 0, 1): -fr/2}
for (a, b, cc), val in expect.items():
    if sp.simplify(Gam[a][b][cc] - val) != 0:
        ok = False; print('Gamma mismatch', a, b, cc)
for i in range(3):
    for j in range(3):
        if sp.simplify(Gam[0][2+i][2+j] + r*gam[i, j]) != 0: ok = False; print('Gamma^v_ij')
        if sp.simplify(Gam[1][2+i][2+j] + r*f*gam[i, j]) != 0: ok = False; print('Gamma^r_ij')
        if sp.simplify(Gam[2+i][1][2+j] - (1/r if i == j else 0)) != 0: ok = False; print('Gamma^i_rj')
# Riemann R^a_{bcd}
Riem = {}
for a in range(n):
    for b in range(n):
        for cc in range(n):
            for d in range(n):
                val = sp.diff(Gam[a][b][d], X[cc]) - sp.diff(Gam[a][b][cc], X[d])
                val += sum(Gam[a][cc][e]*Gam[e][b][d] - Gam[a][d][e]*Gam[e][b][cc] for e in range(n))
                Riem[a, b, cc, d] = sp.simplify(val)
Rl = {(a, b, cc, d): sp.simplify(sum(g[a, e]*Riem[e, b, cc, d] for e in range(n)))
      for a in range(n) for b in range(n) for cc in range(n) for d in range(n)}
if sp.simplify(Rl[0, 1, 0, 1] - frr/2) != 0: ok = False; print('R_vrvr')
for i in range(3):
    for j in range(3):
        if sp.simplify(Rl[0, 2+i, 0, 2+j] - r/2*(f*fr - fv)*gam[i, j]) != 0: ok = False; print('R_vivj', i, j)
        if sp.simplify(Rl[0, 2+i, 1, 2+j] + r/2*fr*gam[i, j]) != 0: ok = False; print('R_virj', i, j)
        if sp.simplify(Rl[1, 2+i, 1, 2+j]) != 0: ok = False; print('R_rirj', i, j)
for i in range(3):
    for j in range(3):
        for k in range(3):
            for l in range(3):
                e = r**2*(1 - f)*(gam[i, k]*gam[j, l] - gam[i, l]*gam[j, k])
                if Z(Rl[2+i, 2+j, 2+k, 2+l] - e) != 0: ok = False; print('R_ijkl')
Ric = sp.Matrix(n, n, lambda b, d: sp.simplify(sum(Riem[a, b, a, d] for a in range(n))))
expRic = {(0, 0): f/2*(frr + 3*fr/r) - 3*fv/(2*r), (0, 1): -(frr + 3*fr/r)/2, (1, 1): 0}
for (a, b), val in expRic.items():
    if sp.simplify(Ric[a, b] - val) != 0: ok = False; print('Ric', a, b, sp.simplify(Ric[a, b]))
for i in range(3):
    for j in range(3):
        if Z(Ric[2+i, 2+j] - (2*(1 - f) - r*fr)*gam[i, j]) != 0: ok = False; print('Ric_ij')
    if sp.simplify(Ric[0, 2+i]) != 0 or sp.simplify(Ric[1, 2+i]) != 0: ok = False; print('Ric_vi')
# Kretschmann
Ru = {}
K = 0
for a in range(n):
    for b in range(n):
        for cc in range(n):
            for d in range(n):
                if Rl[a, b, cc, d] == 0: continue
                up = 0
                for a2 in range(n):
                    for b2 in range(n):
                        for c2 in range(n):
                            for d2 in range(n):
                                if Rl[a2, b2, c2, d2] == 0: continue
                                coef = gi[a, a2]*gi[b, b2]*gi[cc, c2]*gi[d, d2]
                                if coef != 0:
                                    up += coef*Rl[a2, b2, c2, d2]
                K += Rl[a, b, cc, d]*up
K = sp.simplify(K)
dK = sp.simplify(K - (frr**2 + 6*fr**2/r**2 + 12*(1 - f)**2/r**4))
print('Kretschmann diff', dK)
ok &= dK == 0
# Vaidya
mu = sp.Function('mu')(v)
fV = 1 - mu/r**2
RicV = Ric.subs(f, fV).doit()
RicV = sp.simplify(RicV)
print('Vaidya Ricci vv:', sp.simplify(RicV[0, 0]), ' others zero:',
      all(Z(RicV[a, b]) == 0 for a in range(n) for b in range(n) if (a, b) != (0, 0)))
ok &= sp.simplify(RicV[0, 0] - 3*sp.diff(mu, v)/(2*r**3)) == 0
KV = sp.simplify(K.subs(f, fV).doit())
print('Vaidya Kretschmann', KV)
ok &= Z(KV - 72*mu**2/r**8) == 0
print('Vaidya Kretschmann minus 72 mu^2/r^8:', Z(KV - 72*mu**2/r**8))
# Hawking mass of g0 on S_(v,r): n+ = d_v + f/2 d_r, n- = -d_r
nplus = sp.Matrix([1, fV/2, 0, 0, 0]); nminus = sp.Matrix([0, -1, 0, 0, 0])
gV = g.subs(f, fV)
gpm = sp.simplify((nplus.T*gV*nminus)[0])
thp = sp.Rational(3)/r*nplus[1]; thm = sp.Rational(3)/r*nminus[1]
Theta = sp.simplify(2*thp*thm/(-gpm))
M = sp.simplify(r**2*(1 + r**2/9*Theta))
print('g0(n+,n-) =', gpm, ' Theta =', Theta, ' M =', M)
ok &= sp.simplify(M - mu) == 0
# outgoing expansion normalised by dtau(n+) (tau = v - r)
dtau_np = nplus[0] - nplus[1]
print('theta+ normalised:', sp.simplify(thp/dtau_np - (2*r**2/(r**2 + mu))*3*(1 - mu/r**2)/(2*r)))
# boundary margin: Phi = r - r_q(v), r_q = (sqrt72 mu l5^2)^(1/4)
l5 = sp.symbols('l5', positive=True)
rq = (sp.sqrt(72)*mu*l5**2)**sp.Rational(1, 4)
dPhi = sp.Matrix([-sp.diff(rq, v), 1, 0, 0, 0])
giV = gi.subs(f, fV)
marg = sp.simplify((dPhi.T*giV*dPhi)[0]).subs(r, rq)
claim = 1 - sp.sqrt(mu/(sp.sqrt(72)*l5**2)) - rq*sp.diff(mu, v)/(2*mu)
dm = sp.simplify(marg - claim)
print('boundary margin diff:', dm)
ok &= dm == 0
print('ALL OK' if ok else 'FAILURE')
