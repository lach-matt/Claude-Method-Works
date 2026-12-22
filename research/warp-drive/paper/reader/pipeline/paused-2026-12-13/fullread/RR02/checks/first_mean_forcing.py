"""Check of the forcing of the first mean (chapter 8, lem:first-mean-forcing) and, on the way,
of R^(-1) = 0 and of the mean of the leading equation (chapter 2, lem:mean-leading / prop:limit).

Exact symbolic computation (sympy).  Two-scale expansion of Ric^H(G), G = g0 + lam*W, with every
derivative d_a replaced by d_a + lam^-1 v_a d_theta, in the coordinates (v, r, t, x1, x2) where
t = vartheta and x1, x2 = xi1, xi2.  theta enters through C = cos theta, S = sin theta and
d_theta = -S d_C + C d_S; the theta-mean uses <C^a S^b> = (a-1)!!(b-1)!!/(a+b)!! (a, b even).
mu(v), env(v) = E(v), h = H(t) and the chi coefficients are left as undetermined functions.

Usage:  python3 first_mean_forcing.py [nchi] [control]
        nchi = number of chi harmonics (default 2; 0 = no chi);
        control = 'nogauge' drops the gauge term, 'onepol' removes one quadrature (negative controls: must FAIL)
"""
import sys, time
import sympy as sp

t0 = time.time()
nchi = int(sys.argv[1]) if len(sys.argv) > 1 else 2
control = sys.argv[2] if len(sys.argv) > 2 else ''
v, r, t, x1, x2 = X = sp.symbols('v r t x1 x2', real=True)
C, S, A = sp.symbols('C S A', real=True)
n = 5
mu = sp.Function('mu')(v)
E = sp.Function('E')(v)
H = sp.Function('H')(t)
c, s = sp.cos(t), sp.sin(t)
f = 1 - mu / r**2

g0 = sp.zeros(n)
g0[0, 0] = -f
g0[0, 1] = g0[1, 0] = 1
g0[2, 2] = r**2
g0[3, 3] = r**2 * c**2
g0[4, 4] = r**2 * s**2
g0inv = sp.simplify(g0.inv())

# the wave: W_TT = 2 r^(1/2) (c^2 Q1 dx1^2 + s^2 Q2 dx2^2 - (Q1+Q2) dt^2), Q_i = lam^-1 p_i
Q1 = A * E * H * (2 * c**2 * C - s**2 * S) / 3
Q2 = A * E * H * (2 * s**2 * S - c**2 * C) / 3
if control == 'onepol':
    Q1, Q2 = Q1.subs(S, 0), Q2.subs(S, 0)
W = sp.zeros(n)
W[2, 2] = -2 * sp.sqrt(r) * (Q1 + Q2)
W[3, 3] = 2 * sp.sqrt(r) * c**2 * Q1
W[4, 4] = 2 * sp.sqrt(r) * s**2 * Q2
# chi dv^2, chi of zero theta-mean, generic coefficients depending on all five coordinates
cosk = {1: C, 2: C**2 - S**2, 3: C**3 - 3 * C * S**2}
sink = {1: S, 2: 2 * C * S, 3: 3 * C**2 * S - S**3}
chi = 0
for k in range(1, nchi + 1):
    ak = sp.Function('a%d' % k)(*X)
    bk = sp.Function('b%d' % k)(*X)
    chi += ak * cosk[k] + bk * sink[k]
W[0, 0] = chi

def dth(e):
    return -S * sp.diff(e, C) + C * sp.diff(e, S)

LMIN, LMAX = -2, 2

def sadd(*ss):
    out = {}
    for s_ in ss:
        for k, e in s_.items():
            out[k] = out.get(k, 0) + e
    return out

def sscale(a, s_):
    return {k: a * e for k, e in s_.items()}

def smul(a_, b_, maxo=LMAX):
    out = {}
    for i, ei in a_.items():
        if ei == 0:
            continue
        for j, ej in b_.items():
            if ej == 0 or i + j > maxo:
                continue
            out[i + j] = out.get(i + j, 0) + ei * ej
    return out

def sd(a, s_, maxo=LMAX):
    """two-scale derivative d^v_a of a series"""
    out = {}
    for k, e in s_.items():
        if e == 0:
            continue
        out[k] = out.get(k, 0) + sp.diff(e, X[a])
        if a == 0 and k - 1 <= maxo:
            out[k - 1] = out.get(k - 1, 0) + dth(e)
    return {k: e for k, e in out.items() if k <= maxo}

# G and its inverse as series in lam
G = [[{0: g0[i, j], 1: W[i, j]} for j in range(n)] for i in range(n)]
M1 = g0inv * W * g0inv
M2 = g0inv * W * g0inv * W * g0inv
Ginv = [[{0: g0inv[i, j], 1: -M1[i, j], 2: M2[i, j]} for j in range(n)] for i in range(n)]

# Christoffels of g0
G0 = [[[sp.simplify(sum(g0inv[p, q] * (sp.diff(g0[b, q], X[a]) + sp.diff(g0[a, q], X[b])
                                       - sp.diff(g0[a, b], X[q])) for q in range(n)) / 2)
        for b in range(n)] for a in range(n)] for p in range(n)]

dG = [[[sd(a, G[b][q]) for q in range(n)] for b in range(n)] for a in range(n)]
Gam = [[[None] * n for _ in range(n)] for _ in range(n)]
for p in range(n):
    for a in range(n):
        for b in range(a, n):
            acc = {}
            for q in range(n):
                br = sadd(dG[a][b][q], dG[b][a][q], sscale(-1, dG[q][a][b]))
                acc = sadd(acc, smul(Ginv[p][q], br))
            acc = sscale(sp.Rational(1, 2), acc)
            Gam[p][a][b] = Gam[p][b][a] = acc
print('Christoffels done %.1fs' % (time.time() - t0), flush=True)

# D^p = G^ab (Gam - Gam0)^p_ab
Cd = [[[sadd(Gam[p][a][b], {0: -G0[p][a][b]}) for b in range(n)] for a in range(n)] for p in range(n)]
D = []
for p in range(n):
    acc = {}
    for a in range(n):
        for b in range(n):
            acc = sadd(acc, smul(Ginv[a][b], Cd[p][a][b]))
    D.append(acc)
print('D done %.1fs' % (time.time() - t0), flush=True)

OUTMAX = 1
trG = [sadd(*[Gam[p][p][a] for p in range(n)]) for a in range(n)]
RH = {}
for a in range(n):
    for b in range(a, n):
        acc = {}
        for p in range(n):
            acc = sadd(acc, sd(p, Gam[p][a][b], OUTMAX))
        acc = sadd(acc, sscale(-1, sd(b, trG[a], OUTMAX)))
        for p in range(n):
            acc = sadd(acc, smul(trG[p], Gam[p][a][b], OUTMAX))
            for q in range(n):
                acc = sadd(acc, sscale(-1, smul(Gam[p][b][q], Gam[q][a][p], OUTMAX)))
        # gauge term: -(1/2)(G_ap nabla_b D^p + G_bp nabla_a D^p), nabla = d^v + Gamma0
        gt = {}
        for p in range(n):
            nbD = sd(b, D[p], OUTMAX)
            naD = sd(a, D[p], OUTMAX)
            for q in range(n):
                if G0[p][b][q] != 0:
                    nbD = sadd(nbD, sscale(G0[p][b][q], D[q]))
                if G0[p][a][q] != 0:
                    naD = sadd(naD, sscale(G0[p][a][q], D[q]))
            gt = sadd(gt, smul(G[a][p], nbD, OUTMAX), smul(G[b][p], naD, OUTMAX))
        if control != 'nogauge':
            acc = sadd(acc, sscale(-sp.Rational(1, 2), gt))
        RH[(a, b)] = {k: e for k, e in acc.items() if k <= OUTMAX}
print('Ric^H done %.1fs' % (time.time() - t0), flush=True)

def dfact(m):
    return sp.factorial2(m) if m > 0 else 1

def mean(e):
    e = sp.expand(e)
    p = sp.Poly(e, C, S)
    out = 0
    for (i, j), cf in p.terms():
        if i % 2 == 0 and j % 2 == 0:
            out += cf * sp.Rational(dfact(i - 1) * dfact(j - 1), dfact(i + j))
    return out

names = ['v', 'r', 't', 'x1', 'x2']
ok = True
# order -1 vanishes identically
for (a, b), ser in RH.items():
    e = sp.simplify(sp.expand(ser.get(-1, 0)))
    if e != 0:
        ok = False
        print('R^(-1)', names[a], names[b], 'NONZERO:', e)
print('R^(-1) = 0 checked %.1fs' % (time.time() - t0), flush=True)

# mean of order 0: (3 mu'/(2r^3) - (1/4)<|d_theta W|^2>) dv dv, with <|d_th W_TT|^2> = (4/3) A^2 E^2 H^2 (c^4+s^4) r^-3
expect0 = {(0, 0): 3 * sp.diff(mu, v) / (2 * r**3)
           - sp.Rational(1, 4) * sp.Rational(4, 3) * A**2 * E**2 * H**2 * (c**4 + s**4) / r**3}
for (a, b), ser in RH.items():
    m0 = mean(ser.get(0, 0))
    d = sp.simplify(m0 - expect0.get((a, b), 0))
    if d != 0:
        ok = False
        print('<R^(0)>', names[a], names[b], 'differs by', d)
print('<R^(0)> checked %.1fs' % (time.time() - t0), flush=True)

# mean of order 1: -(4/9) A^2 E^2 H^2 r^-3 sin 2t in the (v, t) component
expect1 = {(0, 2): -sp.Rational(4, 9) * A**2 * E**2 * H**2 * sp.sin(2 * t) / r**3}
for (a, b), ser in RH.items():
    m1 = mean(ser.get(1, 0))
    d = sp.simplify(m1 - expect1.get((a, b), 0))
    print('<R^(1)>_%s%s = %s   (difference from stated: %s)' % (names[a], names[b], sp.simplify(m1), d),
          flush=True)
    if d != 0:
        ok = False
print('total %.1fs' % (time.time() - t0))
print('PASS' if ok else 'FAIL')
