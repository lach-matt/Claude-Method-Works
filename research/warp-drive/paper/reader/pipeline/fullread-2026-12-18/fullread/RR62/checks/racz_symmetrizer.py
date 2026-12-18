"""Appendix A, thm:std-racz-hyperbolic and rem:std-racz-characteristic, as transcribed:
(1) H of (4.21) makes H B^(K) symmetric for every K, with B^(K) of (4.20);
(2) the Schur complement of the (n,n) entry of H is -(K/kappa) gamma-hat, so H > 0 iff kappa K < 0;
(3) det(xi_rho I + B^(K) xi_K) vanishes exactly on (xi_rho - N^K xi_K)^(n-2) times the quadratic of (4.22)
    in the variable n-hat.xi = (xi_rho - N^K xi_K)/N, which gives (4.23).
sympy, exact, for slice dimension n = 3 and n = 4."""
import sympy as sp


def run(n):
    idx = range(1, n + 1)          # lower-case indices 1..n
    cap = range(2, n + 1)          # upper-case indices 2..n
    N, kap, KE = sp.symbols('N kappa K_E', nonzero=True)
    NK = {K: sp.Symbol(f'N{K}') for K in cap}
    k = {L: sp.Symbol(f'k{L}') for L in cap}
    g = {}
    for a in cap:
        for b in cap:
            if a <= b:
                g[(a, b)] = g[(b, a)] = sp.Symbol(f'g{a}{b}')
    d = lambda a, b: 1 if a == b else 0
    a_up = {Q: sum(k[P]*g[(P, Q)] for P in cap) for Q in cap}

    def B(K):
        M = sp.zeros(n, n)
        for i in idx:
            for j in idx:
                v = -NK[K]*d(i, j)
                v += -N*sum(g[(K, L)]*d(i, n)*d(j, L - 1) for L in cap)
                v += kap*N/KE*d(i, K - 1)*d(j, n)
                v += -2*sum(N*k[L]/KE*g[(L, Mm)]*d(i, K - 1)*d(j + 1, Mm) for L in cap for Mm in cap)
                M[i - 1, j - 1] = v
        return M

    H = sp.zeros(n, n)
    for i in idx:
        for j in idx:
            v = d(i, n)*d(j, n)
            v += -(2/kap)*sum(a_up[Q]*(d(i, n)*d(j + 1, Q) + d(i + 1, Q)*d(j, n)) for Q in cap)
            v += (1/kap**2)*(4*sum(a_up[Q]*d(i + 1, Q) for Q in cap)*sum(a_up[T]*d(j + 1, T) for T in cap)
                             - kap*KE*sum(g[(P, Q)]*d(i + 1, P)*d(j + 1, Q) for P in cap for Q in cap))
            H[i - 1, j - 1] = v

    ok_sym = all(sp.simplify(H*B(K) - (H*B(K)).T) == sp.zeros(n, n) for K in cap)
    # Schur complement of the (n, n) entry
    A = H[:n - 1, :n - 1]
    c = H[:n - 1, n - 1]
    schur = sp.simplify(A - c*c.T/H[n - 1, n - 1])
    G = sp.Matrix(n - 1, n - 1, lambda i, j: g[(i + 2, j + 2)])
    ok_schur = sp.simplify(schur + (KE/kap)*G) == sp.zeros(n - 1, n - 1)
    # characteristic polynomial
    xr = sp.Symbol('xi_rho')
    xi = {K: sp.Symbol(f'xi{K}') for K in cap}
    P = xr*sp.eye(n) + sum((B(K)*xi[K] for K in cap), sp.zeros(n, n))
    det = sp.factor(sp.simplify(P.det()))
    s = xr - sum(NK[K]*xi[K] for K in cap)
    w = sp.Symbol('w')   # w = n-hat . xi = s / N
    gkx = sum(g[(K, L)]*k[K]*xi[L] for K in cap for L in cap)
    gxx = sum(g[(K, L)]*xi[K]*xi[L] for K in cap for L in cap)
    quad = KE*w**2 - 2*w*gkx + kap*gxx                              # (4.22)
    target = s**(n - 2)*quad.subs(w, s/N)
    ratio = sp.simplify(det/target)
    return ok_sym, ok_schur, ratio


for n in (3, 4):
    ok_sym, ok_schur, ratio = run(n)
    print(f'n = {n}: H B^(K) symmetric for all K: {ok_sym};  Schur complement = -(K/kappa) gamma: {ok_schur};'
          f'  det / [(xi_rho - N.xi)^(n-2) * (4.22)] = {ratio}')
