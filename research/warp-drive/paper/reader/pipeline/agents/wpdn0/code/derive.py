# WP-DN0 derive.py -- exact symbolic derivations (sympy) for the N0 side of lem:appc-data (S-DATA LEMMAS fixed).
#
# Writes code/gen_n0.py (generated formulas, plain Python source) and prints the checks.
# Everything here is exact algebra: no number is computed.
#
#  1. The seed in the gauge (lem:tl5-seed, eq:appc-seed-jets): every derivative of R_s, W_s is a rational function
#     of (R, u) through dR/dv = f(R)/2, dR/du = -f(R)/g(u), e^{2W} = f(R)/(2 g(u)), f(r) = 1 - r^-2, g(u) = 1 - u^-2.
#  2. The approximant's metric eq:tl5-metric with the fields of eq:appc-seedform, F = F_s + (v-1/2)^4 rho_F
#     (rho_F := sum chi_i psi_j G^F_ij), linearised in rho (the quadratic part is O((v-1/2)^8) and does not enter).
#  3. S3 := 2 d_v^2 Ric(ghat)|_{v=1/2} and S4 := L_T^3 (2 Ric(ghat))|_{v=1/2} = 2 d_v^3 Ric + 3 c d_u(2 d_v^2 Ric)
#     + 3 c' n_u (2 d_v^2 Ric), in chart components (u, v, x, phi1, phi2); T = d_v + c(u) d_u, c = g(u)/2.
#     Check of LEMMAS (fixed) D3'' (3.6): (S3)_vv = -144 G^R/R_s, (S3)_vx = 3 R_s^2 e^{-2W_s} G^s, all else 0.
#  4. Seed operators on N0 for a T^2-invariant, reflection-symmetric symmetric 2-tensor P(u, x) given on N0:
#     D_u P (connection part), D_A P (A = x, phi1, phi2), the angular Laplacian of (3.2), Riem.P (= curly R P on the
#     vacuum seed), C(e4, e3) P, and the static Killing field's D T.
import sympy as sp, sys, time, pickle, os

t0 = time.time()
u, v, x, eps = sp.symbols('u v x epsilon', real=True)
p1, p2 = sp.symbols('p1 p2', real=True)
X = [u, v, x, p1, p2]
NAMES = ['u', 'v', 'x', '1', '2']
n = 5
half = sp.Rational(1, 2)
Rs, us = sp.symbols('Rs us', positive=True)      # R_s(u, v) and u as plain symbols (u < -1 in use)
Rfun = sp.Function('R')(u, v)

def fR(r): return 1 - 1/r**2
def gU(uu): return 1 - 1/uu**2
def Om2(r, uu): return fR(r)/(2*gU(uu))         # e^{2 W_s}

# ---- 1. seed derivative rules -------------------------------------------------------------------------------
def d_seed(expr, var):
    """d/dv or d/du of an expression in (Rs, us), using the seed's equations."""
    if var == 'v':
        return sp.diff(expr, Rs)*fR(Rs)/2
    return sp.diff(expr, Rs)*(-fR(Rs)/gU(us)) + sp.diff(expr, us)

_dR = {}
def dR(iv, iu):
    key = (iv, iu)
    if key not in _dR:
        if iv == 0 and iu == 0: e = Rs
        elif iv > 0: e = d_seed(dR(iv-1, iu), 'v')
        else: e = d_seed(dR(iv, iu-1), 'u')
        _dR[key] = sp.cancel(e)
    return _dR[key]

# ---- 2. the metric ---------------------------------------------------------------------------------------------
def metric(Rr, W2, m, nn, s):
    """eq:tl5-metric; W2 stands for e^{2W}."""
    P = (2*(1+x)*m - (1-x)*nn)/3
    Q = (2*(1-x)*nn - (1+x)*m)/3
    g = sp.zeros(n)
    e = Rr**2*sp.exp(-2*(P+Q))
    g[0, 1] = g[1, 0] = -2*W2
    g[2, 2] = e/(4*(1-x**2))
    g[0, 2] = g[2, 0] = -e*s/4
    g[0, 0] = e*(1-x**2)*s**2/4
    g[3, 3] = Rr**2*(1+x)*sp.exp(2*P)/2
    g[4, 4] = Rr**2*(1-x)*sp.exp(2*Q)/2
    return g

FIELDS = ['R', 'm', 'n', 'W', 's']
rho = {F: sp.Function('r'+F)(u, v, x) for F in FIELDS}
w4 = (v - half)**4
O2 = Om2(Rfun, u)
g0 = metric(Rfun, O2, 0, 0, 0)
gpert = metric(Rfun + eps*w4*rho['R'], O2*sp.exp(2*eps*w4*rho['W']), eps*w4*rho['m'], eps*w4*rho['n'], eps*w4*rho['s'])
delta = sp.zeros(n)
for i in range(n):
    for j in range(n):
        delta[i, j] = sp.simplify(sp.diff(gpert[i, j], eps).subs(eps, 0))
g0inv = sp.zeros(n)
g0inv[0, 1] = g0inv[1, 0] = 1/g0[0, 1]
for i in (2, 3, 4): g0inv[i, i] = 1/g0[i, i]
assert sp.simplify(g0*g0inv - sp.eye(n)) == sp.zeros(n)

def christoffel(g, ginv):
    G = [[[0]*n for _ in range(n)] for _ in range(n)]
    for l in range(n):
        for m_ in range(n):
            for k in range(m_, n):
                e = sum(ginv[l, s]*(sp.diff(g[s, m_], X[k]) + sp.diff(g[s, k], X[m_]) - sp.diff(g[m_, k], X[s]))
                        for s in range(n) if ginv[l, s] != 0)/2
                G[l][m_][k] = G[l][k][m_] = e
    return G

G0 = christoffel(g0, g0inv)
# first variation of the Christoffel symbols
G1 = [[[0]*n for _ in range(n)] for _ in range(n)]
for l in range(n):
    for m_ in range(n):
        for k in range(m_, n):
            e = sum(g0inv[l, s]*(sp.diff(delta[s, k], X[m_]) + sp.diff(delta[s, m_], X[k]) - sp.diff(delta[m_, k], X[s]))
                    for s in range(n) if g0inv[l, s] != 0)/2
            e -= sum(g0inv[l, s]*delta[s, b]*G0[b][m_][k] for s in range(n) for b in range(n)
                     if g0inv[l, s] != 0 and delta[s, b] != 0)
            G1[l][m_][k] = G1[l][k][m_] = e

def ric1(m_, k):
    r = 0
    for l in range(n):
        r += sp.diff(G1[l][m_][k], X[l]) - sp.diff(G1[l][m_][l], X[k])
        for s in range(n):
            r += G0[l][l][s]*G1[s][m_][k] + G1[l][l][s]*G0[s][m_][k] - G0[l][k][s]*G1[s][m_][l] - G1[l][k][s]*G0[s][m_][l]
    return r

# ---- substitution at v = 1/2 ---------------------------------------------------------------------------------
JET = {}
def jet_symbol(F, iv, iu, ix):
    name = 'J_%s_v%d_u%d_x%d' % (F, iv, iu, ix)
    if name not in JET: JET[name] = sp.Symbol(name)
    return JET[name]

def at_half(expr):
    """Replace R(u,v) and its derivatives by the seed's (R, u) rules, set v = 1/2, rho-derivatives -> symbols."""
    reps = {}
    for d in expr.atoms(sp.Derivative):
        if d.expr == Rfun:
            iv = sum(c for (var, c) in d.variable_count if var == v)
            iu = sum(c for (var, c) in d.variable_count if var == u)
            reps[d] = dR(iv, iu)
    for F in FIELDS:
        for d in expr.atoms(sp.Derivative):
            if d.expr == rho[F]:
                iv = sum(c for (var, c) in d.variable_count if var == v)
                iu = sum(c for (var, c) in d.variable_count if var == u)
                ix = sum(c for (var, c) in d.variable_count if var == x)
                reps[d] = jet_symbol(F, iv, iu, ix)
    e = expr.xreplace(reps)
    e = e.xreplace({Rfun: Rs, **{rho[F]: jet_symbol(F, 0, 0, 0) for F in FIELDS}})
    e = e.subs(v, half).subs(u, us)
    return e

def collect_linear(expr):
    """expr linear in the jet symbols -> {name: cancelled coefficient in (Rs, us, x)}."""
    expr = sp.expand(expr)
    out = {}
    syms = sorted([s for s in expr.free_symbols if s.name.startswith('J_')], key=lambda s: s.name)
    for s in syms:
        c = sp.cancel(sp.together(expr.coeff(s)))
        if c != 0: out[s.name] = c
    rest = sp.simplify(expr.subs({s: 0 for s in syms}))
    assert rest == 0, rest
    return out

cU = gU(us)/2
cUp = sp.diff(cU, us)
PAIRS = [(i, j) for i in range(n) for j in range(i, n)]
S3, S4 = {}, {}
CACHE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'derive_phaseA.pkl')
if '--phaseA-cache' in sys.argv and os.path.exists(CACHE):
    S3, S4 = pickle.load(open(CACHE, 'rb'))
    for d in (S3, S4):
        for comp in d:
            d[comp] = {k: sp.sympify(vv, locals={'Rs': Rs, 'us': us, 'x': x}) for k, vv in d[comp].items()}
    for k in sorted({kk for d in list(S3.values()) + list(S4.values()) for kk in d}):
        jet_symbol(*[(lambda t: (t[1], int(t[2][1:]), int(t[3][1:]), int(t[4][1:])))(k.split('_'))][0])
    print('phase A (S3, S4 by component) read from', CACHE, flush=True)
else:
    for (i, j) in PAIRS:
        r = ric1(i, j)
        d2 = sp.diff(r, v, 2)
        s3 = at_half(2*d2)
        s4 = at_half(2*sp.diff(d2, v)) + 3*cU*at_half(2*sp.diff(d2, u))
        nu = (i == 0) + (j == 0)
        s4 = s4 + 3*cUp*nu*s3
        S3[(i, j)] = collect_linear(s3)
        S4[(i, j)] = collect_linear(s4)
        print('component', NAMES[i]+NAMES[j], 'S3 terms', len(S3[(i, j)]), 'S4 terms', len(S4[(i, j)]),
              '(%.0f s)' % (time.time()-t0), flush=True)
    pickle.dump(({c: {k: sp.sstr(vv) for k, vv in d.items()} for c, d in S3.items()},
                 {c: {k: sp.sstr(vv) for k, vv in d.items()} for c, d in S4.items()}), open(CACHE, 'wb'))
    print('phase A cached in', CACHE, flush=True)

# ---- 3. check of (3.6) ----------------------------------------------------------------------------------------
GR, Gs = jet_symbol('R', 0, 0, 0), jet_symbol('s', 0, 0, 0)
W2s = Om2(Rs, us)
pred = {(1, 1): -144*GR/Rs, (1, 2): 3*Rs**2/W2s*Gs}
ok36 = True
for (i, j) in PAIRS:
    got = sum(c*JET[k] for k, c in S3[(i, j)].items())
    want = pred.get((i, j), 0)
    good = sp.simplify(got - want) == 0
    ok36 &= good
    if got != 0 or not good:
        print('S3[%s%s] =' % (NAMES[i], NAMES[j]), sp.factor(got), '| (3.6):', want, '| agree:', good)
print('CHECK (3.6) constants -144/R_s and 3 R_s^2 e^{-2W_s} against eq:appc-seedform (v-1/2)^4:', ok36, flush=True)

# ---- normalisation of the components (k-frame) ----------------------------------------------------------------
# normalised component Xn := X * nu(x): uu,uv,vv,ux,vx: 1; xx: (1-x^2); 11: 1/(1+x); 22: 1/(1-x).
NORM = {(0, 0): 1, (0, 1): 1, (1, 1): 1, (0, 2): 1, (1, 2): 1, (2, 2): (1-x**2), (3, 3): 1/(1+x), (4, 4): 1/(1-x)}
def split_x(comp, coeffs):
    nu = NORM.get(comp, None)
    res = {}
    for name, c in coeffs.items():
        if nu is None:
            raise ValueError('component %s should vanish' % (comp,))
        e = sp.cancel(c*nu)
        num, den = sp.fraction(e)
        if sp.Poly(den, x).degree() > 0:
            raise ValueError('not polynomial in x: %s %s %s' % (comp, name, den))
        P = sp.Poly(sp.expand(num), x)
        for (q,), cq in P.terms():
            res[(name, q)] = sp.cancel(cq/den)
    return res

S3n, S4n = {}, {}
for comp in PAIRS:
    if S3[comp]: S3n[comp] = split_x(comp, S3[comp])
    if S4[comp]: S4n[comp] = split_x(comp, S4[comp])
print('S4 nonzero components:', [NAMES[i]+NAMES[j] for (i, j) in S4n], flush=True)
print('S4 jets used:', sorted({k for c in S4n.values() for (k, q) in c}), flush=True)

# ---- 4. seed operators on N0 ----------------------------------------------------------------------------------
G0h = [[[sp.cancel(at_half(G0[l][m_][k])) for k in range(n)] for m_ in range(n)] for l in range(n)]
# Riemann R^r_{s m k} = d_m G^r_{k s} - d_k G^r_{m s} + G^r_{m l} G^l_{k s} - G^r_{k l} G^l_{m s}  (chapter's convention)
def riem_up(r, s, m_, k):
    e = sp.diff(G0[r][k][s], X[m_]) - sp.diff(G0[r][m_][s], X[k])
    for l in range(n):
        e += G0[r][m_][l]*G0[l][k][s] - G0[r][k][l]*G0[l][m_][s]
    return e
RIEM = {}
for r in range(n):
    for s in range(n):
        for m_ in range(n):
            for k in range(m_+1, n):
                e = sp.cancel(at_half(riem_up(r, s, m_, k)))
                if e != 0:
                    RIEM[(r, s, m_, k)] = e
                    RIEM[(r, s, k, m_)] = -e
g0h = g0.applyfunc(lambda e: sp.cancel(at_half(e)))
g0ih = g0inv.applyfunc(lambda e: sp.cancel(at_half(e)))
# vacuum check of the seed: Ric = 0
for (i, j) in PAIRS:
    e = sp.simplify(sum(RIEM.get((r, i, r, j), 0) for r in range(n)))
    assert e == 0, ('seed not vacuum', i, j, e)
print('seed Ricci = 0 at v = 1/2: True', flush=True)

# generic T^2-invariant reflection-symmetric symmetric tensor P on N0: components functions of x (u fixed)
Psym = {}
COMPS = [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (3, 3), (4, 4)]
for (i, j) in COMPS:
    Psym[(i, j)] = sp.Function('P_' + NAMES[i] + NAMES[j])(x)
def Pc(i, j):
    if (i, j) in Psym: return Psym[(i, j)]
    if (j, i) in Psym: return Psym[(j, i)]
    return 0
def DA(A, Pf):
    """(D_A P)_{mu nu} on N0 for A in {x(2), 1(3), 2(4)}; returns dict over all (mu,nu)."""
    out = {}
    for i in range(n):
        for j in range(n):
            e = (sp.diff(Pf(i, j), x) if A == 2 else 0)
            for a in range(n):
                e -= G0h[a][A][i]*Pf(a, j) + G0h[a][A][j]*Pf(i, a)
            out[(i, j)] = e
    return out
DAP = {A: DA(A, Pc) for A in (2, 3, 4)}
# angular Laplacian (3.2): gamma^{AB} [ D_A (D_B P) - Gamma^C_AB D_C P ]
def lap(Pf):
    out = {}
    D1 = {A: DA(A, Pf) for A in (2, 3, 4)}
    for i in range(n):
        for j in range(n):
            e = 0
            for A in (2, 3, 4):
                B = A
                Y = lambda a, b, B=B: D1[B][(a, b)]
                inner = (sp.diff(Y(i, j), x) if A == 2 else 0)
                for a in range(n):
                    inner -= G0h[a][A][i]*Y(a, j) + G0h[a][A][j]*Y(i, a)
                for C in (2, 3, 4):
                    inner -= G0h[C][A][B]*D1[C][(i, j)]
                e += g0ih[A, B]*inner
            out[(i, j)] = sp.cancel(e)
    return out
LAP = lap(Pc)
# Riem.P (= curly R P on the seed): (Riem.P)_ab = R_{a m b k} P^{m k}
Pup = {}
for m_ in range(n):
    for k in range(n):
        Pup[(m_, k)] = sum(g0ih[m_, a]*g0ih[k, b]*Pc(a, b) for a in range(n) for b in range(n))
def Rlow(a, m_, b, k):
    return sum(g0h[a, r]*RIEM.get((r, m_, b, k), 0) for r in range(n))
RP = {(a, b): sp.cancel(sum(Rlow(a, m_, b, k)*Pup[(m_, k)] for m_ in range(n) for k in range(n)))
      for a in range(n) for b in range(n)}
# C(e4, e3) P = C_{vu} P: (C_ab P)_{mn} = -R^r_{m a b} P_{r n} - R^r_{n a b} P_{m r}
CP = {(i, j): sp.cancel(-sum(RIEM.get((r, i, 1, 0), 0)*Pc(r, j) + RIEM.get((r, j, 1, 0), 0)*Pc(i, r) for r in range(n)))
      for i in range(n) for j in range(n)}
# D_u P connection part: (D_u P)_{mn} = d_u P_mn - G^a_{u m} P_an - G^a_{u n} P_ma ; record the Gamma part
DUP = {(i, j): sp.cancel(-sum(G0h[a][0][i]*Pc(a, j) + G0h[a][0][j]*Pc(i, a) for a in range(n)))
       for i in range(n) for j in range(n)}
# D T for the static Killing field T = d_v + c d_u: (DT)^b_a = d_a T^b + G^b_{a c} T^c, on N0
Tvec = [cU.subs(us, u), 1, 0, 0, 0]
DT = sp.zeros(n)
for a in range(n):
    for b in range(n):
        e = sp.diff(Tvec[b], X[a]) + sum(G0[b][a][c]*Tvec[c] for c in range(n))
        DT[a, b] = sp.cancel(at_half(e))
# Killing check: g(D_a T, e_b) + g(D_b T, e_a) = 0
for a in range(n):
    for b in range(n):
        e = sp.simplify(sum(g0h[b, c]*DT[a, c] + g0h[a, c]*DT[b, c] for c in range(n)))
        assert e == 0, ('T not Killing', a, b, e)
print('T = d_v + c d_u Killing for the seed at v = 1/2: True', flush=True)

# ---- check of D3 (a): Box v and the coefficient a = 3 e^{2W}/R --------------------------------------------------
# Box v = g^{ab}(d_a d_b v - G^c_ab d_c v) = -g^{ab} G^v_ab
boxv = sp.cancel(-sum(g0ih[a, b]*G0h[1][a][b] for a in range(n) for b in range(n)))
a_coef = sp.cancel(W2s*boxv)
print('Box v at N0 =', sp.factor(boxv), '; a = Om^2 Box v =', sp.factor(a_coef),
      '; equals 3 e^{2W}/R_s:', sp.simplify(a_coef - 3*W2s/Rs) == 0,
      '; equals -(3/2) d_u log R_s:', sp.simplify(a_coef + sp.Rational(3, 2)*dR(0, 1)/Rs) == 0, flush=True)
# (F3): normal part of D_f f, lambda, Gamma^u_uu, Gamma^A_uB
print('Gamma^u_uu =', sp.factor(G0h[0][0][0]), '= lambda = d_u log Om^2:',
      sp.simplify(G0h[0][0][0] - d_seed(sp.log(W2s), 'u')) == 0)
print('Gamma^x_ux =', sp.factor(G0h[2][0][2]), '= d_uR/R:', sp.simplify(G0h[2][0][2] - dR(0, 1)/Rs) == 0, flush=True)

# ---- write gen_n0.py -------------------------------------------------------------------------------------------
def pystr(e):
    # sympy string form; re-parsed exactly by seed.compile_expr (sympify keeps every rational exact)
    return sp.sstr(e)

lines = ['# GENERATED by derive.py -- do not edit. Exact formulas on N0 (v = 1/2) for the seed and the approximant.',
         '# Symbols: Rs = R_s(u, 1/2), us = u, x = angular coordinate; jets J_F_v{iv}_u{iu}_x{ix} = d_v^iv d_u^iu d_x^ix',
         '# rho_F at v = 1/2, rho_F := sum_ij chi_i psi_j G^F_ij (eq:appc-seedform, F = F_s + (v-1/2)^4 rho_F).',
         '# Normalised component Xn = X * nu: uu,uv,vv,ux,vx: 1; xx: (1-x^2); 11: 1/(1+x); 22: 1/(1-x).',
         'COMPS = %r' % ([NAMES[i]+NAMES[j] for (i, j) in COMPS],)]
def table(name, T):
    lines.append('%s = {' % name)
    for (i, j), d in T.items():
        lines.append('  %r: [' % (NAMES[i]+NAMES[j]))
        for (jet, q), c in sorted(d.items()):
            lines.append('    (%r, %d, %r),' % (jet, q, pystr(c)))
        lines.append('  ],')
    lines.append('}')
table('S3N', S3n)
table('S4N', S4n)
# operators: express each output normalised component in terms of normalised input components and x-derivatives
Pn = {c: sp.Function('Q_' + NAMES[c[0]] + NAMES[c[1]])(x) for c in COMPS}   # normalised inputs
subsP = {Psym[c]: Pn[c]/NORM[c] for c in COMPS}
def op_table(name, OUT):
    for (i, j) in PAIRS:
        if (i, j) not in COMPS:
            assert sp.simplify(OUT[(i, j)]) == 0, ('operator leaves the T2-invariant reflection-symmetric class', name, i, j)
    lines.append('%s = {' % name)
    for c in COMPS:
        e = sp.cancel(sp.together(OUT[c].subs(subsP).doit()*NORM[c]))
        terms = {}
        ee = sp.expand(e)
        # replace derivatives by symbols
        reps = {}
        for d in ee.atoms(sp.Derivative):
            reps[d] = sp.Symbol(d.expr.func.__name__ + '_x%d' % d.derivative_count)
        for c2 in COMPS:
            reps[Pn[c2]] = sp.Symbol(Pn[c2].func.__name__ + '_x0')
        ee = sp.expand(ee.xreplace(reps))
        syms = sorted([s for s in ee.free_symbols if s.name.startswith('Q_')], key=lambda s: s.name)
        assert sp.simplify(ee.subs({s: 0 for s in syms})) == 0
        lines.append('  %r: [' % (NAMES[c[0]]+NAMES[c[1]]))
        for s in syms:
            co = sp.cancel(ee.coeff(s))
            num, den = sp.fraction(co)
            if sp.Poly(den, x).degree() > 0:
                lines.append('    (%r, None, %r),  # NOT polynomial in x' % (s.name, pystr(co)))
                print('WARNING: operator', name, c, s, 'has x-denominator', den)
                continue
            P = sp.Poly(sp.expand(num), x)
            for (q,), cq in P.terms():
                lines.append('    (%r, %d, %r),' % (s.name, q, pystr(sp.cancel(cq/den))))
        lines.append('  ],')
    lines.append('}')
op_table('LAPN', LAP)
op_table('RIEMPN', RP)
op_table('CVUN', CP)
op_table('DUCONN', DUP)
op_table('DXN', DAP[2])
# |nabla-slash P|_k^2 = sum_A |D_{f_A} P|_k^2 as a quadratic form in the normalised inputs Q_c_x0 and d_x Q_c_x1.
# Built from linear forms (run 3 squared whole expressions and did not finish in 95 minutes): for each direction A and
# frame pair (M, N) the frame component is a linear form sum_q c_q q, each c_q a sum of frame monomials times a rational
# function; the quadratic form is the sum of the products c_qa c_qb, and the frame monomials (even powers only) are
# replaced at the end by c = g/2, Om2, 1 - x^2, 2/(1+x), 2/(1-x).
sc, Omg, sxx, s1, s2 = sp.symbols('sc Omg sxx s1 s2', positive=True)
FRS = (sc, Omg, sxx, s1, s2)
FR = {'E0': {0: sc/(2*Omg), 1: 1/(2*sc*Omg)}, 'E1': {0: -sc/(2*Omg), 1: 1/(2*sc*Omg)},
      'fx': {2: 2*sxx/Rs}, 'f1': {3: s1/Rs}, 'f2': {4: s2/Rs}}
fA = {2: FR['fx'][2], 3: FR['f1'][3], 4: FR['f2'][4]}
def full(T, i, j):
    return T[(i, j)] if (i, j) in T else T[(j, i)]
def frame_split(e):
    """e, a monomial in the frame symbols (exponents of either sign) times a factor free of them -> {exponents: factor}"""
    mon, rest = [], e
    for fs in FRS:
        c_, e_ = rest.as_coeff_exponent(fs)
        mon.append(int(e_))
        rest = c_
    assert not rest.has(*FRS), e
    return {tuple(mon): rest}
def frame_value(mon):
    assert all(e % 2 == 0 for e in mon), mon
    return (gU(us)/2)**(mon[0]//2)*W2s**(mon[1]//2)*(1 - x**2)**(mon[2]//2)*(2/(1 + x))**(mon[3]//2)*(2/(1 - x))**(mon[4]//2)
Qsym = {}
for c in COMPS:
    nm = 'Q_' + NAMES[c[0]] + NAMES[c[1]]
    Qsym[(c, 0)] = sp.Symbol(nm + '_x0'); Qsym[(c, 1)] = sp.Symbol(nm + '_x1')
QS = sorted(set(Qsym.values()), key=lambda q: q.name)
QUAD = {}
for A in (2, 3, 4):
    Tc = {}
    for i in range(n):
        for j in range(n):
            e = DAP[A][(i, j)].subs(subsP).doit()
            rr = {}
            for d in e.atoms(sp.Derivative):
                cc = [c for c in COMPS if d.expr == Pn[c]][0]
                assert d.derivative_count == 1
                rr[d] = Qsym[(cc, 1)]
            e = e.xreplace(rr).xreplace({Pn[c]: Qsym[(c, 0)] for c in COMPS})
            Tc[(i, j)] = {q: sp.cancel(sp.diff(e, q)) for q in QS if e.has(q)}      # e is linear in the inputs
            assert sp.cancel(e.xreplace({q: 0 for q in QS})) == 0
    for M in FR:
        for N in FR:
            lin = {}
            for a in FR[M]:
                for b in FR[N]:
                    fm = FR[M][a]*FR[N][b]*fA[A]
                    for q, cq in Tc[(a, b)].items():
                        lin.setdefault(q, {})
                        for mon, co in frame_split(fm).items():
                            lin[q][mon] = lin[q].get(mon, 0) + co*cq
            ql = sorted(lin, key=lambda q: q.name)
            for ia, qa in enumerate(ql):
                for qb in ql[ia:]:
                    mult = 1 if qa == qb else 2
                    acc = QUAD.setdefault((qa.name, qb.name), 0)
                    for ma, ca in lin[qa].items():
                        for mb, cb in lin[qb].items():
                            mon = tuple(p + r for p, r in zip(ma, mb))
                            acc += mult*ca*cb*frame_value(mon)
                    QUAD[(qa.name, qb.name)] = acc
    print('NABLA2 direction', A, 'done (%.0f s)' % (time.time()-t0), flush=True)
lines.append('NABLA2 = [  # (sym1, sym2, x-power, coeff): |nabla-slash P|_k^2 = sum coeff x^q sym1 sym2 (normalised inputs)')
nonpoly = set()
for (qa, qb) in sorted(QUAD):
    co = sp.cancel(sp.together(QUAD[(qa, qb)]))
    if co == 0:
        continue
    num, den = sp.fraction(co)
    if sp.Poly(den, x).degree() > 0:
        lines.append('  (%r, %r, None, %r),  # NOT polynomial in x' % (qa, qb, pystr(co)))
        nonpoly.update((qa[:4], qb[:4]))
        continue
    Pq = sp.Poly(sp.expand(num), x)
    for (q,), cq in Pq.terms():
        lines.append('  (%r, %r, %d, %r),' % (qa, qb, q, pystr(sp.cancel(cq/den))))
print('NABLA2 coefficients not polynomial in x involve the inputs:', sorted(nonpoly), flush=True)
lines.append(']')
print('NABLA2 written', flush=True)
lines.append('DT = %r  # (D_a T)^b, a row, b column, chart order u v x 1 2' %
             ([[pystr(DT[a, b]) for b in range(n)] for a in range(n)],))
lines.append('GINV = %r' % ([[pystr(g0ih[a, b]) for b in range(n)] for a in range(n)],))
lines.append('GLOW = %r' % ([[pystr(g0h[a, b]) for b in range(n)] for a in range(n)],))
# linear map Z: d_v^4 (ghat - g_s) at v = 1/2 = 24 * Z[rho0]  (for E4 and the corner)
Zmap = {}
for (i, j) in PAIRS:
    e = at_half(sp.diff(delta[i, j], v, 4))
    if e != 0: Zmap[NAMES[i]+NAMES[j]] = {k: pystr(c) for k, c in collect_linear(e).items()}
lines.append('DV4 = %r  # d_v^4(ghat - g_s)_{mu nu} at v = 1/2, chart components, linear in the order-0 jets' % (Zmap,))
# M(E) of (3.3) for E = d_v^4(g_N - ghat)(S) given by DV4 on jets (evaluate at u = -10): normalised components
Esym = {}
for (i, j) in PAIRS:
    e = at_half(sp.diff(delta[i, j], v, 4))
    Esym[(i, j)] = Esym[(j, i)] = e
trE = sum(g0ih[a, b]*Esym[(a, b)] for a in range(n) for b in range(n))
Ups = [sum(g0ih[m_, nu_]*g0ih[1, 0]*Esym[(nu_, 0)] for nu_ in range(n)) - g0ih[m_, 1]*trE/2 for m_ in range(n)]
xi4 = [-W2s*Ups[m_] for m_ in range(n)]
MD = {}
for (i, j) in PAIRS:
    e = Esym[(i, j)] - ((sum(g0h[i, c]*xi4[c] for c in range(n)) if j == 0 else 0)
                        + (sum(g0h[j, c]*xi4[c] for c in range(n)) if i == 0 else 0))
    MD[(i, j)] = sp.expand(e)
MDn = {}
for comp in PAIRS:
    co = collect_linear(MD[comp]) if MD[comp] != 0 else {}
    if co:
        MDn[comp] = split_x(comp, co)
table('MDV4N', MDn)
EDn = {}
for comp in PAIRS:
    co = collect_linear(Esym[comp]) if Esym[comp] != 0 else {}
    if co:
        EDn[comp] = split_x(comp, co)
table('DV4N', EDn)
print('M(E4) components:', [NAMES[i]+NAMES[j] for (i, j) in MDn], flush=True)
lines.append('A_COEF = %r' % pystr(a_coef))
lines.append('BOXV = %r' % pystr(boxv))
lines.append('GAMMA = %r' % ({'%d%d%d' % (l, m_, k): pystr(G0h[l][m_][k]) for l in range(n) for m_ in range(n)
                              for k in range(n) if G0h[l][m_][k] != 0},))
pickle.dump({'S3n': {k: {kk: pystr(vv) for kk, vv in d.items()} for k, d in S3n.items()},
             'S4n': {k: {kk: pystr(vv) for kk, vv in d.items()} for k, d in S4n.items()}},
            open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_n0.pkl'), 'wb'))
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gen_n0.py')
open(out, 'w').write('\n'.join(lines) + '\n')
print('wrote', out, '(%.0f s)' % (time.time()-t0))
print([l.strip() for l in open('/proc/self/status') if l.startswith('VmHWM')])
