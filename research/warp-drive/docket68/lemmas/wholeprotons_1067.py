#!/usr/bin/env python3.11
"""Whole protons and whole matter along a hole's magnetic lines (item 1067, question two). Own code; numpy, scipy.
--selftest (p01 to p22; p21, p22 are the second reader's) | --mutants (broken copies, each has to fail) | --table (the mixes) | --words DIR (each old text of the .tsv once in its file in DIR) | no flag: as --selftest.
Pairs: l = 0.667 nm, an example; 10.607 um. Body: 1.4e28 bits. Energies in GeV, hbar = c = 1 in the lane sums.
Clocks and rulers: those on our plane far outside the hole, at rest relative to the hole; at a few radii from the hole they are the same to parts in 100.
A lane: one kind of charge, both signs of it, on one line, one way in, in its lowest step across the line."""
import math, os, sys
import numpy as np
from scipy import constants as C
from scipy.optimize import brentq
pi = math.pi; LN2 = math.log(2); GEV = C.e*1e9; HC = C.hbar*C.c/GEV          # HC in GeV m
NB, ELL = 1.4e28, (0.667e-9, 10.607e-6)
DOOR = (8, 5)                                                                 # lanes a line by which the hole glows (record, CHECK-EDGE-850)
LINES = ((43000, 62000), (8600, 12400)); MOST = (3.5e9, 1.3e8)                # lines across the hole (CHECK-HOLES-1051, demand 6; 1020)
pc = lambda k: C.physical_constants[k][0]
def gev(k): return pc(k+" mass")*C.c**2/GEV
M = dict(e=gev("electron"), mu=gev("muon"), p=gev("proton"), n=gev("neutron"), d=gev("deuteron"), t=gev("triton"), h=gev("helion"), a=gev("alpha particle"))
ZZ = dict(e=1, mu=1, p=1, n=1, d=1, t=1, h=2, a=2)                            # orbits for each line; n: an estimate, see p07
BOSE = ("d", "a")
MOM = dict(p=pc("proton mag. mom. to nuclear magneton ratio"), n=abs(pc("neutron mag. mom. to nuclear magneton ratio")), d=pc("deuteron mag. mom. to nuclear magneton ratio"),
           t=pc("triton mag. mom. to nuclear magneton ratio"), h=abs(pc("helion mag. mom. to nuclear magneton ratio")), a=0.)
CH = dict(p=1, n=0, d=1, t=1, h=2, a=2)
LIFE = dict(mu=2.197e-6, n=878.4, t=12.32*3.156e7, tau=2.903e-13, pi=2.603e-8)   # seconds, recalled
GAM = 1.69e16                                                                 # T for e B = 1 GeV^2: GEV^2/(e hbar c^2), checked in p08

def hole(i, N=NB):
    r = (4*N*LN2*C.hbar*C.G*ELL[i]/C.c**3/(2*pi**2))**(1/3)
    return r, 3*pi*C.c**4*r*r/(8*C.G*ELL[i]), HC/(2*pi*r), r/C.c              # radius m, weight J, heat GeV, beat s
X, W = np.polynomial.legendre.leggauss(300)
def lane(m, T, g=1, bose=False, mu=0., signs=2, low=0.):
    """a line and a unit of time: number, energy, nats, energy less push. dp/2pi times speed is dE/2pi: the rest weight only cuts off the bottom."""
    a = max(m, low); top = a+45*T; E = a+(X+1)/2*(top-a); w = W*(top-a)/2; y = np.clip((E-mu)/T, -600, 600)
    if bose: f = 1/np.expm1(y); s = (1+f)*np.log1p(f)-f*np.log(f)
    else: f = 1/(np.exp(y)+1); s = np.log1p(np.exp(-y))+y*f
    k = signs*g/(2*pi); q = np.sqrt(E*E-m*m)
    return np.array([k*(w*f).sum(), k*(w*E*f).sum(), k*(w*s).sum(), k*(w*(E-q)*f).sum()])
def mix(names, T): return np.array([lane(M[k], T, ZZ[k], k in BOSE) for k in names])
def feed(names, i, doors=None, planes=1):
    """the file keeps the hole at one size: its power is the glow's. Gives its heat, its price in E, the table of lanes."""
    nh = (doors or DOOR[i])*planes; Th = hole(i)[2]; P = nh*pi/12*Th**2
    T = brentq(lambda T: mix(names, T)[:, 1].sum()-P, .05*Th, 20*Th); a = mix(names, T)
    return T, nh*pi/6*Th/a[:, 2].sum()/3, a
def secs(i, a, lines): return NB*LN2/(lines*a[:, 2].sum())*C.hbar/GEV
def near(a, b, t=.01): return abs(a/b-1) <= t
EP, EMP, ALL = ("e", "p"), ("e", "mu", "p"), ("e", "mu", "p", "d", "t", "h", "a")
def eB(R, L): return L/(2*(R/HC)**2)                                          # GeV^2, L lines running straight out of a ball
def where(b, L): return math.sqrt(L/(2*b))*HC
SIZE = .8409e-15/HC; APART = 2/SIZE**2                                        # the orbit, area 2pi/eB, as wide as the proton (radius .84 fm, recalled)

def p01():
    o = [hole(i) for i in (0, 1)]
    return near(o[0][0], 7.0e-18) and near(o[1][0], 1.76e-16) and near(o[0][1], 1.05e19) and near(o[1][1], 4.16e17) and near(o[0][1]/3, 3.5e18) and near(o[1][1]/3, 1.4e17) \
        and all(near(x[1], 1.5*x[2]*GEV*NB*LN2, 1e-9) for x in o), \
        "the hole: %.2g; %.3g m, %.3g; %.3g J, heat %.3g; %.3g GeV, beat %.2g; %.2g s; E is 3/2 heat times room; a third of E %.2g; %.2g J" % (o[0][0], o[1][0], o[0][1], o[1][1], o[0][2], o[1][2], o[0][3], o[1][3], o[0][1]/3, o[1][1]/3)
def p02():
    a = lane(0, 1.); b = lane(0, 2.5, 2)
    c = [abs(lane(m, 1.)[2]-lane(0, 1., low=m)[2]) for m in (.3, 2.)]
    return near(a[1], pi/12, 1e-6) and near(a[2], pi/6, 1e-6) and near(b[2], 2*2.5*pi/6, 1e-6) and max(c) < 1e-12, \
        "a lane without rest weight at heat T: energy pi T^2/12, pi T/6 nats a unit of time; with rest weight m it is the same lane with all under m cut off (exact; %.0e)" % max(c)
def p03():
    f = lambda n, nh: math.sqrt(nh/n)/3
    v = [f(1, 8), f(1, 5), f(2, 8), f(2, 5), f(3, 8)]
    return all(near(x, y, .006) for x, y in zip(v, (.943, .745, .667, .527, .544))), "with no rest weight counted the price is a third of the root of (lanes of the glow over lanes of the file): %s (record: 0.94; 0.75, 0.67; 0.53, 0.54)" % np.round(v, 3)
def p04():
    v = [[feed(k, i)[1] for k in (("e",), ("e", "mu"), EP, EMP)] for i in (0, 1)]; s = feed(EMP, 1, 6)[1]
    w = ((.943, .668, .681, .555), (.746, .566, .714, .560))
    return all(near(x, y, .003) for a, b in zip(v, w) for x, y in zip(a, b)) and near(s, .608, .003), \
        "rest weight counted, of E: electrons %.3f; %.3f, with muons %.3f; %.3f, electrons and whole protons %.3f; %.3f, all three %.3f; %.3f (six kinds of glow at the largest l: %.3f)" % (*[x for p in zip(*v) for x in p], s)
def p05():
    i, names = 0, EMP; T, pr, a = feed(names, i); P = a[:, 1].sum(); best = a[:, 2].sum(); worst = []
    for d in (.7, .9, 1.1, 1.3):                                             # one kind hotter or colder, the rest make up the energy
        for k in range(3):
            one = lane(M[names[k]], T*d); rest = [n for j, n in enumerate(names) if j != k]
            if one[1] >= P: continue
            T2 = brentq(lambda t: mix(rest, t)[:, 1].sum()-(P-one[1]), .01*T, 20*T); worst.append((one[2]+mix(rest, T2)[:, 2].sum())/best)
    h = 1e-4; marg = [(lane(M[k], T+h)[1]-lane(M[k], T-h)[1])/(lane(M[k], T+h)[2]-lane(M[k], T-h)[2]) for k in names]
    return max(worst) < 1-1e-5 and all(near(x, T, 1e-4) for x in marg), "the best mix has one heat for all kinds: %d other mixes at the same bill carry %.4f to %.4f of its bits; one nat more costs T by any kind, %s GeV" % (len(worst), min(worst), max(worst), np.round(marg, 3))
def p06():
    d = {k: CH[k]*M["p"]/M[k]-MOM[k] for k in CH}; h = d["a"]*APART/(2*M["p"])
    ok = all(d[k] < 0 for k in "pndth") and d["a"] > .5 and near(h, .030, .05) and near(h/M["a"], .008, .05)
    pion = math.sqrt(.13957**2+APART)
    return ok and near(pion, .36, .02), "lowest step in units of eB/2m_p: " + ", ".join("%s %+.2f" % (k, v) for k, v in d.items()) + "; below nought runs in by itself. Helium-4's hill where it comes apart: %.0f MeV, %.1f in 1,000 of its weight; a charged pion's, %.2f GeV" % (1e3*h, 1e3*h/M["a"], pion)
def p07():
    v = [feed(EMP+("n",), i)[1] for i in (0, 1)]; J = [where(APART, L[0])/HC*math.sqrt(APART) for L in LINES]
    return near(v[0], .487, .005) and near(v[1], .555, .005) and all(near(2*j*j, L[0], 1e-9) for j, L in zip(J, LINES)), \
        "neutrons too, straight in to within one orbit: as many ways as lines for each spin; counted as one lane more the price is %.2f; %.2f (estimate)" % tuple(v)
def p08():
    g = GEV**2/(C.e*C.hbar*C.c**2); R = [[where(b, L) for b in (APART, 4., 9.)] for L in (LINES[0][0], MOST[0], LINES[1][0], MOST[1])]; edge = [eB(hole(i)[0], LINES[i][0]) for i in (0, 1)]
    return near(g, GAM, .003) and near(APART, .110, .01) and near(R[0][0], 8.7e-14, .02) and near(R[0][1], 1.45e-14, .02) and near(R[1][0], 2.5e-11, .03) and edge[1] > 9, \
        "orbit as wide as the proton at eB = %.2f GeV^2 = %.1e T; 4 GeV^2 (melts at 98 MeV) and 9. So from %.1e to %.1e m with 43,000 lines, %.1e to %.1e with the most; %.1e to %.1e; %.1e to %.1e. At the edge eB = %.1e; %.1e GeV^2" \
        % (APART, APART*g, R[0][0], R[0][1], R[1][0], R[1][1], R[2][0], R[2][1], R[3][0], R[3][1], *edge)
def strong_cap(i, names, quark):                                             # can the strong things' bits pass by that many quark lanes at the edge?
    T, pr, a = feed(names, i); Th = hole(i)[2]; s = [k not in ("e", "mu") for k in names]
    return a[s, 2].sum()/(pi/6*math.sqrt(quark*a[s, 1].sum()*12/pi))
def p09():
    v = [feed(ALL, i)[1] for i in (0, 1)]; cap = [strong_cap(0, ALL, q) for q in (5, 3)]; fl = [math.sqrt(8/n)/3 for n in (8, 7, 5)]
    lad = [feed(ALL[:k], 0)[1] for k in range(3, 8)]
    return near(v[0], .363, .005) and near(v[1], .560, .005) and cap[0] < 1 < cap[1] and all(x > y > 1/3 for x, y in zip(lad, lad[1:])), \
        "with hydrogen-2, -3, helium-3, -4 and their opposites: %s; at the largest l %.3f, no help. They fill %.2f of five quark lanes and %.2f of three: so %.2f is the least with taus left out, %.2f if only their own two sorts of quark ride; never under %.3f" % (np.round(lad, 3), v[1], *cap, fl[1], fl[2], fl[0])
def p10():                                                                   # the door: whatever is sent, the nats per time at the glow's power can't outdo the glow
    o = []
    for i in (0, 1):
        Th = hole(i)[2]; nh = DOOR[i]; P = nh*pi/12*Th**2
        for n in (1, 2, 3, 5, 8, 20, 200): o.append(min(math.sqrt(n*P*pi/3), math.sqrt(nh*P*pi/3))/(nh*pi/6*Th))
    return max(o) <= 1+1e-12 and near(max(o), 1, 1e-12), "any number of kinds outside: nats in over nats glowing out at most %.3f, so the price is at least a third of E (exact on the lanes' law)" % max(o)
def p11():
    o = []
    for i in (0, 1):
        T, pr, a = feed(EMP, i); L = LINES[i]; t = [secs(i, a, x) for x in L]+[secs(i, a, MOST[i])]; b = hole(i)[3]; n = a[:, 0]/a[:, 2].sum()*NB*LN2
        o.append((T, pr*hole(i)[1], t, [x/b for x in t], n, a[:, 2]/a[:, 0]/LN2, a[:, 1]/a[:, 0], a[:, 2]/a[:, 2].sum(), a[:, 1]/a[:, 1].sum()))
    a, b = o
    return near(a[1], 5.8e18, .01) and near(b[1], 2.33e17, .01) and near(a[4].sum(), 4.0e27, .02) and .30 < a[7][2] < .34 and .05 < b[7][2] < .06 and a[2][0] > a[2][1] > a[2][2], \
        "electrons, muons, protons: " + " | ".join("heat %.2f GeV, %.2e J; %.1f to %.1f ms, %.1e s with the most lines; %.1e to %.1e beats; charges %s; bits each %s; GeV each %s; share of bits %s, of energy %s"
        % (x[0], x[1], 1e3*x[2][0], 1e3*x[2][1], x[2][2], x[3][0], x[3][1], ["%.1e" % v for v in x[4]], np.round(x[5], 1), np.round(x[6], 2), np.round(x[7], 3), np.round(x[8], 3)) for x in o)
def p12():                                                                   # what can turn back: E less push is kept on even lines, and who runs out has it at E or more
    o = []; rng = np.random.default_rng(1067); worst = 0
    for i in (0, 1): T, pr, a = feed(EMP, i); o += [a[2, 3]/a[2, 1], a[2, 3]/a[:, 1].sum()]
    for _ in range(400):                                                     # by lot: break a fast body into three without rest weight, in its own frame, and look who runs out
        m = .938; E = rng.uniform(1, 20); g = E/m; v = math.sqrt(1-1/g**2); u = rng.normal(size=(3, 3)); u -= u.mean(0); e0 = np.linalg.norm(u, axis=1); u *= m/e0.sum(); e0 = np.linalg.norm(u, axis=1)
        pz = g*(u[:, 2]+v*e0); en = g*(e0+v*u[:, 2]); worst = max(worst, en[pz < 0].sum()/(E-math.sqrt(E*E-m*m)))
    return worst <= 1+1e-9 and near(o[0], .0108, .01) and near(o[2], .419, .01) and max(o[1], o[3]) < .04, "of the protons' energy at most %.3f; %.2f can turn back, %.4f; %.3f of the file's (exact on even lines; 400 by lot: %.2f of that bound at most)" % (o[0], o[2], o[1], o[3], worst)
def sigma(q):                                                                # m^2, mean of like and unlike at push q GeV: unlike by READ 1210.7074, p. 28 (311, 193, 150, 126 mb at 0.2 to 0.8), like 35 mb (recalled)
    return .5e-31*(35+np.maximum(55, 311*(np.maximum(q, .02)/.2)**-.652))
def quick(i, L, cut=0., muons=True):                                         # protons only over `cut` GeV: price, knocks on the way in to where they come apart, where the first comes, their share of the bits
    Th = hole(i)[2]; P = DOOR[i]*pi/12*Th**2; m = M["p"]
    F = lambda T: np.array([lane(M["e"], T), lane(M["mu"], T)*muons, lane(m, T, low=cut)]); T = brentq(lambda T: F(T)[:, 1].sum()-P, .05*Th, 20*Th); a = F(T); lo = max(m, cut)
    E = lo+(X+1)/2*20*T; w = W*10*T; f = 1/(np.exp(E/T)+1); v = np.sqrt(1-(m/E)**2); y = np.arccosh(E/m); dn = 2*w*f/(2*pi*v)
    rel = np.abs(v[:, None]-v[None, :])*sigma(m*np.sinh(np.abs(y[:, None]-y[None, :]))); per = (w*f@(rel/v[:, None])@dn)/(w*f).sum()/HC
    R = where(APART, L); k = L/(4*pi*R)*per; return DOOR[i]*pi/6*Th/a[:, 2].sum()/3, k, k*R, a[2, 2]/a[:, 2].sum(), dn.sum()/HC
def once(i, L, muons=True, most=1.):                                         # the least cut that leaves a proton `most` knocks on the way in
    k = lambda c: quick(i, L, c, muons)[1]-most; lo = M["p"]
    c = lo if k(lo) < 0 else brentq(k, lo, 40*hole(i)[2]); return (c,)+quick(i, L, c, muons)
def p13():
    o = [quick(i, L) for i in (0, 1) for L in (LINES[i][0], MOST[i])]; s = sigma(np.array([.2, .4, .6, .8]))*2e31-35
    return all(near(x, y, .03) for x, y in zip(s, (311, 193, 150, 126))) and near(o[0][1], 230, .01) and near(o[2][1], 5.08, .01) and near(o[1][1]/o[0][1], math.sqrt(MOST[0]/LINES[0][0]), 1e-6), \
        "all protons sent, slow ones too: each is knocked %.0f; %.0f times by others before it comes apart (%.0f; %.0f with the most lines), first %.0e; %.0e m out (%.0e; %.0e): estimate; it grows as the root of the lines. Protons and opposites to a metre of line: %.1e; %.1e" % (o[0][1], o[2][1], o[1][1], o[3][1], o[0][2], o[2][2], o[1][2], o[3][2], o[0][4], o[2][4])
def p14():
    q = [.3*math.sqrt(L/2)/(feed(EMP, i)[2][2, 1]/feed(EMP, i)[2][2, 0]/M["p"]) for i in (0, 1) for L in (LINES[i][0], MOST[i])]
    return min(q) > 3, "lines hold what is knocked aside with 0.3 GeV (swing a tenth of its distance) within %.1e; %.1e m with the fewest lines. What is knocked off its lowest step falls back %.0f; %.0f times (%.0f; %.0f) before the lines draw together by half: strong force 0.3 times the root of eB, at any distance alike (estimate)" % (*[.05*LINES[i][0]/.3*HC for i in (0, 1)], q[0], q[2], q[1], q[3])
def p15():
    o = []
    for i in (0, 1):
        T, pr, a = feed(EMP, i); n = a[:, 0]/a[:, 2].sum()*NB*LN2; rest = [n[k]*M[x]*GEV for k, x in enumerate(EMP)]; o.append((n[2], rest[2]/C.c**2, rest[2]/hole(i)[1], rest[2]/(a[2, 1]/a[:, 1].sum()*pr*hole(i)[1]), math.sqrt(n[2])*pc("proton mass"), .5*math.log2(2*pi*math.e*n[2])))
    return near(o[0][1], 2.1, .06) and o[1][1] < o[0][1] and max(x[5] for x in o) < 48 and max(x[4] for x in o) < 1e-12, \
        "protons and opposites %.1e; %.1e, %.2f; %.2f kg at rest while far off, %.3f; %.3f of E, %.2f; %.2f of what they bring. Left to chance, one sort is over by %.0e; %.0e kg; to keep it at nought takes %.0f; %.0f bits" % tuple(x for p in zip(*o) for x in p)
def halves(names, i):                                                        # matter alone: minus by electrons (muons), plus by protons and nuclei; heat and one push for charge
    Th = hole(i)[2]; P = DOOR[i]*pi/12*Th**2; neg = [k for k in names if k in ("e", "mu")]; pos = [k for k in names if k not in neg]
    def at(T):
        g = lambda mu: sum(lane(M[k], T, ZZ[k], False, mu, 1)[0]*CH.get(k, 1) for k in neg)-sum(lane(M[k], T, ZZ[k], False, -mu, 1)[0]*CH[k] for k in pos)
        mu = brentq(g, -30*T-4, 30*T+4); return sum(lane(M[k], T, ZZ[k], False, mu, 1) for k in neg)+sum(lane(M[k], T, ZZ[k], False, -mu, 1) for k in pos), sum(lane(M[k], T, ZZ[k], False, -mu, 1)[0]*round(M[k]/M["p"]) for k in pos)
    T = brentq(lambda t: at(t)[0][1]-P, .05*Th, 40*Th); s, b = at(T)
    return DOOR[i]*pi/6*Th/s[2]/3, b/s[2]*NB*LN2
def p16():
    v = [halves(("e", "p"), i) for i in (0, 1)]
    return near(v[0][0], .9575, .002) and near(v[1][0], 1.118, .002) and near(v[0][1], 2.0e27, .03) and near(v[1][1], 1.5e27, .03), "hydrogen taken apart, with no opposites: %.2f; %.2f of E, and the hole is handed a count of %.1e; %.1e protons, %.1f; %.1f kg of matter" % (v[0][0], v[1][0], v[0][1], v[1][1], v[0][1]*pc("proton mass"), v[1][1]*pc("proton mass"))
def p17():
    o = []
    for i in (0, 1): T, pr, a = feed(EMP, i); o.append(LIFE["mu"]*C.c*(a[1, 1]/a[1, 0]/M["mu"]))
    two = [feed(EMP, i, planes=2)[1] for i in (0, 1)]; lep = [feed(("e", "mu"), i, planes=2)[1] for i in (0, 1)]; one = [feed(("e",), i, planes=2)[1] for i in (0, 1)]
    return near(o[0], 5.5e4, .03) and 2e3 < o[1] < 3e3 and near(one[0], 1.33, .01) and near(one[1], 1.05, .01) and near(two[0], .776, .01) and near(lep[0], .944, .003) and near(lep[1], .785, .003), \
        "muons from %.0f; %.1f km at the most; neutrons, protons, electrons from as far as one likes. The one hole, which glows on two planes: %.2f; %.2f E (by electrons alone %.2f; %.2f, with muons %.2f; %.2f)" % (o[0]/1e3, o[1]/1e3, *two, *one, *lep)
def p18():
    mu = [feed(("e", "mu"), i)[1] for i in (0, 1)]; al = [feed(EMP, i)[1] for i in (0, 1)]
    o = [[once(i, LINES[i][0], True, q) for q in (1., .1)] for i in (0, 1)]; far = [once(i, MOST[i]) for i in (0, 1)]; held = [once(i, LINES[i][0], True, .05*LINES[i][0]/.3*HC/where(APART, LINES[i][0])) for i in (0, 1)]; n = [once(i, LINES[i][0], False) for i in (0, 1)]
    ok = all(al[i] < o[i][0][1] < o[i][1][1] < mu[i] for i in (0, 1)) and near(o[0][0][1], .629, .003) and near(o[0][1][1], .656, .003) and near(o[1][0][1], .562, .003) and far[0][1] > .98*mu[0]
    return ok, "only quick protons. Knocked once on the way: over %.1f; %.2f GeV, %.3f; %.3f of E, %.2f; %.3f of the bits. Once in ten: over %.0f; %.2f GeV, %.3f; %.3f. With the most lines, once: over %.0f; %.1f GeV, %.3f; %.3f, where electrons and muons alone ask %.3f; %.3f. Without muons, once: %.3f; %.3f. Knocked only where the lines hold what flies aside: over %.1f; %.2f GeV, %.0f; %.0f knocks, %.3f; %.3f, %.2f; %.2f of the bits" \
        % (o[0][0][0], o[1][0][0], o[0][0][1], o[1][0][1], o[0][0][4], o[1][0][4], o[0][1][0], o[1][1][0], o[0][1][1], o[1][1][1], far[0][0], far[1][0], far[0][1], far[1][1], *mu, n[0][1], n[1][1], held[0][0], held[1][0], held[0][2], held[1][2], held[0][1], held[1][1], held[0][4], held[1][4])
def li(x):                                                                   # -Li2(-e^-x), by its own series, x > 0
    return math.fsum((-1)**(k+1)*math.exp(-k*x)/k**2 for k in range(1, 4000))
def closed(m, T):                                                            # a lane in closed form: number, energy, nats
    x = m/T; n = T/pi*math.log1p(math.exp(-x)); P = T*T*li(x)/pi; return n, m*n+P, (m*n+2*P)/T
def p19():
    o = []
    for i in (0, 1):                                                         # the price once more, by closed forms and halving, no quadrature
        Th = hole(i)[2]; need = DOOR[i]*pi/12*Th**2; lo, hi = .05*Th, 20*Th
        for _ in range(60):
            T = (lo+hi)/2; hi, lo = (T, lo) if sum(closed(M[k], T)[1] for k in EMP) > need else (hi, T)
        o.append(DOOR[i]*pi/6*Th/sum(closed(M[k], T)[2] for k in EMP)/3)
    rng = np.random.default_rng(7); T = feed(EMP, 0)[0]; m = M["p"]           # the knocks once more, by lot: energies drawn from the lane's own law
    E = rng.uniform(m, 25*T, 4000000); E = E[rng.uniform(size=E.size) < 2/(np.exp(E/T)+1)]; h = E.size//2; a, b = E[:h], E[h:2*h]; v, u = np.sqrt(1-(m/a)**2), np.sqrt(1-(m/b)**2)
    q = m*np.sinh(np.abs(np.arccosh(a/m)-np.arccosh(b/m))); n = lane(m, T)[0]; L = LINES[0][0]
    k = L/(4*pi*where(APART, L))*n/HC*float(np.mean(np.abs(v-u)*sigma(q)/(v*u))); z = quick(0, L)[1]
    return near(o[0], feed(EMP, 0)[1], 1e-5) and near(o[1], feed(EMP, 1)[1], 1e-5) and near(k, z, .03), "second road: prices by closed forms %.4f; %.4f, the same; knocks by lot %.0f for %.0f" % (*o, k, z)
def p20():                                                                   # the file's own warmth and crowd: seen by who runs with its mean pace
    o = []
    for i in (0, 1):
        T, pr, a = feed(EMP, i); m = M["p"]; E = m+(X+1)/2*20*T; w = W*10*T; f = 1/(np.exp(E/T)+1); v = np.sqrt(1-(m/E)**2); dn = w*f/v
        u = (dn*v*E).sum()/(dn*E).sum()                                      # the mean pace: push over energy of a stretch of file
        g = 1/math.sqrt(1-u*u); own = (dn*g*(E-u*E*v)).sum()/(dn*g*(1-u*v)).sum(); n = 2*dn.sum()/(2*pi)/HC/g                # energy each and number to a metre, by clocks and rulers that run along
        b = np.array([APART, 4.]); o.append((g, own-m, *(n*b/(2*pi*HC**2)*1e-45)))
    return all(x[1] > .098 for x in o) and o[0][2] > .4, "for who runs along with the file (%.1f; %.1f is the stretch), a proton moves with %.2f; %.2f GeV, melting heat at 4 GeV^2 is 0.098; protons in a cube of 1e-15 m where the orbit is a proton wide: %.2f; %.3f, at 4 GeV^2 %.0f; %.2f (a proton fills 0.4 of one)" % tuple(x for p in zip(*o) for x in p)
QUARKS = (5, 3)                                                               # of the glow's lanes (record, CHECK-EDGE-850)
def p21():                                                                   # the glow comes out on the same lines: its quarks are bound again where protons are whole, one thing for two at the least, 24 mb (recalled)
    o = [2*(QUARKS[i]*hole(i)[2]*LN2/pi/HC*.5)*2.4e-30*L/(4*pi*where(APART, L)) for i in (0, 1) for L in (LINES[i][0], MOST[i])]
    return 1500 < o[0] < 4000 and 10 < o[2] < 50 and near(o[1]/o[0], math.sqrt(MOST[0]/LINES[0][0]), 1e-6), "head on with the hole's own glow: %.0f; %.0f knocks a proton at the least, whatever its pace (%.0e; %.0e with the most lines): estimate" % (o[0], o[2], o[1], o[3])
def swell(names, i, w, S=60):                                                # room 1 at first, a file w times as warm as the hole at each moment: room at the end, bits out, energy of the file over E
    N = NB*LN2; r, e0, t1, b = hole(i); e0 = 1.5*t1*N; a, out, f = 1., 0., 0.
    for _ in range(S):
        for half in (.5, 1.):
            x = a if half == .5 else mid; t = t1*x**(-1/3); m = mix(names, w*t); dt = N/S/m[:, 2].sum(); gain = (m[:, 1].sum()-DOOR[i]*pi/12*t*t)*dt/t/N; mid = a+gain/2
        a += gain; out += DOOR[i]*pi/6*t*dt/N; f += m[:, 1].sum()*dt/e0
    return a, out, f
def p22():
    o = []
    for names in (("e",), ("e", "mu"), EMP):
        for i in (0, 1):
            k = math.sqrt(DOOR[i]/len(names)); w = brentq(lambda w: (lambda z: z[0]-z[1])(swell(names, i, w, 24)), k*.95, k*3, xtol=1e-3); a, out, f = swell(names, i, w); o.append((a, 1.01+f))
    want = ((2., 2.185), (1.667, 1.923), (1.537, 1.817), (1.36, 1.668), (1.348, 1.657), (1.345, 1.654))
    return all(near(a, c, .007) and near(b, d, .007) for (a, b), (c, d) in zip(o, want)), "n tells at most file + room - glow: so room as much as glows out, pairs one for each bit. From the README's own size grown to (room, all energy): %s" % [tuple(round(x, 2) for x in y) for y in o]
TESTS = [p01, p02, p03, p04, p05, p06, p07, p08, p09, p10, p11, p12, p13, p14, p15, p16, p17, p18, p19, p20, p21, p22]

MUTANTS = [("k = signs*g/(2*pi); q", "k = signs*g/pi; q"), ("a = max(m, low); top", "a = low; top"), ("3*pi*C.c**4*r*r/(8*", "3*pi*C.c**4*r*r/(4*"), ("nh*pi/6*Th/a[:, 2].sum()/3, a", "nh*pi/6*Th/a[:, 2].sum()/2, a"),
    ("return math.sqrt(L/(2*b))*HC", "return L/(2*b)*HC"), ("CH[k]*M[\"p\"]/M[k]-MOM[k]", "CH[k]*M[\"p\"]/M[k]-.1*MOM[k]"), ("APART = 2/SIZE**2", "APART = 1/SIZE**2"), ("DOOR = (8, 5)", "DOOR = (10, 5)"),
    ("(w*(E-q)*f)", "(w*(E+q)*f)"), ("math.sqrt(n*P*pi/3), math.sqrt(nh*P*pi/3)", "math.sqrt(n*P*pi/3), math.sqrt(2*nh*P*pi/3)"), ("s = np.log1p(np.exp(-y))+y*f", "s = np.log1p(np.exp(-y))"),
    ("rel = np.abs(v[:, None]-v[None, :])*", "rel = np.abs(v[:, None]+v[None, :])*"), ("h=2, a=2)                            #", "h=1, a=1)                            #"), ("one = lane(M[names[k]], T*d)", "one = lane(M[names[k]], T)"),
    ("planes=2)[1] for i in (0, 1)]; one", "planes=1)[1] for i in (0, 1)]; one"), ("a[:, 0]/a[:, 2].sum()*NB*LN2; rest", "a[:, 0]/a[:, 2].sum()*NB; rest"), ("-mu, 1)[0]*CH[k] for k in pos)", "-mu, 2)[0]*CH[k] for k in pos)"), ("en[pz < 0].sum()", "en[pz > 0].sum()"), ("QUARKS = (5, 3)", "QUARKS = (0, 3)"), ("gain = (m[:, 1].sum()-DOOR[i]*pi/12*t*t)", "gain = (m[:, 1].sum()-DOOR[i]*pi/24*t*t)")]
def run(quiet=False):
    bad = 0
    for f in TESTS:
        try: ok, msg = f()
        except Exception as x: ok, msg = False, "broke: %r" % x
        bad += not ok
        if not quiet: print(f.__name__, "ok  " if ok else "FAIL", msg)
    if not quiet: print("%d of %d pass" % (len(TESTS)-bad, len(TESTS)))
    return bad
if __name__ == "__main__":
    if "--mutants" in sys.argv:
        src = open(os.path.abspath(__file__), encoding="utf-8").read(); head, tail = src.split("\nMUTANTS = ", 1); caught = 0; assert run(True) == 0, "the whole copy has to pass first"
        for j, (old, new) in enumerate(MUTANTS):
            assert head.count(old) == 1, (j, old, head.count(old)); ns = {"__name__": "broken", "__file__": __file__}
            exec(compile(head.replace(old, new)+"\nMUTANTS = "+tail, "broken", "exec"), ns); b = ns["run"](True); caught += b > 0; print("broken copy %d: %s (%d checks fail)" % (j+1, "caught" if b else "MISSED", b))
        print("%d of %d caught" % (caught, len(MUTANTS))); sys.exit(caught != len(MUTANTS))
    if "--words" in sys.argv:                                                # columns of a words row: kind, file, old, new, why, whose, flag
        d = sys.argv[sys.argv.index("--words")+1]; rows = [x.rstrip("\n").split("\t") for x in open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "WHOLEPROTONS-1067.tsv"), encoding="utf-8")]
        rows = [x for x in rows if x[0] == "words"]; n = 0; text = {}
        for x in rows:
            t = text.setdefault(x[1], open(os.path.join(d, x[1]), encoding="utf-8").read()); k = t.count(x[2]); n += k == 1; text[x[1]] = t.replace(x[2], x[3]); print(x[1], k, x[2][:60])
        print("%d of %d old texts stand once, one after another too" % (n, len(rows))); sys.exit(n != len(rows))
    if "--table" in sys.argv:
        for names in (("e",), ("e", "mu"), EP, EMP, EMP+("n",), ALL, ("e", "p", "d", "t", "h", "a")):
            print("%-14s" % " ".join(names), "  ".join("%.3f E at heat %.2f GeV" % (feed(names, i)[1], feed(names, i)[0]) for i in (0, 1)))
        sys.exit(0)
    sys.exit(run() > 0)
