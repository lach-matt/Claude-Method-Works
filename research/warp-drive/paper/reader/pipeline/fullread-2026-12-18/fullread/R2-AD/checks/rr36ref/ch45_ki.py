# Chapter 45 (64-rw-gauge.md): checks of the Kodama-Ishibashi formulas used there, from scratch.
#  (1) lem:rw-potentials: Q of eq:s15-ki-q rewritten in H; r^2 W_S and r^2 W_T.
#  (2) thm:rw-ki (T): V_T from the H_T equation of thm:s15-ki (T).
#  (3) thm:rw-ki (S), eq:np-10-1: h = F_ab S dy^a dy^b + 2 r^2 F S gamma, with F, F_ab given by eq:np-10-1 from a
#      solution Phi of the master equation, satisfies DRic(h) = 0 identically (master equation used to remove
#      mixed derivatives).  Computed in the ingoing chart (v, r, th, p1, p2), S(th) a generic class harmonic.
#  (4) lem:rw-coefficients: rF in the ingoing chart.
# Run: python3 ch45_ki.py
import sympy as sp

v, r, th, p1, p2 = sp.symbols('v r theta phi1 phi2', real=True)
m0, k2 = sp.symbols('m0 k2', positive=True)
X = [v, r, th, p1, p2]
f = 1 - m0/r**2
vs = m0/r**2            # varsigma
pp = k2 - 3             # frak p
H = pp + 6*vs

# ---------------- (1) potentials
s, Hs, ps = sp.symbols('s H p')
Q = 1296*s**3 + (624*ps - 144)*s**2 + 36*ps*(ps - 12)*s + 16*ps**3 + 60*ps**2
Qh = sp.expand(Q.subs(ps, Hs - 6*s))
claim = 16*Hs**3 + (60 - 252*s)*Hs**2 - (1152*s - 1920*s**2)*Hs + 4608*s**2*(1 - s)
print('(1) Q in H:', sp.simplify(Qh - claim) == 0)
# r^2 W_S = Q/(16 H^2) (V_S = f Q /(16 r^2 H^2), W = V/f)
k2s = sp.Symbol('k2s')
r2WS = (Qh/(16*Hs**2)).subs(Hs, k2s - 3 + 6*s)
claimWS = k2s + sp.Rational(3, 4) - sp.Rational(39, 4)*s - (72*s - 120*s**2)/(k2s - 3 + 6*s) \
    + 288*s**2*(1 - s)/(k2s - 3 + 6*s)**2
print('(1) r^2 W_S:', sp.simplify(r2WS - claimWS) == 0)

# ---------------- (2) tensor potential from the H_T equation (static chart, functions of t, r)
t = sp.Symbol('t')
kT2 = sp.Symbol('kT2')
Phi = sp.Function('Phi')(t, r)
HT = r**sp.Rational(-3, 2)*Phi
box = lambda u: -sp.diff(u, t, 2)/f + sp.diff(f*sp.diff(u, r), r)
eqH = box(HT) + (3/r)*f*sp.diff(HT, r) - (kT2 + 2)/r**2*HT
VT = (f/r**2)*(kT2 + 2 + sp.Rational(3, 4) + 9*m0/(4*r**2))
eqPhi = box(Phi) - VT/f*Phi
print('(2) V_T:', sp.simplify(sp.expand(eqH*r**sp.Rational(3, 2) - eqPhi)) == 0)

# ---------------- (3) scalar reconstruction
# Phi(v, r) master field; jets as symbols P[a,b] = d_v^a d_r^b Phi
NMAX = 6
P = {(a, b): sp.Symbol('P_%d_%d' % (a, b)) for a in range(NMAX) for b in range(NMAX)}
PhiF = sp.Function('F0')(v, r)
WS = claimWS.subs({k2s: k2, s: vs})/r**2
# master equation in the ingoing chart: 2 d_v d_r Phi + d_r(f d_r Phi) = W Phi
# => d_v d_r Phi = (W Phi - f' Phi_r - f Phi_rr)/2
mixed_rhs = (WS*PhiF - sp.diff(f, r)*sp.diff(PhiF, r) - f*sp.diff(PhiF, r, 2))/2

def to_jets(expr):
    """replace derivatives of PhiF by P symbols"""
    reps = {}
    for d in expr.atoms(sp.Derivative):
        if d.expr == PhiF:
            a = sum(c for (x, c) in d.variable_count if x == v)
            b = sum(c for (x, c) in d.variable_count if x == r)
            reps[d] = P[(a, b)]
    expr = expr.xreplace(reps)
    return expr.xreplace({PhiF: P[(0, 0)]})

# reduction rule: P[a,b] with a>=1,b>=1 -> d_v^(a-1) d_r^(b-1) mixed_rhs
mixed_cache = {}
def mixed(a, b):
    if (a, b) not in mixed_cache:
        e = mixed_rhs
        if a - 1:
            e = sp.diff(e, v, a - 1)
        if b - 1:
            e = sp.diff(e, r, b - 1)
        mixed_cache[(a, b)] = to_jets(e)
    return mixed_cache[(a, b)]

def reduce(expr):
    expr = sp.expand(expr)
    for _ in range(20):
        syms = [P[(a, b)] for (a, b) in P if a >= 1 and b >= 1 and expr.has(P[(a, b)])]
        if not syms:
            return expr
        expr = sp.expand(expr.xreplace({sy: mixed(*[k for k in P if P[k] == sy][0]) for sy in syms}))
    raise RuntimeError('no convergence')

# background metric, ingoing chart
g = sp.zeros(5, 5)
g[0, 0] = -f; g[0, 1] = g[1, 0] = 1
g[2, 2] = r**2; g[3, 3] = r**2*sp.cos(th)**2; g[4, 4] = r**2*sp.sin(th)**2
gi = g.inv()
Gam = [[[sp.simplify(sum(gi[a, d]*(sp.diff(g[d, b], X[c]) + sp.diff(g[d, c], X[b]) - sp.diff(g[b, c], X[d]))
                         for d in range(5))/2) for c in range(5)] for b in range(5)] for a in range(5)]

Sf = sp.Function('S')(th)
# class harmonic: S'' = -2 cot(2 th) S' - k2 S
S2 = -2*sp.cot(2*th)*sp.diff(Sf, th) - k2*Sf

def reduceS(expr):
    expr = expr.subs(sp.Derivative(Sf, (th, 3)), sp.diff(S2, th))
    expr = expr.subs(sp.Derivative(Sf, (th, 2)), S2)
    expr = expr.subs(sp.Derivative(Sf, (th, 2)), S2)
    return expr

def dRic(h):
    # delta Gamma^a_bc = 1/2 g^ad (d_b h_dc + d_c h_db - d_d h_bc) - g^ae h_ed Gamma^d_bc
    dG = [[[sum(gi[a, d]*(sp.diff(h[d, c], X[b]) + sp.diff(h[d, b], X[c]) - sp.diff(h[b, c], X[d])) for d in range(5))/2
            - sum(gi[a, e]*h[e, d]*Gam[d][b][c] for e in range(5) for d in range(5))
            for c in range(5)] for b in range(5)] for a in range(5)]
    R = sp.zeros(5, 5)
    for b in range(5):
        for d in range(b, 5):
            e_ = sum(sp.diff(dG[a][b][d], X[a]) for a in range(5)) - sum(sp.diff(dG[a][a][b], X[d]) for a in range(5))
            e_ += sum(dG[a][a][e]*Gam[e][b][d] + Gam[a][a][e]*dG[e][b][d] - dG[a][d][e]*Gam[e][b][a]
                      - Gam[a][d][e]*dG[e][b][a] for a in range(5) for e in range(5))
            R[b, d] = R[d, b] = e_
    return R

# eq:np-10-1 in the ingoing chart, Phi~ = r^(3/2) H Phi
Pt = r**sp.Rational(3, 2)*H*PhiF
Dr_DPt = sp.diff(Pt, v) + f*sp.diff(Pt, r)         # g^{ab} d_a r d_b
Ft = ((2*H - 3*r*sp.diff(f, r))*Pt + 6*r*Dr_DPt)/(12*r**2*H)     # F~ = r F
fp = sp.diff(f, r)
def hess(u):
    uv, ur = sp.diff(u, v), sp.diff(u, r)
    return sp.Matrix([[sp.diff(u, v, 2) - fp/2*uv - f*fp/2*ur, sp.diff(u, v, r) + fp/2*ur],
                      [sp.diff(u, v, r) + fp/2*ur, sp.diff(u, r, 2)]])
Hs_ = hess(Pt)
boxPt = 2*sp.diff(Pt, v, r) + fp*sp.diff(Pt, r) + f*sp.diff(Pt, r, 2)
gab = sp.Matrix([[-f, 1], [1, 0]])
A = (Hs_ - boxPt*gab/2)/H                              # = F~_ab + F~ g_ab
Ftab = A - Ft*gab
# h = F_ab S dy^a dy^b + 2 r^2 F S gamma,  F = F~/r, F_ab = F~_ab / r
h = sp.zeros(5, 5)
for a in range(2):
    for b in range(2):
        h[a, b] = Ftab[a, b]/r*Sf
h[2, 2] = 2*r**2*Ft/r*Sf
h[3, 3] = 2*r**2*Ft/r*Sf*sp.cos(th)**2
h[4, 4] = 2*r**2*Ft/r*Sf*sp.sin(th)**2

R = dRic(h)
ok = True
for (i, j) in [(0, 0), (0, 1), (1, 1), (0, 2), (1, 2), (2, 2), (3, 3), (4, 4), (2, 3), (0, 3)]:
    e_ = reduceS(R[i, j])
    e_ = to_jets(e_)
    e_ = reduce(e_)
    e_ = sp.simplify(sp.factor(e_))
    # factor() leaves a product; a factor in theta alone that is a trigonometric identity equal to 0 makes the
    # component vanish. Decide each such factor exactly in exponential form.
    z = e_
    if e_ != 0:
        for fac in sp.Mul.make_args(e_):
            base = fac.as_base_exp()[0]
            if base.free_symbols == {th} and not base.has(sp.Derivative):
                if sp.simplify(sp.expand(base.rewrite(sp.exp))) == 0:
                    z = sp.Integer(0)
                    break
    print('(3) DRic component', (i, j), 'reduces to', z)
    ok = ok and z == 0
print('(3) scalar reconstruction gives a vacuum solution:', ok)

# ---------------- (4) rF in the ingoing chart (lem:rw-coefficients)
psi = r**sp.Rational(3, 2)*PhiF
claim_rF = pp/(6*r**2)*psi + (vs - 12*f*vs/H)/(2*r**2)*psi + sp.diff(psi, v)/(2*r) + f/(2*r)*sp.diff(psi, r)
print('(4) rF of lem:rw-coefficients:', sp.simplify(Ft - claim_rF) == 0)
# coefficient of Phi in rF (iii): r^(-1/2)(p/6 + s/2 - 6 f s/H + 3f/4)
cPhi = sp.expand(to_jets(Ft)).coeff(P[(0, 0)])
print('(4) coefficient of Phi in rF:', sp.simplify(cPhi - r**sp.Rational(-1, 2)*(pp/6 + vs/2 - 6*f*vs/H + 3*f/4)) == 0)
