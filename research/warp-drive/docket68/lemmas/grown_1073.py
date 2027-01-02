#!/usr/bin/env python3.11
"""grown_1073.py: a hole that grows on the README itself (item 1073). Own code; numpy, scipy; amounts only.
Second reader: CHECK-GROWN-1073.md; its corrections are worked in (a21, a23 to a25 new or changed).
--selftest (a01 to a25) | --mutants (each check's own broken copy has to fail) | --words [DIR] (each old text stands once) | --lean | --table (the curve) | no flag: --selftest.
Units: bits in N (the README's), weight in E (the lightest hole with room for N), room x in N, radius in r. w: how many times as warm as the hole the stream is.
q: the share of the hole's own lanes that is fed. s: room at the beginning. p: pairs laid beforehand, borne by the README, in N. Pairs of numbers: l = 0.667 nm; 10.607 um.
exact: a01 a02 a03 a04 a06 a09 a14 a19   computed: a05 a07 a08 a10 a12 a13 a15 a16 a17 a23 a24 a25   estimate: a11 a18   words, form, Lean: a20 a21 a22"""
import math, os, re, subprocess, sys, tempfile
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np
from scipy.optimize import brentq, fsolve, minimize_scalar
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); LEAN = "/root/sci/bin/lean/lean"
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
PI, LN2 = math.pi, math.log(2); c, hb, G, ev = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
HC = hb*c/ev/1e9; LP2 = hb*G/c**3; ELL = (0.667e-9, 10.607e-6); N = 1.4e28; DOOR = (8, 5); GS = hb/(ev*1e9)
R = [(4*N*LN2*LP2*l/(2*PI**2))**(1/3) for l in ELL]; E = [3*PI*c**4*r*r/(8*G*l) for r, l in zip(R, ELL)]; T = [HC/(2*PI*r) for r in R]; BEAT = [r/c for r in R]
# READ off the record, for a hole with room N: fewest lines that hold it (warmth alone; with our plane's thickness), lines that charge asks for to ride without weight, most that our plane bears, lines at b = 1,
# the lightest end at b = 1 in TeV (CHECK-EMLINES-1020, CHAINRUN-1043, CHECK-CHAIN-1024, CHECK-INTURN-1067, PREMISES-998)
FEW, RIDE, MOST, ONE, POLE = ((43400., 62200.), (8660., 12400.)), (0., 25000.), (2.3e9, 9.1e7), (1.34e9, 5.3e7), (32000., 260.)
near = lambda a, b, t=.01: abs(a-b) <= t*max(abs(a), abs(b), 1e-300)
read = lambda p: open(p, encoding="utf8").read()
OUT = {}

def warm(s, q=1., p=0.): a = 1-s-p; return a+math.sqrt(a*a+3/q)
def end(s, q=1., p=0.): return 1-p+1/(q*warm(s, q, p))
def file_(s, x, q, w):
    if near(q*w*w, 1, 1e-9): return x**(-1/3)/(3*q*w)
    return q*w*w/(q*w*w-1)*(x**(2/3)-s**(2/3))
def bill(s, q=1., p=0.): w = warm(s, q, p); return 1.01*s**(2/3)+file_(s, end(s, q, p), q, w)
def steps(s, q, w, n=20000):
    """no closed form: bits run in one after another, each brings w/2 heats of the hole as it is then and 1/(q w) bits glow out with half a heat each; the hole's weight is x^(2/3)"""
    x, U, g = max(s, 1e-9), 0., 0.; d = 1/n; up = (w/2-1/(2*q*w))*d
    for _ in range(n): U += w/2*2/3*(x+up/2)**(-1/3)*d; g += d/(q*w); x += up
    return x, g, U

def a01(m=0):
    """the law: w = (1 - s - p) + root((1 - s - p)^2 + 3/q), room at the end 1 - p + 1/(q w). Held against a run bit by bit, with the hole's own heat at each moment"""
    o = []
    for s, q, p in ((0, 1, 0), (.1, 1, 0), (1, 1, 0), (2, 1, 0), (0, .125, 0), (.3, .2, .5), (0, 1, 1)):
        w = warm(s, q, p)*(1+.05*m); x, g, U = steps(s, q, w); o.append(near(x, 1-p+g, 2e-4) and near(x, end(s, q, p), 2e-4) and near(1.01*s**(2/3)+U, bill(s, q, p), 4e-3))
    return all(o), "seven cases, room and bill"
def a02(m=0):
    """the record's own cases come out: from own size 1.58 N, 1.54 E, 1.73 heats; kept at 2 N 1.87 E; electrons alone from own size 2.63; 2.29 N, 2.37; 2.12 E; with one pair a bit 2.0; 1.67 N, 2.18; 1.92 E"""
    o = (end(1), bill(1), warm(1), end(2), bill(2), end(1, 1/8), end(1, 1/5), bill(1, 1/8), bill(1, 1/5), end(1, 1/8, 1), end(1, 1/5, 1), bill(1, 1/8, 1), bill(1, 1/5, 1))
    return all(near(a, b+m*.1, .004) for a, b in zip(o, (1.577, 1.5426, 1.732, 2., 1.868, 2.633, 2.291, 2.370, 2.117, 2., 1.667, 2.185, 1.923))), " ".join("%.3f" % x for x in o)
def a03(m=0):
    """from next to nothing, no pairs: every kind 3 heats, 4/3 N, 1.363 E, a third of N glows out; electrons and positrons alone 6; 5 heats, 7/3; 2 N, 2.26; 1.98 E"""
    o = [(warm(0, q), end(0, q), bill(0, q)) for q in (1, 1/8, 1/5)]; w = ((3, 4/3, 1.3628), (6, 7/3, 2.2618), (5, 2+m, 1.9843))
    return all(near(a, b, 1e-4) for x, y in zip(o, w) for a, b in zip(x, y)), str([[round(a, 3) for a in x] for x in o])
def a04(m=0):
    """no order of hot and cool ends with less room, whatever the beginning and the kinds (4,000 orders by chance; the proof is in Lean for 1, 1/5, 1/8 from nothing): one warmth all through is best"""
    rng = np.random.default_rng(1073); low = 9.
    for _ in range(4000):
        q = rng.choice((1, .4, .25, .2, .125)); s = rng.choice((0, .1, .5, 1.)); k = rng.integers(2, 7); g = rng.random(k); w = warm(s, q)*np.exp(rng.normal(size=k)*rng.choice((.05, .3, 1.))); I = q*(w*g).sum(); g /= I
        x = s+((q*w*w-1)*g).sum()/2
        if x < (1+g.sum())*(1-.1*m): continue                       # n can't tell it all: not a way. Broken copy: lets short ones pass
        low = min(low, x/end(s, q))
    return 1 <= low < 1.05, "least room over the law's: %.4f" % low
def best(q, x1, v0):
    """least bill from next to nothing for a given end x1: hotter first, by two multipliers, place by place"""
    z = np.linspace(1e-3, x1**(1/3), 4001)**3; xm = (z[1:]+z[:-1])/2; dx = np.diff(z); A = 2/3*xm**(-1/3)
    def W(v): B_ = A+2*v[1]; return (B_+np.sqrt(np.maximum(B_*B_-4*v[0]**2*q, 0)))/(2*v[0]*q)
    def f(v): w = W(v); h = 1/(q*w*w-1); return [(2*q*w*h*dx).sum()-1, (2*h*dx).sum()-(x1-1)]
    v, _, ok, _ = fsolve(f, v0, full_output=True); w = W(v); good = ok == 1 and (q*w*w > 1).all() and max(map(abs, f(v))) < 1e-6
    return float((A*q*w*w/(q*w*w-1)*dx).sum()) if good else 9.
def a05(m=0):
    """the least bill: by one warmth 1.360 E, at a beginning of some 2 in 100; a tenth costs 1.365, a thousandth 1.362. Hotter at first and cooler at last saves 1 in 100 (1.349 E, every kind), 3 in 100 for electrons at 0.667 nm"""
    import warnings; warnings.simplefilter("ignore"); o = minimize_scalar(bill, bounds=(1e-9, 1), method="bounded"); hot = []
    for q in (1., 1/8): hot.append(min(best(q, end(0, q)*k, v0) for k in np.linspace(1.002, 1.03, 8) for v0 in ((.6, .1), (1., .1), (.3, .4), (1.5, .8), (3., .4))))
    OUT["hot"] = hot; return near(o.fun, 1.360+.1*m, .001) and .01 < o.x < .04 and near(bill(.1), 1.3651, .001) and near(bill(1e-3), 1.362, .001) and near(hot[0], 1.349, .002) and .965 < hot[1]/bill(0, 1/8) < .98, "%.4f at %.3f; hot first %.3f, %.3f" % (o.fun, o.x, *hot)
def a06(m=0):
    """pairs against energy: a pair and a bit of blank room at the start do the same to the warmth. With every kind from a thousandth: none 1.362 E, 0.25 N 1.265, 0.5 1.176, 1 N 1.036 (then it ends at 0.58 N, smaller than the README).
    To end at just N it takes 0.414 N of pairs, 5.8e27, and 1.21 E. That can be had only if over a third of the hole's kinds is fed"""
    P = [(p, end(1e-3, 1, p), bill(1e-3, 1, p), warm(1e-3, 1, p)) for p in (0, .25, .5, .75, 1)]; OUT["pairs"] = P
    f = lambda q, s=0.: brentq(lambda p: end(s, q, p)-1, 0, 30); p1 = f(1.); third = brentq(lambda q: f(q)-1, .2, .9); same = near(warm(.3, .4, .2), warm(.5, .4, 0), 1e-12)
    return same and near(p1, math.sqrt(2)-1, 1e-6) and near(bill(0, 1, p1), 1.207+m, .002) and near(third, 1/3, 1e-6) and near(P[0][2], 1.362, .002) and near(P[-1][2], 1.036, .002) and near(P[-1][1], .5777, .002), \
        "p, room, bill, warmth: %s; own size at the end: %.3f N, %.3f E; a third: %.4f" % ([tuple(round(y, 3) for y in x) for x in P], p1, bill(0, 1, p1), third)

M = dict(e=.51099895e-3, mu=.1056584)
JJ = np.arange(1., 1501.); SJ = np.where(JJ % 2 == 1, 1., -1.)/JJ**2; SJ[-1] /= 2
def li2(x): return float((SJ*np.exp(-JJ*x)).sum())
def lane(k, t): m_ = M[k]; x = m_/t; q_ = t*t*li2(x)/PI; n = t/PI*math.log1p(math.exp(-x)); return m_*n+q_, (m_*n+2*q_)/t
def grow(ks, i, w, s, g=None):
    """with rest weight: fed by lanes of these kinds, w times as warm as the hole at each moment"""
    g = g or DOOR[i]; a, I, Gl, U = max(s, 1e-12), 0., 0., 0.
    f = lambda a: (lambda t: (t, sum(lane(k, w*t)[0] for k in ks), sum(lane(k, w*t)[1] for k in ks)))(T[i]*a**(-1/3))
    while True:
        t, P_, e_ = f(a); dx = (P_-g*PI*t*t/12)/t; dt = min(.02*a/abs(dx) if dx else 1e9, .01/e_); t, P_, e_ = f(a+dx*dt/2); last = I+e_*dt >= 1
        if last: dt = (1-I)/e_
        a += (P_-g*PI*t*t/12)/t*dt; I += e_*dt; Gl += g*PI*t/6*dt; U += P_*dt/(1.5*T[i])
        if last: return a, Gl, U
def real(ks, i, s, p=0., g=None):
    w0 = warm(s, len(ks)/(g or DOOR[i]), p); w = brentq(lambda w: (lambda z: z[0]-z[1]-1+p)(grow(ks, i, w, s, g)), w0*.9, w0*1.5, xtol=1e-3); z = grow(ks, i, w, s, g); return w, z[0], 1.01*s**(2/3)+z[2], z[1]
def a07(m=0):
    """with rest weight (muons count at 10.607 um): from a thousandth, no pairs, electrons, muons and their opposites 1.87; 1.66 N, 1.87; 1.68 E; electrons and positrons 2.33; 2.00 N, 2.26; 1.98 E. From own size the record's 2.01; 1.86 E"""
    o = [real(k, i, 1e-3) for k in (("e", "mu"), ("e",)) for i in (0, 1)]; z = [real(("e", "mu"), i, 1.) for i in (0, 1)]; OUT["real"] = o
    want = ((4.60, 1.870, 1.869), (3.88, 1.663, 1.681), (6.0, 2.334, 2.260), (5.0, 2.001, 1.982+m))
    return all(near(a, b, .004) for x, y in zip(o, want) for a, b in zip(x, y)) and near(z[0][2], 2.014, .004) and near(z[1][2], 1.858, .004), str([[round(a, 3) for a in x] for x in o+z])
tw = lambda i, L: N*LN2*6/(L*DOOR[i]*PI*T[i])*GS                       # a write of N bits at own size, every lane, as warm as the hole
def few(i, x, k=1): return max(FEW[i][k]*x**(1/3), RIDE[i]*x**(2/3))      # fewest at room x: warmth and thickness go as the radius (a08), weightless charge as its square
def a08(m=0):
    """the window of lines. What holds goes as the radius, what our plane bears as its square. So a number that doesn't change does for the end and isn't too dense for the beginning from 1.1e-7 to 1.6e-7; 6e-6 of N on
    (1.1e-6 to 1.8e-6 if charge needn't ride weightless). Lines of a field kept up grow with the hole's face: from ten times the fewest, a thousandth of N; from the most, 1e-14; 1e-12. No line has to come in step"""
    hold = lambda r: math.sqrt(1/r**2*r**3*r); law = near(hold(.01)/hold(1.), .01, 1e-9)     # lines = root(hold . push . radius); the hold that warmth asks goes as 1/r^2, and so does the thickness's
    x1 = end(0); a = [[(few(i, x1, k)/MOST[i])**1.5*(1+m) for k in (0, 1)] for i in (0, 1)]; a2 = [(FEW[1][k]*x1**(1/3)/MOST[1])**1.5 for k in (0, 1)]; b = [(FEW[i][0]/MOST[i])**3 for i in (0, 1)]; OUT["window"] = a, a2, b
    return law and near(a[0][0], 9.5e-8, .02) and near(a[0][1], 1.62e-7, .02) and near(a[1][0], 6.1e-6, .02) and near(a2[0], 1.07e-6, .02) and near(a2[1], 1.84e-6, .02) and 5e-15 < b[0] < 1e-14 and 5e-13 < b[1] < 1e-12, "constant: %s; held only %s; a kept field %s" % (*[["%.2g" % y for y in np.ravel(z)] for z in (a, a2, b)],)
def span(s, kept=False, q=1.): w, x = warm(s, q), end(s, q); return (3*(x**(2/3)-s**(2/3)) if kept else 1.5*(x**(4/3)-s**(4/3)))/(q*w*w-1)
def a09(m=0):
    """how long, by clocks beside the hole: 0.28 of a write at own size on as many lines; with the fewest that hold the end 1.4 to 2.0 ms; 0.12 s (30,000 lines), 0.4 s with 9,500. If the field is kept up and the lines grow with the hole 0.45. Electrons alone 1.3; 0.95"""
    t = [span(0)*tw(i, few(i, 4/3, k)) for i in (0, 1) for k in (0, 1)]; u = span(0)*tw(1, FEW[1][0]*(4/3)**(1/3)); x, tt = 1e-9, 0.
    while x < 4/3: h = min(.01*x/(4*x**(-1/3)), 1e-4); x += 4*(x+2*x**(-1/3)*h)**(-1/3)*h; tt += h                                  # run beside the closed form: dG = x^(-1/3) dt, dx = 4 dG
    return near(span(0), .2752+m, .002) and near(tt, .2752, .003) and near(span(0, True), .454, .003) and near(t[0], 1.96e-3, .02) and near(t[1], 1.37e-3, .02) and near(t[2], .124, .02) and near(u, .395, .02) and near(span(0, q=1/8), 1.326, .003) and near(span(0, q=1/5), .945, .003), \
        "%.3f, run %.3f; %.3f; ms %s; %.2f s; electrons %.2f; %.2f" % (span(0), tt, span(0, True), np.round(np.array(t)*1e3, 2), u, span(0, q=1/8), span(0, q=1/5))
def spark(i, s): z = s**(1/3); e = 1.01*E[i]*z*z; return dict(e=e, a=.6*R[i]*z, t=2*BEAT[i]*z, side=c*R[i]*z, W=e/(2*BEAT[i]*z), r=R[i]*z, T=T[i]/z, bits=(s*N)**.75, life=1.5*s**(4/3))
def a10(m=0):
    """the first hole: a thousandth of N asks a hundredth of E, 1.06e17; 4.2e15 J, ten times as narrow and as quick; the least with a steady number of lines 3e14; 1.4e14 J, 180; 55 times as narrow. One of 1e17 bits 3.9e11; 1.6e10 J, 1.4e-21; 3.4e-20 m.
    Its heat 45; 1.8 GeV, the stream's 135; 5.4; at the end 4.1; 0.16 and 12.2; 0.49. It can bring some 7e18 bits itself, 5e-10 of N: so it may be the README's own first bits"""
    a = [spark(i, 1e-3) for i in (0, 1)]; b = [spark(i, s) for i, s in ((0, 1.6e-7), (1, 6.1e-6))]; k = [spark(i, 1e17/N) for i in (0, 1)]; te = [T[i]*(4/3)**(-1/3) for i in (0, 1)]; OUT["spark"] = a, b, k, te
    return near(a[0]["e"], 1.057e17*(1+m), .01) and near(a[1]["e"], 4.20e15, .01) and near(b[0]["e"], 3.1e14, .05) and near(b[1]["e"], 1.4e14, .05) and near(k[0]["e"], 3.9e11, .02) and near(k[1]["e"], 1.56e10, .02) and near(k[0]["r"], 1.35e-21, .03) and near(a[0]["T"]*3, 134.6, .01) \
        and near(a[1]["T"]*3, 5.35, .01) and near(te[0]*3, 12.23, .01) and near(te[1]*3, .486, .01) and near(a[0]["bits"]/N, 5.2e-10, .05), str([{u: "%.2g" % v for u, v in z.items()} for z in a+b+k])+" end heat %.2f; %.3f" % tuple(te)
def a11(m=0):
    """HEAVY at the small beginning (estimate: the lightest end that stays goes as the root of the field). Same number of lines: at a thousandth 10 times as heavy as for the whole hole, some 2,000; 60 TeV; at the least beginning as for the densest lines, 42,000; 340"""
    W = lambda i, L, x: POLE[i]*math.sqrt(L/(ONE[i]*x**(2/3))); o = [W(0, few(0, 4/3), 1.), W(1, few(1, 4/3), 1.)]; a = [W(i, few(i, 4/3), 1e-3) for i in (0, 1)]; b = [W(0, few(0, 4/3), 1.6e-7), W(1, few(1, 4/3), 6.1e-6)]; OUT["ends"] = o, a, b
    return near(a[0]/o[0], 10+m, 1e-6) and near(a[0], 2290, .02) and near(a[1], 62, .02) and near(b[0], 41900, .03) and near(b[1], 340, .03), "whole %s, a thousandth %s, least %s TeV" % tuple(np.round(x, 1).tolist() for x in (o, a, b))
def a12(m=0):
    """THIN: light and matter lie within 4e-20 m (colliders, record). A hole ten times as wide asks a beginning of 1.9e-4; 1.2e-8 of N, one just as wide 1.9e-7 at 0.667 nm. LAW: even the least beginning is some 7e6; 2e7 least lengths wide"""
    thin = 4e-20; a = [(10*thin*(1+m)/R[i])**3 for i in (0, 1)]; b = (thin/R[0])**3; l5 = [(LP2*l)**(1/3) for l in ELL]; w = [spark(0, 1.6e-7)["r"]/l5[0], spark(1, 6.1e-6)["r"]/l5[1]]; OUT["thin"] = a, b, w
    return near(a[0], 1.87e-4, .02) and near(a[1], 1.17e-8, .03) and near(b, 1.87e-7, .02) and w[0] > 1e6 and w[1] > 1e6, "%.2g; %.2g; %.2g; %.1g; %.1g" % (*a, b, *w)
def a13(m=0):
    """charge that runs along the lines can't make the first hole: what lies on them within the hole's width, going both ways, weighs as much as the hole only at some 1e10 times the hole's heat (a thousandth of N, the lines that hold the end). So the first spark has to come from all sides. Unfed it is gone in 1.5e-4 of a write"""
    o = []
    for i in (0, 1):
        s = 1e-3; L = few(i, 4/3); r = R[i]*s**(1/3)/HC; t = math.sqrt(E[i]*s**(2/3)/ev/1e9*12/(4*PI*r*L*DOOR[i])); o.append(t/(T[i]/s**(1/3))*(1+20*m))
    OUT["lanes"] = o; life = [spark(i, 1e-3)["life"]*tw(i, few(i, 4/3)) for i in (0, 1)]; OUT["life"] = life
    return near(o[0], 1.3e10, .05) and near(o[1], 2.4e10, .05) and 1e-4 < spark(0, 1e-3)["life"] < 2e-4, "%.2g; %.2g heats; unfed gone after %.1g; %.1g s" % (*o, *life)
def a14(m=0):
    """how full: from nothing the hole is just full at every size (room = in + out at each step); with a blank tenth at the start it has a tenth to spare at first and none at the end, for 1.365 E. What is over at the part f of the write is s (1 - f).
    And it grows slowly: by 1.2e-16; 9e-19 of itself a beat at the least beginning, 2e-20; 5e-21 at a thousandth, so each place along the inside is laid down as in an empty round hole"""
    g = lambda w, G_: (w*w-1)/2*G_-w*G_-G_; ok = all(near(g(3., G_)+1, 1, 1e-12) for G_ in (.01, .1, .3)); w = warm(.1); over = [.1+g(w, f/w*(1+m)) for f in (0, .25, .5, 1)]
    L = (few(0, 4/3, 1), few(1, 4/3)); pace = lambda i, s: 4*BEAT[i]/tw(i, L[i])/s; slow = [pace(0, 1.6e-7), pace(1, 6.1e-6), pace(0, 1e-3), pace(1, 1e-3)]; OUT["slow"] = slow
    return ok and all(near(x+1, .1*(1-f)+1, 1e-9) for x, f in zip(over, (0, .25, .5, 1))) and near(slow[0], 1.2e-16, .05) and near(slow[1], 8.5e-19, .05) and near(slow[2], 1.9e-20, .05) and near(slow[3], 5.2e-21, .05), str(np.round(over, 4).tolist())+" %.2g; %.2g, %.2g; %.2g" % tuple(slow)
def extra(d, s=0.):
    """warmth, room and bill if the hole is to have d to spare at the end"""
    w = brentq(lambda w: s+(w*w-1)/(2*w)-1-1/w-d, 1.01, 50); x = s+(w*w-1)/(2*w); return w, x, 1.01*s**(2/3)+file_(s, x, 1, w)
def a15(m=0):
    """how well the warmth has to be met: a stream 1 in 100 too cool lacks 2 in 100 of N. And lateness can be bought: each bit that our face still glows after the last of the README asks 1.5 of room to spare. Late by a tenth of the whole write: 0.015 E more; by a whole write: 0.13 E more (1.5 in all)"""
    short = -((2.97**2-1)/(2*2.97)-1-1/2.97); o = []
    for f in (.1, 1.):
        def go(d): w, x, U = extra(d); t = 1.5*x**(4/3)/(w*w-1); g = d/1.5; return 1.5*(x**(4/3)-(x-g/2)**(4/3))-f*t   # unfed: x falls by half of what glows out, dG = x^(-1/3) dt, so t = 1.5 (x0^4/3 - x1^4/3)
        d = brentq(go, 1e-6, 2.); w, x, U = extra(d); o.append((d, w, x, U, U-bill(0)))
    OUT["late"] = o; return near(short, .0201+m, .02) and .005 < o[0][4] < .03 and .05 < o[1][4] < .3, "lacks %.4f N; late by 0.1 and 1 write: spare, warmth, room, bill, more: %s" % (short, [[round(y, 3) for y in x] for x in o])
def states(s, plan, rng):
    """whole states: bits come in with their twins kept apart, the hole is stirred at each step into its new room, some glow out. What the hole tells of what came in, in bits"""
    h, r, g = s, 0, 0; psi = np.zeros((1, 1, 2**s), complex); psi[0, 0, 0] = 1
    for k, o, h2 in plan:
        V = np.linalg.qr(rng.normal(size=(2**(h2+o), 2**(h+k)))+1j*rng.normal(size=(2**(h2+o), 2**(h+k))))[0].reshape(2**h2, 2**o, 2**h, 2**k)/2**(k/2)
        t = np.einsum("xh,yghk->xkgy", psi.reshape(-1, 2**h), V, optimize=True).reshape(2**r, 2**g, 2**k, 2**o, 2**h2); psi = t.transpose(0, 2, 1, 3, 4).reshape(2**(r+k), 2**(g+o), 2**h2); r += k; g += o; h = h2
    def S(a): z = np.linalg.svd(a, compute_uv=False)**2; z = z[z > 1e-15]; return float(-(z*np.log2(z)).sum())
    return (S(psi.reshape(2**r, -1))+S(psi.reshape(-1, 2**h))-S(psi.transpose(1, 0, 2).reshape(2**g, -1)))/2, r
def a16(m=0):
    """tried on whole states of 8 to 18 bits: 3 in, 1 out, 4 more room, twice, from nothing: the hole tells all 6 but for half a bit. Electrons' step, 3 in, 4 out, 7 more room: 3 but for a third. Too cool, 6 in, 3 out, room 5: 4 of 6, as the count says. Kept at own size, 6 in, 6 out: 3 of 6"""
    rng = np.random.default_rng(1073); mean = lambda s, pl: np.mean([states(s, pl, rng)[0] for _ in range(3)]); o = [mean(0, [(3, 1, 4), (3, 1, 8)]), mean(0, [(3, 4, 7)]), mean(0, [(4, 2, 3), (2, 1, 5)]), mean(6, [(3, 3, 6), (3, 3, 6)]), mean(2, [(2, 1, 5), (2, 1, 7)])]
    return all(abs(a-b) < .55 for a, b in zip(o, (6, 3, 4-2*m, 3, 4))), str(np.round(o, 2).tolist())
def a17(m=0):
    """at position n, against a hole kept at own size: weight and the least pull 1.21 times, so 2.1e9; 8.0e7 of n's lines; radius, spot, push of the last end, beats 1.10; out 1.21 times as long by clocks, 1.10 in beats; the white face a beat of its own longer by 0.29; out while it is white 1.24 times a millionth.
    By electrons and muons 1.52; 1.40 times the weight, electrons alone 1.76; 1.59"""
    x = 4/3; z = [y**(2/3) for y in (x, 1.870, 1.663, 2.334, 2.001)]; o = (1.7e9*z[0], 6.6e7*z[0], x**(1/3), math.log(x), x**.75); OUT["n"] = z, o
    return near(z[0], 1.2114+m, .001) and near(o[0], 2.06e9, .01) and near(o[1], 8.0e7, .01) and near(o[2], 1.1006, .001) and near(o[3], .288, .01) and near(o[4], 1.241, .005) and near(z[1], 1.518, .005) and near(z[2], 1.404, .005), "%s; %s" % (np.round(z, 3).tolist(), ["%.3g" % y for y in o])
def a18(m=0):
    """quarks made on the spot (estimate): loose only within 1.4e-14; 6.5e-15 m of the hole (READ off WHOLEPROTONS-1067, field x charge 4 GeV^2). One quantum that crosses the lines there breaks into a pair above the lowest step from 1.6 GeV (charge 1/3), 2.3 (2/3) on; far out a pair of pions asks 0.28, tau 3.6, charm 3.7, bottom 10.6.
    To bring their five eighths; three fifths of the bits as gamma rays into that ball they have to be 4.8; 2.0 GeV warm. At 10.607 um that is 6 times the energy per bit of the lanes: 5.5 E in all, dearer than electrons alone"""
    o = []
    for i, (rho, sh) in enumerate(((1.4e-14, 5/8), (6.5e-15, 3/5))):
        te = T[i]*(4/3)**(-1/3); rate = few(i, 4/3, 0)*DOOR[i]*3*PI*te/6*sh; t = (rate/(4*PI*(rho/HC)**2*4/3*PI**2/60))**(1/3); o.append((t, .75*t/(1.5*te)))
    step = [math.sqrt(2*q*4) for q in (1/3, 2/3)]; allin = bill(0)*(.4+.6*o[1][1]); OUT["quarks"] = o, step, allin
    return near(o[0][0], 4.79, .03) and near(o[1][0], 1.98+m, .03) and near(step[0], 1.63, .01) and near(step[1], 2.31, .01) and o[0][1] < 1 and near(o[1][1], 6.1, .05) and near(allin, 5.5, .05), "%s; steps %s GeV; %.1f E" % (np.round(o, 2).tolist(), np.round(step, 2).tolist(), allin)
def a19(m=0):
    """does the math demand it? Without pairs the end needs 4/3 N at the least, so own size and no pairs shut each other out. Kept at one size without pairs 2 N, with few kinds 3.83; 3.24 N (electrons), 3; 2.58 (muons too, weightless), for 3.07; 2.71 and 2.56; 2.29 E: dearer than growing, and not impossible"""
    k = lambda q: (1+1/math.sqrt(q), 1.01*(1+1/math.sqrt(q))**(2/3)+(1+1/math.sqrt(q))**(-1/3)/3/math.sqrt(q)); o = [k(q) for q in (1, 1/8, 1/5, 1/4, 2/5)]; OUT["kept"] = o
    return near(o[0][0], 2, 1e-9) and near(o[0][1], 1.868, .002) and near(o[1][0], 3.828, .001) and near(o[2][0], 3.236, .001) and near(o[1][1], 3.074+m, .005) and all(x[1] > bill(1e-3, q) and x[0] > end(0, q) for x, q in zip(o, (1, 1/8, 1/5, 1/4, 2/5))), str([[round(y, 3) for y in x] for x in o])

# ---------------------------------------------------------------- words, form, Lean
KINDS = ("record", "map (M's yes)", "register (only if M chooses it)")
def words():
    L = [x.split("\t") for x in read(os.path.join(TOP, "GROWN-1073.tsv")).split("\n") if x and not x.startswith("#")]; i = next(j for j, x in enumerate(L) if x[0] == "n" and "old" in x); return [dict(zip(L[i], r)) for r in L[i+1:]]
def a20(m=0):
    """seated: a row that was carried has its new text exactly once in its file; a row said in other words on the map is
    left to the map; every other row has its old text exactly once, also when the changes go in one after another (those
    kept for M's choice as a set of their own)"""
    n = 0; W = words(); bad = []
    for kinds in (KINDS[:2], KINDS[2:]):
        t = {}
        for w in W:
            if w["kind"] not in kinds: continue
            p = os.path.join(D68, w["file"]); old, new = w["old"].replace("⏎", "\n"), w["new"].replace("⏎", "\n"); s = t.setdefault(p, read(p))
            if w["file"].endswith(".md"): s, old, new = (" ".join(x.split()) for x in (s, old, new))
            if w["became"].startswith("carried"): k = s.count(new+"#"*m)
            elif w["became"].startswith("said in other words"): k = 1 - m
            else:
                k = s.count(old+"#"*m); t[p] = s.replace(old, new) if k == 1 else s
            n += k == 1
            if k != 1: bad.append((w["n"], k))
    return n == len(W) == 21 and {w["kind"] for w in W} <= set(KINDS), "%d of %d %s" % (n, len(W), bad)
def a21(m=0):
    """form: at most 120 lines of 121 characters, tables, quotes and equations apart; the words for M at most 120, no question, no formula"""
    s = read(os.path.join(TOP, "GROWN-1073.md")); L = s.rstrip("\n").split("\n"); plain = [x for x in L if not x.startswith(("|", ">"))]; long_ = [len(x) for x in plain if len(x) > 121-60*m]; f = s.split("**For M, in plain words.**")[1]; k = len(f.split())
    return len(plain) <= 120 and not long_ and k <= 120 and "?" not in f and "=" not in f, "%d lines, %d without tables; too long %s; %d words for M" % (len(L), len(plain), long_, k)
FALSE = (("3 * M ≥ 4 * N := by", "3 * M ≥ 5 * N := by"), ("3 * M ≥ 7 * N := by", "3 * M ≥ 8 * N := by"), ("M ≥ 2 * N := by", "M ≥ 2 * N + 1 := by"), ("room l = filed l + glowed l := by", "room l = filed l + glowed l + 1 := by"),
         ("roomier s l = s + filed l + glowed l := by", "roomier s l = filed l + glowed l := by"), ("(short : 3 * M < 4 * N)", "(short : 3 * M ≤ 4 * N)"), ("(few : 3 * fed < all_)", "(few : 2 * fed < all_)"))
def a22(m=0):
    """Lean: the proofs hold, the false copies are refused"""
    src = os.path.join(HERE, "Grown1073.lean")
    if not os.path.exists(LEAN): return True, "no Lean at hand"
    text = read(src); go = lambda p: subprocess.run([LEAN, p], capture_output=True).returncode == 0; ok = go(src); bad = 0
    with tempfile.TemporaryDirectory() as d:
        for j, (a, b) in enumerate(FALSE):
            assert text.count(a) == 1, a; p = os.path.join(d, "F%d.lean" % j); open(p, "w", encoding="utf8").write(text.replace(a, b if not m else a)); bad += not go(p)
    return ok and bad == len(FALSE), "%d false copies refused" % bad
# ---------------------------------------------------------------- from the second reader
def a23(m=0):
    """room at each moment, and not only in the end: two writes with the same sums, hot first and cool first, both with room for all at the end. On whole states of 15 bits (6 in, 3 out, room 9) the hole tells 5.6 and 4.1 of 6. And a blank start stays to spare all through"""
    def run(ws, s):
        x, low, i, g, d = s, 9., 0., 0., 1/4000
        for w in (ws(k*d) for k in range(4000)): x += (w*w-1)/(2*w)*d; i += d; g += d/w; low = min(low, x-i-g)
        return x-i-g, low
    hot, cool = run(lambda f: 5. if f < .5 else 1.9, .05), run(lambda f: 1.9 if f < .5 else 5., .05); blank = run(lambda f: 3., 1e-3); rng = np.random.default_rng(1073)
    a, b = (np.mean([states(1, pl, rng)[0] for _ in range(3)]) for pl in ([(3, 0, 6), (3, 3, 9)], [(3, 3, 2), (3, 0, 9)]))
    return near(hot[0], cool[0], 1e-6) and hot[1] > 0 and cool[1] < -.3 and a > 5.4 and b < 4.5-m and near(blank[1]+1, 1.001, 1e-5), "over at the end %.2f both; least on the way %.2f, %.2f; told %.2f, %.2f of 6" % (hot[0], hot[1], cool[1], a, b)
def a24(m=0):
    """pairs and growing together: with N pairs from a thousandth, electrons and muons 1.65; 1.44 E, electrons alone 2.08; 1.78. And with six lanes at 10.607 um (fewest lines at the end) 1.76; 2.09 E without pairs"""
    o = [real(k, i, 1e-3, 1.)[2] for k in (("e", "mu"), ("e",)) for i in (0, 1)]+[real(k, 1, 1e-3, 0., 6)[2] for k in (("e", "mu"), ("e",))]
    return all(near(a, b, .005) for a, b in zip(o, (1.649, 1.439, 2.077, 1.776+m, 1.759, 2.085))), str(np.round(o, 3).tolist())
def a25(m=0):
    """lateness by a whole write of this road, if the lines come on with the hole's face 0.24 E, steady with electrons and muons 0.23; 0.19 (weightless); by a write at own size 0.38. At own size kept there is 0.015 N to spare, so 1 in 100 of N of late glow"""
    def late(q, k, f=1., s=1e-3):
        def z(w): x = s+(q*w*w-1)/(2*q*w); a, b = s**(1/3), x**(1/3); return x-1-1/(q*w)-1.5/(q*w)*f*3*(b**(4-k)-a**(4-k))/(4-k)*b**(k-1)/(x-s)
        w = brentq(z, warm(s, q), 60); x = s+(q*w*w-1)/(2*q*w); return 1.01*s**(2/3)+file_(s, x, q, w)-bill(s, q)
    o = late(1, 0), late(1, 2), late(1/4, 0), late(2/5, 0), late(1, 0, 1/.2752); spare = (1.01**1.5-1)/1.5
    return all(near(a, b, .03) for a, b in zip(o, (.132, .237, .229, .193, .38+m))) and near(spare, .01, .01), str(np.round(o, 3).tolist())+" %.4f" % spare
ALL = [v for k, v in sorted(globals().items()) if re.fullmatch(r"a\d\d", k)]
def table():
    print("s       w     room  bill  glow | with pairs 0, .25, .5, .75, 1: bill (room)")
    for q in (1, 1/4, 2/5, 1/8, 1/5):
        print("share %.3f" % q)
        for s in (1e-7, 1e-5, 1e-3, .01, .03, .1, .3, .5, 1, 1.5, 2):
            print("%-7g %.2f  %.3f %.3f %.3f | %s" % (s, warm(s, q), end(s, q), bill(s, q), 1/(q*warm(s, q)), " ".join("%.3f(%.2f)" % (bill(s, q, p), end(s, q, p)) for p in (0, .25, .5, .75, 1))))
def main():
    a = sys.argv[1:]
    if "--table" in a: table(); return 0
    if "--mutants" in a:
        n = 0
        for f in ALL:
            try: r = f(1)[0]
            except Exception: r = False
            n += not r; print(f.__name__, "caught" if not r else "MISSED")
        print("%d of %d broken copies caught" % (n, len(ALL))); return n != len(ALL)
    if "--words" in a: r = a20(); print(r); return not r[0]
    if "--lean" in a: r = a22(); print(r); return not r[0]
    bad = 0
    for f in ALL:
        if [x for x in a if re.fullmatch(r"a\d\d", x)] and f.__name__ not in a: continue
        try: ok, s = f()
        except Exception as x: ok, s = False, "broke: %r" % x
        bad += not ok; print(f.__name__, "ok  " if ok else "FAIL", s)
    print("all hold" if not bad else "%d fail" % bad); return bad > 0
if __name__ == "__main__": sys.exit(main())
