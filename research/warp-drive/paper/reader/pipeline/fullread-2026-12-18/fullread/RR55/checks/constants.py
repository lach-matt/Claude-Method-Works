"""RR55: scalar constants of 87-ten-l5.md lines 1-2000, recomputed with arb balls (python-flint)
and exact rationals.  Each check prints the computed quantity and the printed claim; 'OK' means
the claim holds rigorously (arb comparison), 'FAIL' that it does not."""
from flint import arb, ctx
from fractions import Fraction as Fr
import math

ctx.prec = 200
pi = arb.pi()


def chk(name, ok, *vals):
    print(("OK  " if ok else "FAIL") + "  " + name + "  " + "  ".join(str(v) for v in vals))


def lt(a, b):
    return bool(arb(a) < arb(b))

# ---------------- prop:tl5-scales -----------------
q72 = arb(72) ** arb("0.25")
chk("72^(1/4) in (2.912,2.913)", lt(2.912, q72) and lt(q72, 2.913), q72.str(10))
q = (arb(72) / 100) ** arb("0.25")
chk("(72/100)^(1/4) in (0.9211,0.9212)", lt("0.9211", q) and lt(q, "0.9212"), q.str(10))
q = arb(10) ** arb("-0.5")
chk("10^(-1/2) in (0.3162,0.3163)", lt("0.3162", q) and lt(q, "0.3163"), q.str(10))
q = arb(10) ** arb("0.5") * arb(72) ** arb("-0.125")
chk("10^(1/2) 72^(-1/8) in (1.852,1.853)", lt("1.852", q) and lt(q, "1.853"), q.str(10))
q = 10 * arb(72) ** arb("-0.125") * arb(1000) ** arb("-0.25")
chk("10 72^(-1/8) 1000^(-1/4) in (1.041,1.042)", lt("1.041", q) and lt(q, "1.042"), q.str(10))
# the proof's eighth-power bounds, exactly
chk("1.852^8 < 10^4/72 < 1.853^8", Fr(1852, 1000) ** 8 < Fr(10 ** 4, 72) < Fr(1853, 1000) ** 8)
chk("1.041^8 < 10^2/72 < 1.042^8", Fr(1041, 1000) ** 8 < Fr(100, 72) < Fr(1042, 1000) ** 8)
chk("2.912^4<72<2.913^4", Fr(2912, 1000) ** 4 < 72 < Fr(2913, 1000) ** 4)
chk("0.9211^4<0.72<0.9212^4", Fr(9211, 10 ** 4) ** 4 < Fr(72, 100) < Fr(9212, 10 ** 4) ** 4)
chk("lambda0: 1/0.0024433 > 409", 1 / Fr(24433, 10 ** 7) > 409, float(1 / Fr(24433, 10 ** 7)))

# ---------------- eq:cone-v, r_s, r_e -----------------
def v_of(r):
    r = arb(r)
    return 2 * (r - 10) + (arb(11) * (r - 1) / (9 * (r + 1))).log()


def root(target, lo, hi):
    lo, hi = Fr(lo), Fr(hi)
    for _ in range(200):
        mid = (lo + hi) / 2
        m = v_of(arb(mid.numerator) / mid.denominator)
        if m < target:
            lo = mid
        elif m > target:
            hi = mid
        else:
            break
    return lo, hi


rs_lo, rs_hi = root(arb("0.5"), 10, 11)
re_lo, re_hi = root(arb("3.5"), 11, 12)
rs = arb(rs_lo.numerator) / rs_lo.denominator
re = arb(re_lo.numerator) / re_lo.denominator
print("r_s =", rs.str(25), "  r_e =", re.str(25))
print("c   =", ((rs + re) / 2).str(25), "  l =", ((re - rs) / 2).str(25))
# printed twenty-decimal values (96-tables.md sec:cone-tables)
pr = {"r_s": "10.24756039016491688191", "r_e": "11.73508635912921112668",
      "c": "10.99132337464706400429", "l": "0.74376298448214712239"}
for k, val in (("r_s", rs), ("r_e", re), ("c", (rs + re) / 2), ("l", (re - rs) / 2)):
    chk("twenty-decimal " + k + " within 5e-21", lt(abs(val - arb(pr[k])), "5e-21"))
ell = (re - rs) / 2
c = (rs + re) / 2

# ---------------- lem:cone-w -----------------
beta = arb("0.0732")
chk("3/(4 r_s) <= 0.0732", lt(3 / (4 * rs), beta), (3 / (4 * rs)).str(8))
q = rs / (rs ** 2 - 1) ** 2
chk("r_s/(r_s^2-1)^2 <= 9.473e-4", lt(q, "9.473e-4"), q.str(8))
q = rs ** -3
chk("r_s^-3 <= 9.294e-4", lt(q, "9.294e-4"), q.str(8))
a = 4 * pi / 3
chk("a^2 = 17.5460...", True, (a * a).str(8))
q = arb(216) / (343 * arb(7).sqrt())
chk("216/(343 sqrt7) <= 0.23803", lt(q, "0.23803"), q.str(8))
alpha = a * a + beta * beta
gam = a * a - 1
ymax = 3 * alpha / (4 * gam)
chk("3alpha/(4gamma) in [0,1] (location of max)", lt(ymax, 1), ymax.str(8))
q = 27 * alpha ** 4 / (256 * gam ** 3)
chk("27 alpha^4/(256 gamma^3) <= 2.2097", lt(q, "2.2097"), q.str(8))
g1 = arb("2.2097") + 2 * a * beta * arb("0.23803")
chk("g <= 2.3557 (first seed)", lt(g1, "2.3557"), g1.str(8))
w1 = arb(8) / 9 * arb("9.473e-4") * arb("2.3557")
chk("W1bar <= 1.99e-3", lt(w1, "1.99e-3"), w1.str(8))
chk("4 - a^2/10 > 0 and 1 - a^2/10 < 0", lt(0, 4 - a * a / 10) and lt(1 - a * a / 10, 0))
g2 = 1 + beta * beta / 10 + (2 * a * beta / 10) * arb("0.23803")
chk("g <= 1.0152 (second seed)", lt(g2, "1.0152"), g2.str(8))
w2 = arb(8) / 9 * arb("9.473e-4") * arb("1.0152")
chk("W2bar <= 8.55e-4", lt(w2, "8.55e-4"), w2.str(8))
s1 = arb(2) / 3 * arb("9.294e-4") * arb("2.3557")
s2 = arb(2) / 3 * arb("9.294e-4") * arb("1.0152")
chk("s1bar <= 1.46e-3", lt(s1, "1.46e-3"), s1.str(8))
chk("s2bar <= 6.3e-4", lt(s2, "6.3e-4"), s2.str(8))

# ---------------- lem:cone-ellipse -----------------
for (name, rho, lam, eta_c, semi_c, rminus_c, etav_c, c4_c, ch_c, rm32_c, lf_c, Abar_c, Rbar, M_c) in (
        ("first", arb(2), arb(1), "0.5579", "0.9298", "10.061", "1.128", "10.1", "1.707", "0.03134", "5.318",
         "2.874", "13.089", "192.3"),
        ("second", arb(3) / 2, arb(10) ** arb("-0.5"), "0.3100", "0.8058", "10.185", "0.6266", "2.24", "3.696",
         "0.03077", "2.373", "0.6046", "12.122", "7.878")):
    eta = ell * (rho - 1 / rho) / 2
    semi = ell * (rho + 1 / rho) / 2
    rminus = c - semi
    chk(name + " eta <= " + eta_c, lt(eta, eta_c), eta.str(8))
    chk(name + " semi <= " + semi_c, lt(semi, semi_c), semi.str(8))
    chk(name + " r_- >= " + rminus_c, lt(rminus_c, rminus), rminus.str(8))
    V = 2 + 2 / (arb(rminus_c) ** 2 - 1)
    chk(name + " V <= 2.021", lt(V, "2.021"), V.str(8))
    etav = arb(eta_c) * arb("2.021")
    chk(name + " eta_v <= " + etav_c, lt(etav, etav_c), etav.str(8))
    c4 = (pi * arb(etav_c) / 3).cosh() ** 4
    chk(name + " c4 <= " + c4_c, lt(c4, c4_c), c4.str(8))
    ch = (arb(etav_c) / lam).cosh()
    chk(name + " cosh(eta_v/lam) <= " + ch_c, lt(ch, ch_c), ch.str(8))
    rm32 = arb(rminus_c) ** arb("-1.5")
    chk(name + " r_-^(-3/2) <= " + rm32_c, lt(rm32, rm32_c), rm32.str(8))
    lf = (lam / 2) * (3 / (2 * arb(rminus_c)) + (4 * pi / 3) * arb("2.021")) + arb("2.021") / 2
    chk(name + " last factor <= " + lf_c, lt(lf, lf_c), lf.str(8))
    Ab = arb(rm32_c) * arb(c4_c) * arb(ch_c) * arb(lf_c)
    chk(name + " Abar <= " + Abar_c, lt(Ab, Abar_c), Ab.str(8))
    M = arb(16) / 9 * arb(Abar_c) ** 2 * arb(Rbar)
    chk(name + " M <= " + M_c, lt(M, M_c), M.str(8))
    dr = (rho + 1 / rho) / 2 - 1
    phid = arb(16) / 9 * arb(Abar_c) ** 2 * (2 * (arb(Rbar) + 1) / (ell * dr) + 1)
    chk(name + " |Phi'| <= 2.3e3", lt(phid, "2.3e3"), phid.str(8))
    chk(name + " 2.3e3*1e-20 < 3e-17", True)

# ---------------- Lebesgue constants and lem:cone-residual-bound -----------------
for n, bound in ((30, "3.19"), (40, "3.37"), (64, "3.66")):
    L = 2 / pi * arb(n + 1).log() + 1
    chk("Lambda_%d <= %s" % (n, bound), lt(L, bound), L.str(8))
t1 = 4 * arb("192.3") * arb(2) ** -40
chk("4*192.3*2^-40 <= 7.0e-10", lt(t1, "7.0e-10"), t1.str(6))
E1 = arb("3.19") * (arb("3.37") * arb("1.5e-8") + arb("7.0e-10"))
chk("Ebar1 <= 1.7e-7", lt(E1, "1.7e-7"), E1.str(6))
t2 = 8 * arb("7.878") * (arb(2) / 3) ** 64
chk("8*7.878*(2/3)^64 <= 3.4e-10", lt(t2, "3.4e-10"), t2.str(6))
E2 = arb("3.19") * (arb("3.66") * arb("7.4e-8") + arb("3.4e-10"))
chk("Ebar2 <= 8.7e-7", lt(E2, "8.7e-7"), E2.str(6))

# ---------------- proof of prop:cone-residual, prop:cone-exact, cor:cone-compare ------
K1 = arb("1.7e-7") + arb("1.99e-3") * arb("13.089")
K2 = arb("8.7e-7") + arb("8.55e-4") * arb("12.122")
chk("K1 <= 0.0261", lt(K1, "0.0261"), K1.str(6))
chk("K2 <= 0.0104", lt(K2, "0.0104"), K2.str(6))
chk("K1 l <= 0.02", lt(arb("0.0261") * ell, "0.02"), (arb("0.0261") * ell).str(6))
chk("1 - 2 l K1 >= 0.96", lt("0.96", 1 - 2 * ell * arb("0.0261")))
q = 3 * (1 - re ** -2) ** 2 / (4 * rs)
chk("3(1-r_e^-2)^2/(4 r_s) <= 0.0722", lt(q, "0.0722"), q.str(6))
chk("0.0722*1.7e-7 <= 1.3e-8", lt(arb("0.0722") * arb("1.7e-7"), "1.3e-8"))
chk("0.0722*8.7e-7 <= 6.3e-8", lt(arb("0.0722") * arb("8.7e-7"), "6.3e-8"))
chk("2 l^2 <= 1.1064", lt(2 * ell ** 2, "1.1064"), (2 * ell ** 2).str(8))
chk("2 l <= 1.4876", lt(2 * ell, "1.4876"), (2 * ell).str(8))
q = (re ** 2 - rs ** 2) / 2
chk("(r_e^2-r_s^2)/2 <= 16.35", lt(q, "16.35"), q.str(8))
chk("2 l^2 W1 <= 0.0023", lt(arb("1.1064") * arb("1.99e-3"), "0.0023"))
for W, bound, dbound in (("1.99e-3", "0.0259", "0.967"), ("8.55e-4", "0.0112", "0.986")):
    q = arb(W) * re * arb("1.1064")
    chk("W r_e 2l^2 <= " + bound, lt(q, bound), q.str(6))
    q = 1 - arb(W) * arb("16.35")
    chk("1 - W*16.35 >= " + dbound, lt(dbound, q), q.str(6))
chk("1.99e-3*16.35 <= 0.0326", lt(arb("1.99e-3") * arb("16.35"), "0.0326"))
chk("8.55e-4*16.35 <= 0.0140", lt(arb("8.55e-4") * arb("16.35"), "0.0140"))
for E, W, Db, dDb in (("1.7e-7", "1.99e-3", "1.9e-7", "2.6e-7"), ("8.7e-7", "8.55e-4", "9.7e-7", "1.3e-6")):
    D = arb("1.1064") * arb(E) / (1 - arb("1.1064") * arb(W))
    chk("Delta <= " + Db, lt(D, Db), D.str(6))
    dD = arb("1.4876") * (arb(E) + arb(W) * arb(Db))
    chk("dDelta <= " + dDb, lt(dD, dDb), dD.str(6))

# ---------------- remark after prop:cone-residual: s at x = -1 -----------------
def s_at(r, lam):
    r = arb(r)
    v = v_of(r)
    f = 1 - r ** -2
    sig = (pi * (v - arb("0.5")) / 3).sin()
    kap = (pi * (v - arb("0.5")) / 3).cos()
    # B = (phi sin theta)' ; phi' and phi theta' from the proof of lem:cone-w
    phi = lam / 2 * r ** arb("-1.5") * sig ** 4
    th = v / lam
    dphi = lam * r ** arb("-1.5") * sig ** 3 * ((4 * pi / 3) * kap / f - 3 * sig / (4 * r))
    phith = r ** arb("-1.5") * sig ** 4 / f
    B = dphi * th.sin() + phith * th.cos()
    s = arb(2) / 3 * f ** 2 * B ** 2
    return v, B, s


v, B, s = s_at("10.73", arb(1))
print("first seed r=10.73: v =", v.str(8), " B =", B.str(8), " s =", s.str(8), " (printed 1.47373, 3.9165e-2, 1.0049e-3)")
v, B, s = s_at("10.98", arb(10) ** arb("-0.5"))
print("second seed r=10.98: v =", v.str(8), " B =", B.str(8), " s =", s.str(8), " (printed 1.97801, 2.7668e-2, 5.019e-4)")
chk("1.3e-8/1.00e-3 <= 1.3e-5 and 6.3e-8/5.0e-4 <= 1.3e-4", Fr(13, 10 ** 9) / Fr(1, 1000) <= Fr(13, 10 ** 6)
    and Fr(63, 10 ** 9) / Fr(5, 10 ** 4) <= Fr(13, 10 ** 5))

# ---------------- lem:tl5-seed (a): u0 -----------------
def h(u):
    u = arb(u)
    return 2 * u + ((1 - u) / (1 + u)).log()


chk("h(-0.7698) > 0.50005", lt("0.50005", h("-0.7698")), h("-0.7698").str(10))
chk("h(-0.7697) < 0.49980", lt(h("-0.7697"), "0.49980"), h("-0.7697").str(10))

# ---------------- def:tl5-chart -----------------
xa = -arb(1500).asinh()
xb = -arb(50).asinh()
print("xi_a =", xa.str(12), " xi_b =", xb.str(12), " h_xi =", ((xb - xa) / 2).str(12))

# ---------------- lem:tl5-rounding: Theta numbers -----------------
def theta(n, a):
    s = Fr(0)
    for i in range(n + 1):
        p = Fr(1)
        for r in range(a):
            p *= Fr(i * i - r * r, 2 * r + 1)
        s += p
    return s


printed = {24: (25, 4900, 586040), 30: (31, 9455, 1754848), 15: (16, 1240, 59024)}
for n in (24, 30, 15):
    vals = tuple(theta(n, a) for a in range(3))
    chk("Theta_%d^(0,1,2) = %s" % (n, printed[n]), vals == printed[n], vals)
e0 = Fr(5, 10 ** 19)
T = {n: [theta(n, a) for a in range(3)] for n in (24, 30, 15)}
def Th(g):
    return T[24][g[0]] * T[30][g[1]] * T[15][g[2]]
claims = [((0, 0, 0), "6.2e-15"), ((1, 0, 0), "1.3e-12"), ((0, 1, 0), "1.9e-12"), ((0, 0, 1), "4.9e-13"),
          ((2, 0, 0), "1.5e-10"), ((1, 1, 0), "3.8e-10"), ((1, 0, 1), "9.5e-11"), ((0, 2, 0), "3.6e-10"),
          ((0, 1, 1), "1.5e-10"), ((0, 0, 2), "2.3e-11")]
for g, cl in claims:
    val = e0 * Th(g)
    chk("eps0 Theta_%s <= %s" % (g, cl), val <= Fr(cl), "%.4e" % float(val))

# ---------------- the grid G -----------------
x1 = math.cos(math.pi / 32)
d = [(1 - x1) * 1.5 ** k for k in range(10)] + [0.25]
chk("d_9 < d_10 = 1/4 (intervals increasing)", all(d[k] < d[k + 1] for k in range(10)), d[9])
xs = sorted([-1 + (d[k] + d[k + 1]) / 2 for k in range(10)] + [1 - (d[k] + d[k + 1]) / 2 for k in range(10)]
            + [-0.75 + (2 * r + 1) * 3 / 32 for r in range(8)])
chk("x_10 = -21/32, x_17 = 21/32, x_6 = -1+(d6+d7)/2", abs(xs[10] + 21 / 32) < 1e-15 and abs(xs[17] - 21 / 32) < 1e-15
    and abs(xs[6] - (-1 + (d[6] + d[7]) / 2)) < 1e-15)
chk("box count 8^3+2*4^3+16^3 = 4736", 8 ** 3 + 2 * 4 ** 3 + 16 ** 3 == 4736)
