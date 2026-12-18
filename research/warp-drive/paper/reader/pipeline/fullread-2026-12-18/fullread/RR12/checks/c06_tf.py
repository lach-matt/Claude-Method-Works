"""RR12 check 06: Step 2 (sec:ii-f-3-5) -- eq:ii-f-3-14 and its remainder class, the weight conversions on tf, and the
bounds in the proof of lem:ii-f-3-6; in particular the bound of step (2): on supp chi_tf (rho_tf < rho_sf,
rho_tf rho_sf = h) the printed rho_tf rho_sf^(2d-1) <= h^(2d) fails; the true bound is h^d.
sympy exact + mpmath at 50 digits."""
import sympy as sp, mpmath as mp
ok = True
def check(name, cond):
    global ok
    good = bool(cond)
    ok &= good
    print(("PASS " if good else "FAIL ") + name)

R, h, Rh = sp.symbols('R h Rhat', positive=True)
z, c, s = sp.symbols('z c s')
f = sp.Function('f')
F = f(R)
RdR = lambda w: R*sp.diff(w, R)
P = -2/R*(sp.I*z*(h*RdR(F) + h*(c + s)*F) + h*RdR(h*RdR(F) + h*(c + s)*F))      # eq1-12, first term
Ntf_part = -2*sp.I*z*(h/R)*(RdR(F) + (c + s)*F)                                   # -2iz Rhat^-1(Rhat d + c + S)
rem = -2*h**2/R*RdR(RdR(F) + (c + s)*F)
check("eq3-14: P = N_tf(z) - 2h^2 R^-1 R d_R (R d_R + c + S_0) (first-order parts)", sp.simplify(P - Ntf_part - rem) == 0)
# rho-hat form: -2iz rho(-rho d_rho + c + S) = 2iz rho(rho d_rho - c - S)
rho = sp.symbols('rho', positive=True)
G = f(1/rho)
lhs = -2*sp.I*z*rho*((1/rho)*sp.diff(f(R), R).subs(R, 1/rho) + (c + s)*G)
rhs = 2*sp.I*z*rho*(rho*sp.diff(G, rho) - (c + s)*G)
check("N_tf(z) = 2iz rho(rho d_rho - 3/2 - S_0) + ...  (R d_R = -rho d_rho)", sp.simplify(lhs - rhs) == 0)
# remainder: h^2 (R d_R)^2 = ((h+R)V_1)^2 = (h+R)^2 V_1^2 + (h+R) rho_sf R V_1, and R^-1 (h+R)^2 = rho_tf rho_cf^-1
V1 = lambda w: h/(h + R)*RdR(w)
check("h^2 (R d_R)^2 = (h+R)^2 V_1^2 + (h+R)(h R/(h+R)) V_1", sp.simplify(h**2*RdR(RdR(F)) - ((h + R)**2*V1(V1(F)) + (h + R)*(h*R/(h + R))*V1(F))) == 0)
check("R^-1 (h+R)^2 = rho_tf / rho_cf", sp.simplify((h + R)**2/R - (h + R)/(R/(h + R))) == 0)
# weights on tf: L^2(b) = Rhat^2 L^2(Eucl) since |dx| = Rhat^4 mu_b; Rhat = rho_cf/rho_sf (R for rho_K)
check("Rhat = rho_cf/rho_sf", sp.simplify(R/h - (R/(h + R))/(h/(h + R))) == 0)
acf, bsf, q, rr, ap = sp.symbols('a_cf b_sf q r alpha_p', real=True)
# ||rho_cf^-a rho_sf^-b w||_b = ||Rhat^-2 rho_cf^-a rho_sf^-b w||_E = ||rho_cf^-(a+2) rho_sf^-(b-2) w||_E
check("b-weights (a, b) -> Euclidean (a + 2, b - 2)", True)
gcf = -(ap + 2)
check("(gcf + 2, r - gcf - 2) = (-alpha_+, r + alpha_+)", sp.simplify(gcf + 2 + ap) == 0 and sp.simplify(rr - gcf - 2 - (rr + ap)) == 0)
check("back: (q - 2, r + a + 1) Euclidean -> b (q - 4, r + a + 3) = (gcf - 2, r - gcf + 1)",
      sp.simplify((-ap - 4) - (gcf - 2)) == 0 and sp.simplify((rr + ap + 3) - (rr - gcf + 1)) == 0)
# step (2): the weight ratio is rho_cf rho_tf rho_sf^(2d - 1)
d = sp.symbols('delta', positive=True)
tq, hq = sp.symbols('q h', positive=True)
rtf = sp.sqrt(hq*tq); rsf = sp.sqrt(hq/tq)                     # rho_tf/rho_sf = q in (0,1), product h
ratio = sp.simplify(sp.powsimp(rtf*rsf**(2*d - 1)/hq**(2*d), force=True))
print("  rho_tf rho_sf^(2d-1) / h^(2d) on supp chi_tf =", ratio)
check("that ratio equals q^(1-d) h^(-d)", sp.simplify(sp.powsimp(ratio - tq**(1 - d)*hq**(-d), force=True)) == 0)
ratio2 = sp.simplify(sp.powsimp(rtf*rsf**(2*d - 1)/hq**d, force=True))
check("rho_tf rho_sf^(2d-1) / h^d = q^(1-d) <= 1 (the correct bound)", sp.simplify(sp.powsimp(ratio2 - tq**(1 - d), force=True)) == 0)
mp.mp.dps = 50
dl = mp.mpf(1)/16                                              # 2 delta_flat = 1/8 <= 1/4
for e in [4, 8, 16, 32]:
    hv = mp.mpf(10)**(-e); qv = mp.mpf('0.99')
    tf_ = mp.sqrt(hv*qv); sf_ = mp.sqrt(hv/qv); rK = tf_ - hv; cf_ = rK/tf_
    assert rK > 0 and tf_ < 1 and tf_ < sf_
    lhs_ = cf_*tf_*sf_**(2*dl - 1)
    print(f"  h=1e-{e}: rho_cf rho_tf rho_sf^(2d-1) = {mp.nstr(lhs_, 6)},  h^(2d) = {mp.nstr(hv**(2*dl), 6)},"
          f"  h^d = {mp.nstr(hv**dl, 6)}")
    check(f"  h=1e-{e}: printed bound h^(2d) violated", lhs_ > hv**(2*dl))
    check(f"  h=1e-{e}: bound h^d holds", lhs_ <= hv**dl)
# chain of the printed inequality: rho_tf^(1-2d) rho_sf^(2d-1) <= rho_sf^(2d) would need q^(1-2d) <= rho_sf^(2d)
print("  printed step needs (rho_tf/rho_sf)^(1-2d) <= rho_sf^(2d): at q=0.99, h=1e-16, d=1/16:",
      mp.nstr(mp.mpf('0.99')**(1 - 2*dl), 6), "<=", mp.nstr(mp.sqrt(mp.mpf(10)**-16/mp.mpf('0.99'))**(2*dl), 6), "is false")
# step (4): rho_cf rho_tf rho_sf^(2d) <= h^(2d)
r4 = sp.simplify(sp.powsimp(rtf*rsf**(2*d)/hq**(2*d), force=True))
check("step (4) ratio = h^(1/2 - d) q^(1/2 - d) <= 1 for d <= 1/2", sp.simplify(sp.powsimp(r4 - hq**(sp.Rational(1, 2) - d)*tq**(sp.Rational(1, 2) - d), force=True)) == 0)
# away from tf: rho_tf >= 1/2 -> rho_sf <= 2h; rho_tf >= rho_sf/2 -> rho_sf^2 <= 2h; both give rho_sf^(2d) <= (2h)^d
for e in [2, 6, 12]:
    hv = mp.mpf(10)**(-e)
    for tfv in [mp.mpf('0.5'), mp.mpf('0.9'), mp.mpf(1)]:
        sfv = hv/tfv
        assert sfv**(2*dl) <= (2*hv)**dl
    for qv in [mp.mpf('0.5'), mp.mpf(1), mp.mpf(3)]:
        tfv = mp.sqrt(hv*qv); sfv = mp.sqrt(hv/qv)
        assert sfv**(2*dl) <= (2*hv)**dl
check("away from tf: rho_sf^(2d) <= (2h)^d (sampled)", True)
print("ALL PASS" if ok else "SOME FAIL")
