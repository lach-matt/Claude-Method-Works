"""RR49 check: second-derivative (principal) parts of the Ricci tensor of a metric in
natural double-null form  g = -2 W (du dv + dv du) + gamma_AB (dth^A - b^A du)(dth^B - b^B du),
W = Omega^2, with two angles (x, y) in place of the three of S^3 (the claims are
dimension-independent in form).  Ricci is computed from the Christoffel symbols; only the
terms d Gamma carry second derivatives, so those are collected.

Checks (lem:civp-axes-principal, proof):
  1. the stated inverse metric is the inverse;
  2. no second u-derivative of any metric function in E(Lb, d_v), E(Lb, d_A), E(d_A, d_B);
     Ric_uu does contain d_u^2;
  3. coefficients of the d_u d_v and d_u d_C terms agree with the displayed formulas
       E(Lb,d_A) = -(1/(4W)) gam_AC d_u d_v b^C + 1/2 gam^CD (d_D d_u gam_CA - d_A d_u gam_CD)
                   - (1/(2W)) d_u d_A W + (first-derivative terms)
       E(Lb,d_v) = -(1/W) d_u d_v W - 1/2 gam^CD d_u d_v gam_CD + ...
                 (= -(2/Omega) d_u d_v Omega + ... )
       E(d_A,d_B) = (1/(2W)) d_u d_v gam_AB + (no second derivative containing d_u)
     and that Ric_Av holds no second derivative containing d_u.
Run: python3 check_principal.py
"""
import itertools
import sympy as sp

u, v, x, y = X = sp.symbols('u v x y')
W = sp.Function('W')(*X)
b1, b2 = sp.Function('b1')(*X), sp.Function('b2')(*X)
g11, g12, g22 = (sp.Function(n)(*X) for n in ('g11', 'g12', 'g22'))
gam = sp.Matrix([[g11, g12], [g12, g22]])
b = sp.Matrix([b1, b2])
n = 4
# components in order (u, v, x, y)
g = sp.zeros(4, 4)
g[0, 1] = g[1, 0] = -2 * W
bl = gam * b  # b_A = gam_AB b^B
g[0, 0] = (b.T * gam * b)[0]
for A in range(2):
    g[0, 2 + A] = g[2 + A, 0] = -bl[A]
    for B in range(2):
        g[2 + A, 2 + B] = gam[A, B]
# stated inverse: g^uu = g^uA = g^vv = 0, g^uv = -1/(2W), g^vA = -b^A/(2W), g^AB = gam^AB
gami = gam.inv()
gi = sp.zeros(4, 4)
gi[0, 1] = gi[1, 0] = -1 / (2 * W)
for A in range(2):
    gi[1, 2 + A] = gi[2 + A, 1] = -b[A] / (2 * W)
    for B in range(2):
        gi[2 + A, 2 + B] = gami[A, B]
# g^vv: from -(2W)^{-1}(Lb (x) d_v + d_v (x) Lb) + gam^AB d_A d_B with Lb = d_u + b^A d_A:
# vv component is 0.  Check g * gi = I.
assert sp.simplify(g * gi - sp.eye(4)) == sp.zeros(4, 4), 'inverse metric wrong'
print('1. inverse metric as stated: OK')

Gam = [[[sp.S(0)] * n for _ in range(n)] for _ in range(n)]
for l, m, k in itertools.product(range(n), repeat=3):
    Gam[l][m][k] = sum(gi[l, r] * (sp.diff(g[r, m], X[k]) + sp.diff(g[r, k], X[m])
                                    - sp.diff(g[m, k], X[r])) for r in range(n)) / 2


def ric2(m, k):
    """second-derivative part of Ric_mk = d_l Gam^l_mk - d_k Gam^l_lm + (first-derivative terms)"""
    return sum(sp.diff(Gam[l][m][k], X[l]) for l in range(n)) - sum(sp.diff(Gam[l][l][m], X[k]) for l in range(n))


funcs = [W, b1, b2, g11, g12, g22]
second = {}
for f in funcs:
    for i, j in itertools.combinations_with_replacement(range(4), 2):
        second[(f, i, j)] = sp.Derivative(f, X[i], X[j]) if i != j else sp.Derivative(f, (X[i], 2))
syms = {key: sp.Symbol('D_%s_%s%s' % (str(key[0].func), 'uvxy'[key[1]], 'uvxy'[key[2]])) for key in second}


def sec_part(expr):
    """replace second derivatives by symbols and keep the part linear in them"""
    e = sp.expand(expr.doit())
    rep = {}
    for key, d in second.items():
        rep[d.doit()] = syms[key]
    e = e.subs(rep)
    out = 0
    for key, s in syms.items():
        c = sp.simplify(e.coeff(s))
        if c != 0:
            out += c * s
    return out


R = {}
for m, k in [(0, 0), (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 2), (2, 3), (3, 3)]:
    R[(m, k)] = sec_part(ric2(m, k))
    R[(k, m)] = R[(m, k)]


def has_u(key):
    return 0 in key[1:]


def u_terms(expr):
    expr = sp.expand(expr)
    return sum(expr.coeff(syms[key]) * syms[key] for key in syms if has_u(key))


# 2. d_u^2 terms
uu = [syms[(f, 0, 0)] for f in funcs]
ELv = sp.expand(R[(0, 1)] + b1 * R[(2, 1)] + b2 * R[(3, 1)])
ELA = [sp.expand(R[(0, 2 + A)] + b1 * R[(2, 2 + A)] + b2 * R[(3, 2 + A)]) for A in range(2)]
EAB = {(A, B): R[(2 + A, 2 + B)] for A in range(2) for B in range(2)}
for name, e in [('E(Lb,d_v)', ELv), ('E(Lb,d_x)', ELA[0]), ('E(Lb,d_y)', ELA[1])] + \
        [('E(d_%s,d_%s)' % ('xy'[A], 'xy'[B]), EAB[(A, B)]) for A in range(2) for B in range(2)]:
    assert all(sp.simplify(e.coeff(s)) == 0 for s in uu), name + ' contains d_u^2'
assert any(sp.simplify(R[(0, 0)].coeff(s)) != 0 for s in uu)
print('2. no d_u^2 in E(Lb,d_v), E(Lb,d_A), E(d_A,d_B); Ric_uu contains d_u^2: OK')

# Ric_uA alone keeps -(b^C/(2W)) d_u d_v gam_CA, which b^B Ric_BA cancels (as the proof says)
_gs = {(0, 0): g11, (0, 1): g12, (1, 0): g12, (1, 1): g22}
for A in range(2):
    rua = u_terms(R[(0, 2 + A)])
    got = sum(rua.coeff(syms[(f, 0, 1)]) * syms[(f, 0, 1)] for f in (g11, g12, g22))
    want = -sum([b1, b2][C] * syms[(_gs[(C, A)], 0, 1)] for C in range(2)) / (2 * W)
    assert sp.simplify(sp.expand(got - want)) == 0
print('   Ric_uA carries -(b^C/(2W)) d_u d_v gam_CA, cancelled by b^B Ric_BA: OK')
# Ric_Av: no second derivative with a u
for A in range(2):
    assert sp.simplify(u_terms(R[(2 + A, 1)])) == 0
print('   Ric_Av holds no second derivative containing d_u: OK')

# 3. coefficients
S = syms
gl = [[g11, g12], [g12, g22]]
gu = gami
gsym = {(0, 0): g11, (0, 1): g12, (1, 0): g12, (1, 1): g22}
claimELv = -S[(W, 0, 1)] / W - sp.Rational(1, 2) * sum(gu[C, D] * S[(gsym[(C, D)], 0, 1)]
                                                 for C in range(2) for D in range(2))
assert sp.simplify(u_terms(ELv) - claimELv) == 0
print('3a. E(Lb,d_v) principal u-part = -(1/W) d_u d_v W - 1/2 gam^CD d_u d_v gam_CD: OK')

gfun = {(0, 0): g11, (0, 1): g12, (1, 0): g12, (1, 1): g22}
bfun = [b1, b2]


def dsym(f, i, j):
    i, j = sorted((i, j))
    return S[(f, i, j)]


for A in range(2):
    claim = -sum(gfun[(A, C)] * dsym(bfun[C], 0, 1) for C in range(2)) / (4 * W)
    claim += sp.Rational(1, 2) * sum(gu[C, D] * (dsym(gfun[(C, A)], 2 + D, 0) - dsym(gfun[(C, D)], 2 + A, 0))
                                     for C in range(2) for D in range(2))
    claim += -dsym(W, 0, 2 + A) / (2 * W)
    assert sp.simplify(u_terms(ELA[A]) - claim) == 0, A
print('3b. E(Lb,d_A) principal u-part as displayed: OK')
for A in range(2):
    for B in range(2):
        claim = dsym(gfun[(A, B)], 0, 1) / (2 * W)
        assert sp.simplify(u_terms(EAB[(A, B)]) - claim) == 0
print('3c. E(d_A,d_B) principal u-part = (1/(2W)) d_u d_v gam_AB, no d_u d_C term: OK')
# -(1/W) d_u d_v (Omega^2) = -(2/Omega) d_u d_v Omega + first-derivative terms
Om = sp.Function('Om')(u, v)
assert sp.simplify(sp.expand(-sp.diff(Om**2, u, v) / Om**2 + 2 * sp.diff(Om, u, v) / Om)
                   - (-2 * sp.diff(Om, u) * sp.diff(Om, v) / Om**2)) == 0
print('    -(1/Omega^2) d_u d_v Omega^2 = -(2/Omega) d_u d_v Omega - 2 d_uOm d_vOm/Om^2: OK')
print('ALL OK')
