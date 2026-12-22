"""RR24 check 3: the rows (eq:iii-h-3-1, rem:s18-rows) and the 11 x 11 pairing matrix of prop:iii-h-3-2.

(1) rem:s18-rows: with tau : S_1 (dim 4) -> b (dim 7) isometric, the pairing matrix [[I7, tau], [tau^T, I4]] of the
    eleven states (columns g, h) with the rows (f*_1, f*_2) has the block-diagonal blocks I (so [Hin26, (10.6b)] holds)
    and a 4-dimensional kernel {(-tau S, S)}: the state g(-tau S) + h(S) has zero pairings. Same in 3+1 (4 and 3).
    A random isometric tau (QR of a rational matrix, checked exactly) gives the same.
(2) The pairing system of prop:iii-h-3-2: rows (m, S, A) of sizes 1, 4, 6, columns (s0, s1, v1), block upper triangular
    with unknown entries above the diagonal; its determinant in orthonormal bases is 3 pi^2 (3 pi^2 m/2)^4 (2 pi^2 m)^6.
"""
import sympy as sp
import random

def kernel_dim_and_check(nb, ns, tau):
    M = sp.BlockMatrix([[sp.eye(nb), tau], [tau.T, sp.eye(ns)]]).as_explicit()
    ker = M.nullspace()
    for j in range(ns):
        Svec = sp.Matrix([1 if i == j else 0 for i in range(ns)])
        v = sp.Matrix.vstack(-tau * Svec, Svec)
        assert M * v == sp.zeros(nb + ns, 1)
    return len(ker), M

for (nb, ns) in [(7, 4), (4, 3)]:
    tau = sp.zeros(nb, ns)
    for j in range(ns):
        tau[j, j] = 1
    assert tau.T * tau == sp.eye(ns)
    kd, M = kernel_dim_and_check(nb, ns, tau)
    assert kd == ns, kd
    print(f"(1) dim b = {nb}, dim S_1 = {ns}: kernel of the pairing matrix has dimension {kd} = dim S_1   [OK]")

# an isometric tau with rational entries: Cayley-type construction from a skew matrix gives an orthogonal 7x7 Q
random.seed(1)
A = sp.zeros(7, 7)
for i in range(7):
    for j in range(i + 1, 7):
        x = sp.Rational(random.randint(-5, 5), random.randint(1, 5))
        A[i, j] = x; A[j, i] = -x
Q = (sp.eye(7) - A) * (sp.eye(7) + A).inv()
assert sp.simplify(Q.T * Q - sp.eye(7)) == sp.zeros(7, 7)
tau = Q[:, :4]
kd, M = kernel_dim_and_check(7, 4, tau)
assert kd == 4
print("(1') a generic rational isometry tau: kernel dimension 4   [OK]")

# (2) the triangular system
m, pi = sp.symbols('m'), sp.pi
X = sp.Matrix(1, 6, lambda i, j: sp.Symbol(f'x{j}'))         # (m-row, v1-columns) unknown
Y = sp.Matrix(4, 6, lambda i, j: sp.Symbol(f'y{i}{j}'))      # (S-rows, v1-columns) unknown
top = sp.Matrix.hstack(sp.Matrix([[3 * pi**2]]), sp.zeros(1, 4), X)
mid = sp.Matrix.hstack(sp.zeros(4, 1), sp.Rational(3, 2) * pi**2 * m * sp.eye(4), Y)
bot = sp.Matrix.hstack(sp.zeros(6, 1), sp.zeros(6, 4), 2 * pi**2 * m * sp.eye(6))
Mfull = sp.Matrix.vstack(top, mid, bot)
d = sp.factor(Mfull.det())
want = 3 * pi**2 * (sp.Rational(3, 2) * pi**2 * m)**4 * (2 * pi**2 * m)**6
assert sp.simplify(d - want) == 0
print("(2) det of the 11 x 11 block upper triangular matrix =", d, "  [OK]; nonzero for m != 0")
print("ALL OK")
