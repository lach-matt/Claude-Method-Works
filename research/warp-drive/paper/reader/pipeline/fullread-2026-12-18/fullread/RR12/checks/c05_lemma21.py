"""RR12 check 05: lem:ii-f-2-1 -- (a) the bound on rho_sf on the cells U_3 (rho_K in [1/2,1]); (b) the logarithmic
derivatives; (c) the class of the factors of eq:ii-f-1-12 near cf. R is used in place of rho_K, as the proof allows.
sympy, exact."""
import sympy as sp
ok = True
def check(name, cond):
    global ok
    good = bool(cond)
    ok &= good
    print(("PASS " if good else "FAIL ") + name)

h, rK, R = sp.symbols('h rho_K R', positive=True)
rsf = h/(h + rK); rtf = h + rK; rcf = rK/(h + rK)
# (a) on rho_K in [1/2, 1], h in (0, 1]: h/2 <= rho_sf <= 2h, i.e. h <= 2 rho_sf <= 4h; NOT rho_sf <= h
q = sp.simplify(rsf/h)                          # = 1/(h + rho_K)
check("rho_sf/h = 1/(h + rho_K)", sp.simplify(q - 1/(h + rK)) == 0)
check("min of rho_sf/h over the cell is 1/2 (h=1, rho_K=1)", q.subs({h: 1, rK: 1}) == sp.Rational(1, 2))
check("sup of rho_sf/h over the cell is 2 (h->0, rho_K=1/2)", sp.limit(q.subs(rK, sp.Rational(1, 2)), h, 0) == 2)
v = q.subs({h: sp.Rational(1, 100), rK: sp.Rational(1, 2)})
print(f"  example h = 1/100, rho_K = 1/2: rho_sf = {sp.nsimplify(v)} h, so 2 rho_sf = {2*v} h > 2h (text: 'h <= 2 rho_sf <= 2h')")
check("text's upper bound 2 rho_sf <= 2h fails at that point", 2*v > 2)
check("global lower bound h <= 2 rho_sf (h + rho_K <= 2)", sp.simplify(2*rsf - h - h*(2 - h - rK)/(h + rK)) == 0)
# (b) rho_K d_rho_K log of the weights
L = lambda w: sp.simplify(rK*sp.diff(sp.log(w), rK))
check("rho_K d log rho_tf = rho_cf", sp.simplify(L(rtf) - rcf) == 0)
check("rho_K d log rho_cf = 1 - rho_cf", sp.simplify(L(rcf) - (1 - rcf)) == 0)
check("rho_K d log rho_sf = -rho_cf", sp.simplify(L(rsf) + rcf) == 0)
check("rho_K d rho_cf = rho_cf(1 - rho_cf)", sp.simplify(rK*sp.diff(rcf, rK) - rcf*(1 - rcf)) == 0)
check("rho_K d log(rho_tf/rho_sf) = 2 rho_cf", sp.simplify(L(rtf/rsf) - 2*rcf) == 0)
check("rho_tf rho_sf = h", sp.simplify(rtf*rsf - h) == 0)
# (c) near cf with R for rho_K: R^-1(h+R) = rho_cf^-1, R^-1 h = rho_sf rho_cf^-1, V_1(h+R) = rho_sf R
Rsf = h/(h + R); Rtf = h + R; Rcf = R/(h + R)
f = sp.Function('f')(R)
V1 = lambda w: h/(h + R)*R*sp.diff(w, R)
check("h R d_R = (h + R) V_1", sp.simplify(h*R*sp.diff(f, R) - Rtf*V1(f)) == 0)
check("R^-1 (h+R) = rho_cf^-1", sp.simplify((h + R)/R - 1/Rcf) == 0)
check("R^-1 h = rho_sf rho_cf^-1", sp.simplify(h/R - Rsf/Rcf) == 0)
check("V_1(h + R) = rho_sf R", sp.simplify(V1(h + R) - Rsf*R) == 0)
# the printed claim R^-1(iz + h R d_R) in rho_cf^-1 Diff^1: the zeroth-order coefficient R^-1 iz = rho_cf^-1 * (iz/rho_tf)
z = sp.symbols('z')
check("R^-1 = rho_cf^-1 rho_tf^-1 (so R^-1 iz is not rho_cf^-1 times a bounded function near tf)",
      sp.simplify(1/R - 1/(Rcf*Rtf)) == 0)
print("  rho_cf * R^-1 at R = h -> 0:", sp.limit((Rcf/R).subs(R, h), h, 0), "(unbounded)")
# but the product is in rho_cf^-1 Diff^2: R^-1(iz + hR d_R)(hR d_R + h(c+S)) = rho_cf^-1 (iz + rho_tf V_1 + rho_cf h)(V_1 + rho_sf(c+S))
c, s = sp.symbols('c s')
W = lambda w: V1(w) + Rsf*(c + s)*w
lhs = (sp.I*z*(h*R*sp.diff(f, R) + h*(c + s)*f) + h*R*sp.diff(h*R*sp.diff(f, R) + h*(c + s)*f, R))/R
rhs = (sp.I*z*W(f) + Rtf*V1(W(f)) + Rcf*h*W(f))/Rcf
check("product identity: factor rho_tf moves from the first factor to the second", sp.simplify(lhs - rhs) == 0)
check("h R d_R + h(c+S) = rho_tf (V_1 + rho_sf (c+S))", sp.simplify(h*R*sp.diff(f, R) + h*(c + s)*f - Rtf*W(f)) == 0)
print("ALL PASS" if ok else "SOME FAIL")
