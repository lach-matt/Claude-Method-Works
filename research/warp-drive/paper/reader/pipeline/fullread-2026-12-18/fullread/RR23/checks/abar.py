"""RR23 check: the matrix Abar of lem:iii-c-4-2 / prop:np-10-38 (1) from eq:s17-sbar.

Builds Sbar h = -gC(2 c (x)_s w - (2/(n-1))(1-eC) g <c,w>) - gU dx1 (x)_s beta,
w = iota_X Gbar h (X = -2 d0), beta = 2 iota_Y h - eU (tr h) dt, Y = g^-1 dt,
in the null frame (dx0, dx1, e^a) of g = -1/2(dx0 dx1 + dx1 dx0) + sum (e^a)^2,
for spatial dimension n, and reads the 7x7 slot matrix
(slots: 00, 0a, s=tr'h/(n-1), 01, 1a, tf, 11).  Compares with the chapter's values.
Run: python3 abar.py
"""
import sympy as sp

gC, gU, eC, eU, v = sp.symbols('gamma_C gamma_U e_C e_U v_C')


def slot_matrix(n):
    N = n + 1                      # spacetime dimension
    g = sp.zeros(N)
    g[0, 1] = g[1, 0] = sp.Rational(-1, 2)
    for a in range(2, N):
        g[a, a] = 1
    gi = g.inv()

    def tr(h):
        return sum(gi[i, j] * h[i, j] for i in range(N) for j in range(N))

    def sym(a, b):  # a (x)_s b for covectors
        return sp.Matrix(N, N, lambda i, j: sp.Rational(1, 2) * (a[i] * b[j] + a[j] * b[i]))

    def pair(a, b):
        return sum(gi[i, j] * a[i] * b[j] for i in range(N) for j in range(N))

    dx0 = [1] + [0] * (N - 1)
    dx1 = [0, 1] + [0] * (N - 2)
    dt = [sp.Rational(1, 2) * (dx0[i] + dx1[i]) for i in range(N)]
    c = [sp.Rational(1, 2) * (1 - v) * dx0[i] + sp.Rational(1, 2) * (1 + v) * dx1[i] for i in range(N)]
    X = [gi[i, :].dot(sp.Matrix(dx1)) for i in range(N)]      # g^-1 dt_* , dt_* = dx1
    Y = [gi[i, :].dot(sp.Matrix(dt)) for i in range(N)]

    def Sbar(h):
        Gh = h - sp.Rational(1, 2) * g * tr(h)
        w = [sum(X[i] * Gh[i, j] for i in range(N)) for j in range(N)]
        beta = [2 * sum(Y[i] * h[i, j] for i in range(N)) - eU * tr(h) * dt[j] for j in range(N)]
        return (-gC * (2 * sym(c, w) - sp.Rational(2, n - 1) * (1 - eC) * g * pair(c, w))
                - gU * sym(dx1, beta))

    def slots(S):
        trp = sum(S[a, a] for a in range(2, N))
        return [S[0, 0], S[0, 2], trp / (n - 1), S[0, 1], S[1, 2],
                S[2, 2] - trp / (n - 1), S[1, 1]]

    def basis(k):
        h = sp.zeros(N)
        if k == 0: h[0, 0] = 1
        if k == 1: h[0, 2] = h[2, 0] = 1
        if k == 2:
            for a in range(2, N): h[a, a] = 1          # s = 1
        if k == 3: h[0, 1] = h[1, 0] = 1
        if k == 4: h[1, 2] = h[2, 1] = 1
        if k == 5: h[2, 2] = 1; h[3, 3] = -1          # trace-free tangential, component (2,2) = 1
        if k == 6: h[1, 1] = 1
        return h

    M = sp.zeros(7)
    for k in range(7):
        out = slots(Sbar(basis(k)))
        for i in range(7):
            M[i, k] = sp.simplify(out[i])
    # sanity: off-support components of the outputs (other vector components, other tf entries) vanish
    for k in range(7):
        S = Sbar(basis(k))
        for a in range(3, N):
            assert sp.simplify(S[0, a]) == 0 and sp.simplify(S[1, a]) == 0
        for a in range(2, N):
            for b in range(2, N):
                if a != b:
                    assert sp.simplify(S[a, b]) == 0
    return M


ok = True
for n in (3, 4, 5, 6):
    M = slot_matrix(n)
    diag = [2 * (1 - v) * gC, (1 - v) * gC, (1 - eC) * (1 - v) * gC, (1 - eU) * gU, gU, 0, 2 * gU]
    f = sp.Rational(n - 3, 1) + 2 * eC
    expect = {
        (2, 0): sp.Rational(4, n - 1) * (1 - eC) * (1 + v) * gC,
        (3, 0): f / (n - 1) * (1 + v) * gC + gU,
        (3, 2): (f * (1 - v) * gC + (n - 1) * eU * gU) / 4,
        (4, 1): (1 + v) * gC + gU,
        (6, 2): sp.Rational(n - 1, 2) * ((1 + v) * gC + eU * gU),
        (6, 3): 2 * (1 - eU) * gU,
    }
    for i in range(7):
        for j in range(7):
            want = diag[i] if i == j else expect.get((i, j), 0)
            if sp.simplify(M[i, j] - want) != 0:
                ok = False
                print(f"n={n} entry ({i+1},{j+1}): got {sp.factor(M[i, j])}, chapter {want}")
    print(f"n={n}: lower triangular:", all(M[i, j] == 0 for i in range(7) for j in range(i + 1, 7)))
    if n == 4:
        print("n=4 matrix:"); sp.pprint(M)
        # eq:s17-abar printed values
        printed = {(2, 0): sp.Rational(4, 3) * (1 - eC) * (1 + v) * gC,
                   (3, 0): (1 + 2 * eC) * (1 + v) * gC / 3 + gU,
                   (3, 2): ((1 + 2 * eC) * (1 - v) * gC + 3 * eU * gU) / 4,
                   (4, 1): (1 + v) * gC + gU,
                   (6, 2): sp.Rational(3, 2) * ((1 + v) * gC + eU * gU),
                   (6, 3): 2 * (1 - eU) * gU}
        for k, val in printed.items():
            assert sp.simplify(M[k] - val) == 0, k
        print("eq:s17-abar matches")
    if n == 3:
        printed3 = {(2, 0): 2 * (1 - eC) * (1 + v) * gC, (3, 0): eC * (1 + v) * gC + gU,
                    (3, 2): (eC * (1 - v) * gC + eU * gU) / 2, (6, 2): (1 + v) * gC + eU * gU}
        for k, val in printed3.items():
            assert sp.simplify(M[k] - val) == 0, k
        print("n=3 values of prop:np-10-38 (1) match")
print("ALL OK" if ok else "MISMATCH")
