"""Check lem:iv5-6-tform (b): the formulas for b, beta, b(c), b(n), the two halves of Q,
and the sum-of-squares identity, exactly in sympy, for D = 3, 4, 5, 6."""
import sympy as sp

def run(D):
    e = sp.symbols('e')
    q = D - 2
    eps = [-1] + [1]*(D-1)                      # <f^mu, f^nu> = eps_mu delta_mu_nu
    ginv = sp.diag(*eps)
    x = sp.Matrix(D, D, lambda m, l: sp.Symbol(f'x{m}{l}'))
    c = sp.Matrix([1] + [0]*(D-1))               # f^0 = c, G(c) = -1
    n = sp.Matrix([0, 1] + [0]*(D-2))            # f^1 = n
    def ip(a, b):
        return (a.T*ginv*b)[0, 0]
    Gc = ip(c, c)
    # B as a matrix on covectors: B(w,w') = <w,w'> - (1+e) G(c)^-1 <c,w><c,w'>
    def B(w, wp):
        return ip(w, wp) - (1+e)/Gc*ip(c, w)*ip(c, wp)
    def ell(z, w):  # ell(zeta) omega = 2(<c,z>w + <z,w>c - e<w,c>z)
        return 2*(ip(c, z)*w + ip(z, w)*c - e*ip(w, c)*z)
    basis = [sp.Matrix([1 if i == m else 0 for i in range(D)]) for m in range(D)]
    xi = [sp.Matrix([x[m, l] for l in range(D)]) for m in range(D)]   # xi_mu = sum_l x_{mu l} f^l
    # check b formula
    z, w, wp = [sp.Matrix(sp.symbols(f'{s}0:{D}')) for s in 'zwv']
    b_formula = ip(z, c)*ip(w, wp) - e*ip(z, w)*ip(c, wp) - e*ip(c, w)*ip(z, wp) + (1-e**2)*ip(z, c)*ip(w, c)*ip(wp, c)
    assert sp.expand(B(ell(z, w), wp)/2 - b_formula) == 0
    # self-adjointness
    assert sp.expand(B(ell(z, w), wp) - B(w, ell(z, wp))) == 0
    def T(z1, z2, eta):
        return lambda w: ip(z1, eta)*ell(z2, w) + ip(z2, eta)*ell(z1, w) - ip(z1, z2)*ell(eta, w)
    def Q(eta):
        s = 0
        for m in range(D):
            for nn in range(D):
                s += B(T(basis[m], basis[nn], eta)(xi[nn]), xi[m])
        return sp.expand(s)
    Qc, Qn = Q(c), Q(n)
    # the printed halves
    X = lambda i, j: x[i, j]
    j_idx = range(1, D); a_idx = range(2, D)
    y = sum(X(a, a) for a in a_idx)
    half_c = (e*(2-e)*X(0, 0)**2 - 2*e*X(0, 0)*(X(1, 1)+y) + sum(X(0, j)**2 for j in j_idx)
              + e*(2-e)*sum(X(j, 0)**2 for j in j_idx) - 2*e*sum(X(0, j)*X(j, 0) for j in j_idx)
              + sum(X(j, k)**2 for j in j_idx for k in j_idx))
    half_n = (-2*sum(X(0, j)*X(1, j) for j in j_idx) + 2*e*X(0, 0)*X(0, 1) - 2*e*(2-e)*X(0, 0)*X(1, 0)
              + 2*e*X(1, 0)*(X(1, 1)+y) + 2*e*sum(X(1, a)*X(a, 0) for a in a_idx)
              - 2*e*sum(X(a, 0)*X(a, 1) for a in a_idx))
    ok_c = sp.expand(Qc/2 - half_c) == 0
    ok_n = sp.expand(Qn/2 - half_n) == 0
    u = lambda l: X(0, l) - X(1, l)
    sos = ((u(1) + e*u(0))**2 + q*(y/q - e*u(0))**2 + e*(2 - D*e)*u(0)**2
           + sum((u(a) - e*X(a, 0))**2 + (X(a, 1) - e*X(a, 0))**2 + e*(2 - 3*e)*X(a, 0)**2 for a in a_idx)
           + sum(X(a, ap)**2 for a in a_idx for ap in a_idx if a != ap)
           + sum((X(a, a) - y/q)**2 for a in a_idx))
    ok_sos = sp.expand((Qc + Qn)/2 - sos) == 0
    # beta(w) and b(c), b(n) formulas
    wv = sp.Matrix(sp.symbols(f'w0:{D}'))
    beta = sum((B(ell(basis[nn], xi[nn]), wv)/2) for nn in range(D))
    trx = sum(eps[nn]*X(nn, nn) for nn in range(D))
    beta_pr = (-ip(xi[0], wv) + e*trx*wv[0] + e*sum(eps[nn]*X(nn, 0)*wv[nn] for nn in range(D))
               - (1-e**2)*X(0, 0)*wv[0])
    ok_beta = sp.expand(beta - beta_pr) == 0
    om = sp.Matrix(sp.symbols(f'o0:{D}'))
    ok_bc = sp.expand(B(ell(c, om), om)/2 - (-ip(om, om) - (1+2*e-e**2)*om[0]**2)) == 0
    ok_bn = sp.expand(B(ell(n, om), om)/2 - 2*e*om[0]*om[1]) == 0
    # the formula 1/2 Q = 2 sum <eta,f^mu> beta(xi_mu) - sum eps_mu b(eta; xi_mu, xi_mu)
    def halfQ_formula(eta):
        s = 0
        for m in range(D):
            bet = sum(B(ell(basis[nn], xi[nn]), xi[m])/2 for nn in range(D))
            s += 2*ip(eta, basis[m])*bet - eps[m]*B(ell(eta, xi[m]), xi[m])/2
        return sp.expand(s)
    ok_half = (sp.expand(halfQ_formula(c) - Qc/2) == 0) and (sp.expand(halfQ_formula(n) - Qn/2) == 0)
    print(f'D={D}: b, self-adj ok; halfQ form {ok_half}; beta {ok_beta}; b(c) {ok_bc}; b(n) {ok_bn}; '
          f'Q_c {ok_c}; Q_n {ok_n}; SOS {ok_sos}')

for D in (3, 4, 5, 6):
    run(D)
