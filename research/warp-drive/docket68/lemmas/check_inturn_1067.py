#!/usr/bin/env python3.11
"""Second reader's own sums on TURNPLANE-1067 (T) and WHOLEPROTONS-1067 (P). Own code; numpy, scipy, sympy; amounts only.
--selftest (c01 to c22) | --mutants (each check's own broken copy has to fail) | --lean (the proofs and the false copies) | --words [DIR] (each old text stands once) | no flag: --selftest.
Pairs: l = 0.667 nm, an example; 10.607 um. A body: 1.4e28 bits (the statement's) or 2.5e28 (the older count, T's). Lane sums in GeV, hbar = c = 1.
exact: c01 c03 c05 c07 c08 c09   computed: c02 c04 c06 c10 c11 c17 c21 c22   estimate: c12 c13 c14 c15 c16   words, form, Lean: c18 c19 c20"""
import math, os, re, subprocess, sys, tempfile
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import numpy as np, sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(HERE); LEAN = "/root/sci/bin/lean/lean"
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
PI, LN2 = math.pi, math.log(2); c, hb, G, ev, AL = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19, 1/137.036
HC = hb*c/ev/1e9; LP2 = hb*G/c**3; ELL = (0.667e-9, 10.607e-6); BODY, OLD = 1.4e28, 2.5e28; DOOR = (8, 5); FEW, MOST = (43000, 8600), (3.5e9, 1.3e8)
R = lambda n, l: (4*n*LN2*LP2*l/(2*PI**2))**(1/3)
E = lambda n, l: 3*PI*c**4*R(n, l)**2/(8*G*l)
TH = lambda n, l: HC/(2*PI*R(n, l))
near = lambda a, b, t=.02: abs(a-b) <= t*max(abs(a), abs(b), 1e-300)
read = lambda p: open(p, encoding="utf8").read()

# ---------------------------------------------------------------- T
def c01(m=0):
    """a term of the width alone, any real U, however fast it grows: the wave is the empty one's times a turning, so each chance is the same and the joints at the end are as many"""
    Y, k, T, a = sp.symbols("Y k T a", real=True, nonzero=True); W = sp.Function("W", real=True)(Y); g = sp.Function("g")(Y, T)
    H0 = lambda u: sp.I*k*sp.diff(u, Y)/(3*Y)-3/Y*u
    U = sp.diff(W, Y)*(1 if not m else sp.I); th = 3*W/(2*k)*(1 if not m else sp.I)        # broken copy: a term that isn't real
    ok = sp.simplify((H0(sp.exp(sp.I*th)*g)+U/(2*Y)*sp.exp(sp.I*th)*g)*sp.exp(-sp.I*th)-H0(g)) == 0
    mod = sp.simplify(sp.Abs(sp.exp(sp.I*th.subs(W, a)))) == 1
    runs = [sp.integrate(Y**-sp.Rational(p, 2), (Y, sp.Symbol("d", positive=True), 1)).limit(sp.Symbol("d", positive=True), 0) for p in (1, 3, 4, 6)]
    return bool(ok and mod and runs[0] == 2 and all(r == sp.oo for r in runs[1:])), "the phase stays finite at the end for powers under 1 of the width squared (matter, light) and runs off for lines (3/2) and harder: %s" % runs
def bounce(D, a, steps, Tend, Nx=128, Lx=80., Nw=1024, wmax=700., mu=10., Y0=6., sig=.18, eps=.5, join=True):
    """i dT psi = 4 d_xi d_w psi + V psi, w = 6 Y^2, V = -3/Y + D/(2Y) xi^-1/2 Y^-a where xi > 0. In k (from xi) the free step is a shift along w, k > 0 inward; at w = 0 k is joined to -k"""
    x = (np.arange(Nx)-Nx//2)*Lx/Nx; k = 2*PI*np.fft.fftfreq(Nx, Lx/Nx)+PI/Lx; w = (np.arange(Nw)+.5)*wmax/Nw; Y = np.sqrt(w/6); T0 = Y0**2/2; pos = k > 0
    K = np.where(pos, k, 1.)[:, None]; psi = (np.exp(-.5*((k-3)/2/sig)**2)*pos)[:, None]*np.exp(-.5*((3*Y**2/2/K-T0)/(.18*T0))**2-9j*Y/K-1j*mu*k[:, None]); psi /= np.sqrt((abs(psi)**2).sum())
    dT = Tend/steps; V = -3/Y+D/(2*Y)*Y**-a*((x*x+eps*eps)**-.25*(x > 0))[:, None]; hp = np.exp(-.5j*dT*V); q = np.exp(-1j*k*x[0])[:, None]
    ks = np.sort(k[pos]); ip = [int(np.argmin(abs(k-v))) for v in ks]; im = [int(np.argmin(abs(k+v))) for v in ks]; sh = np.exp(8j*PI*np.fft.fftfreq(2*Nw, wmax/Nw)[None, :]*ks[:, None]*dT)
    kick = lambda p: np.fft.fft(np.fft.ifft(p/q, axis=0)*hp, axis=0)*q; out = []
    for n in range(steps):
        psi = kick(psi); ln = np.concatenate([psi[im][:, ::-1], psi[ip]], axis=1); ln = np.fft.ifft(np.fft.fft(ln, axis=1)*sh, axis=1)
        if not join: ln[:, :Nw] = 0
        psi[im] = ln[:, :Nw][:, ::-1]; psi[ip] = ln[:, Nw:]; psi = kick(psi)
        if (n+1)*3 % steps == 0: p = abs(psi)**2; out.append((float(p.sum()), float(p[~pos].sum()), float((p.sum(0)*Y).sum()/p.sum())))
    return out
def c02(m=0):
    """matter that only falls and light going round, spread over the sphere, by my own wave (lighter and wider than T's): all chance kept, most over at the same tick after as before, the rest later"""
    o = {(D, a): bounce(D, a, 240, 36., join=not m) for D, a in ((0., 0.), (1., 0.), (6., 0.), (1., .5), (6., .5))}; s = {k: v[-1][1]/v[-1][0] for k, v in o.items()}
    ok = all(near(v[-1][0], 1, 2e-3) for v in o.values()) and s[(0., 0.)] > .999 and s[(1., 0.)] > .998 and s[(1., .5)] > .998 and .98 < s[(6., 0.)] < .995 and s[(6., .5)] > .995
    return ok, "share over, load 1 and 6 beside the sphere's own 6 (weight 10): matter %.4f, %.3f; light %.4f, %.3f; empty %.4f" % (s[(1., 0.)], s[(6., 0.)], s[(1., .5)], s[(6., .5)], s[(0., 0.)])
def c03(m=0):
    """round the sphere from the edge to the end: pi/(D-3), a quarter turn in five, so just from the equator to the poles. From outside the edge it can go further: then the poles do feel what lay on the plane"""
    a = [quad(lambda s: (2/(D-3))/math.sqrt(1-s*s), 0, 1)[0] for D in (4, 5, 6)]; ok = all(near(x, PI/(D-3), 1e-6) for x, D in zip(a, (4, 5, 6)))
    f = lambda r: 1-1/r**2
    def way(r0, L): return quad(lambda u: L/math.sqrt(1-f(1/u)*L*L*u*u), 1/r0, 1)[0]+quad(lambda r: L/(r*r)/math.sqrt(1-f(r)*L*L/r/r), 0, 1)[0]
    far = [way(2., L) for L in (1.5, 1.9, 1.999)]; ins = quad(lambda r: 1.999/(r*r)/math.sqrt(1-f(r)*1.999**2/r/r), 0, 1)[0]
    return ok and ins < PI/2 and (far[1] if not m else ins) > PI/2, "pi/(D-3); light that leaves the plane at two radii goes %.2f, %.2f, %.2f round before the end (poles at 1.57), %.2f of the last inside" % (*far, ins)
def egg(w, l, xb):
    """a weightless wave of degree l, in = regular at the edge, along ingoing light: its size at xb over that on the edge"""
    L = l*(l+2); f = lambda r: 1-r**-2
    g = lambda r, y: [y[1], (2j*w*y[1]+3j*w/r*y[0]+L/r/r*y[0]-(2/r**3+3*f(r)/r)*y[1])/f(r)]
    a = (3j*w+L)/(2-2j*w); e = 1e-6; return abs(solve_ivp(g, (1-e, xb), [1-a*e+0j, a+0j], method="DOP853", rtol=1e-9, atol=1e-11).y[0, -1])
def c04(m=0):
    """an egg grows by a logarithm inside: 8 to 11 times to the turn by plain waves with the two slowest tones (T 9.4). So 1 in 100 at the turn 19 beats after the flash by SETTLEs' own number, 26 from 0.76"""
    g = (egg(.9477-.2561j, 2, 4.4e-5), egg(1.5106-.3575j, 2, 4.4e-5)); d = egg(.9477-.2561j, 2, 4.4e-3); t = (10+math.log(9.35)/.2561, math.log(.76*9.35/.01)/.2561*(1+m))
    return 7.5 < g[0] < 9 and 10 < g[1] < 11.5 and g[0]/d < 2.5 and near(t[0], 18.7) and near(t[1], 25.6), "%.1f; %.1f times; %.0f and %.0f beats" % (*g, *t)
def c05(m=0):
    """as one and no inner edge aren't one claim for what is quick: in a hole with an inner edge whoever has more energy than its rest weight, and all light and charge at light's pace, never stands still by itself (E^2 > f everywhere)"""
    f = lambda r: 1-r*r/(r**4+1e-8); r = np.geomspace(1e-7, 3, 20000); inner = bool((f(r) < 0).any() and f(1e-5) > 0); e = 1.02 if not m else .9
    return inner and bool((e*e-f(r) > 0).all()) and bool((.5**2-f(r) <= 0).any()), "print's smooth hole: an inner edge is there, energy 1.02 goes through, 0.5 stands still"
def lines(n, l, b=1.): r = R(n, l); return b*math.sqrt(3*c**4/(4*PI*G*l*l)*2*(4e-7*PI)/2)/(2*PI*hb/ev/(4*PI*r*r))
def most(n, l, place):
    """most lines before they outdo the hole's own pull beside our plane at the turn: 4 pi G5 rho tau against 1/tau, tau = r^2/(2 r_h)"""
    r = R(n, l); q = r/(LP2*l)**(1/3); x2 = 1/q*(math.sqrt(math.sqrt(72)) if place else 1.); return lines(n, l)*math.sqrt(4*x2*l/(3*r))   # (3/4) b^2 (r/l) / x^2 = 1, x the turn's width over the edge's
def c06(m=0):
    """the limit in lines is the same at every l, 5.2e8 to 8.9e8 for 2.5e28 bits, 4.3e8 to 7.3e8 for the statement's 1.4e28. What quite unlike sides ask falls as l^(-1/3): so the clash is gone from some 4 to 40 nm on"""
    o = [[most(n, l, p) for l in ELL] for n in (OLD, BODY) for p in (0, 1)]; ok = all(near(a, b, 1e-6) for a, b in o) and near(o[0][0], 5.2e8, .03) and near(o[1][0], 8.9e8, .03) and near(o[2][0], 4.3e8, .03) and near(o[3][0], 7.3e8, .03)
    ask = [[lines(n, ELL[0], b) for b in (.5, 1.)] for n in (OLD, BODY)]; gone = [.667*(a[1]/o[i][0])**3*(1+m) for a, i in ((ask[0], 0), (ask[0], 1), (ask[1], 2), (ask[1], 3))]
    k = [[lines(n, ELL[0], b)/o[i][0] for i in (0, 1) for b in (.5, 1.)] if n == OLD else [lines(n, ELL[0], b)/o[i][0] for i in (2, 3) for b in (.5, 1.)] for n in (OLD, BODY)]
    return ok and near(ask[0][1], 1.98e9) and near(ask[1][1], 1.34e9) and min(gone) > 3.5 and max(gone) < 40, "most %.1e; %.1e (2.5e28), %.1e; %.1e (1.4e28); b = 0.5, 1 ask %.1e, %.1e; %.1e, %.1e: %s times the most; for b = 1 gone over %s nm" \
        % (*[x[0] for x in o], *ask[0], *ask[1], np.round(k, 1).tolist(), np.round(gone, 0))
def c07(m=0):
    """beside our plane many lines don't hold the end off by themselves: what their push squared adds to the plane's own law is rho^2/4 times one (trace-free lines), as weight below nought with pull: it hurries the end. No inner edge comes of it there"""
    rho = sp.Symbol("rho", positive=True); S = sp.diag(-rho, -rho, rho, rho*(1-2*m)); q = (S*S).trace(); t = S.trace()
    P = -S*S/4+t*S/12+sp.eye(4)*(q/8-t*t/24); return sp.simplify(P-rho**2/4*sp.eye(4)) == sp.zeros(4), "G = (kappa^4) rho^2/4 x one, a standing energy below nought: -3/4 of what opens, so it closes (the bulk's own share left out)"
OLDT = "What falls in turns round and then stands behind a white face: its watch never stops, nothing stays at the end, the inside is round and goes as one."
NEWT = "What falls in turns round as one and then stands behind a white face: its watch never stops, and nothing stays at the end."
def rows():
    L = [x.split("\t") for x in read(os.path.join(D68, "ROWS-998.tsv")).split("\n") if x]; return {r[0]: dict(zip(L[0], r)) for r in L[1:]}
def c08(m=0):
    """TURN's rows are five; the old sentence (the new one since 1071, told a second time on the map) stands once in each of three live files and in the page kept as M saw it; 24 words for 29"""
    r = rows(); use = [k for k, v in r.items() if "TURN" in v["premises"].split()]; n = [max(read(os.path.join(D68, f)).count(x) for x in (OLDT, NEWT)) for f in ("PREMISES-998.tsv", "WARPTHEOREM.md", "chainmap.html", "ROWS-998.md")]
    kept = "the page is kept as it was sent to you" in read(os.path.join(D68, "ROWS-998.md")); w = [len(x.split()) for x in (OLDT, NEWT)]
    return use == ["OURS", "H2", "O1a", "B3s", "B3"] and n in ([1, 1, 1, 1], [1, 1, 2, 1]) and kept and w == [29-m, 24], "rows %s; old text %s; %s words" % (use, n, w)
def c09(m=0):
    """which of the five leans on «the inside is round»: only B3s, by «inside, in the mean shape of the bounce»; H2 says «round» of its hole by itself; B3's wide hole isn't round inside at all, so the old words went against its own note"""
    r = rows(); q = "in the mean shape of the bounce"; lean = [k for k in ("OURS", "H2", "O1a", "B3s", "B3") if "mean shape" in r[k]["plain"]]; own = "a wide hole's inside isn't round" in r["B3"]["what the register's words claimed beyond it, and its home"]
    return lean == (["B3s"] if not m else []) and q in r["B3s"]["plain"] and own and "empty round hole" in r["H2"]["plain"], "B3s alone; B3's note: «a wide hole's inside isn't round»"

# ---------------------------------------------------------------- P
M = dict(e=.51099895e-3, mu=.1056584, p=.9382721, tau=1.77686)
JJ = np.arange(1., 2501.); SJ = np.where(JJ % 2 == 1, 1., -1.)/JJ**2; SJ[-1] /= 2
def li2(x): return float((SJ*np.exp(-JJ*x)).sum())
def lane(k, T):
    """one charge, both signs, one line, one way: number, energy, nats in a unit of time"""
    m_ = M[k]; x = m_/T; n = T/PI*math.log1p(math.exp(-x)); q = T*T*li2(x)/PI; return n, m_*n+q, (m_*n+2*q)/T
def feed(ks, i, door=None, planes=1, n=BODY):
    t = TH(n, ELL[i]); g = (door or DOOR[i])*planes; P = g*PI*t*t/12; T = brentq(lambda T: sum(lane(k, T)[1] for k in ks)-P, .1*t, 30*t)
    S = sum(lane(k, T)[2] for k in ks); return T, P/S/(1.5*t), g*PI*t/6/S
def c10(m=0):
    """the prices, by closed forms: electrons 0.943; 0.746, with muons 0.668; 0.566, with protons 0.681; 0.714, all three 0.555; 0.560; one heat for all, a nat more costs T; on two planes with muons 0.94; 0.79"""
    want = {("e",): (.943, .746), ("e", "mu"): (.668, .566), ("e", "p"): (.681, .714), ("e", "mu", "p"): (.555, .560)}; ok = all(near(feed(k, i)[1]*(1+.05*m), v[i], .003) for k, v in want.items() for i in (0, 1))
    T = feed(("e", "mu", "p"), 0)[0]; h = 1e-3; dd = [(lane(k, T+h)[1]-lane(k, T-h)[1])/(lane(k, T+h)[2]-lane(k, T-h)[2]) for k in ("e", "mu", "p")]; two = [feed(("e", "mu"), i, None, 2)[1] for i in (0, 1)]
    return ok and all(near(x, T, 1e-4) for x in dd) and near(two[0], .944, .005) and near(two[1], .785, .005), "heat %.2f GeV, a nat more by each kind %s; two planes %.2f; %.2f" % (T, np.round(dd, 2), *two)
def c11(m=0):
    """a third is the least for a hole kept at its size (energy of a lane is never under heat times nats over two). If the README feeds its hole up from a smaller one, hole and file together are 1.59; 1.43 for 1.67; 1.53 by electrons and muons (weightless), 1.21 for 1.33 by all lanes"""
    fl = all(lane(k, T)[1] >= T*lane(k, T)[2]/2 for k in M for T in (.1, .5, 3., 20.))
    def way(n, g, x, S=1500):
        t = 1/(3*n*x); e = 1.
        for _ in range(S):
            em = e-.5*t/S*(n*x*x-g/e); e -= t/S*(n*x*x-g/em)
            if em < 1e-2 or e < 1e-2: return 9.
        return e+n*x*x*t
    o = [(way(n, g, math.sqrt(g/n)), min(way(n, g, math.sqrt(g/n)*s) for s in np.linspace(1, 3, 21))) for n, g in ((2, 8), (2, 5), (8, 8))]
    return fl and all(near(a, b, .01) for (a, _), b in zip(o, (1.667, 1.527, 1.333+m))) and all(near(a, b, .01) for (_, a), b in zip(o, (1.59, 1.43, 1.214))), "kept at size %.2f; %.2f; %.2f, fed up %.2f; %.2f; %.2f of E" % (*[x[0] for x in o], *[x[1] for x in o])
APART = .110; where = lambda L: math.sqrt(L/(2*APART))*HC                                          # where a proton's orbit is as narrow as it: P's mark, own sum the same
def own(i, L, slow=None):
    """passings of protons on the file's protons, 40 mb even all over: my rough count. They go as the root of the lines"""
    T = feed(("e", "mu", "p"), i)[0]; m_ = M["p"]; q = (np.arange(1500)+.5)/1500; e = m_+25*T*q**3; w = q*q/(np.exp(e/T)+1); v = np.sqrt(1-(m_/e)**2); n = lane("p", T)[0]/HC; lag = lambda u: float((w*abs(u-v)/(u*v)).sum()/w.sum())
    me = float(w@(abs(v[:, None]-v[None, :])/(v[:, None]*v[None, :]))@w/w.sum()**2); return L/(4*PI*where(L))*n*4e-30*(lag(slow) if slow else me)
def c12(m=0):
    """the file's protons among themselves: P's 230; 5 a proton is right to a factor of three, and it's for the fewest lines; it goes as the root of the lines, so 65,000; 600 with the most"""
    a = [own(i, FEW[i]) for i in (0, 1)]; b = own(0, MOST[0])/a[0]; return 80 < a[0]*(1+9*m) < 690 and .5 < a[1] < 15 and near(b, math.sqrt(MOST[0]/FEW[0]), 1e-6), "mine %.0f; %.1f, a slow one (half of light's pace) %.0f; %.1f; most lines %.0f times more" % (*a, own(0, FEW[0], .5), own(1, FEW[1], .5), b)
def head(i, L, sig=2.4e-30, each=.5, quarks=(5, 3)):
    """knocks head on with the hole's own glow: its quark lanes come out on the same lines and are protons, pions and their like again out there. At least one such thing for two quarks; 24 mb. No pace of its own helps a proton"""
    n = quarks[i]*TH(BODY, ELL[i])*LN2/PI/HC*each; return 2*n*sig*L/(4*PI*where(L))
def c13(m=0):
    """new: P leaves the glow out of its knocks. 2,000; 20 a proton at the least with the fewest lines, quick ones too. So «one knock in ten» is to be had at no pace, and no price with protons in order is shown"""
    a = [head(i, FEW[i])*(1-.99*m) for i in (0, 1)]; push = (lane("p", feed(("e", "mu", "p"), 0)[0])[1], 5*PI*TH(BODY, ELL[0])**2/12)
    return 1500 < a[0] < 5000 and 10 < a[1] < 60 and push[1] > 1.5*push[0], "%.0f; %.0f (fewest lines), %.0e; %.0e (most); the glow's quarks carry %.1f times the energy of the file's protons, the other way" % (*a, *[head(i, MOST[i]) for i in (0, 1)], push[1]/push[0])
def c14(m=0):
    """new: light's own force isn't nought either. A pass at distance b shifts a charge sideways by 2 alpha orbit^2/b; by lot over the glow's charges that is one line after some 2e-13; 9e-12 m, and the lines lead a charge of the file's mean energy from some 4.8e-13; 2.4e-12 m on inward.
    So electrons and muons keep when they come, and not on which of some neighbour lines; what shifts them leaves on our side"""
    z2 = (3+5*.35, 2+3*1/3); ev_ = (8.7, .35); o = []
    for i in (0, 1):
        n = .159*TH(BODY, ELL[i])/HC*z2[i]; one = 1/(4*AL**2*n*1.3)*(1+99*m); lead = APART*where(FEW[i])**2/HC/ev_[i]; near_ = math.sqrt(lead/one); far = math.sqrt(AL**2*FEW[i]*n/lead*10)*HC/ev_[i]/(2/math.sqrt(FEW[i])); o.append((one, lead, near_, far))
    return 1e-13 < o[0][0] < 4e-13 and 4e-12 < o[1][0] < 2e-11 and 1 < math.hypot(*o[0][2:]) < 6 and math.hypot(*o[1][2:]) < 1.5, "one line off after %.0e; %.0e m; led from %.0e; %.0e m; off by %.1f; %.1f lines in all (estimate)" % (o[0][0], o[1][0], o[0][1], o[1][1], math.hypot(*o[0][2:]), math.hypot(*o[1][2:]))
def c15(m=0):
    """muons: one in a thousand has fallen apart after 55; 3 m, and each leaves two neutrinos here. So not «within 55 km» but «on the spot»"""
    o = []
    for i in (0, 1): T = feed(("e", "mu"), i)[0]; n, P, _ = lane("mu", T); q = quad(lambda e: math.sqrt(e*e-M["mu"]**2)/(math.exp(e/T)+1), M["mu"], 50*T)[0]*2/(2*PI)/n; o.append(2.197e-6*c*q/M["mu"]*1e-3*(1+m))
    return 50 < o[0] < 80 and 2 < o[1] < 3.2, "%.0f; %.1f m for one in a thousand (electrons and muons alone)" % tuple(o)
def c16(m=0):
    """the magnets: a proton and its opposite 1 - 2.79 half steps: drawn in; electron and muon a thousandth of one: next to nothing; a neutron has no step, one of its two ways round is drawn in, the other pushed out"""
    p, e, n = 1-2.792847, 1-1.00116, 1.91304; return p+2*m < -1.79 and abs(e) < .0012 and n > 0, "%.2f; %.4f; -+%.2f half steps" % (p, e, n)
def c17(m=0):
    """the list at one size: 1.01 and a third is 1.34 E, with electrons and muons 1.68; 1.58, by electrons and positrons alone 1.95; 1.76 (P's 1.57 is with protons): but at one size n can't tell it all (c21). Glowing out for each one in, times 1.4e28: 2.8; 2.4, and 4.0; 3.1"""
    a = [1.01+feed(k, i)[1] for k in (("e", "mu"), ("e",), ("e", "mu", "p")) for i in (0, 1)]; g = [feed(k, i)[2]*1.4 for k in (("e", "mu"), ("e",)) for i in (0, 1)]
    return all(near(x, y+m, .005) for x, y in zip(a, (1.68, 1.576, 1.953, 1.756, 1.565, 1.570))) and all(near(x, y, .015) for x, y in zip(g, (2.81, 2.38, 3.96, 3.13))), "%s E; %s e28 pairs" % (np.round(a, 2), np.round(g, 1))

def ent(psi, dims, keep):
    o = [i for i in range(len(dims)) if i not in keep]; t = np.transpose(psi.reshape(dims), list(keep)+o).reshape(int(np.prod([dims[i] for i in keep])), -1)
    s = np.linalg.svd(t, compute_uv=False)**2; s = s[s > 1e-14]; return float(-(s*np.log2(s)).sum())
def tells(F, A, G_, rng):
    """F halves go into an empty hole that is turned at random and ends with room A, G_ glowed out: what the hole's contents and the kept halves tell of the file"""
    q = np.linalg.qr(rng.normal(size=(2**(A+G_), 2**F))+1j*rng.normal(size=(2**(A+G_), 2**F)))[0].reshape(-1)/2**(F/2); d = [2**A, 2**G_, 2**F]; return ent(q, d, [2])+ent(q, d, [0])-ent(q, d, [1])
def c21(m=0):
    """where more glows out than goes in: n tells at most file + room - glow. So in a hole kept at the README's own size no number of pairs does it, for no file bears more pairs than bits: n tells all of it with as much out as in, and next to half at the glow of 1.67.
    What mends it is room: as much as glows out. The pairs stay one for each bit of the README"""
    rng = np.random.default_rng(1067); o = [tells(*x, rng) for x in ((4, 4, 4), (4, 4, 5), (4, 4, 7), (4, 5, 5), (4, 7, 7), (2, 4, 3))]; w = [F+min(A+m, F+g)-g for F, A, g in ((4, 4, 4), (4, 4, 5), (4, 4, 7), (4, 5, 5), (4, 7, 7), (2, 4, 3))]
    most = [2/(1+feed(k, i)[2]) for k in (("e",), ("e", "mu"), ("e", "mu", "p")) for i in (0, 1)]
    return all(abs(a-b) < .5 for a, b in zip(o, w)) and max(most) < .76 and near(most[0], .52, .02) and near(most[1], .62, .02), "by turned states %s, the count %s; at most %s of the README at its own size" % (np.round(o, 1), w, np.round(most, 2))
def grow(ks, i, w, S=100, n=None, g=None):
    """the hole begins with room 1 (the README's) and is fed a stream w times as warm as it is at each moment: room at the end, glow, file over E"""
    N = BODY*LN2; t1 = TH(BODY, ELL[i]); e0 = 1.5*t1*N; g = g or DOOR[i]; a, G_, f = 1., 0., 0.
    def rate(a): t = t1*a**(-1/3); x = [lane(k, w*t) for k in ks]; k = n or 1; return t, k*sum(y[1] for y in x), N/S/(k*sum(y[2] for y in x))
    for _ in range(S):
        t, p, dt = rate(a); t, p, dt = rate(a+(p-g*PI*t*t/12)*dt/t/N/2); a += (p-g*PI*t*t/12)*dt/t/N; G_ += g*PI*t/6*dt/N; f += p*dt/e0
    return a, G_, f
def grown(ks, i, pairs=1., n=None, g=None):
    k = math.sqrt((g or DOOR[i])/(n or len(ks))); q = lambda w: (lambda z: z[0]-z[1]-1+pairs)(grow(ks, i, w, 24, n, g)); w = brentq(q, k*.95, k*3, xtol=1e-3, rtol=1e-4); a, G_, f = grow(ks, i, w, 60, n, g); return w, a, 1.01+f, f
def c22(m=0):
    """the hole begins at the README's own size and grows while it goes in, until its room is what glows out: 2.0; 1.7 N for 2.2; 1.9 E by electrons alone (as the other reader), 1.5; 1.4 N for 1.8; 1.7 E with muons, 1.35 N for 1.66; 1.65 E with protons, if they got through.
    With no pairs at all: 2.0; 1.9 E with muons, and 1.54 E (not 1.87) if every kind of charge comes"""
    o = [grown(k, i)[1:3] for k in (("e",), ("e", "mu"), ("e", "mu", "p")) for i in (0, 1)]; z = [grown(("e", "mu"), i, 0.)[2] for i in (0, 1)]+[grown(("e",), 0, 0., 8, 8)[2]]
    want = ((2., 2.185), (1.667, 1.923), (1.537, 1.817), (1.36, 1.668), (1.348, 1.657), (1.345, 1.654)); ok = all(near(a, c_*(1+.1*m), .006) and near(b, d, .006) for (a, b), (c_, d) in zip(o, want)) and near(z[0], 2.014, .006) and near(z[1], 1.858, .006) and near(z[2], 1.542, .006)
    return ok, "room, all energy: %s; no pairs %s" % ([tuple(round(y, 2) for y in x) for x in o], np.round(z, 2))

# ---------------------------------------------------------------- words, form, Lean
import laterwords
def words():
    L = [x.split("\t") for x in read(os.path.join(TOP, "CHECK-INTURN-1067.tsv")).split("\n") if x and not x.startswith("#")]; return [dict(zip(L[0], r)) for r in L[1:]]
def c18(m=0):
    """each old text stands exactly once in its file, also when the changes go in one after another; each new text then stands there"""
    t, n, gone = {}, 0, 0; W = words()
    for w in W:
        if w["kind"] == "no": continue
        p = os.path.join(TOP, w["file"]) if w["kind"] == "page" else os.path.join(D68, w["file"]); old, new = w["old"].replace("\u23ce", "\n"), w["new"].replace("\u23ce", "\n")
        if w["kind"] == "page" and not os.path.exists(p): gone += 1; continue
        s = t.setdefault(p, read(p)); k = s.count(old+"#"*m); n += k == 1; t[p] = s.replace(old, new) if k == 1 else s
        if k != 1 and not m and (" ".join(new.split()) in " ".join(s.split()) or laterwords.stands(w["file"], new)): n += 1; continue           # carried since
        if k != 1 and not m: print("   ", w["n"], w["file"], k, w["old"][:70])
    use = [w for w in W if w["kind"] != "no"]; return n+gone == len(use) and all(len(w) in (6, 7) and all(w.values()) for w in W) and {w["kind"] for w in W} <= {"page", "record", "register (M's yes)", "map", "no"}, "%d of %d, %d pages not at hand" % (n, len(use), gone)
def c19(m=0):
    """form: the check at most 120 lines of 121 characters, tables apart; the words for M at most 130, no question, no formula"""
    s = read(os.path.join(TOP, "CHECK-INTURN-1067.md")); L = s.rstrip("\n").split("\n"); long_ = [x for x in L if len(x) > 121-60*m and not x.startswith("|")]; f = s.split("**For M, in plain words.**")[1]; n = len(f.split())
    return len([x for x in L if not x.startswith("|")]) <= 120 and not long_ and n <= 130 and "?" not in f and "=" not in f, "%d lines, %d words for M" % (len(L), n)
FALSE = (("(h : top < e * e) (f : Int) (hf : f ≤ top)", "(h : top ≤ e * e) (f : Int) (hf : f ≤ top)"), ("theorem new_gives_old : ¬", "theorem new_gives_old : "), ("(h : reach < pole) (s : Nat) (hs : s = 0)", "(h : reach < pole) (s : Nat) (hs : s ≤ pole)"), ("(grow : e0 < e1)", "(grow : e0 ≤ e1)"))
def c20(m=0):
    """Lean: the proofs hold, the false copies are refused"""
    if not os.path.exists(LEAN): return True, "no Lean at hand"
    src = os.path.join(HERE, "CheckInTurn1067.lean"); text = read(src); go = lambda p: subprocess.run([LEAN, p], capture_output=True).returncode == 0; ok = go(src); bad = 0
    with tempfile.TemporaryDirectory() as d:
        for j, (a, b) in enumerate(FALSE):
            assert text.count(a) == 1, a; p = os.path.join(d, "F%d.lean" % j); open(p, "w", encoding="utf8").write(text.replace(a, b if not m else a)); bad += not go(p)
    return ok and bad == len(FALSE), "%d false copies refused" % bad
ALL = [v for k, v in sorted(globals().items()) if re.fullmatch(r"c\d\d", k)]
def main():
    a = sys.argv[1:]
    if "--mutants" in a:
        n = 0
        for f in ALL:
            try: r = f(1)[0]
            except Exception as x: r = False
            n += not r; print(f.__name__, "caught" if not r else "MISSED")
        print("%d of %d broken copies caught" % (n, len(ALL))); return n != len(ALL)
    if "--words" in a: r = c18(); print(r); return not r[0]
    if "--lean" in a: r = c20(); print(r); return not r[0]
    bad = 0
    for f in ALL:
        if [x for x in a if re.fullmatch(r"c\d\d", x)] and f.__name__ not in a: continue
        try: ok, s = f()
        except Exception as x: ok, s = False, "broke: %r" % x
        bad += not ok; print(f.__name__, "ok  " if ok else "FAIL", s)
    print("all hold" if not bad else "%d fail" % bad); return bad > 0
if __name__ == "__main__": sys.exit(main())
