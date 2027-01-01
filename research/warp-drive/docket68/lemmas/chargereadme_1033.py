#!/usr/bin/env python3.11
"""What the README-as-light results become for charge along the hole's magnetic lines (item 1033, last part). Own code; numpy, scipy, sympy.
--selftest (z01 to z23; z23 is the second reader's) | --mutants (broken copies, all to be caught) | --sums (the numbers alone, no files read) | no flag: as --selftest.
Pairs: l = 0.667 nm, an example; 10.607 um. Body: 2.5e28 bits. Units in the wave sums: the hole's radius r = c = hbar = 1; the hole's heat is 1/2pi.
Round shape f = 1 - 1/r^2 (empty, five directions). Lanes: one kind of charge on one line, both signs of it, one way."""
import csv, glob, math, os, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.linalg import eigh_tridiagonal

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
c, hbar, G, e_ = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
ALPHA = 1/137.035999
ELL, N = (0.667e-9, 10.607e-6), 2.5e28
TH = 1/(2*math.pi)                                            # the hole's own heat
KINDS = (8, 5)                                                # lanes a line that get off, out of ten; six light enough (READ, CHECK-EDGE-850, 0.3)
FEW, MOST, ONE = (52000, 10500), (3.5e9, 1.3e8), ((1e9, 1.9e9), (3.8e7, 7.6e7))   # lines: one plane, least and most (1020); the one hole, a side (850)
MASS = dict(e=.511e-3, mu=.10566, tau=1.777, u=2.2e-3, d=4.7e-3, s=.095, c=1.27, b=4.18)   # GeV
LANES = dict(e=1, mu=1, tau=1, u=2, d=1, s=1, c=2, b=1)       # three colours times the charge
CH = dict(e=1, mu=1, tau=1, u=2/3, d=1/3, s=1/3, c=2/3, b=1/3)

def radius(n, ell): return (4*n*math.log(2)*hbar*G*ell/c**3/(2*math.pi**2))**(1/3)
def energy(n, ell): return 3*math.pi*c**4*radius(n, ell)**2/(8*G*ell)
def unit(n, ell): return hbar*c/radius(n, ell)/e_/1e9          # GeV
def beat(n, ell): return radius(n, ell)/c
def weight(n): return 1.5*TH*n*math.log(2)                     # E in units of one over the radius: E = (3/2) T S
S_ = N*math.log(2)

# ---- the hole's outside, wave by wave
def f(r): return 1-1/r**2
def back(E, step=0., mu=0., wall=None, rmax=None):
    """share thrown back. Spin half: step on the ball, rest weight mu. wall: a plain wave with wall*f/r^2 instead."""
    size = math.sqrt(wall) if wall is not None else step
    r1 = rmax or max(30., 40*(size+1)/E); y0, y1 = -16., math.log(r1-1)
    if wall is None:
        def w(r): return complex(step*math.sqrt(f(r))/r, mu*math.sqrt(f(r)))
        def rhs(y, u):
            r = 1+math.exp(y); g = math.exp(y)/f(r); return [g*(-1j*E*u[0]+w(r)*u[1]), g*(1j*E*u[1]+w(r).conjugate()*u[0])]
        u, v = solve_ivp(rhs, (y0, y1), [1+0j, 0j], method="DOP853", rtol=1e-9, atol=1e-13).y[:, -1]
        W = w(r1); k2 = E*E-abs(W)**2
        if k2 <= 0: return 1.
        k = math.sqrt(k2); x, z = (1j*(E-k)/W, 1j*(k-E)/W.conjugate()) if W != 0 else (0, 0)
        A, B = np.linalg.solve(np.array([[1, z], [x, 1]], complex), np.array([u, v])); return float(abs(B)**2/abs(A)**2)
    def V(r): return f(r)*wall/r**2
    def rhs(y, u): r = 1+math.exp(y); g = math.exp(y)/f(r); return [g*u[1], g*(V(r)-E*E)*u[0]]
    u, du = solve_ivp(rhs, (y0, y1), [1+0j, -1j*E], method="DOP853", rtol=1e-9, atol=1e-13).y[:, -1]
    k = math.sqrt(E*E-V(r1)); return float(abs(u-1j*du/k)**2/abs(u+1j*du/k)**2)
xg, wg = np.polynomial.legendre.leggauss(16)
def mean(fn, T, top=12.):                                     # mean over the energy that a full lane carries at heat T
    E = (xg+1)/2*top*T; w = wg*E/(np.exp(E/T)+1); return float(sum(w*np.array([fn(x) for x in E]))/sum(w))

# ---- steps of spin half on a ball with lines through it
def ball(m, Q, net, n=900):                                   # least step for turning number m; net: all Q lines one way; else Q through each half, b cos(theta)
    if net: lo, hi = 0., math.pi; th = lo+(np.arange(2*n)+1)*(hi-lo)/(2*n+1); A = Q*(1-np.cos(th))/2
    else:
        Y = min(math.pi/2*.999, 9*Q**(-1/3)+1.6*math.sqrt(max(Q-m, 0)/Q)); th = math.pi/2+np.linspace(-Y, Y, 2*n); A = Q*np.sin(th)**2
    W = (m-A)/np.sin(th); h = th[1]-th[0]; off = np.where(np.arange(2*n-1) % 2 == 0, 1, -1)/(2*h)+(W[:-1]+W[1:])/4
    return np.abs(eigh_tridiagonal(np.zeros(2*n), off, eigvals_only=True, select="i", select_range=(n, n+(2 if net else 0))))
STEPS = np.array([.01, .03, .06, .1, .15, .2, .3, .45, .6, .9, 1.3, 2.])
def rim(Q, T=TH):                                             # lanes of one half that are lost to the hill, when lines only run through
    s = np.array([mean(lambda E: back(E, x), T) for x in STEPS])
    def F(x): return np.where(x < 1e-6, 0, np.exp(np.interp(np.log(np.maximum(x, 1e-6)), np.log(np.r_[1e-6, STEPS]), np.log(np.r_[s[0]*1e-8, s]))))
    k = int(8*Q**(1/3)); L = np.array([ball(Q-j-.5, Q, False, 500)[0] for j in range(k)]); return float(F(L).sum())

# ---- what rest weight throws back far out, if it comes back gently: all quanta under it (a full lane at heat T)
xl, wl = np.polynomial.legendre.leggauss(60)
def under(x): E = (xl+1)/2*x; return float(sum(wl*x/2*E/(np.exp(E)+1)))/(math.pi**2/12)
def sudden(x):                                                # the most it can be: the weight comes back at one spot
    y = np.exp((xl+1)/2*math.log(40/x))*x; w = wl*math.log(40/x)/2*y; p = np.sqrt(y*y-x*x)
    return under(x)+float(sum(w*y/(np.exp(y)+1)*(y-p)/(y+p)))/(math.pi**2/12)
def kinds_back(T, names, strong=0.):                          # T in GeV; strong: least weight of a quark far out
    w = sum(LANES[k] for k in names); return sum(LANES[k]*under(max(MASS[k], strong if CH[k] < 1 else 0)/T) for k in names)/w
TEN, SIX = ("e", "mu", "tau", "u", "c", "d", "s", "b"), ("e", "mu", "u", "d", "s")
def quark_weight(eB, a, q):                                   # READ hep-ph/0205348, eq. 1, 2, with its two numbers of order one set to one; three families
    cq = 9/(6*math.pi)/q; return math.sqrt(2*q*eB*(cq*a)**(2/3)*math.exp(-12*math.pi/(8*a*math.log(1/(cq*a)))))

# ---- price, time, bits of glow: lanes in g a line, lanes out G a line (both planes counted)
def price(g, G_): return math.sqrt(G_/g)/3                    # of E, for a hole kept at one size
def glow(g, G_): return math.sqrt(G_/g)                       # bits out for each bit in
def beats(g, G_, lines, n=N): return 6*n*math.log(2)/(math.pi*g*lines*TH*math.sqrt(G_/g))
def through(nT): return 3/math.pi*S_**2/nT/weight(N)          # of E: the least energy for N bits on lanes times beats, no glow about

# ---- the coin: a thin round holder between two empty sides, weights m1, m2 in E, throat a in the README's own size
def coin(a, m1, m2):
    q1, q2 = math.sqrt(1-m1/a**2), math.sqrt(1-m2/a**2); return -2*a*a*(q1+q2), 2/3+(m1/q1+m2/q2)/(3*a*a*(q1+q2))

def net_wall(lines, al=ALPHA): return al*lines/math.pi*sum(LANES[k]*CH[k]**2 for k in TEN)
def near(a, b, tol): return abs(a/b-1) <= tol
def rd(p): return open(p, encoding="utf-8").read()
def un(s): return s.replace("\u21e5", "\t").replace("\u23ce", "\n")

def selftest(quiet=False, text=True, only=None):
    bad = []
    def t(k, ok, msg):
        if not ok: bad.append(k)
        if not quiet: print(k, "ok  " if ok else "FAIL", msg)
    def on(k): return only is None or k in only
    U, B = [unit(N, l) for l in ELL], [beat(N, l) for l in ELL]
    if on("z01"):
        t("z01", near(radius(N, ELL[0]), 8.5e-18, .01) and near(radius(N, ELL[1]), 2.14e-16, .01) and near(energy(N, ELL[0]), 1.54e19, .01) and near(energy(N, ELL[1]), 6.1e17, .01)
          and near(energy(N, ELL[0])/(hbar*c/radius(N, ELL[0])), weight(N), .01), "radius, weight as on record; E = 3/2 T S = %.3g over the radius; heat %.2f; %.3f GeV" % (weight(N), TH*U[0], TH*U[1]))
    if on("z02"):
        a = [ball(m, 12, True) for m in (.5, 4.5, 8.5)]; b = [math.sqrt(k*k+12*k) for k in (0, 1)]
        t("z02", all(x[0] < 1e-6 and near(x[1], b[1], .01) for x in a), "net lines: one step of nought for each line, the next at sqrt(1+Q): %s, by law %s" % ([round(float(x[1]), 3) for x in a], round(b[1], 3)))
    if on("z03"):
        a = [1-back(q/23.24, wall=2.) for q in (10, 15, 23)]; b = [back(q/23.24, 1.) for q in (10, 15, 23)]; d = back(.48, 0., .01)
        t("z03", all(near(x, y, .03) for x, y in zip(a, (.12, .58, .97))) and all(near(x, y, .03) for x, y in zip(b, (.60, .19, .016))) and near(d, .2e-4, .02) and back(.1) == back(.48) == 0,
          "my waves give the record's: light over %s; spin half without lines back %s; rest weight .01 back %.3g; lowest step 0 at any colour" % (np.round(a, 3), np.round(b, 3), d))
    if on("z04"):
        a = [math.sqrt(1+x/3)/2/TH for x in FEW]
        t("z04", min(a) > 150, "the next step's hill, for the least charge (a third) and the fewest lines: %.0f; %.0f of the hole's heats" % tuple(a))
    if on("z05"):
        import sympy as sp
        x, tt = sp.symbols("x t"); g, L = sp.symbols("g L", positive=True); A0, A1, p = [sp.Function(n_)(tt, x) for n_ in ("A0", "A1", "p")]; s = sp.Function("s")(x)   # s = R^2/f, any shape
        F = A1.diff(tt)-A0.diff(x); Lg = s*F**2/2+L*(A0**2-A1**2)/2+(p.diff(tt)**2-p.diff(x)**2)/2+g*p*F
        def eom(q): return sp.expand(Lg.diff(q)-Lg.diff(q.diff(tt)).diff(tt)-Lg.diff(q.diff(x)).diff(x))
        P = s*F+g*p; s0 = sp.expand(eom(A0)-(L*A0+P.diff(x))); s1 = sp.expand(eom(A1)-(-L*A1-P.diff(tt)))
        def box(q): return q.diff(tt, 2)-q.diff(x, 2)
        bP = -L*F; bp = g*F                                       # by A0 = -P_x/L, A1 = -P_t/L: box P = -L F; by eom(p): box p = g F
        ok = s0 == 0 and s1 == 0 and sp.expand(eom(p)+box(p)-g*F) == 0 and sp.expand((-P.diff(tt)/L).diff(tt)-(-P.diff(x)/L).diff(x)+box(P)/L) == 0
        free = sp.expand(g*bP+L*bp); wall_ = sp.expand((bP-g*bp)+(L+g**2)*F)
        t("z05", ok and free == 0 and wall_ == 0, "light and charge on lines, any shape R, f: one joint wave is free (g P + L p), the other has wall L + g^2; for net charge (L = 0) only the walled one answers")
    if on("z06"):
        g2 = [net_wall(x) for x in FEW]; top = [math.sqrt(x)/2/TH for x in g2]; lanes = [k*x for k, x in zip(KINDS, FEW)]; sh = [12/x for x in lanes]
        t("z06", top[0] > 60 and top[1] > 25 and back(.48, wall=g2[1]/20) > .999 and near(sh[0], 2.9e-5, .02) and near(sh[1], 2.3e-4, .02),
          "the sum of charge over the whole ball: hill of %.0f; %.0f heats, all of it back. Twelve such sums (light 1, colour 8, weak 3) of %.3g; %.3g lanes: %.1e; %.1e" % (*top, *lanes, *sh))
    if on("z07"):
        a = {Q: rim(Q)/Q for Q in (300, FEW[1], FEW[0])}; law = [a[Q]*Q**(2/3) for Q in a]
        t("z07", near(a[FEW[0]], 1.44e-3, .05) and near(a[FEW[1]], 3.8e-3, .05) and 1.2 < min(law) and max(law) < 2.2 and ball(20.5, 30, False)[0] < .01 < 1 < ball(29.5, 30, False)[0],
          "lines that only run through: lanes by the rim meet a hill: %s of them, near 2/Q^(2/3)" % {k: round(v, 5) for k, v in a.items()})
    if on("z08"):
        T = [TH*u for u in U]; one = {k: [under(MASS[k]/x) for x in T] for k in TEN}
        al = [kinds_back(T[0], TEN), kinds_back(T[1], SIX)]; al2 = [kinds_back(math.sqrt(2)*T[0], TEN), kinds_back(math.sqrt(2)*T[1], SIX)]; st = [kinds_back(T[0], TEN, .3), kinds_back(T[1], SIX, .3), kinds_back(math.sqrt(2)*T[1], SIX, .3)]
        el = [sudden(MASS["e"]/x) for x in T]; chk = back(.1, 0., 1e-3, rmax=400)/(1e-3/.2)**2
        t("z08", near(one["e"][0], 5.8e-9, .05) and near(one["e"][1], 3.7e-6, .05) and near(al[0], .038, .05) and near(al[1], .037, .06) and .01 < al2[0] < .025 and .3 < st[1] < .5 and near(el[0], 3.2e-8, .05) and near(el[1], 1.5e-5, .05) and .8 < chk < 1,
          "turned back far out by rest weight, electrons %.1e; %.1e, muons %.1e; %.2f, tau %.3f, bottom %.2f; all lanes alike %.3f; %.3f (warmer by sqrt2 %.3f; %.3f), quarks at 0.3 GeV %.3f; %.2f (warmer %.2f); electrons with no weightless zone at all, at the most %.1e; %.1e"
          % (*one["e"], *one["mu"], one["tau"][0], one["b"][0], *al, *al2, *st, *el))
    if on("z09"):
        w = [quark_weight(FEW[0]/2, .08, 2/3), quark_weight(FEW[1]/2, .126, 2/3)]; r_ = [math.sqrt(2/3*x/2)*u/.3 for x, u in zip(FEW, U)]; o = [math.sqrt(2/3*x[1]/2)*u/.3*radius(N, l) for x, u, l in zip(ONE, U, ELL)]
        t("z09", w[0] < .01*TH*3 and w[1] < .2*TH and w[1] > w[0] and r_[0] > 1000 and r_[1] > 100, "the strong force's own gift of weight at the edge: %.0e; %.0e of the hole's heat; its 0.3 GeV is back some %.0f; %.0f radii out, on the one hole's lines %.0e; %.0e m" % (w[0]/TH, w[1]/TH, *r_, *o))
    if on("z10"):
        a = [price(k, k) for k in KINDS]; b = [price(k, 2*k) for k in KINDS]; el = [price(1, k) for k in KINDS]; el2 = [price(1, 2*k) for k in KINDS]; mu = [price(2, k) for k in KINDS]
        # second road: feed a hole by hand, lane by lane
        Ts = TH*math.sqrt(8); pin, pout = math.pi/12*Ts**2, 8*math.pi/12*TH**2; tb = S_/(math.pi/6*Ts)
        t("z10", near(a[0], 1/3, 1e-9) and near(b[1], math.sqrt(2)/3, 1e-9) and near(el[0], .943, .002) and near(el[1], .745, .002) and near(el2[0], 1.333, .002) and near(el2[1], 1.054, .002)
          and near(pin, pout, 1e-9) and near(pin*tb/weight(N), el[0], 1e-9), "price in E: every lane %.3f (two planes %.3f); by electrons alone %.2f; %.2f (two planes %.2f; %.2f), with muons %.2f; %.2f" % (a[0], b[0], *el, *el2, *mu))
    if on("z11"):
        a = [beats(k, k, x)*b for k, x, b in zip(KINDS, FEW, B)]; m = [beats(k, k, x)*b for k, x, b in zip(KINDS, MOST, B)]; o = [beats(k, 2*k, x[1])*b for k, x, b in zip(KINDS, ONE, B)]; el = [beats(1, k, x)*b for k, x, b in zip(KINDS, FEW, B)]
        y = 4.4e25/N; op = [beats(k, k, x*y**(1/3), N*y)*b*y**(1/3) for k, x, b in zip(KINDS, FEW, B)]; row = [beats(5, 5, x)*B[1] for x in (16400, 15200)]; fr = .252*N*B[0]
        t("z11", near(a[0], .0142, .02) and near(a[1], 2.82, .02) and near(m[0], 2.1e-7, .03) and near(o[0], 2.74e-7, .05) and near(o[1], 2.77e-4, .05) and near(beats(8, 8, 1)*8/N, 8.318, .001) and near(op[0], 2.5e-5, .03) and near(op[1], 5.0e-3, .03) and near(row[0], 1.8, .02) and near(fr, 178, .02),
          "the write, fewest lines %.1f ms; %.1f s (electrons alone %.0f ms; %.1f s), most %.2g; %.2g s; the one hole's most %.2g; %.2g s; a README of 4.4e25 bits %.2g; %.2g s; the rows' 15,200 to 16,400 lines %.1f to %.1f s; no lines, by free waves, %.0f s" % (a[0]*1e3, a[1], el[0]*1e3, el[1], *m, *o, *op, *row, fr))
    if on("z12"):
        a = 2/math.sqrt(3); E0, p0 = coin(a, 0, 1); run = [coin(a, x, 1-x)[1] for x in np.linspace(0, 1, 41)]; w = [coin(y, 0, 1)[1] for y in (1.05, 1.25, math.sqrt(2))]
        t("z12", near(E0, -4, 1e-9) and near(p0, 1, 1e-9) and max(run) <= 1+1e-9 and coin(a-.01, 0, 1)[1] > 1 > coin(a+.01, 0, 1)[1] and near(w[0], 1.4, .03) and near(w[2], .8, .01) and near(coin(math.sqrt(2), 0, 1)[0], -6.83, .01)
          and near(1-1/a**2, .25, 1e-9), "the coin without a hill: 2/sqrt3 = %.4f wide, -4 E, colours from 1/2 to 2, push at most its weight all the way (%.3f to %.3f); the record's 1.4, 0.8 at 1.05, 1.41" % (a, min(run), max(run)))
    if on("z13"):
        nT = 3/math.pi*S_**2/weight(N); ln = [[k*x for x in y] for k, y in zip(KINDS, ((FEW[0], ONE[0][1]), (FEW[1], ONE[1][1])))]
        co = [[nT/x*b for x in y] for y, b in zip(ln, B)]; q = through(ln[0][1]*3.5); q64 = through(ln[0][1]*64)
        t("z13", near(nT, 6.9e28, .01) and near(co[0][0], 4.7e-3, .03) and near(co[0][1], 1.29e-7, .03) and near(co[1][0], .94, .03) and q > 1e18 and q64 > 1e16,
          "lanes times beats for just E %.2g: through an open coin %.1f ms to %.2g us; %.2f s to %.2g ms; all in 3.5 beats %.0e E, in 64 beats %.0e E" % (nT, co[0][0]*1e3, co[0][1]*1e6, co[1][0], co[1][1]*1e3, q, q64))
    if on("z14"):
        Ts = [6.9e28/(k*x) for k, y in zip(KINDS, ((ONE[0][1], FEW[0]), (ONE[1][1], FEW[1]))) for x in y]; fl = [6*(math.pi/2/x)**(1/3) for x in Ts]; old = [6*(math.pi/2/x)**(1/3) for x in (3.7e25, 9.3e28)]
        t("z14", near(old[0], 2.1e-8, .03) and near(old[1], 1.55e-9, .05) and near(fl[0], 4.2e-6, .03) and 5e-8 < min(fl) and max(fl) < 5e-6, "the floor of energy below nought for two still streams: %.1e; %.1e E in the old writes, %s E as charge" % (*old, ["%.1e" % x for x in fl]))
    if on("z15"):
        def roof(T, b): return math.sqrt(1.219*T/b)            # READ: WHITE-KINDS-756, W6
        old = [math.log10(x/roof(x, b)) for x, b in ((3.7e25, .012), (2.2e28, .05), (9.3e28, .09))]
        out = [4.5*S_/(1*x[1]) for x in ONE]; new = [math.log10(x/roof(x, b)) for x, b in zip(out, (5.8e-9, 3.7e-6))]; al = [math.log10(4.5*S_/(k*x[1])/roof(4.5*S_/(k*x[1]), .03)) for k, x in zip(KINDS, ONE)]
        face = [(12*x/b)**(1/3) for x, b in zip(out, (5.8e-9, 3.7e-6))]+[(12*4.5*S_/(k*x[1])/.03)**(1/3) for k, x in zip(KINDS, ONE)]
        t("z15", near((12*9.3e28/.06)**(1/3), 2.65e10, .01) and 1e9 < min(face[:2]) < max(face[:2]) < 1e10 and 11.5 < min(old) and max(old) < 14.2 and 5 < new[0] < 7 and 7 < new[1] < 9 and 8 < al[0] < 10.5, "a cold white face falls short by %s powers of ten for light, %.1f; %.1f if the README leaves as electrons, %.1f; %.1f by all lanes alike; the one face ends after %.1e; %.1e beats, %.1e; %.1e" % ([round(x, 1) for x in old], *new, *al, *face))
    if on("z16"):
        a = [glow(1, k) for k in KINDS]; b = [glow(1, 2*k) for k in KINDS]
        t("z16", glow(8, 8) == 1 and near(glow(5, 10), math.sqrt(2), 1e-9) and near(1+a[0], 3.83, .002) and near(1+a[1], 3.24, .002), "bits of glow for each bit in: 1, two planes 1.41; by electrons alone %.2f; %.2f, two planes %.2f; %.2f (CANSHARE-1030's 3.8; 3.2 N of room)" % (*a, *b))
    if on("z17"):
        bits = (math.pi**2/6)/math.log(2)/math.log(2); n = N/bits; q = n/2*e_; me = n*9.1093837e-31; col = [math.pi**2/12/math.log(2)*TH*u for u in U]
        long_ = [[beats(k, k, x)*b*c for x in y] for k, y, b in zip(KINDS, ((MOST[0], FEW[0]), (MOST[1], FEW[1])), B)]
        slip = [2*math.pi*radius(N, l)/(1.187*TH)*2*(x/MASS["e"])**2 for l, x in zip(ELL, col)]
        t("z17", near(n, 7.3e27, .01) and near(q, 5.85e8, .01) and near(me, 6.65e-3, .01) and near(col[0], 4.39, .01) and 1e-9 < slip[1] < slip[0] < 1e-7,
          "%.2g charges of %.1f; %.3f GeV, %.2g C of each sign if electrons, %.1f g at rest, %.0e; %.0e of E; file %.0f m to %.0f km; %.0f to %.0f thousand km; order smears from %.0f; %.1f nm on"
          % (n, *col, q, me*1e3, *[me*c*c/energy(N, l) for l in ELL], long_[0][0], long_[0][1]/1e3, long_[1][0]/1e3, long_[1][1]/1e6, slip[0]*1e9, slip[1]*1e9))
    if on("z18"):
        I = 2/3*weight(N); n = 7.3e27; jump = [math.sqrt(n)*x/2 for x in (*FEW, ONE[0][1])]; die = [I*12*ALPHA/x**2 for x in FEW]; w = [beats(k, k, x) for k, x in zip(KINDS, FEW)]
        t("z18", near(jump[0], 2.2e18, .02) and all(x < y/1e4 for x, y in zip(die, w)) and math.sqrt(3*I*TH) < 1e14 < 2.3e18, "each charge turns the hole by half the lines: by chance %.1e; %.1e, %.0e of hbar with the one hole's lines (round up to 2.3e18), but the lines let the spin out in %.0e; %.0e beats of %.0e; %.0e: %.0e stays"
          % (*jump, *die, *w, math.sqrt(3*I*TH)))
    if on("z19"):
        end = dict(e=(0, 0, 1, 0), mu=(0, 2/3, 1/3, 0), tau=(.15, .6, .2, .05), q=(.27, .46, .19, .08))    # light, neutrinos, electrons of both signs, nucleons of both; rough
        w = dict(e=1, mu=1, tau=1, q=7); a = [sum(w[k]*end[k][i] for k in w)/10 for i in range(4)]
        t("z19", near(sum(a), 1, 1e-9) and .15 < a[0] < .25 and a[1] > .4, "far out at n, from ten full lanes: light %.2f, neutrinos %.2f, electrons and positrons %.2f, nucleons and opposites %.2f (rough)" % tuple(a))
    if on("z20"):
        d = [N/beats(k, k, x) for k, x in zip(KINDS, FEW)]
        t("z20", near(d[0], 5.0e4, .01) and near(d[1], 6.3e3, .01), "it streams: %.2g; %.2g bits a beat with the fewest lines, %.2g; %.2g with the most" % (*d, *[N/beats(k, k, x) for k, x in zip(KINDS, MOST)]))
    if on("z21"):
        a = math.sqrt(math.pi/3*KINDS[0]*MOST[0]*58*weight(N))/S_
        t("z21", 3e-9 < a < 1e-8, "what lanes can bring out while the white face lasts, most lines, all of E behind it: %.0e of a body's README: the statement's 1e-8 stands" % a)
    if on("z23"):
        def nats(x): E = (xl+1)/2*x; p_ = 1/(np.exp(E)+1); return float(sum(wl*x/2*-(p_*np.log(p_)+(1-p_)*np.log(1-p_))))/(math.pi**2/6)   # bits of a full lane that lie under the rest weight
        bits = [sum(LANES[k]*nats(min(MASS[k]/TH/u, 40)) for k in ks)/sum(LANES[k] for k in ks) for ks, u in zip((TEN, SIX), U)]
        per = [ALPHA/math.pi*sum(LANES[k]*CH[k]**2 for k in ks) for ks in (TEN, SIX)]; bare = [x*math.log(1+1/x)/n for x, n in zip(per, (10, 6))]; alone = [ALPHA/math.pi*math.log(1+1/x) for x in per]
        edge = FEW[1]*4.135667696e-15/(4*math.pi*radius(N, ELL[1])**2)
        t("z23", near(bits[0], .0955, .02) and near(bits[1], .0976, .03) and near(1/per[0], 84, .02) and near(1/per[1], 138, .02) and near(bare[0], 5.3e-3, .03) and near(bare[1], 6.0e-3, .03) and near(alone[0], .0103, .03) and edge < 1.09e20 and near(price(1, 6), .816, .002),
          "under rest weight %.3f; %.3f of the bits; sent without its own pull %.4f; %.4f of all lanes come back, %.3f; %.3f of electrons alone, patches of %.0f; %.0f lines; fewest lines at the largest l %.1e T, under the weak force's 1.1e20: six kinds, price %.2f" % (*bits, *bare, *alone, *[1/x for x in per], edge, price(1, 6)))
    if text and on("z22"):
        Z = os.path.dirname(HERE); rows = [r for r in csv.reader(open(os.path.join(Z, "CHARGEREADME-1033.tsv"), encoding="utf-8"), delimiter="\t", quoting=csv.QUOTE_NONE)]
        pages = [r[1] for r in rows[1:] if r[0] != "words"]; miss = sorted({p_ for p_ in pages if not os.path.exists(os.path.join(D68, p_))}); verd = {r[5].split(",")[0].split(" ")[0] for r in rows[1:] if r[0] != "words"}
        words = [r for r in rows[1:] if r[0] == "words"]; flat = lambda s: " ".join(s.replace("\n> ", "\n").split()); off = [r[1]+"/"+r[2][:30] for r in words if flat(rd(os.path.join(D68, r[1]))).count(flat(un(r[3] if r[6].startswith("carried") else r[2]))) != 1 or not r[3]]
        md = rd(os.path.join(Z, "CHARGEREADME-1033.md")).split("\n"); long_ = [i+1 for i, x in enumerate(md) if len(x) > 121 and not x.startswith("|")]
        t("z22", not miss and not off and verd <= {"stands", "changes", "falls", "open"} and all(len(r) == 8 for r in rows) and len([x for x in md if not x.startswith("|")]) <= 110 and not long_,
          "%d page rows, %d word changes; not found %s; old text not once %s; verdicts %s; page %d lines, too long %s" % (len(pages), len(words), miss, off, sorted(verd), len(md), long_))
    if not quiet: print("selftest:", "all pass" if not bad else "FAILED "+" ".join(bad))
    return bad

MUT = [("z01", "return 3*math.pi*c**4", "return 2*math.pi*c**4"), ("z02", "A = Q*(1-np.cos(th))/2", "A = Q*(1-np.cos(th))/3"), ("z03", "return f(r)*wall/r**2", "return f(r)*wall/r**3"),
 ("z03", "complex(step*math.sqrt(f(r))/r, mu*math.sqrt(f(r)))", "complex(step*math.sqrt(f(r))/r, mu)"), ("z04", "FEW, MOST, ONE = (52000, 10500)", "FEW, MOST, ONE = (520, 105)"),
 ("z05", "bP = -L*F; bp = g*F", "bP = -L*F; bp = -g*F"), ("z05", "+g*p*F\n", "+g*p*F**2\n"), ("z06", "return al*lines/math.pi*", "return al*math.sqrt(lines)/math.pi*"), ("z07", "A = Q*np.sin(th)**2", "A = Q*np.sin(th)"),
 ("z08", "return float(sum(wl*x/2*E/(np.exp(E)+1)))", "return float(sum(wl*x/2/(np.exp(E)+1)))"), ("z08", "strong if CH[k] < 1 else 0)/T)", "0)/T)") , ("z09", "math.exp(-12*math.pi/(8*a*", "math.exp(-2*math.pi/(8*a*"),
 ("z10", "return math.sqrt(G_/g)/3 ", "return G_/g/3 "), ("z11", "return 6*n*math.log(2)/(math.pi*g*lines", "return 3*n*math.log(2)/(math.pi*g*lines"), ("z12", "return -2*a*a*(q1+q2), 2/3+", "return -2*a*a*(q1+q2), 1/3+"),
 ("z13", "return 3/math.pi*S_**2/nT/weight(N)", "return 3/math.pi*S_/nT/weight(N)"), ("z14", "fl = [6*(math.pi/2/x)**(1/3)", "fl = [6*(math.pi/2/x)**(1/2)"), ("z15", "return math.sqrt(1.219*T/b)", "return 1.219*T"),
 ("z16", "def glow(g, G_): return math.sqrt(G_/g)", "def glow(g, G_): return G_/g"), ("z17", "bits = (math.pi**2/6)/", "bits = (math.pi**2/12)/"), ("z18", "jump = [math.sqrt(n)*x/2", "jump = [n*x/2"), ("z19", "q=(.27, .46, .19, .08)", "q=(.57, .46, .19, .08)"),
 ("z20", "TH = 1/(2*math.pi)", "TH = 1/math.pi"), ("z21", "math.sqrt(math.pi/3*KINDS[0]", "math.sqrt(math.pi/3*1e6*KINDS[0]"),
 ("z23", "+(1-p_)*np.log(1-p_)", "-(1-p_)*np.log(1-p_)"), ("z23", "x*math.log(1+1/x)/n", "math.log(1+1/x)/n")]
def mutants():
    src = rd(os.path.abspath(__file__)); head = src.split("\nMUT = [")[0]; missed = 0
    for i, (k, a, b) in enumerate(MUT, 1):
        assert head.count(a) == 1, (i, head.count(a), a)
        ns = {"__name__": "broken", "__file__": __file__}
        try: exec(compile(head.replace(a, b), "broken", "exec"), ns); bad = ns["selftest"](True, False, (k,))
        except Exception as x: bad = [type(x).__name__]
        print("m%02d" % i, "caught by "+" ".join(bad) if bad else "MISSED", "|", a[:60].strip()); missed += not bad
    print("mutants:", len(MUT), "broken copies,", len(MUT)-missed, "caught"); return missed
if __name__ == "__main__":
    if "--mutants" in sys.argv: sys.exit(bool(mutants()))
    sys.exit(bool(selftest(False, "--sums" not in sys.argv)))
