"""RR24 check 1: the zero-frequency formula of lem:iii-h-2-3 and the commutator expansion of lem:iii-h-2-2.

(1) Noncommutative algebra (sympy): L_b(c(t)(t h + hb)) expanded, against the stated expression; the difference is
    c t L0 h, which vanishes as L0 h = 0.  Same for [L_b, chi]h of lem:iii-h-2-2 (a).
(2) Exact (sympy, rationals): with concrete C^2 cut-offs chi_+, chi_c of the stated shape,
    int (t chi_+)'' = 1, int chi_+' = 1, int chi_+'' = 0, and kappa(r) = kappa_0 r - kappa_1,
    kappa'(r) = kappa'_0 r^2 - kappa'_1 identically in r >= 1.
(3) Toy end-to-end (mpmath, 30 digits): constant matrices L0, L1, L2 with L0 h = 0, L1 h + L0 hb = 0; the integral over
    t of L_b(chi_K h^(<=1)) equals L2 h + L1 hb + L0 w_S, w_S = -kappa' h - (kappa + kappa_2) hb, at r = 1/3 and r = 3/2;
    and for g: int L_b(chi_K g) = L1 g + L0 w_b, w_b = -kappa g.
The identities used depend only on the boundary values of the cut-offs, so C^2 cut-offs suffice.
"""
import sympy as sp
import mpmath as mp

t, r, s, u = sp.symbols('t r s u', real=True)

# ---- (1) noncommutative algebra ----
L0, L1, L2, h, hb, gdot = sp.symbols('L0 L1 L2 h hb gdot', commutative=False)
c = sp.Function('c')(t)


def Lb(vec_coeffs):
    """vec_coeffs: list of (scalar function of t, noncommutative vector symbol). L_b = L0 + L1 d_t + L2 d_t^2."""
    out = 0
    for f, v in vec_coeffs:
        out += L0 * v * f + L1 * v * sp.diff(f, t) + L2 * v * sp.diff(f, t, 2)
    return sp.expand(out)


lhs = Lb([(c * t, h), (c, hb)])
stated = sp.expand(c * (L1 * h + L0 * hb) + t * sp.diff(c, t) * L1 * h + sp.diff(t * c, t, 2) * L2 * h
                   + sp.diff(c, t) * L1 * hb + sp.diff(c, t, 2) * L2 * hb)
diff1 = sp.expand(lhs - stated)
assert sp.simplify(diff1 - c * t * L0 * h) == 0, diff1
print("(1a) L_b(c(t h + hb)) = stated expression + c t L0 h   [OK]")

lhs_g = Lb([(c, gdot)])
assert sp.expand(lhs_g - (c * L0 * gdot + sp.diff(c, t) * L1 * gdot + sp.diff(c, t, 2) * L2 * gdot)) == 0
print("(1b) L_b(c g) = c L0 g + c' L1 g + c'' L2 g   [OK]")

# commutator [L_b, chi] applied to h^(<=1) = t h + hb with L_b h^(<=1) = 0:
chi = sp.Function('chi')(t)
comm = Lb([(chi * t, h), (chi, hb)]) - sp.expand(chi * Lb([(t, h), (1, hb)]))
# stated: [L0,chi]h is 0 here (chi depends on t only, L0 has no t-derivative); L1(chi' h) + L2(chi'' h + 2 chi' dt h)
stated_c = sp.expand(L1 * (t * h + hb) * sp.diff(chi, t) + L2 * ((t * h + hb) * sp.diff(chi, t, 2)
                                                                 + 2 * h * sp.diff(chi, t)))
assert sp.expand(comm - stated_c) == 0
print("(1c) [L_b, chi](t h + hb) = L1(chi' v) + L2(chi'' v + 2 chi' d_t v) for t-dependent chi   [OK]")

# ---- (2) exact cut-off integrals ----
S = 6 * u**5 - 15 * u**4 + 10 * u**3          # C^2 smoothstep, S(0)=0, S(1)=1, S',S'' vanish at 0,1


def chi_plus_mid(tt):          # chi_+ on [1,2]; 0 below, 1 above
    return S.subs(u, tt - 1)


def chi_c_mid(y):              # chi_c on [1/4,1/2]; 1 below, 0 above
    return 1 - S.subs(u, 4 * (y - sp.Rational(1, 4)))


cp = chi_plus_mid(t)
I1 = sp.integrate(sp.diff(t * cp, t, 2), (t, 1, 2))
I2 = sp.integrate(sp.diff(cp, t), (t, 1, 2))
I3 = sp.integrate(sp.diff(cp, t, 2), (t, 1, 2))
# (t chi_+)'' outside [1,2]: zero for t<1 and t>2 (t chi_+ = t there, second derivative 0)
assert (I1, I2, I3) == (1, 1, 0), (I1, I2, I3)
kappa2 = sp.integrate(t * sp.diff(cp, t), (t, 1, 2))
print("(2a) int (t chi_+)'' = 1, int chi_+' = 1, int chi_+'' = 0   [OK];  kappa_2 =", kappa2)

rp = sp.symbols('rp', positive=True)
# kappa(r) for r >= 1:  int_1^2 chi_+ (1 - chi_c(r/t)) dt with r/t >= 1/2 there, so 1 - chi_c = 1
kappa_r = (sp.integrate(cp, (t, 1, 2)) + (2 * rp - 2)
           + sp.integrate(1 - chi_c_mid(rp / t), (t, 2 * rp, 4 * rp)))
kappap_r = (sp.integrate(t * cp, (t, 1, 2)) + sp.integrate(t, (t, 2, 2 * rp))
            + sp.integrate(t * (1 - chi_c_mid(rp / t)), (t, 2 * rp, 4 * rp)))
k0 = 2 + sp.integrate(1 - chi_c_mid(1 / s), (s, 2, 4))
k0p = sp.integrate(s, (s, 0, 2)) + sp.integrate(s * (1 - chi_c_mid(1 / s)), (s, 2, 4))
k1 = 1 + sp.integrate(1 - cp, (t, 1, 2))
k1p = sp.integrate(t, (t, 0, 1)) + sp.integrate(t * (1 - cp), (t, 1, 2))
assert sp.simplify(kappa_r - (k0 * rp - k1)) == 0
assert sp.simplify(kappap_r - (k0p * rp**2 - k1p)) == 0
print("(2b) kappa(r) = kappa_0 r - kappa_1 and kappa'(r) = kappa'_0 r^2 - kappa'_1 for r >= 1   [OK]")
print("     kappa_0 =", sp.N(k0, 15), " kappa_1 =", k1, " kappa_0 prime =", sp.N(k0p, 15), " kappa_1 prime =", k1p)

# ---- (3) toy end-to-end with mpmath ----
mp.mp.dps = 30
Sf = sp.lambdify(u, S, 'mpmath')


def chi_plus(tt):
    return mp.mpf(0) if tt <= 1 else (mp.mpf(1) if tt >= 2 else Sf(tt - 1))


def chi_c(y):
    return mp.mpf(1) if y <= mp.mpf(1) / 4 else (mp.mpf(0) if y >= mp.mpf(1) / 2 else 1 - Sf(4 * (y - mp.mpf(1) / 4)))


def integrate_f(rr, Lmats, vecs, which):
    """int over t of L_b(chi_K v), v = t h + hb ('h') or g ('g'), chi_K = chi_+(t) chi_c(rr/t)."""
    rr_s = sp.nsimplify(rr)
    # breakpoints of the piecewise definition
    bps = sorted(set([mp.mpf(1), mp.mpf(2), 2 * mp.mpf(rr), 4 * mp.mpf(rr)]))
    bps = [b for b in bps if b >= 1]
    # build symbolic expression on each sub-interval
    L0m, L1m, L2m = Lmats
    tot = mp.matrix(2, 1)
    edges = bps + [max(bps) + 1]
    for a, b in zip(edges[:-1], edges[1:]):
        mid = (a + b) / 2
        e_plus = sp.Integer(0) if mid <= 1 else (sp.Integer(1) if mid >= 2 else cp)
        y = rr_s / t
        ymid = mp.mpf(rr) / mid
        e_c = sp.Integer(1) if ymid <= mp.mpf(1) / 4 else (sp.Integer(0) if ymid >= mp.mpf(1) / 2 else chi_c_mid(y))
        ck = e_plus * e_c
        d0 = sp.lambdify(t, ck, 'mpmath')
        d1 = sp.lambdify(t, sp.diff(ck, t), 'mpmath')
        d2 = sp.lambdify(t, sp.diff(ck, t, 2), 'mpmath')
        if which == 'h':
            hv, hbv = vecs

            def F(tt, comp):
                v0 = d0(tt) * (tt * hv + hbv)
                v1 = d1(tt) * (tt * hv + hbv) + d0(tt) * hv
                v2 = d2(tt) * (tt * hv + hbv) + 2 * d1(tt) * hv
                return (L0m * v0 + L1m * v1 + L2m * v2)[comp]
        else:
            gv = vecs[0]

            def F(tt, comp):
                return (L0m * (d0(tt) * gv) + L1m * (d1(tt) * gv) + L2m * (d2(tt) * gv))[comp]
        for comp in range(2):
            tot[comp] += mp.quad(lambda tt: F(tt, comp), [a, b])
    return tot


L0m = mp.matrix([[0, 1], [0, 0]])
L1m = mp.matrix([[mp.mpf(3) / 7, 2], [5, -1]])
L2m = mp.matrix([[1, mp.mpf(-2) / 3], [mp.mpf(1) / 5, 4]])
hv = mp.matrix([1, 0])                 # L0 h = 0
# L1 h = (3/7, 5): need it in the range of L0 = span(e1): choose L1 so that its first column is (a, 0)
L1m = mp.matrix([[mp.mpf(3) / 7, 2], [0, -1]])
a = (L1m * hv)[0]
hbv = mp.matrix([mp.mpf(1) / 2, -a])   # L0 hb = (hb_2, 0) = (-a, 0) = -L1 h
assert mp.norm(L0m * hv) == 0 and mp.norm(L1m * hv + L0m * hbv) < mp.mpf(10)**-25
gv = mp.matrix([mp.mpf(2), 0])            # L0 g = 0, as for the states g of the chapter
assert mp.norm(L0m * gv) == 0


def kappa_num(rr, weight):
    f = lambda tt: chi_plus(tt) * (1 - chi_c(mp.mpf(rr) / tt)) * (tt if weight else 1)
    pts = sorted(set([mp.mpf(1), mp.mpf(2), 2 * mp.mpf(rr), 4 * mp.mpf(rr)]))
    pts = [p for p in pts if p >= 1]
    # integrand is 1 (or t) beyond 4r only if chi_c(r/t) = 1 -> 1 - chi_c = 0; so finite support [1, 4r]
    return mp.quad(f, [mp.mpf(1)] + [p for p in pts if p > 1]) if max(pts) > 1 else mp.mpf(0)


k2_num = mp.quad(lambda tt: tt * sp.lambdify(t, sp.diff(cp, t), 'mpmath')(tt), [1, 2])
for rr in [sp.Rational(1, 3), sp.Rational(3, 2)]:
    kap = kappa_num(rr, False)
    kapp = kappa_num(rr, True)
    got_h = integrate_f(rr, (L0m, L1m, L2m), (hv, hbv), 'h')
    wS = -kapp * hv - (kap + k2_num) * hbv
    want_h = L2m * hv + L1m * hbv + L0m * wS
    got_g = integrate_f(rr, (L0m, L1m, L2m), (gv,), 'g')
    want_g = L1m * gv + L0m * (-kap * gv)
    eh = mp.norm(got_h - want_h)
    eg = mp.norm(got_g - want_g)
    print(f"(3) r = {rr}: |int f_S - (L2 h + L1 hb + L0 w_S)| = {mp.nstr(eh, 5)},"
          f" |int f_b - (L1 g + L0 w_b)| = {mp.nstr(eg, 5)}")
    assert eh < mp.mpf(10)**-20 and eg < mp.mpf(10)**-20
    if rr >= 1:
        assert abs(kap - (mp.mpf(sp.N(k0, 40)) * mp.mpf(rr) - mp.mpf(sp.N(k1, 40)))) < mp.mpf(10)**-20
print("ALL OK")
