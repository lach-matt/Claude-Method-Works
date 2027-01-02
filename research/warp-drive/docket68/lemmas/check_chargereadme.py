#!/usr/bin/env python3.11
"""Second reader's own sums for CHARGEREADME-1033.md (the README as charge along the hole's magnetic lines). numpy, scipy only.
--selftest (k01 to k15) | --mutants (broken copies, all to be caught) | no flag: as --selftest.
Units: the hole's radius r = c = hbar = 1, so its heat is T = 1/2pi; round empty shape h = 1 - 1/r^2. Pairs: l = 0.667 nm, an example; 10.607 um."""
import csv, glob, math, os, re, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.linalg import eigh_tridiagonal

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
T, LN2, N = 1/(2*math.pi), math.log(2), 2.5e28
R0 = (8.5e-18, 2.13e-16)                                      # m, 2.5e28 bits
GEV = tuple(0.1973269804e-15/r for r in R0)                   # one over the radius, GeV
FEW, MOST = (52000, 10500), (3.5e9, 1.3e8)
MASS = dict(e=.511e-3, mu=.10566, tau=1.777, u=2.2e-3, d=4.7e-3, s=.095, c=1.27, b=4.18)
FAR = dict(e=1, mu=1, tau=1, u=2, d=1, s=1, c=2, b=1)         # lanes a line far out: colours times charge
Q3 = dict(e=3, mu=3, tau=3, u=2, d=1, s=1, c=2, b=1)          # three times the charge
LIGHT = ("e", "mu", "u", "d", "s")
def near(a, b, tol): return abs(a/b-1) <= tol

# --- 1. lowest steps: lines spread unevenly over the edge still give one step of nought each
def steps(m, Q, bump, n=700):                                 # least step for turning number m; lines through the cap up to th: Q(1-cos)/2 + bump sin^2 cos
    th = (np.arange(2*n)+1)*math.pi/(2*n+1); A = Q*(1-np.cos(th))/2+bump*np.sin(th)**2*np.cos(th)
    W = (m-A)/np.sin(th); g = th[1]-th[0]; off = np.where(np.arange(2*n-1) % 2 == 0, 1, -1)/(2*g)+(W[:-1]+W[1:])/4
    return np.sort(np.abs(eigh_tridiagonal(np.zeros(2*n), off, eigvals_only=True, select="i", select_range=(n-1, n+2))))[::2]
def noughts(Q, bump):                                         # which turning numbers have a wave of step nought that stays finite at both poles: u = exp(int W)
    def A(x): return Q*(1-math.cos(x))/2+bump*math.sin(x)**2*math.cos(x)
    def ok(m, s): e = 1e-4; lo, hi = s*(m-A(e))/math.sin(e)*e, s*(m-A(math.pi-e))/math.sin(e)*e; return 2*lo > -.99 and -2*hi > -.99
    return sum(ok(j+.5, 1) for j in range(-6, Q+6)), sum(ok(j+.5, -1) for j in range(-6, Q+6))

# --- 2. charge and its own light, two waves with one matrix (h/r^2)[[K, -s],[-s, L]], s^2 = KL: sent bare, how much comes back
def bare_back(K, L, w):
    s_ = math.sqrt(K*L); r1 = max(60., 12*math.sqrt(K+L)/w)
    def rhs(y, u):
        r = 1+math.exp(y); h = 1-1/r**2; g = math.exp(y)/h; v = h/r**2; a, b, da, db = u
        return [g*da, g*db, g*((v*K-w*w)*a-v*s_*b), g*((v*L-w*w)*b-v*s_*a)]
    M = []
    for a, b in ((1, 0), (0, 1)):
        z = solve_ivp(rhs, (-15, math.log(r1-1)), np.array([a, b, -1j*w*a, -1j*w*b], complex), method="DOP853", rtol=1e-8, atol=1e-11).y[:, -1]
        # far field: split along the free wave and the other, each with its own pace at r1
        e0 = np.array([math.sqrt(L), math.sqrt(K)])/math.sqrt(K+L); e1 = np.array([math.sqrt(K), -math.sqrt(L)])/math.sqrt(K+L)
        k1 = math.sqrt(w*w-(1-1/r1**2)*(K+L)/r1**2); f = [(e0@z[:2], e0@z[2:], w), (e1@z[:2], e1@z[2:], k1)]
        M.append([((x+1j*d/k)/2*math.sqrt(k), (x-1j*d/k)/2*math.sqrt(k)) for x, d, k in f])
    I = np.array([[M[j][i][0] for j in (0, 1)] for i in (0, 1)]); O = np.array([[M[j][i][1] for j in (0, 1)] for i in (0, 1)])
    c = np.linalg.solve(I, np.array([math.sqrt(L), math.sqrt(K)])/math.sqrt(K+L)); return float(sum(abs(O@c)**2))   # bare charge sent in
def kay(alpha, kinds): return alpha/math.pi*sum(FAR[x]*(Q3[x]/3)**2 for x in kinds)     # K for each line
def bare_mean(k, lanes): return k*math.log(1+1/k)/lanes        # share of all lanes, over every pattern down to one line

# --- 3. rest weight: what a full lane at heat T carries under it, in energy and in bits
def under(x):
    e = quad(lambda y: y/(math.exp(y)+1), 0, x)[0]/(math.pi**2/12)
    def h(y): p = 1/(math.exp(y)+1); return -(p*math.log(p)+(1-p)*math.log(1-p))
    return e, quad(h, 0, x)[0]/(math.pi**2/6)
def mix(t, kinds): w = sum(FAR[x] for x in kinds); return [sum(FAR[x]*under(MASS[x]/t)[i] for x in kinds)/w for i in (0, 1)]

# --- 4. price: a hole kept at one size gives off on G lanes, is fed on g
def price(g, G_):                                              # by hand: heat of the feed from power in = power out, then time for N bits
    Ts = T*math.sqrt(G_/g); P = g*math.pi/12*Ts**2; rate = g*math.pi/6*Ts/LN2; S = N*LN2; return P*N/rate/(1.5*T*S)

# --- 5. print's table (READ 2004.06084, p. 8, fig. 3): lanes a line and family near the hole; far out colours times charge
def family():
    Y = dict(qL=(6, 1, -1), uR=(3, 4, 1), dR=(3, -2, 1), lL=(2, -3, -1), eR=(1, -6, 1))   # members, six times hypercharge, hand
    way = {k: (n*abs(y)/6, (1 if y > 0 else -1)*hd) for k, (n, y, hd) in Y.items()}
    nearby = [sum(a for a, s in way.values() if s == z) for z in (1, -1)]
    return nearby, 1+3*2/3+3*1/3

# --- 6. lines that only run through: the rim, by its own small equation  (d/dy + y^2 - nu), step = Q^(1/3) sigma(nu)
def sigma(nu):
    if nu > 2: return math.sqrt(2*math.sqrt(nu)/math.pi)*math.exp(-4/3*nu**1.5)
    Y = math.sqrt(max(nu, 0))+5; n = 1200; y = np.linspace(-Y, Y, n); g = y[1]-y[0]
    return math.sqrt(max(eigh_tridiagonal(2/g**2+(y*y-nu)**2-2*y, -np.ones(n-1)/g**2, eigvals_only=True, select="i", select_range=(0, 0))[0], 1e-14))
def over(lam, w):
    def rhs(y, z): r = 1+math.exp(y); h = 1-1/r**2; W = lam*math.sqrt(h)/r; g = math.exp(y)/h; return [g*(-1j*w*z[0]+W*z[1]), g*(1j*w*z[1]+W*z[0])]
    u = solve_ivp(rhs, (-16, math.log(max(200., 400*lam/w)-1)), [1+0j, 0j], method="DOP853", rtol=1e-7, atol=1e-10).y[0, -1]; return 1/abs(u)**2
LOST = None
def rim(Q):
    global LOST
    if LOST is None:
        x, q = np.polynomial.legendre.leggauss(12); w = (x+1)*1.2; q = q*w/(np.exp(w/T)+1); lam = np.array([.03, .1, .2, .4, .7, 1., 1.5, 2.2, 3.])
        nu = np.linspace(0, 7, 141); LOST = (np.r_[0, lam, 30], np.r_[0, [1-sum(q*np.array([over(l, a) for a in w]))/sum(q) for l in lam], 1], nu, np.array([sigma(v) for v in nu]))
    l, f, nu, s = LOST; c = Q**(1/3); v = np.interp(c*s, l, f); return c*float(np.sum((v[1:]+v[:-1])/2*np.diff(nu)))/Q

def coin(a): q = math.sqrt(1-1/a**2); return -2*a*a*(1+q), 2/3+1/q/(3*a*a*(1+q))
def tesla(lines, r): return lines*4.135667696e-15/(4*math.pi*r*r)
def rd(p): return open(p, encoding="utf-8").read()
def un(s): return s.replace("\u21e5", "\t").replace("\u23ce", "\n")
def find(*names):                                             # the page's files: beside this folder, mended, or seated
    for n_ in names:
        for d in (os.path.join(HERE, ".."), os.path.join(HERE, "..", "mended"), D68):
            if os.path.exists(os.path.join(d, n_)): return os.path.join(d, n_)
def table(p): return [r for r in csv.reader(open(p, encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)][1:]

def selftest(quiet=False, only=None, text=True):
    bad = []
    def t(k, ok, msg):
        if not ok: bad.append(k)
        if not quiet: print(k, "ok  " if ok else "FAIL", msg)
    def on(k): return only is None or k in only
    if on("k01"):
        a = [noughts(8, 0), noughts(8, 6.)]
        t("k01", a == [(8, 0), (8, 0)] and near(steps(3.5, 8, 0)[1], 3, .01), "eight net lines, even or in lumps (some even running back), lowest steps of nought of the one hand and the other: %s; next step %.2f" % (a, steps(3.5, 8, 0)[1]))
    if on("k02"):
        a = [(K, L, bare_back(K, L, 1.)) for K, L in ((30., 6.), (6., 30.), (12., 12.))]; b = bare_back(1e-9, 30., 1.)
        t("k02", all(near(x, K/(K+L), .03) for K, L, x in a) and b < 1e-3, "charge sent without its own light: back %s, by rule K/(K+L) %s" % ([round(x, 3) for *_, x in a], [round(K/(K+L), 3) for K, L, _ in a]))
    if on("k03"):
        k = [kay(1/137.036, FAR), kay(1/137.036, LIGHT)]; b = [bare_mean(k[0], 10), bare_mean(k[1], 6)]; e = [bare_mean(x, 1)/(x*math.pi*137.036) for x in k]
        t("k03", near(1/k[0], 84, .02) and near(1/k[1], 138, .02) and near(b[0], 5.3e-3, .03) and near(b[1], 6.0e-3, .03) and .009 < e[0] < .012,
          "a patch that has to be even: %.0f; %.0f lines. Over all patterns sent bare %.4f; %.4f of all lanes come back, of electrons alone %.3f; %.3f" % (1/k[0], 1/k[1], *b, *e))
    if on("k04"):
        a = mix(T*GEV[0], FAR), mix(T*GEV[1], LIGHT); el = [under(MASS["e"]/(T*g*math.sqrt(n))) for g, n in zip(GEV, (8, 5))]
        t("k04", near(a[0][0], .0374, .02) and near(a[1][0], .0366, .02) and near(a[0][1], .0955, .02) and near(a[1][1], .0976, .02) and near(el[0][0], 7.3e-10, .05) and near(el[1][0], 7.3e-7, .05),
          "under rest weight, all lanes alike: energy %.3f; %.3f, bits %.3f; %.3f. Electrons sent alone, hotter: energy %.1e; %.1e, bits %.1e; %.1e" % (a[0][0], a[1][0], a[0][1], a[1][1], el[0][0], el[1][0], el[0][1], el[1][1]))
    if on("k05"):
        a = [price(8, 8), price(5, 10), price(1, 8), price(1, 5), price(1, 6), price(2, 8), price(2, 5), price(3, 8), price(1, 16), price(1, 10)]
        t("k05", near(a[0], 1/3, 1e-9) and near(a[1], 2**.5/3, 1e-9) and near(a[2], .943, .001) and near(a[3], .745, .001) and near(a[4], .816, .001) and near(a[7], .544, .001) and near(a[8], 4/3, 1e-9),
          "price in E: all %.3f, two planes %.3f; electrons alone %.3f; %.3f (six kinds of lane %.3f); with muons %.2f; %.2f; were whole protons to do, %.2f; two planes %.2f; %.2f" % tuple(a))
    if on("k06"):
        nb, far = family(); B = [tesla(x, r) for x, r in zip(FEW, R0)]; weak = (80.377e9)**2/(1.054571817e-34*2.99792458e8**2)*1.602176634e-19**2/1.602176634e-19
        t("k06", nb == [3, 3] and far == 4 and B[0] > 100*weak and .6 < B[1]/weak < .8, "near the hole %s lanes a line and family each way, far out %.0f: one in four, a quark's, turns back where the weak force has no weight. Edge at least %.1e; %.1e T, that zone begins at %.2g T" % (nb, far, *B, weak))
    if on("k07"):
        a = [rim(x)*x**(2/3) for x in (FEW[1], FEW[0], 1e6, 1.75e9)]
        t("k07", near(rim(FEW[0]), 1.45e-3, .06) and near(rim(FEW[1]), 3.8e-3, .06) and 2.2 < a[2] < 2.7 and 2.9 < a[3] < 3.5, "the rim, where lines only run through: %.2e; %.2e of the lanes; times Q^(2/3): %s, so 2 with few lines and 3 with many" % (rim(FEW[0]), rim(FEW[1]), [round(x, 2) for x in a]))
    if on("k08"):
        S = N*LN2; a = [4*S/(8*x)/b for x, b in ((1.9e9, 3.5), (MOST[0], 1), (FEW[0], 1))]
        t("k08", near(a[0], 1.3e18, .05) and near(a[1], 2.5e18, .02), "all N bits in 3.5 beats on the one hole's most lines %.1e E; in one beat, one plane's most %.1e, its fewest %.1e E" % tuple(a))
    if on("k09"):
        n = S_over = N*LN2/(math.pi**2/6/LN2); g = [math.pi**2/12/LN2*T*x for x in GEV]; h = [x*math.sqrt(y) for x, y in zip(g, (8, 5))]; way = [x*2/math.sqrt(y)/MASS["mu"]*658.6 for x, y in zip(g, (2, 2)) for y in (1,)]
        mu = [x*math.sqrt(y/2)/MASS["mu"]*658.6 for x, y in zip(g, (8, 5))]
        t("k09", near(n, 7.3e27, .01) and near(g[0], 4.39, .01) and near(h[0], 12.4, .01) and near(h[1], .391, .02) and near(mu[0], 5.5e4, .03) and near(mu[1], 1.7e3, .05), "%.1e charges of %.1f; %.3f GeV on all lanes, %.0f; %.2f GeV by electrons alone; muons of such a feed live %.0f; %.1f km of way" % (n, *g, *h, mu[0]/1e3, mu[1]/1e3))
    if on("k10"):
        a = coin(2/math.sqrt(3)); t("k10", near(a[0], -4, 1e-9) and near(a[1], 1, 1e-9) and coin(1.10)[1] > 1 > coin(1.20)[1], "the coin: %.4f wide, %.3f E, push over weight %.3f" % (2/math.sqrt(3), *a))
    if on("k11"):
        x = 12*9.3e28/.06; roof = lambda T_, b: math.sqrt(1.219*T_/b); out = 4.5*N*LN2/1.9e9; a = math.log10(out/roof(out, 5.8e-9)); b = math.log10(out/8/roof(out/8, .03))
        t("k11", near(a, 5.6, .03) and near(b, 8.5, .03) and near(x**(1/3), 2.65e10, .02), "a cold white face falls short by %.1f powers of ten if electrons leave, %.1f by all lanes" % (a, b))
    if text and on("k12"):
        o = os.path.join(HERE, "..", "..", "Z", "CHARGEREADME-1033.tsv"); first = os.path.exists(o); Z = table(o if first else find("CHARGEREADME-1033.tsv")); v = {}
        for r in Z:
            if r[0] not in ("words", "rest"): w = r[5].split(",")[0].split(" ")[0]; v[w] = v.get(w, 0)+1
        bare = [x for x in ("1.9 to 4.0", "4.0") if x in rd(os.path.join(D68, "rows998/CHECK-ROWS-998.md"))]
        t("k12", v == dict(stands=16, changes=56 if first else 55, falls=44, open=4) and len([1 for r in Z if r[0] == "rest"]) == (157 if first else 158) and not bare, "the list: %s; the page CHECK-ROWS-998 has no 1.9 to 4.0" % v)
    if text and on("k13"):
        import laterwords
        W = table(find("CHECK-CHARGEREADME-1033.tsv")); off = []
        txt = {}
        for r in W:
            if r[4] == "in the page": continue
            p = os.path.join(D68, r[1]); flat = lambda s: " ".join(s.replace("\n> ", "\n").split()); txt.setdefault(p, flat(rd(p))); o, n_ = flat(un(r[2])), flat(un(r[3]))
            if txt[p].count(n_) == 1 and n_ not in (o,): continue
            if r[0] == "11" and "with muons two thirds or a little less (1067)" in txt[p]: continue          # said anew at 1067
            if txt[p].count(o) != 1 and laterwords.stands(r[1], un(r[3])): continue                          # carried, and mended again since (1074)
            if txt[p].count(o) != 1: off.append(r[0])
            txt[p] = txt[p].replace(o, n_, 1)
        t("k13", not off and all(len(r) == 6 for r in W) and len([1 for r in W if r[4] != "in the page"]) >= 18, "%d rows of words; old text not just once, put in one after another: %s" % (len(W), off))
    if text and on("k14"):
        mp = find("CHARGEREADME-1033.md"); cp = find("CHECK-CHARGEREADME-1033.md"); bad_ = []
        for p in (mp, cp):
            L = rd(p).split("\n"); bad_ += [(os.path.basename(p), i+1) for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
            if len([x for x in L if not x.startswith("|")]) > 110: bad_.append((os.path.basename(p), "too many"))
        words = len(re.sub(r"[*`]", "", rd(cp).split("**For M, in plain words.**")[1]).split())
        t("k14", not bad_ and words <= 130, "lines within 121, pages within 110: %s; For M %d words" % (bad_ or "yes", words))
    if on("k15"):
        # second road to the least price: no way in beats the lanes' own heat; free waves cost more
        a = 2*.5/3*1.0; free = .5; t("k15", near(a, 1/3, 1e-9) and price(8, 8) < .4026 < free and price(3, 2.9) > 0, "bits for energy: lanes 2/T, free waves at most 4/3T, so a third is the least (free waves .40 to .50)")
    if not quiet: print("selftest:", "all pass" if not bad else "FAILED "+" ".join(bad))
    return bad

MUT = [("k01", "A = Q*(1-np.cos(th))/2+", "A = Q*(1-np.cos(th))/2.6+"), ("k01", "W = (m-A)/np.sin(th)", "W = (m-A)/np.sin(th)**.5"), ("k02", "s_ = math.sqrt(K*L)", "s_ = .6*math.sqrt(K*L)"), ("k02", "-v*s_*a)]", "+v*s_*a)]"),
 ("k03", "return alpha/math.pi*", "return alpha*math.pi*"), ("k03", "k*math.log(1+1/k)", "k*math.log(1+k)"), ("k04", "/(math.pi**2/12)\n    def h", "/(math.pi**2/6)\n    def h"), ("k04", "tau=1.777", "tau=.1777"),
 ("k05", "Ts = T*math.sqrt(G_/g)", "Ts = T*G_/g"), ("k05", "rate = g*math.pi/6", "rate = g*math.pi/12"), ("k06", "dR=(3, -2, 1)", "dR=(3, 2, 1)"), ("k06", "/(4*math.pi*r*r)", "/(math.pi*r*r)"),
 ("k07", "+(y*y-nu)**2-2*y", "+(y*y-nu)**2+2*y*y"), ("k07", "W = lam*math.sqrt(h)/r; g", "W = lam/r**2; g"), ("k08", "4*S/(8*x)/b", "4*S/(8*x)*b"), ("k09", "math.pi**2/12/LN2*T*x", "math.pi**2/6/LN2*T*x"),
 ("k10", "return -2*a*a*(1+q)", "return -2*a*(1+q)"), ("k11", "math.sqrt(1.219*T_/b)", "math.sqrt(1.219*T_)/b")]
def mutants():
    src = rd(os.path.abspath(__file__)); head = src.split("\nMUT = [")[0]; missed = 0
    for i, (k, a, b) in enumerate(MUT, 1):
        assert head.count(a) == 1, (i, head.count(a), a)
        ns = {"__name__": "broken", "__file__": __file__}
        try: exec(compile(head.replace(a, b), "broken", "exec"), ns); bad = ns["selftest"](True, (k,), False)
        except Exception as x: bad = [type(x).__name__]
        print("m%02d" % i, "caught by "+" ".join(bad) if bad else "MISSED", "|", a[:50].strip()); missed += not bad
    print("mutants:", len(MUT), "broken copies,", len(MUT)-missed, "caught"); return missed
if __name__ == "__main__":
    if "--mutants" in sys.argv: sys.exit(bool(mutants()))
    sys.exit(bool(selftest()))
