"""RR41 check c06: the R^4 identities and the computations of lem:sp-two-roots (a), (b), and the sets sigma^(2),
sigma^(3) of prop:is-ci-pp (71-explicit-constants.md). sympy, exact; the symbolic exponent a is kept symbolic and the
identities are tested at two rational points with integer r."""
import sympy as sp
from itertools import combinations_with_replacement as cwr

ok = True
def chk(name, cond):
    global ok
    print(("PASS " if cond else "FAIL ") + name)
    ok = ok and bool(cond)

X = sp.symbols("x1:5", real=True)
a, io, e = sp.symbols("a iota e")
r = sp.sqrt(sum(t**2 for t in X))
n = [t / r for t in X]
A = sp.Matrix([[0, 1, 2, -3], [-1, 0, 5, 7], [-2, -5, 0, 11], [3, -7, -11, 0]])  # antisymmetric: rotation 1-form
W = [sum(A[i, j] * X[j] for j in range(4)) for i in range(4)]
def lap(f): return sum(sp.diff(f, t, 2) for t in X)
pts = [dict(zip(X, (1, 2, 2, 4))), dict(zip(X, (2, 4, 5, 6)))]   # r = 5, r = 9
def same(lhs, rhs):
    for P in pts:
        R = sp.sqrt(sum(v**2 for v in P.values()))
        d = sp.simplify(sp.expand_power_base((lhs - rhs).subs(P) / R**a, force=True))
        if sp.simplify(d) != 0:
            return False
    return True
chk("x.W = 0 and Killing", sp.expand(sum(X[i] * W[i] for i in range(4))) == 0 and all(sp.diff(W[j], X[i]) + sp.diff(W[i], X[j]) == 0 for i in range(4) for j in range(4)))
chk("Delta r^a = a(a+2) r^(a-2)", same(lap(r**a), a*(a + 2)*r**(a - 2)))
ok_ij = all(same(lap(r**a*n[i]*n[j]), r**(a - 2)*((a - 2)*(a + 4)*n[i]*n[j] + 2*(1 if i == j else 0))) for i in range(4) for j in range(i, 4))
chk("Delta(r^a n_i n_j)", ok_ij)
chk("d_j(r^a delta_ij) = a r^(a-1) n_i", all(same(sp.diff(r**a, X[i]), a*r**(a - 1)*n[i]) for i in range(4)))
chk("d_j(r^a n_i n_j) = (a+3) r^(a-1) n_i", all(same(sum(sp.diff(r**a*n[i]*n[j], X[j]) for j in range(4)), (a + 3)*r**(a - 1)*n[i]) for i in range(4)))
chk("d_j(r^a x_i W_j) = r^a W_i", all(same(sum(sp.diff(r**a*X[i]*W[j], X[j]) for j in range(4)), r**a*W[i]) for i in range(4)))
chk("d_j(r^a x_j W_i) = (a+5) r^a W_i", all(same(sum(sp.diff(r**a*X[j]*W[i], X[j]) for j in range(4)), (a + 5)*r**a*W[i]) for i in range(4)))
chk("Delta(r^a (x_i W_j + x_j W_i)) = a(a+6) r^(a-2)(...)",
    all(same(lap(r**a*(X[i]*W[j] + X[j]*W[i])), a*(a + 6)*r**(a - 2)*(X[i]*W[j] + X[j]*W[i])) for i in range(4) for j in range(i, 4)))
# (a): K_s0 and K_v1 with a = -iota (spatial components; the time components vanish)
d = lambda i, j: 1 if i == j else 0
us0 = [[r**(-io)*(d(i, j) - 4*n[i]*n[j]) for j in range(4)] for i in range(4)]
uv1 = [[sp.Rational(1, 2)*r**(-io - 2)*(X[i]*W[j] + X[j]*W[i]) for j in range(4)] for i in range(4)]
def same_i(lhs, rhs):
    return same(lhs.subs(io, -a), rhs.subs(io, -a))
chk("(a) K_s0: Delta u = (iota+2)(iota-4) r^-2 u", all(same_i(lap(us0[i][j]), (io + 2)*(io - 4)*r**-2*us0[i][j]) for i in range(4) for j in range(i, 4)))
chk("(a) K_s0: delta u = -3(iota-4) r^(-iota-1) dr",
    all(same_i(-sum(sp.diff(us0[i][j], X[j]) for j in range(4)), -3*(io - 4)*r**(-io - 1)*n[i]) for i in range(4)))
chk("(a) K_v1: Delta u = (iota+2)(iota-4) r^-2 u", all(same_i(lap(uv1[i][j]), (io + 2)*(io - 4)*r**-2*uv1[i][j]) for i in range(4) for j in range(i, 4)))
chk("(a) K_v1: delta u = (1/2)(iota-4) r^(-iota-1) V, V = W/r",
    all(same_i(-sum(sp.diff(uv1[i][j], X[j]) for j in range(4)), sp.Rational(1, 2)*(io - 4)*r**(-io - 1)*W[i]/r) for i in range(4)))
chk("(a) iota_{d_r} u: K_s0 gives -3 r^-iota dr, K_v1 gives (1/2) r^-iota V",
    all(same_i(sum(n[j]*us0[i][j] for j in range(4)), -3*r**(-io)*n[i]) and
        same_i(sum(n[j]*uv1[i][j] for j in range(4)), sp.Rational(1, 2)*r**(-io)*W[i]/r) for i in range(4)))
chk("(a) iota^2 - 2 iota - 8 = (iota+2)(iota-4)", sp.expand(io**2 - 2*io - 8 - (io + 2)*(io - 4)) == 0)
# (b): Z with metric -dt^2 + sum dx^2; trace, Gbar, divergence, Laplacian
tr = 6*e + 4*(4 - e) - (4 + 2*e)
chk("(b) tr Z = 12", sp.expand(tr) == 12)
Gs = [[r**-2*((4 - e)*d(i, j) - (4 + 2*e)*n[i]*n[j]) - sp.Rational(1, 2)*d(i, j)*12*r**-2 for j in range(4)] for i in range(4)]
chk("(b) spatial part of Gbar u = r^-2(-(2+e) delta - (4+2e) n n)",
    all(sp.simplify(Gs[i][j] - r**-2*(-(2 + e)*d(i, j) - (4 + 2*e)*n[i]*n[j])) == 0 for i in range(4) for j in range(4)))
chk("(b) time part: -6e - (1/2)(-1)(12) = 6 - 6e", sp.expand(-6*e + 6) == 6 - 6*e)
chk("(b) delta Gbar u = 0", all(sp.simplify(sum(sp.diff(Gs[i][j], X[j]) for j in range(4)).subs(pts[0])) == 0 for i in range(4)))
us = [[r**-2*((4 - e)*d(i, j) - (4 + 2*e)*n[i]*n[j]) for j in range(4)] for i in range(4)]
chk("(b) -Delta u = 4(e+2) r^-4 K_s0 (spatial), time part harmonic",
    all(sp.simplify((-lap(us[i][j]) - 4*(e + 2)*r**-4*(d(i, j) - 4*n[i]*n[j])).subs(pts[1])) == 0 for i in range(4) for j in range(i, 4))
    and sp.simplify(lap(r**-2).subs(pts[0])) == 0)
chk("(b) Ebar^Y Gbar u: 2*6e - 12e = 0", 2*6*e - 12*e == 0)
# (c) of lem:sp-two-roots: (a) at iota = 3 and 2
S = sp.symbols("S")
chk("(c) (3-4)(2S-3-2) = 2(5/2-S), (2-4)(2S-2-2) = 4(2-S), 4(3/2-S) = 4(2-S) - 2",
    sp.expand((3 - 4)*(2*S - 5) - 2*(sp.Rational(5, 2) - S)) == 0 and sp.expand((2 - 4)*(2*S - 4) - 4*(2 - S)) == 0
    and sp.expand(4*(sp.Rational(3, 2) - S) - (4*(2 - S) - 2)) == 0)
# prop:is-ci-pp: sigma^(2), sigma^(3)
sig = [0, 99, 100, 200]
s2 = sorted(set(sum(c) for c in cwr(sig, 2)))
s3 = sorted(set(sum(c) for c in cwr(sig, 3)))
chk("sigma^(2) as printed", s2 == [0, 99, 100, 198, 199, 200, 299, 300, 400])
chk("sigma^(3) as printed", s3 == [0, 99, 100, 198, 199, 200, 297, 298, 299, 300, 398, 399, 400, 499, 500, 600])
print("ALL PASS" if ok else "SOME FAIL")
