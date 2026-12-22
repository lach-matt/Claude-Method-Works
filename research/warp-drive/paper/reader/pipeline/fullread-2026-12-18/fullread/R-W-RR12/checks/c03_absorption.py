"""R-W-RR12 check 03: orders and the Cauchy-Schwarz step of the repaired proof of prop:ii-f-2-5, and the s01 patch.

(1) s08 orders, as vectors (s; a, c, l; b) with e = (1;0,0,0;1), m = (2;-2,2,0;0), k = o - (m - e)/2:
    q in S^(2o - m + eps e); Op(q)* : H^(o - (1-eps)e) -> H^(-o + m - e), the dual of H^(o - m + e) (the G P u norm);
    (1 - eps) e >= e/2 iff eps <= 1/2; D_j of order -(1 - eps)e over a compact interior set at finite frequencies,
    where only the sf component is kept; T_r of sf order 2b + eps (principal symbol 2 l w_(2o) phi^2 r log),
    R_D of sf order 2b - 1 + 2 eps, inside 2o - e/2 iff eps <= 1/4.
(2) s01 orders, pairs (s, r) with 1 = (1, 1), m = (2, 0): q_eps of order 2s - m + delta 1; Op(q)* maps
    H^(s - 1 + delta 1) to H^(-s + m - 1), dual of H^(s - m + 1); s - 1 + delta 1 <= s - kappa 1 for delta <= 1 - kappa.
(3) Principal symbol of 2 l Re (D_j A)* Mt_jk W_k A, with sigma(D_j) = i d_j, d_j real: Re(-i d_j Mt_jk sigma(W_k))
    equals d_j Mt_jk Im sigma(W_k) when Mt is real; control: a complex Hermitian Mt breaks it.
(4) 2 Re <Mt X, Y> <= <Mt X, X> + <Mt Y, Y> for Mt >= 0 (real symmetric, acting on C^N-valued components);
    control: an indefinite Mt violates it.
Interpreter: python3 (3.13), stdlib only.
"""
from fractions import Fraction as F
import random, cmath

ok = True


def check(name, cond):
    global ok
    ok &= bool(cond)
    print(("PASS " if cond else "FAIL ") + name)


def add(*vs):
    return tuple(sum(c) for c in zip(*vs))


def sc(a, v):
    return tuple(a*c for c in v)


eps = F(1, 4)
o = (F(3, 2), F(1, 3), F(-2, 5), F(1, 7), F(-3, 4))      # an arbitrary order
e = (1, 0, 0, 0, 1)
m = (2, -2, 2, 0, 0)
k = add(o, sc(F(-1, 2), add(m, sc(-1, e))))
q = add(sc(2, o), sc(-1, m), sc(eps, e))
src = add(o, sc(-(1 - eps), e))
tgt = add(src, sc(-1, q))
check("(1) Op(q)* maps H^(o-(1-eps)e) to H^(-o+m-e)", tgt == add(sc(-1, o), m, sc(-1, e)))
check("(1) H^(-o+m-e) is dual to H^(o-m+e)", add(tgt, add(o, sc(-1, m), e)) == (0, 0, 0, 0, 0))
check("(1) o-(1-eps)e <= o-e/2 componentwise for eps = 1/4", all(x <= y for x, y in zip(src, add(o, sc(F(-1, 2), e)))))
check("(1) control: eps = 3/4 would exceed o-e/2 in the sf slot", add(o, sc(-(1 - F(3, 4)), e))[4] > add(o, sc(F(-1, 2), e))[4])
sf = 4
d_sf = -(1 - eps)                       # w_(m-e) ~ rho_sf at finite frequencies over a compact interior set, times log
two_k_sf = 2*k[sf]
check("(1) 2k has sf component 2b + 1", two_k_sf == 2*o[sf] + 1)
check("(1) T_r sf order 2b + eps (W_k of sf order 0 at finite frequencies)", two_k_sf + d_sf == 2*o[sf] + eps)
check("(1) R_D sf order 2b - 1 + 2eps <= 2b - 1/2 for eps <= 1/4", two_k_sf + 2*d_sf == 2*o[sf] - 1 + 2*eps
      and two_k_sf + 2*d_sf <= 2*o[sf] - F(1, 2))
# (2) s01
s_ = (F(5, 2), F(-1, 3)); one = (1, 1); mm = (2, 0); delta = F(1, 2); kappa = F(1, 4)
qq = add(sc(2, s_), sc(-1, mm), sc(delta, one))
src2 = add(s_, sc(-1, one), sc(delta, one))
check("(2) s01: Op(q)* maps H^(s-1+delta) to H^(-s+m-1)", add(src2, sc(-1, qq)) == add(sc(-1, s_), mm, sc(-1, one)))
check("(2) s01: dual of H^(s-m+1)", add(add(sc(-1, s_), mm, sc(-1, one)), add(s_, sc(-1, mm), one)) == (0, 0))
check("(2) s01: s-1+delta <= s-kappa for delta = 1/2, kappa = 1/4", all(x <= y for x, y in zip(src2, add(s_, sc(-kappa, one)))))
# (3) principal symbol
random.seed(7)
N = 4
d = [random.uniform(-1, 1) for _ in range(N)]
w = [complex(random.uniform(-1, 1), random.uniform(-1, 1)) for _ in range(N)]   # sigma(W_k), general
Mr = [[0.0]*N for _ in range(N)]
for i in range(N):
    for j in range(i, N):
        Mr[i][j] = Mr[j][i] = random.uniform(-1, 1)
lhs = sum((-1j*d[i]*Mr[i][j]*w[j]).real for i in range(N) for j in range(N))
rhs = sum(d[i]*Mr[i][j]*w[j].imag for i in range(N) for j in range(N))
check("(3) real Mt: Re(-i d Mt sigma(W)) = d Mt Im sigma(W)", abs(lhs - rhs) < 1e-12)
Mc = [[complex(Mr[i][j], 0) for j in range(N)] for i in range(N)]
Mc[0][1] += 0.5j; Mc[1][0] -= 0.5j                                               # Hermitian, not real
lhs_c = sum((-1j*d[i]*Mc[i][j]*w[j]).real for i in range(N) for j in range(N))
rhs_c = sum(d[i]*Mc[i][j]*w[j].imag for i in range(N) for j in range(N))
check("(3) control: complex Hermitian Mt breaks it (r would not be real)", abs(lhs_c - rhs_c) > 1e-6 and abs(rhs_c.imag) > 1e-6)


# (4) Cauchy-Schwarz
def form(M, X, Y):
    return sum((M[i][j]*sum(X[j][c]*Y[i][c].conjugate() for c in range(len(X[0])))) for i in range(N) for j in range(N))


def psd(n):
    B = [[random.uniform(-1, 1) for _ in range(n)] for _ in range(n)]
    return [[sum(B[i][l]*B[j][l] for l in range(n)) for j in range(n)] for i in range(n)]


def vec():
    return [[complex(random.gauss(0, 1), random.gauss(0, 1)) for _ in range(3)] for _ in range(N)]


worst = min((form(M, X, X).real + form(M, Y, Y).real - 2*form(M, X, Y).real)
            for M, X, Y in ((psd(N), vec(), vec()) for _ in range(2000)))
check("(4) 2Re<MX,Y> <= <MX,X> + <MY,Y> for Mt >= 0 (2000 random cases, min margin %.2e)" % worst, worst >= -1e-10)
Mi = [[1.0 if i == j else 0.0 for j in range(N)] for i in range(N)]; Mi[0][0] = -1.0
X = [[0j]*3 for _ in range(N)]; X[0][0] = 1; Y = [[0j]*3 for _ in range(N)]; Y[0][0] = -1
check("(4) control: indefinite Mt violates it", form(Mi, X, X).real + form(Mi, Y, Y).real - 2*form(Mi, X, Y).real < 0)
print("ALL PASS" if ok else "SOME FAIL")
