"""Independent check of Prop. (charge map near Tangherlini) of the gluing chapter.

Computes, exactly with sympy, the derivative of the charge map at p_m = (m,0,0,0):
for each parameter direction (m, w_k, A_ab, c_k) the linearised data (dh, dK) on {t=0},
and for each Killing pair X of the basis (e0, e_l, e_ab, e'_l) the limit of the flux of
  b_X(h,K) = [N(d_j h_ij - d_i tr h) - (d_j N h_ij - d_i N tr h) - 2(Y^j K_ij - Y_i tr K)] nu^i dS
over S_R as R -> oo.  K is the second fundamental form with the convention
K_ij = (1/(2N))(d_t g_ij - D_i b_j - D_j b_i), which equals N * Gamma^0_ij of the spacetime metric.

Metric: Myers-Perry in Kerr-Schild form as in the definition of the edition:
  g = eta + H k (x) k,  k = dt + l_A,  l_A = (M (rI + A) x / Pi) . dx,
  H = m r^2/(Pi F), F = 1 + x^T A^2 M^2 x / Pi^2, M = (r^2+s)I + A^2, Pi = r^4 + s r^2 + p^2,
  s = -tr(A^2)/2, p = Pf(A), r = r_A(x) the positive root.
Boost: P_p(y) = Lambda_w y, Lambda_w = exp(sum w_k B_k), B_k the linear map with vector field
  Z_k = x^k d_t + t d_k; d/dw of Lambda_w^* g = Lie_{Z_k} g.
Translation: P_p(y) = y + (0,c): d/dc_k of g(y+c) = d_k g.
"""
import sympy as sp
from itertools import combinations
from math import prod

t, m, R, s_ = sp.symbols('t m R s', positive=True)
X = sp.symbols('x1:5', real=True)
W = sp.symbols('w1:5', real=True)  # omega on S^3
rs = sp.Symbol('rs', positive=True)
r = rs


def D(f, c):
    """Derivative in coordinate c, with r = |x| a separate symbol (chain rule)."""
    if c == t:
        return sp.diff(f, t)
    return sp.diff(f, c) + sp.diff(f, rs) * c / rs

coords = (t,) + X
eta = sp.diag(-1, 1, 1, 1, 1)


def Wab(a, b):
    M = sp.zeros(4, 4)
    M[a, b] = 1
    M[b, a] = -1
    return M


def mp_metric(A):
    """Kerr-Schild Myers-Perry metric (5x5) with rotation matrix A (sympy 4x4, may contain s_)."""
    s = -sp.Rational(1, 2) * (A * A).trace()
    pf = A[0, 1] * A[2, 3] - A[0, 2] * A[1, 3] + A[0, 3] * A[1, 2]
    xv = sp.Matrix(X)
    Ax = A * xv
    # positive root r_A^2 (lemma on the radial function)
    x2 = rs**2
    rA2 = sp.Rational(1, 2) * (x2 - s + sp.sqrt((x2 - s)**2 - 4 * (pf**2 - s * x2 + (Ax.T * Ax)[0])))
    rA = sp.sqrt(rA2)
    Pi = rA**4 + s * rA**2 + pf**2
    Mm = (rA**2 + s) * sp.eye(4) + A * A
    lvec = Mm * (rA * sp.eye(4) + A) * xv / Pi
    F = 1 + (xv.T * A * A * Mm * Mm * xv)[0] / Pi**2
    H = m * rA**2 / (Pi * F)
    k = [sp.Integer(1)] + list(lvec)
    G = sp.Matrix(5, 5, lambda i, j: eta[i, j] + H * k[i] * k[j])
    return G


def lie(Z, G):
    """Lie derivative of the metric G along vector field Z (components in coords)."""
    out = sp.zeros(5, 5)
    for mu in range(5):
        for nu in range(5):
            e = 0
            for la in range(5):
                e += Z[la] * D(G[mu, nu], coords[la])
                e += G[la, nu] * D(Z[la], coords[mu])
                e += G[mu, la] * D(Z[la], coords[nu])
            out[mu, nu] = e
    return out


def K_of(G):
    """Second fundamental form of {t=0}: K_ij = N Gamma^0_ij, N = (-G^00)^(-1/2)."""
    Ginv_row0 = G.inv()[0, :] if False else None
    return None


# base metric at A = 0
G0 = mp_metric(sp.zeros(4, 4))
G0 = G0.applyfunc(sp.simplify)
H0 = m / r**2
xh = [xi / r for xi in X]
kk = [1] + xh
G0chk = sp.Matrix(5, 5, lambda i, j: eta[i, j] + H0 * kk[i] * kk[j])
assert all(sp.simplify(G0[i, j] - G0chk[i, j]) == 0 for i in range(5) for j in range(5))
ONS = {X[0]: sp.Rational(1, 2), X[1]: sp.Rational(1, 2), X[2]: sp.Rational(1, 2), X[3]: sp.Rational(1, 2), rs: 1}
# exact inverse (Kerr-Schild): eta^-1 - H k# k#, k# = (-1, xhat)
ksh = [-1] + xh
G0inv = sp.Matrix(5, 5, lambda i, j: eta[i, j] - H0 * ksh[i] * ksh[j])
assert all(sp.simplify((G0 * G0inv)[i, j].subs(ONS) - (1 if i == j else 0)) == 0 for i in range(5) for j in range(5))


def dK(dG):
    """Linearised K at t=0 for G0 + eps dG.  dG may depend on t."""
    eps = sp.Symbol('eps')
    Gs = G0 + eps * dG
    Ginv = G0inv - eps * G0inv * dG * G0inv  # exact to first order
    N = 1 / sp.sqrt(-Ginv[0, 0])
    K = sp.zeros(4, 4)
    for i in range(4):
        for j in range(4):
            gam = 0
            for la in range(5):
                gam += Ginv[0, la] * (D(Gs[la, j + 1], coords[i + 1]) + D(Gs[la, i + 1], coords[j + 1])
                                      - D(Gs[i + 1, j + 1], coords[la]))
            Kij = N * gam / 2
            K[i, j] = sp.diff(Kij, eps).subs(eps, 0).subs(t, 0)
    return K


def flux_limit(h, K, Y, Nf, order):
    """lim_{R->oo} of the flux of b_X over S_R.  h, K: 4x4 (functions of x at t=0); Y: 4-vector, Nf: function.
    order: expected leading power so that R^3 * integrand is O(1)."""
    trh = sum(h[i, i] for i in range(4))
    trK = sum(K[i, i] for i in range(4))
    nu = [xi / r for xi in X]
    integrand = 0
    for i in range(4):
        term = Nf * (sum(D(h[i, j], X[j]) for j in range(4)) - D(trh, X[i]))
        term -= sum(D(Nf, X[j]) * h[i, j] for j in range(4)) - D(Nf, X[i]) * trh
        term -= 2 * (sum(Y[j] * K[i, j] for j in range(4)) - Y[i] * trK)
        integrand += term * nu[i]
    # substitute x = R w, r = R, dS = R^3 dw
    u = sp.Symbol('u', positive=True)
    sub = {X[i]: W[i] / u for i in range(4)}
    sub[rs] = 1 / u
    e = integrand.subs(sub) / u**3
    lead = sp.series(e, u, 0, 1).removeO()
    lead = sp.expand(lead)
    # only the u^0 term survives the limit; negative powers must vanish on the sphere
    terms = sp.collect(lead, u, evaluate=False)
    for powr, coeff in terms.items():
        if powr != 1 and powr.as_base_exp()[1] < 0 and sphere_int(coeff) != 0:
            raise ValueError(f'flux diverges: integral of u^{powr} coefficient nonzero: {coeff}')
    lim = terms.get(sp.Integer(1), 0)
    return sphere_int(sp.expand(lim))


def sphere_int(poly):
    """Integral over S^3 of a polynomial in w1..w4 (exact)."""
    poly = sp.expand(poly)
    if poly == 0:
        return sp.Integer(0)
    P = sp.Poly(poly, *W)
    tot = 0
    for mon, coeff in P.terms():
        if any(a % 2 for a in mon):
            continue
        # int_{S^{n-1}} w^a = 2 prod Gamma((a_i+1)/2) / Gamma((|a|+n)/2)
        val = 2 * prod(sp.gamma(sp.Rational(a + 1, 2)) for a in mon) / sp.gamma(sp.Rational(sum(mon) + 4, 2))
        tot += coeff * val
    return sp.simplify(tot)


def sphere_reduce(poly):
    """Reduce a polynomial in w modulo |w|^2 - 1 (w4^2 -> 1 - w1^2 - w2^2 - w3^2)."""
    poly = sp.expand(poly)
    if poly == 0:
        return 0
    return sp.expand(sp.rem(sp.Poly(poly, *W), sp.Poly(W[3]**2 + W[0]**2 + W[1]**2 + W[2]**2 - 1, *W)).as_expr())


if __name__ == '__main__':
    zero4 = [0, 0, 0, 0]
    basis = []  # (name, Y, N)
    basis.append(('e0', zero4, sp.Integer(1)))
    for l in range(4):
        Y = [0] * 4
        Y[l] = 1
        basis.append((f'e_{l+1}', Y, sp.Integer(0)))
    for (a, b) in combinations(range(4), 2):
        Yv = list(Wab(a, b) * sp.Matrix(X))
        basis.append((f'e_{a+1}{b+1}', Yv, sp.Integer(0)))
    for l in range(4):
        basis.append((f"e'_{l+1}", zero4, X[l]))

    # parameter directions
    dirs = []
    dirs.append(('m', G0.applyfunc(lambda e: sp.diff(e, m))))
    for k in range(4):
        Z = [X[k]] + [t if j == k else 0 for j in range(4)]
        dirs.append((f'w{k+1}', lie(Z, G0)))
    for (a, b) in combinations(range(4), 2):
        GA = mp_metric(s_ * Wab(a, b))
        dGA = GA.applyfunc(lambda e: sp.diff(e, s_).subs(s_, 0))
        dirs.append((f'A{a+1}{b+1}', dGA))
    for k in range(4):
        dirs.append((f'c{k+1}', G0.applyfunc(lambda e: D(e, X[k]))))

    import sys
    sel = sys.argv[1:]  # optional subset of direction names
    results = {}
    for dname, dG in dirs:
        if sel and dname not in sel:
            continue
        dG = dG.applyfunc(sp.simplify)
        h = sp.Matrix(4, 4, lambda i, j: dG[i + 1, j + 1].subs(t, 0))
        K = dK(dG).applyfunc(sp.simplify)
        row = []
        for bname, Y, Nf in basis:
            v = flux_limit(h, K, Y, Nf, None)
            row.append(v)
            if v != 0:
                print(f'd Q_{bname} / d {dname} = {sp.factor(v)}', flush=True)
        results[dname] = row
        print(f'[{dname}] done', flush=True)
    # charge vector at p_m itself
    if not sel or 'base' in sel:
        h = sp.Matrix(4, 4, lambda i, j: G0[i + 1, j + 1] - (1 if i == j else 0))
        K = dK(sp.zeros(5, 5))  # zero; compute K0 directly below
        print('base flux e0:', flux_limit(h, sp.zeros(4, 4), zero4, sp.Integer(1), None))
