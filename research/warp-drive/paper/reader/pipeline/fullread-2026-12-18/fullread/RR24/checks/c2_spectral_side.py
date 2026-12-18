"""RR24 check 2: the spectral side (lem:iii-h-2-5, lem:iii-h-5-2 (a), rem:iii-h-5-3, eq:iii-h1-5-4, cor:iii-h-4-3).

(1) sympy: -i d_sigma(i sigma^-1 Psi) = d_sigma(sigma^-1 Psi); -sigma^2 h^aug = (Psi - sigma Psi') h - i sigma Psi hb;
    with Psi = Phi(sigma r): sigma d_sigma Psi = zeta Phi'(zeta) and -i sigma Psi hb = r^-3(-i zeta Phi r^2 hb).
(2) noncommutative sympy: lem:iii-h-5-2 (a), L^(sigma)(-sigma^-2 h + i sigma^-1 hb) = L2 h + L1 hb - i sigma L2 hb under
    L0 h = 0, L1 h + L0 hb = 0, and L^(sigma)(i sigma^-1 g) = L1 g - i sigma L2 g under L0 g = 0.
(3) exact: Phi(0) = chi_c(1/4) - chi_c(1/2) = 1 for a C^2 chi_c of the stated shape.
(4) mpmath, toy (constant matrices, a fixed r): for Im sigma > 0, the transform of chi_K g is i sigma^-1 Psi g, that of
    chi_K t is d_sigma(sigma^-1 Psi), and the transform of L_b(chi_K h^(<=1)) equals L^(sigma) h^aug(sigma)
    (lem:iii-h-2-5 (a), (c)); for r >= 1, Psi(sigma, r) = Phi(sigma r).
(5) the leading term of B^(sigma) D(sigma) in cor:iii-h-4-3: with Psi = 1 + sigma p1 + ..., the 2x2 block-scalar model.
"""
import sympy as sp
import mpmath as mp

sig, zeta, r = sp.symbols('sigma zeta r', nonzero=True)
Psi = sp.Function('Psi')(sig)
h, hb = sp.symbols('h hb')
# (1)
lhs = -sp.I * sp.diff(sp.I / sig * Psi, sig)
assert sp.simplify(lhs - sp.diff(Psi / sig, sig)) == 0
haug = sp.diff(Psi / sig, sig) * h + sp.I / sig * Psi * hb
assert sp.simplify(sp.expand(-sig**2 * haug) - ((Psi - sig * sp.diff(Psi, sig)) * h - sp.I * sig * Psi * hb)) == 0
Phi = sp.Function('Phi')
PsiR = Phi(sig * r)
lhs = sig * sp.diff(PsiR, sig)
assert sp.simplify(lhs - (zeta * sp.Subs(sp.diff(Phi(zeta), zeta), zeta, sig * r).doit()).subs(zeta, sig * r)) == 0
assert sp.simplify(-sp.I * sig * PsiR * hb - r**-3 * (-sp.I * (sig * r) * PsiR * r**2 * hb)) == 0
print("(1) Fourier identities, eq:iii-h1-5-4 and its zeta form   [OK]")

# (2)
L0, L1, L2, H, HB, G = sp.symbols('L0 L1 L2 H HB G', commutative=False)
s_ = sp.symbols('s_', nonzero=True)
Lhat = lambda v: sp.expand(L0 * v - sp.I * s_ * L1 * v - s_**2 * L2 * v)
e1 = Lhat(-s_**-2 * H + sp.I / s_ * HB)
e1 = e1.subs(L0 * H, 0).subs(L0 * HB, -L1 * H)
assert sp.expand(e1 - (L2 * H + L1 * HB - sp.I * s_ * L2 * HB)) == 0
e2 = Lhat(sp.I / s_ * G).subs(L0 * G, 0)
assert sp.expand(e2 - (L1 * G - sp.I * s_ * L2 * G)) == 0
print("(2) lem:iii-h-5-2 (a) main terms; F'(0) = L1 g, L2 h + L1 hb   [OK]")
chis = sp.symbols('chi_s')
assert sp.expand(s_**2 * chis * (-s_**-2 * H + sp.I / s_ * HB) - chis * (-H + sp.I * s_ * HB)) == 0
print("    rem:iii-h-5-3: sigma^2 h^sing = chi_s(-h + i sigma hb)   [OK]")

# (3)
u, s = sp.symbols('u s', positive=True)
S = 6 * u**5 - 15 * u**4 + 10 * u**3
chi_c_mid = lambda y: 1 - S.subs(u, 4 * (y - sp.Rational(1, 4)))
Phi0 = sp.integrate(sp.diff(chi_c_mid(1 / s), s), (s, 2, 4))
assert sp.simplify(Phi0 - 1) == 0
print("(3) Phi(0) = 1   [OK]")

# (4) toy transforms
mp.mp.dps = 25
Sf = sp.lambdify(u, S, 'mpmath')
tt = sp.symbols('t', positive=True)


def chiK_pieces(rr):
    """symbolic chi_K(t) = chi_+(t) chi_c(rr/t) on the sub-intervals between breakpoints (t >= 1)."""
    rr = sp.nsimplify(rr)
    bps = sorted(set([sp.Integer(1), sp.Integer(2), 2 * rr, 4 * rr]))
    bps = [b for b in bps if b >= 1]
    pieces = []
    for a, b in zip(bps[:-1], bps[1:]):
        mid = (a + b) / 2
        ep = S.subs(u, tt - 1) if mid < 2 else sp.Integer(1)
        y = rr / mid
        ec = sp.Integer(1) if y <= sp.Rational(1, 4) else (sp.Integer(0) if y >= sp.Rational(1, 2)
                                                          else chi_c_mid(rr / tt))
        pieces.append((a, b, ep * ec))
    tail = bps[-1]  # beyond: chi_K = 1
    return pieces, tail


def transform(expr_fn, sigma, pieces, tail, tail_expr):
    tot = mp.mpc(0)
    for a, b, e in pieces:
        f = sp.lambdify(tt, expr_fn(e), 'mpmath')
        tot += mp.quad(lambda x: mp.exp(1j * sigma * x) * f(x), [a, b])
    f = sp.lambdify(tt, tail_expr, 'mpmath')
    tot += mp.quad(lambda x: mp.exp(1j * sigma * x) * f(x), [tail, mp.inf])
    return tot


for rr in [sp.Rational(1, 3), sp.Rational(3, 2)]:
    pieces, tail = chiK_pieces(rr)
    sigma = mp.mpc('0.7', '0.35')
    Psi_n = transform(lambda e: sp.diff(e, tt), sigma, pieces, tail, sp.Integer(0))
    F0 = transform(lambda e: e, sigma, pieces, tail, sp.Integer(1))
    F1 = transform(lambda e: tt * e, sigma, pieces, tail, tt)
    dPsi = transform(lambda e: sp.I * tt * sp.diff(e, tt), sigma, pieces, tail, sp.Integer(0))
    e_a = abs(F0 - 1j / sigma * Psi_n)
    e_b = abs(F1 - (-Psi_n / sigma**2 + dPsi / sigma))
    print(f"(4) r = {rr}: |F(chi_K) - i Psi/sigma| = {mp.nstr(e_a, 3)}, |F(t chi_K) - d(Psi/sigma)| = {mp.nstr(e_b, 3)}")
    assert e_a < 1e-15 and e_b < 1e-15
    if rr >= 1:
        # Phi(zeta) = int_2^4 e^{i zeta s} d_s chi_c(1/s) ds
        dch = sp.lambdify(s, sp.diff(chi_c_mid(1 / s), s), 'mpmath')
        Phi_n = mp.quad(lambda x: mp.exp(1j * sigma * mp.mpf(rr) * x) * dch(x), [2, 4])
        print(f"    |Psi - Phi(sigma r)| = {mp.nstr(abs(Psi_n - Phi_n), 3)}")
        assert abs(Psi_n - Phi_n) < 1e-15
    # (c): transform of L_b(chi_K (t h + hb)) = Lhat(sigma) h^aug(sigma), constant 2x2 matrices
    L0m = mp.matrix([[0, 1], [0, 0]]); L1m = mp.matrix([[mp.mpf(3) / 7, 2], [0, -1]])
    L2m = mp.matrix([[1, mp.mpf(-2) / 3], [mp.mpf(1) / 5, 4]])
    hv = mp.matrix([1, 0]); hbv = mp.matrix([mp.mpf(1) / 2, -L1m[0, 0]])
    Lhat_m = L0m - 1j * sigma * L1m - sigma**2 * L2m
    haug_v = (-Psi_n / sigma**2 + dPsi / sigma) * hv + 1j / sigma * Psi_n * hbv
    rhs = Lhat_m * haug_v
    # lhs: transform of f = [L_b, chi_K] v, computed componentwise
    lhs = mp.matrix(2, 1)
    for comp in range(2):
        def mk(e, comp=comp):
            v0 = [e * (tt * hv[i] + hbv[i]) for i in range(2)]
            v1 = [sp.diff(v0[i], tt) for i in range(2)]
            v2 = [sp.diff(v0[i], tt, 2) for i in range(2)]
            return sum(L0m[comp, j] * v0[j] + L1m[comp, j] * v1[j] + L2m[comp, j] * v2[j] for j in range(2))
        lhs[comp] = transform(lambda e: mk(e), sigma, pieces, tail, sp.Integer(0) * tt)
    e_c = mp.norm(lhs - rhs)
    print(f"    (c) |F(L_b(chi_K h)) - L^(sigma) h^aug(sigma)| = {mp.nstr(e_c, 3)}")
    assert e_c < 1e-12

# (5) B^ D leading term: scalar model on supp f*: Psi = 1 + sigma p1, dPsi = q0 (bounded)
p1, q0, q1 = sp.symbols('p1 q0 q1')
Psi_m = 1 + s_ * p1
gcol = sp.I / s_ * Psi_m            # coefficient of g in g^aug
hcol = -Psi_m / s_**2 + q0 / s_      # coefficient of h in h^aug
hbcol = sp.I / s_ * Psi_m            # coefficient of hb
# D = diag(sigma, sigma^2): column for b scaled by sigma, for S by sigma^2
lead_b = sp.limit(gcol * s_, s_, 0)
lead_h = sp.limit(hcol * s_**2, s_, 0)
lead_hb = sp.limit(hbcol * s_**2, s_, 0)
assert (lead_b, lead_h, lead_hb) == (sp.I, -1, 0)
print("(5) B^(sigma)D(sigma) -> diag(i I, -I) (the hb-part is O(sigma))   [OK]")
print("ALL OK")
