# Independent outward-rounded check of the numbers of P-XT (python-flint arb).
from flint import arb, ctx
ctx.prec = 200
def A(s): return arb(s)
def I(lo, hi): return arb(lo).union(arb(hi))
fails = []
def le(name, x, bound):
    ok = x.upper() <= arb(bound) if False else (x < arb(bound)) or (x.upper() == arb(bound).upper())
    # strict check: upper(x) <= bound
    ub = x.upper()
    ok = bool(ub <= arb(bound))
    print(("OK  " if ok else "FAIL"), name, "upper =", ub.str(12, radius=False), "<=", bound)
    if not ok: fails.append(name)
def ge(name, x, bound):
    lb = x.lower()
    ok = bool(lb >= arb(bound))
    print(("OK  " if ok else "FAIL"), name, "lower =", lb.str(12, radius=False), ">=", bound)
    if not ok: fails.append(name)
def lt(name, x, bound):
    ok = bool(x < arb(bound))
    print(("OK  " if ok else "FAIL"), name, "upper =", x.upper().str(12, radius=False), "<", bound)
    if not ok: fails.append(name)
def gt(name, x, bound):
    ok = bool(x > arb(bound))
    print(("OK  " if ok else "FAIL"), name, "lower =", x.lower().str(12, radius=False), ">", bound)
    if not ok: fails.append(name)

def vfun(r): return 2*(r-10) + ((11*(r-1))/(9*(r+1))).log()
def f(r): return 1 - 1/(r*r)
half = arb(1)/2
lt("v(10.24756039) < 1/2", vfun(A("10.24756039")), "0.5")
gt("v(10.24756040) > 1/2", vfun(A("10.24756040")), "0.5")
lt("v(11.73508635) < 7/2", vfun(A("11.73508635")), "3.5")
gt("v(11.73508636) > 7/2", vfun(A("11.73508636")), "3.5")
rs = I("10.24756039", "10.24756040")
re = I("11.73508635", "11.73508636")
ge("f(r_s) >= 0.9904773", f(rs), "0.9904773")
le("f(r_e) <= 0.992739", f(re), "0.992739")
f10 = f(arb(10))
em2 = f(rs)/(2*f10); ep2 = f(re)/(2*f10)
ge("e-^2 >= 0.500241", em2, "0.500241")
le("e+^2 <= 0.501384", ep2, "0.501384")
ge("e- >= 0.707277", em2.sqrt(), "0.707277")
le("e+/e- <= 1.001142", (ep2/em2).sqrt(), "1.001142")
# also from the printed rounded values
ge("sqrt(0.500241) >= 0.707277", A("0.500241").sqrt(), "0.707277")
le("sqrt(0.501384/0.500241) <= 1.001142", (A("0.501384")/A("0.500241")).sqrt(), "1.001142")
print("  true 3e+/(sqrt2 r_s) =", (3*ep2.sqrt()/(arb(2).sqrt()*rs)).str(10))
# first two pieces
le("1/(2 r_s^3) <= 4.6464e-4", 1/(2*rs**3), "4.6464e-4")
le("3 f(r_e)/(4 r_s) <= 0.072657", 3*f(re)/(4*rs), "0.072657")
le("3*0.992739/(4*10.24756039) <= 0.072657", 3*A("0.992739")/(4*A("10.24756039")), "0.072657")
# ell
ell = (re-rs)/2
le("2 ell^2 <= 1.1064", 2*ell**2, "1.1064")
le("2 ell <= 1.4876", 2*ell, "1.4876")
le("r_e <= 11.7351", re, "11.7351")
for name, Wb, X_pr, Xp_pr, c1, x1, d1, c2, x2, pr2 in [
    ("seed1", "1.99e-3", "0.025895", "0.034817", "2.20174e-3", "0.0258377", "0.997798", "2.96033e-3", "11.76100", None),
    ("seed2", "8.55e-4", "0.011112", "0.014940", "9.4598e-4", "0.0111011", "0.999054", "1.27190e-3", "11.74622", None)]:
    Wb = A(Wb)
    t = A("1.1064")*Wb
    le(name+" 2l^2 Wbar <= "+c1, t, c1)
    le(name+" "+c1+"*11.7351 <= "+x1, A(c1)*A("11.7351"), x1)
    ge(name+" 1-"+c1+" >= "+d1, 1-A(c1), d1)
    le(name+" "+x1+"/"+d1+" <= "+X_pr, A(x1)/A(d1), X_pr)
    Xb = A("1.1064")*Wb*A("11.7351")/(1-A("1.1064")*Wb)
    le(name+" Xbar (from 1.1064, 11.7351) <= "+X_pr, Xb, X_pr)
    # true X with true ell, r_e
    Xt = 2*ell**2*Wb*re/(1-2*ell**2*Wb)
    le(name+" Xbar (true ell) <= "+X_pr, Xt, X_pr)
    le(name+" 2l Wbar = 1.4876 Wbar <= "+c2, A("1.4876")*Wb, c2)
    le(name+" 11.7351 + "+X_pr+" <= "+x2, A("11.7351")+A(X_pr), x2)
    le(name+" printed "+c2+" x "+x2+" <= "+Xp_pr, A(c2)*A(x2), Xp_pr)
    Xpb = A("1.4876")*Wb*(A("11.7351")+A(X_pr))
    le(name+" Xbar' (1.4876 Wbar (11.7351+Xbar_pr)) <= "+Xp_pr, Xpb, Xp_pr)
    Xpt = 2*ell*Wb*(re+Xt)
    le(name+" Xbar' (true ell, true Xbar) <= "+Xp_pr, Xpt, Xp_pr)
