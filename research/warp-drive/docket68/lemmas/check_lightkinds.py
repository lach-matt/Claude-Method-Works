#!/usr/bin/env python3.11
"""Second reader's own sums on LIGHTKINDS-1033 (item 1033). Own code; numpy and scipy.
--selftest (k01 to k17) | --mutants (broken copies, all to be caught) | no flag: the numbers.
Pairs: l = 0.667 nm, an example; 10.607 um. Body: 2.5e28 bits. Units in the wave sums: the radius of the ball is 1."""
import csv, glob, math, os, re, sys
import numpy as np
import scipy.special as sp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = (glob.glob("/home/user/*/research/warp-drive/docket68") or [HERE])[0]
c, hbar, G, e_ = 2.99792458e8, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
me, mmu, mp, alpha = 0.51099895e-3, 0.1056583755, 0.93827209, 1/137.035999       # GeV
ELL, N = (0.667e-9, 10.607e-6), 2.5e28

def radius(n, ell):                        # face 2 pi^2 r^3 = 4 n ln2 l5^3
    l53 = hbar*G*ell/c**3
    return (4*n*math.log(2)*l53/(2*math.pi**2))**(1/3)
def energy(n, ell): return 3*math.pi*c**4*radius(n, ell)**2/(8*G*ell)
def unit(n, ell): return hbar*c/radius(n, ell)/e_/1e9          # GeV: one over the radius, as a quantum

# ---- light kept to a plane, even all round: how hard must it be to lie within a ball of radius 1 at one instant?
def grid(top=36, n=130, nr=90):
    x, w = np.polynomial.legendre.leggauss(n); k = (x+1)*top/2; wk = w*top/2
    x, w = np.polynomial.legendre.leggauss(nr); return k, wk, (x+1)/2, w/2
k_, wk_, r_, wr_ = grid()
def ball(l):                               # share of a spectrum's energy inside the ball, for waves of order l
    F = np.sqrt(2/np.pi)*np.outer(k_, r_)*sp.spherical_jn(l, np.outer(k_, r_))*np.sqrt(np.outer(wk_, wr_)); return F@F.T
B = {l: ball(l) for l in range(5)}
def magnetic(l): return B[l]
def electric(l): return ((l+1)*B[l-1]+l*B[l+1])/(2*l+1)
LIGHT1 = (magnetic(1)+electric(1))/2       # lowest light there is, phase left open: half its energy is electric, half magnetic
def state(M, mu):                          # the spectrum with the least mean energy for its share inside
    a = np.linalg.eigh(-np.diag(k_)+mu*M)[1][:, -1]
    return 1-a@M@a, float(np.sum(a*a*k_)), a
def least(M, out):                         # mean quantum (weighted by energy), in units of one over the radius
    return state(M, math.exp(brentq(lambda s: math.log(state(M, math.exp(s))[0]/out), 0, 14)))[1]
def most(M, km):                           # the most that can be inside for a mean quantum km
    return 1-state(M, math.exp(brentq(lambda s: state(M, math.exp(s))[1]-km, -1, 14)))[0]
PROVED = 2.0                               # READ 1110.2415, eq. 5 and 13: <r^2> * (mean k) * (rms k) >= 4, so k >= 2 if all lies within 1
def spread_test(out):                      # my own best states against that theorem
    a = state(LIGHT1, math.exp(brentq(lambda s: math.log(state(LIGHT1, math.exp(s))[0]/out), 0, 14)))[2]
    R, n = 20, 1500; rr = (np.arange(n)+.5)*R/n; amp = a*np.sqrt(wk_)*k_; s = t = 0
    for l, w in ((1, .5), (0, 1/3), (2, 1/6)):
        f = np.sqrt(2/np.pi)*(amp@sp.spherical_jn(l, np.outer(k_, rr)))*rr; s += w*np.sum(f*f*rr*rr); t += w*np.sum(f*f)
    q = np.sum(a*a/k_); return s/t/q*math.sqrt(np.sum(a*a*k_)/q)

def pair_from(q, aim=1.0): return aim*q/me                     # radii out where two rays aimed within `aim` make electrons: E*angle = 2m
def soup(n, ell):                                              # warmth, GeV, if all of E stood loose in a ball of the hole's radius
    u = energy(n, ell)/(4/3*math.pi*radius(n, ell)**3)/e_/1e9*(hbar*c/e_/1e9)**3
    return (u/(math.pi**2/30*106.75))**.25
def pushed(m): return 9/4*m/alpha                              # where the light of a charge pushed across lines fades, GeV
def two_body(m, x=0.0): return (4*m*m-x*x)/(4*m)               # a thing and its opposite at rest: one quantum and a rest x
def gamma_up_to(ell, q=1e-4): return N*(least1*unit(N, ell)/q)**3      # bits up to which the flash is over 0.1 MeV a quantum
least1 = least(LIGHT1, 0.01)
MAKERS = {  # GeV: the hardest by law, the hardest seen, source
 "quick electron on soft light": (math.inf, 1.1e6, "READ 2111.06545, abstract"),
 "quarks knocked at each other": (math.inf, 2500., "READ 1908.02746, p. 6, 20"),
 "neutral pions falling apart in flight": (math.inf, 5000., "READ 1703.07678, p. 2 (nine in ten from pions), 19 (bins to 6 TeV)"),
 "quick electron that a core stops": (math.inf, 100., "READ hep-ph/0311063, p. 4, 7: electrons of 149 to 287 GeV"),
 "electron and its opposite, quick, head on": (math.inf, 94.5, "READ hep-ex/9907064, p. 1"),
 "the Higgs's quantum falling apart": (math.inf, 63., "READ 1207.7214, abstract: 126.0 GeV into two"),
 "charge led along bent lines of dead stars": (math.inf, 0.96, "READ 1305.4385, 1503.04060, abstracts: to a few GeV, by a model"),
 "heat": (math.inf, .8, "READ 1509.07324, abstract"),
 "a horizon": (math.inf, 0., "seen for sound: READ 1809.00913"),
 "a pole that moves, or meets its opposite": (math.inf, 0., "none seen"),
 "room that changes unevenly; two of gravity's waves that meet": (math.inf, 0., "deduced"),
 "a proton pushed across lines": (pushed(mp), 0., "READ astro-ph/0003159, p. 13: 0.3 TeV"),
 "an electron pushed across lines": (pushed(me), .1, "READ 1011.3855, astro-ph/0003159, p. 13: 0.160 GeV"),
 "a proton and its opposite at rest": (two_body(mp), .93, "exact"),
}
def rd(f): return open(os.path.join(D68, f), encoding="utf-8").read()
def words():
    p = os.path.join(os.path.dirname(HERE), "WORDS-1033-R.tsv")
    with open(p, encoding="utf-8") as h: return [x.rstrip("\n").split("\t") for x in h][1:]
def un(s): return s.replace("⏎", "\n").replace("⇥", "\t")
TABLE_ROWS = None

def selftest(quiet=False, text=True):
    bad = []
    def t(i, ok, what):
        if not ok: bad.append(i)
        if not quiet: print("ok  " if ok else "FAIL", i, what)
    near = lambda a, b, tol: abs(a/b-1) < tol
    u = [unit(N, l) for l in ELL]
    t("k01", near(radius(N, ELL[0]), 8.49e-18, .003) and near(radius(N, ELL[1]), 2.135e-16, .003) and near(energy(N, ELL[0]), 1.541e19, .003), "radius, energy")
    t("k02", near(u[0], 23.24, .003) and near(u[1], .924, .003), "one over the radius: %.1f; %.3f GeV, the old colour is that" % tuple(u))
    a = [least(LIGHT1, x) for x in (.1, .01, .001)]
    t("k03", near(a[0], 3.32, .02) and near(a[1], 4.62, .02) and near(a[2], 5.57, .03), "least mean quantum, 1 in 10, 100, 1000 outside: %.2f %.2f %.2f over the radius" % tuple(a))
    t("k04", near(a[1]*u[0], 107, .03) and near(a[1]*u[1], 4.27, .03), "so at the very least 0.11 TeV; 4.3 GeV")
    t("k05", near(3*a[1], math.sqrt(2)/.1, .03), "the page's 0.33 TeV; 13 GeV is 99 in 100 within a THIRD of the radius, and no least")
    b = most(LIGHT1, 1.035)
    t("k06", near(b, .308, .02), "light of the old colour: at the most %.2f of it within the radius at any instant" % b)
    price = min(y/most(LIGHT1, 1.035*math.sqrt(y)) for y in np.linspace(1, 9, 9))
    t("k07", 3.1 < price < 3.4, "so the old colour would do for %.1f E, not for 1.01" % price)
    w = [spread_test(x) for x in (.1, .01)]
    t("k08", min(w) >= 4 and a[2] > PROVED > 1.035, "my best states obey print's theorem; by it alone %.0f; %.1f GeV" % (PROVED*u[0], PROVED*u[1]))
    t("k09", near(least(magnetic(1), .01), 3.75, .02) and least(magnetic(2), .01) > least(magnetic(1), .01), "phase tuned, 3.75; higher orders need more")
    t("k10", near(pair_from(20*math.pi*u[0]), 2.9e6, .03) and near(pair_from(20*math.pi*u[1]), 1.1e5, .05) and near(soup(N, ELL[0]), 5.3e7, .1), "pairs from 3e6; 1e5 radii; a soup at the radius would have %.0e; %.0e GeV" % (soup(N, ELL[0]), soup(N, ELL[1])))
    t("k11", soup(N, ELL[1]) > 5900 and 2*20*math.pi*u[0] < 5900, "single quanta stay under 5.9 TeV, the soup near the hole doesn't")
    t("k12", near(pushed(me), .158, .01) and near(pushed(mp), 289.5, .01) and near(pushed(mmu), 32.6, .01), "pushed across lines: electron 0.16, muon 33, proton 290 GeV: no «no» for 0.95, 24, 58")
    t("k13", two_body(mp) == mp and all(two_body(mp, x) < mp for x in (.1, .135, 1.)) and near(.952/mp, 1.0146, .001) and near(1.035*u[1]/mp, 1.0197, .001), "a proton and its opposite at rest: 0.938 at the most; the old colour is 1.5 (0.952) or 2 in 100 (0.957) over")
    g = [0.95, 24., 58., 1460.]
    law = [sum(m[0] >= q for m in MAKERS.values()) for q in g]; seen = [sum(m[1] >= q for m in MAKERS.values()) for q in g]
    t("k14", law == [12, 12, 12, 11] and seen == [7, 6, 6, 3], "makers by law %s, seen %s" % (law, seen))
    m = [gamma_up_to(l) for l in ELL]
    t("k15", 1e42 < m[1] < 1e43 and m[0] > m[1], "gamma rays for any README up to %.0e; %.0e bits, a mountain's (%.0e kg)" % (m[0], m[1], m[1]/N*70))
    if text:
        import laterwords
        W = words(); miss = []
        for w_ in W:
            x = rd(w_[1])
            x, o_, n_ = (" ".join(y.replace("\n> ", "\n").split()) for y in (x, un(w_[2]), un(w_[3])))
            if not (laterwords.stands(w_[1], w_[3]) if w_[-1].startswith("carried") else x.count(o_) == 1 and n_ not in x): miss.append(w_[0])
        t("k16", not miss and len(W) >= 30 and all(len(w_) == 7 for w_ in W), "%d changes, each old text stands once, or the new one where it has been carried %s" % (len(W), miss))
        # the register with the changes worked in: same rows, same premises, no formal line but B4ds's moved, each row with such a word is in the table
        # (1036 has carried them: the register as it stood before is the one with its new words turned back)
        x, s = rd("ROWS-998.tsv"), rd("STATEMENT-998.md")
        for w_ in W:
            if w_[1] == "ROWS-998.tsv" and w_[-1].startswith("carried"): x = x.replace(un(w_[3]), un(w_[2]))
        R0 = [r for r in csv.reader(x.split("\n"), delimiter="\t", quoting=csv.QUOTE_NONE) if r]
        for w_ in W:
            if w_[1] == "ROWS-998.tsv": x = x.replace(un(w_[2]), un(w_[3]))
            if w_[1] == "STATEMENT-998.md": s = s.replace(un(w_[2]), un(w_[3]))
        R1 = [r for r in csv.reader(x.split("\n"), delimiter="\t", quoting=csv.QUOTE_NONE) if r]
        same = [r[0] for r in R0] == [r[0] for r in R1] and all(p[3:6] == q[3:6] for p, q in zip(R0, R1))
        moved = [p[0] for p, q in zip(R0, R1) if p[2] != q[2]]
        tab = s[s.index("The light in the theorem"):s.index("## 4. What changed")] if "The light in the theorem" in s else ""
        lack = [r[0] for r in R1 if re.search(r"\blight\b|glow|flash|free wave|\brays?\b|our wave|magnetic|smooth wave|bell-shaped|quiet sky", r[1], re.I) and not re.search(r"(?<![\w'])"+re.escape(r[0])+r"(?![\w'])", tab)]
        t("k17", same and moved == ["B4ds"] and not lack, "rows, premises and standing unmoved; formal line moved: %s; not in the small table: %s" % (moved, lack))
    if not quiet: print("selftest:", "all pass" if not bad else "FAILED "+" ".join(bad))
    return bad

MUT = [("(4*n*math.log(2)*l53","(2*n*math.log(2)*l53"), ("return 3*math.pi*c**4","return 2*math.pi*c**4"), ("def electric(l): return ((l+1)*B[l-1]+l*B[l+1])","def electric(l): return (l*B[l-1]+(l+1)*B[l+1])"),
 ("def magnetic(l): return B[l]","def magnetic(l): return B[l-1]"), ("np.sqrt(2/np.pi)*np.outer(k_, r_)*sp","np.sqrt(1/np.pi)*np.outer(k_, r_)*sp"), ("eigh(-np.diag(k_)+mu*M)","eigh(-np.diag(k_**2)+mu*M)"),
 ("PROVED = 2.0","PROVED = 1.0"), ("return aim*q/me ","return aim*q/me/2 "), ("(math.pi**2/30*106.75))**.25","(math.pi**2/30*106.75))**.5"), ("def pushed(m): return 9/4*m/alpha","def pushed(m): return 9/4*me/alpha"),
 ("return (4*m*m-x*x)/(4*m)","return (4*m*m+x*x)/(4*m)"), ("(math.inf, 94.5,","(math.inf, .5,"), ("(pushed(mp), 0.,","(pushed(me), 0.,"), ("*(least1*unit(N, ell)/q)**3","*(least1*unit(N, ell)/q)**2"), ("B = {l: ball(l)","B = {l: ball(l+1)"),
 ("hbar*c/radius(n, ell)/e_/1e9","2*math.pi*hbar*c/radius(n, ell)/e_/1e9")]
def mutants():
    src = open(os.path.abspath(__file__), encoding="utf-8").read(); head = src.split("\nMUT = [")[0]; missed = 0
    for i, (a, b) in enumerate(MUT, 1):
        assert head.count(a) == 1, (i, head.count(a), a)
        ns = {"__name__": "broken", "__file__": __file__}
        try: exec(compile(head.replace(a, b), "broken", "exec"), ns); bad = ns["selftest"](True, False)
        except Exception as x: bad = [type(x).__name__]
        print("m%02d" % i, "caught by "+" ".join(bad) if bad else "MISSED", "|", a[:60]); missed += not bad
    print("mutants:", len(MUT), "broken copies,", len(MUT)-missed, "caught"); return missed
if __name__ == "__main__":
    if "--mutants" in sys.argv: sys.exit(bool(mutants()))
    sys.exit(bool(selftest(False, "--sums" not in sys.argv)))
