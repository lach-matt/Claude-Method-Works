"""RIG-COND: frame components of the background's Riemann tensor in closed form (sympy), regular at x = +-1.

Metric (g0/geom.py):  g = -4 e^{2W} du dv + Gx (dx - b du)^2 + g33 dphi1^2 + g44 dphi2^2,
    Gx = R^2 e^{-2(P+Q)}/(4w), w = 1 - x^2, b = w s, g33 = R^2 (1+x) e^{2P}/2, g44 = R^2 (1-x) e^{2Q}/2,
    P = (2(1+x)m - (1-x)n)/3, Q = (2(1-x)n - (1+x)m)/3.
Null-orthonormal basis: kp = (d_u + b d_x)/(sqrt2 e^W), km = d_v/(sqrt2 e^W), e2 = d_x/sqrt(Gx), e3 = d_phi1/sqrt(g33),
e4 = d_phi2/sqrt(g44) (g(kp, km) = -1).  rhat's k-frame is e0 = (l kp + km/l)/sqrt2, e1 = (-l kp + km/l)/sqrt2, l = sqrt(c),
an orthogonal change of components on the (0, 1) block, so |R^|^2 = sum_{ABCD} c^{w(ABCD)} R(kp.., ..)^2 over the basis
(kp, km, e2, e3, e4), w = #kp - #km.
Each component R[P1, P2] (P = an index pair) is written as  pref * (polynomial in x and the jets) / R^k  where pref is a
monomial in e^W, e^P, e^Q; components with an odd number of index 2 carry a factor sqrt(w), which is taken out
(the stored expression is R/sqrt(w)).  Output: symR.pkl with the 19 non-zero components (even counts of 3 and 4)."""
import sympy as sp, itertools, pickle, time, sys
T0 = time.time()
u, v, x = sp.symbols('u v x', real=True)
X = (u, v, x)
FN = ['R', 'm', 'n', 'W', 's']
F = {k: sp.Function(k)(u, v, x) for k in FN}
R, m, n, W, s = [F[k] for k in FN]
w = 1 - x ** 2
P = (2 * (1 + x) * m - (1 - x) * n) / 3
Q = (2 * (1 - x) * n - (1 + x) * m) / 3
E = sp.exp(2 * W)
Gx = R ** 2 * sp.exp(-2 * (P + Q)) / (4 * w)
b = w * s
g33 = R ** 2 * (1 + x) * sp.exp(2 * P) / 2
g44 = R ** 2 * (1 - x) * sp.exp(2 * Q) / 2
g = sp.zeros(5, 5)
g[0, 0] = Gx * b ** 2; g[0, 1] = g[1, 0] = -2 * E; g[0, 2] = g[2, 0] = -Gx * b; g[2, 2] = Gx; g[3, 3] = g33; g[4, 4] = g44
gi = sp.zeros(5, 5)
gi[0, 1] = gi[1, 0] = -1 / (2 * E); gi[1, 2] = gi[2, 1] = -b / (2 * E); gi[2, 2] = 1 / Gx; gi[3, 3] = 1 / g33; gi[4, 4] = 1 / g44
assert sp.simplify(g * gi - sp.eye(5)) == sp.zeros(5, 5)
def d(f, i): return sp.diff(f, X[i]) if i < 3 else 0
# Christoffel symbols of the first kind Gam1[e][b][c] = 1/2 (g_eb,c + g_ec,b - g_bc,e)
Gam1 = [[[sp.Rational(1, 2) * (d(g[e, bb], c) + d(g[e, c], bb) - d(g[bb, c], e)) for c in range(5)] for bb in range(5)] for e in range(5)]
print('Gam1 %.1fs' % (time.time() - T0), flush=True)
# vectors
fv = [[1, 0, b, 0, 0], [0, 1, 0, 0, 0], [0, 0, 1, 0, 0], [0, 0, 0, 1, 0], [0, 0, 0, 0, 1]]
def Rlow(a, bb, c, dd):
    """coordinate R_abcd = 1/2 (g_ad,bc + g_bc,ad - g_ac,bd - g_bd,ac) + g^ef (G_e,bc G_f,ad - G_e,bd G_f,ac)"""
    t = sp.Rational(1, 2) * (d(d(g[a, dd], bb), c) + d(d(g[bb, c], a), dd) - d(d(g[a, c], bb), dd) - d(d(g[bb, dd], a), c))
    for e in range(5):
        for f in range(5):
            if gi[e, f] != 0:
                t += gi[e, f] * (Gam1[e][bb][c] * Gam1[f][a][dd] - Gam1[e][bb][dd] * Gam1[f][a][c])
    return t
_RC = {}
def Rc(a, bb, c, dd):
    key = (a, bb, c, dd)
    if key not in _RC:
        _RC[key] = Rlow(a, bb, c, dd)
    return _RC[key]
def Rf(A, B, C, D):
    """R(f_A, f_B, f_C, f_D) for the unnormalised vectors"""
    t = 0
    for a in range(5):
        if fv[A][a] == 0: continue
        for bb in range(5):
            if fv[B][bb] == 0: continue
            for c in range(5):
                if fv[C][c] == 0: continue
                for dd in range(5):
                    if fv[D][dd] == 0: continue
                    if a == bb or c == dd: continue
                    t += fv[A][a] * fv[B][bb] * fv[C][c] * fv[D][dd] * Rc(a, bb, c, dd)
    return t
# jet symbols
JA = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), (2, 0, 0), (1, 1, 0), (1, 0, 1), (0, 2, 0), (0, 1, 1), (0, 0, 2)]
def jname(k, a): return k + ''.join('uvx'[i] * a[i] for i in range(3)) if sum(a) else k + '0'
SY = {(k, a): sp.Symbol(jname(k, a), real=True) for k in FN for a in JA}
ew, ep, eq = sp.symbols('ew ep eq', positive=True)       # e^W, e^P, e^Q (P, Q as above, at the point)
def to_jets(expr):
    rep = {}
    for k in FN:
        for a in sorted(JA, key=lambda a: -sum(a)):
            if sum(a) == 0: continue
            der = sp.Derivative(F[k], *[(X[i], a[i]) for i in range(3) if a[i]])
            rep[der] = SY[(k, a)]
    e = expr.subs(rep)
    e = e.subs({F[k]: SY[(k, (0, 0, 0))] for k in FN})
    return e
P0 = (2 * (1 + x) * SY[('m', JA[0])] - (1 - x) * SY[('n', JA[0])]) / 3
Q0 = (2 * (1 - x) * SY[('n', JA[0])] - (1 + x) * SY[('m', JA[0])]) / 3
W0 = SY[('W', JA[0])]
def expsub(e):
    """exp(a W0 + b P0 + c Q0) -> ew^a ep^b eq^c (exponents read off by matching the linear form)"""
    e = sp.powsimp(sp.expand_power_exp(e))
    reps = {}
    for ex in e.atoms(sp.exp):
        arg = sp.expand(ex.args[0])
        a_, b_, c_ = sp.symbols('a_ b_ c_')
        sol = sp.solve(sp.Poly(sp.expand(arg - a_ * W0 - b_ * P0 - c_ * Q0), x, SY[('m', JA[0])], SY[('n', JA[0])], W0).coeffs(), [a_, b_, c_], dict=True)
        assert sol, ('exponent not in span', arg)
        so = sol[0]
        reps[ex] = ew ** so[a_] * ep ** so[b_] * eq ** so[c_]
    return e.xreplace(reps)
sqw = sp.sqrt(w)
Nn = [1 / (sp.sqrt(2) * ew), 1 / (sp.sqrt(2) * ew), 2 * sp.sqrt(w) * ep * eq / SY[('R', JA[0])],
      sp.sqrt(2) / (sp.sqrt(1 + x) * ep * SY[('R', JA[0])]), sp.sqrt(2) / (sp.sqrt(1 - x) * eq * SY[('R', JA[0])])]
NAMES = ['p', 'm', '2', '3', '4']
pairs = [(0, 1), (0, 2), (1, 2), (0, 3), (1, 3), (2, 3), (0, 4), (1, 4), (2, 4), (3, 4)]
def cnt(Pq, i): return sum(1 for t in Pq if t == i)
comps = []
for i1, P1 in enumerate(pairs):
    for P2 in pairs[i1:]:
        c3 = cnt(P1, 3) + cnt(P2, 3); c4 = cnt(P1, 4) + cnt(P2, 4)
        if c3 % 2 or c4 % 2: continue
        comps.append((P1, P2))
print(len(comps), 'components', flush=True)
out = {}
for (P1, P2) in comps:
    t1 = time.time()
    A, B = P1; C, D = P2
    raw = Rf(A, B, C, D)
    e = to_jets(raw)
    e = expsub(e)
    N2 = Nn[A] * Nn[B] * Nn[C] * Nn[D]
    n2c = cnt(P1, 2) + cnt(P2, 2)
    if n2c % 2: N2 = N2 / sqw
    N2 = sp.powsimp(sp.powdenest(N2, force=True), force=True)
    e = sp.together(sp.expand(e * N2))
    e = sp.factor_terms(sp.cancel(e))
    num, den = sp.fraction(e)
    out[(P1, P2)] = e
    print('R[%s%s,%s%s] n2=%d  %.1fs  den: %s   nterms(num) %d' % (NAMES[A], NAMES[B], NAMES[C], NAMES[D], n2c, time.time() - t1, den, len(sp.Add.make_args(sp.expand(num)))), flush=True)
pickle.dump({'comps': out, 'syms': SY, 'ew': ew, 'ep': ep, 'eq': eq, 'x': x, 'JA': JA}, open('symR.pkl', 'wb'))
print('done %.1fs' % (time.time() - T0))
