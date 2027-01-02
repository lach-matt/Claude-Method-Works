#!/usr/bin/env python3
"""check_flash_1090.py -- second reader of FLASH-1090.md (item 1090). Own code; own0.py ran before the page was opened.
Pairs: l = 0.667 nm, an example; 10.607 um. SI units. r, E: radius, weight of the lightest round hole with that room.
No flag: the checks (q01 to q16). --mutants: broken copies, each to be caught. --places: my sorted list of the words'
places. --start: how wide slow stuff may begin. One process, one thread, seconds. Reads docket68, writes nothing."""
import itertools, math as m, os, re, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
from scipy.special import spherical_jn
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..") + os.sep
HERE = os.path.dirname(os.path.abspath(__file__))
c, hb, G, eV = 2.99792458e8, 1.054571817e-34, 6.67430e-11, 1.602176634e-19
ELL, N, TH, pi, ln2 = (0.667e-9, 10.607e-6), 1.4e28, 1.4e25, m.pi, m.log(2)
K0 = dict(power=3, loss=.004, lobe=1, barrier=1, spin=1.5, old=1, kept=.991, drop=0, heat=3, ways=3)
near = lambda a, b, t=.02: abs(a/b-1) < t
def hole(n, l, K=K0):
    r = (2*hb*G/c**3*l*N*ln2/pi**2)**(1/3)*(n/N)**(1/K['power'])
    w = 3*pi*c**4*r*r/(8*G*l); return r, w
CH = []
def q(f): CH.append(f); return f
@q
def q01(K):
    """the holes: 7.0e-18; 1.76e-16 m, 1.05e19; 4.16e17 J; for a thousandth a tenth as wide, a hundredth as heavy"""
    a = [hole(N, l, K) for l in ELL]; b = [hole(TH, l, K) for l in ELL]
    ok = near(a[0][0], 7.0e-18) and near(a[1][0], 1.76e-16) and near(a[0][1], 1.05e19) and near(a[1][1], 4.16e17)
    ok = ok and all(near(y[0]/x[0], .1, 1e-6) and near(y[1]/x[1], .01, 1e-6) for x, y in zip(a, b))
    return ok, "%.3g; %.3g m, %.3g; %.3g J, %.3g; %.3g kg" % (a[0][0], a[1][0], a[0][1], a[1][1], a[0][1]/c**2,
        a[1][1]/c**2)
@q
def q02(K):
    """the page's row of the flash: J, kg, aim, s, W, both sizes"""
    o = []
    for n in (N, TH):
        for l in ELL:
            r, w = hole(n, l, K); e = 1.01*w; o += [e, e/c**2, .6*r, 2*r/c, e*c/2/r]
    page = [1.06e19, 118, 4.2e-18, 4.7e-26, 2.3e44, 4.2e17, 4.7, 1.06e-16, 1.2e-24, 3.6e41, 1.06e17, 1.18, 4.2e-19,
            4.7e-27, 2.3e43, 4.2e15, .047, 1.06e-17, 1.2e-25, 3.6e40]
    return all(near(x, y, .03) for x, y in zip(o, page)), "20 numbers of part 2"
@q
def q03(K):
    """1.01 E and an aim of 0.6 r don't go together: 0.991 stays in (record), so 1.01 leaves 1.4 in 1,000 of the room to
    spare; the 0.4 in 100 that come back at 0.62 r take more. 1.02 does it"""
    f = lambda e, lost: (e*K['kept']*(1-lost))**1.5
    v = f(1.01, 0), f(1.01, K['loss']), f(1.02, K['loss'])
    return v[0] > 1 and v[1] < 1 < v[2], "room: straight %.4f; at 0.6 r %.4f; with 1.02 %.4f" % v
_E = {}
def softest(lobe=1, n=14):
    """least energy for each quantum, hbar c/r, all within r at one instant; waves r^L P_n(2r^2-1), colours
    j_(L+2n+1)(k)/k"""
    if lobe not in _E:
        k = np.linspace(1e-6, 3000, 900001); J = np.array([spherical_jn(lobe+2*i+1, k)/k for i in range(n)])
        B = 2/pi*(J*k)@J.T*(k[1]-k[0]); A = np.diag([1/(4*i+2*lobe+3) for i in range(n)])
        _E[lobe] = 1/max(np.linalg.eigvals(np.linalg.solve(A, B)).real)
    return _E[lobe]
@q
def q04(K):
    """the least quantum, a third road: 3.45 hbar c/r; 97; 3.9 GeV. The softest is the ring field: for the other kind of
    light energy over number is <k^2>/<k> of a ring field g, and <k^2>/<k> >= <k> >= 1/<1/k>"""
    x = softest(K['lobe']); u = [hb*c/hole(N, l, K)[0]/eV/1e9 for l in ELL]; y = softest(2) if K['lobe'] == 1 else 0
    ok = near(x, 3.4535, .001) and y > x and near(x*u[0], 97, .01) and near(x*u[1], 3.9, .01)
    return ok, "%.4f; two lobes %.2f; %.3g; %.3g GeV" % (x, y, x*u[0], x*u[1])
@q
def q05(K):
    """the record's 0.1 TeV; 4 GeV is another rule on another hole: 4.62 on the energy's mean, 99 in 100, 2.5e28 bits.
    That rule at 1.4e28 bits: 0.13 TeV; 5.2 GeV"""
    f = lambda n: [4.62*hb*c/hole(n, l, K)[0]/eV/1e9 for l in ELL]; v = (*f(2.5e28), *f(N))
    return all(near(x, y) for x, y in zip(v, (107, 4.27, 130, 5.2))), "%.0f; %.2f, and %.0f; %.2f GeV" % v
def reach(beta, K=K0):
    """greatest aim, in r, at which a hole that is there catches what comes from far off with pace beta c, by barrier"""
    p = beta/m.sqrt(1-beta**2); E2 = 1+p*p; u = np.linspace(1e-9, 1, 200001)
    def caught(b): L2 = (p*b)**2; return np.max((1-K['barrier']*u)*(1+L2*u)) <= E2*(1+1e-13)
    lo, hi = .5, 10/beta
    for _ in range(60): z = (lo+hi)/2; lo, hi = (z, hi) if caught(z) else (lo, z)
    return lo
@q
def q06(K):
    """one rule for every pace: caught if aimed in r (1 + c/v). Light 2 r; half light's pace 3 r; slow: aim x v < rc"""
    v = (.9999, .5, .1, .01); a = [reach(x, K) for x in v]
    return all(near(x, 1+1/y, .002) for x, y in zip(a, v)), "; ".join("%.4g c: %.4g r" % z for z in zip(v, a))
@q
def q07(K):
    """slow stuff: r c = 2.1e-9; 5.3e-8 m2/s, a thousandth a tenth; as wide as l at 3.1 m/s; 5 mm/s, a thousandth 0.31;
    0.5 mm/s. An even ball by energy, sum of pull 9/(4 b^2): 6 in 100 more"""
    a = [hole(n, l, K)[0]*c for n in (N, TH) for l in ELL]; v = [x/l for x, l in zip(a, ELL*2)]
    x = (np.arange(400)+.5)/400; X, Y = np.meshgrid(x, x)        # two shells: mean of 1/d^2 = ln((x+y)/|x-y|)/(2xy)
    with np.errstate(divide='ignore'): L = np.log((X+Y)/abs(X-Y))
    i = np.arange(400); L[i, i] = np.log(4*x*400)+1; s = np.sum(9*X*X*Y*Y*L/(2*X*Y))/400**2
    ok = all(near(p, z) for p, z in zip(a, (2.1e-9, 5.3e-8, 2.1e-10, 5.3e-9))) and near(s, 2.25, .002)
    ok = ok and all(near(p, z, .03) for p, z in zip(v, (3.1, 5e-3, .31, 5e-4)))
    return ok and near(m.sqrt(s/2), 1.06, .002), "%.2g; %.2g; %.2g; %.2g m2/s; ball %.4f" % (*a, m.sqrt(s/2))
@q
def q08(K):
    """the page's formal flash says nothing on spin. All rays past the same side at 0.6 r: room 0.44 of it. With 1.01 E
    it may turn with 0.035 r c, with 1.02 E with 0.09 (five directions, one way of turning: radius^2 = m - a^2,
    a = 3/2 spin over weight)"""
    room = lambda j: m.sqrt(max(0, 1-(K['spin']*j)**2))
    top = lambda e, x: m.sqrt(1-1/(e*.991*(1-x))**3)/K['spin']
    a, b, z = room(.6), top(1.01, 0), top(1.02, .004)
    ok = near(a, .436, .01) and near(b, .035, .05) and near(z, .094, .02) and near(room(.1), .989, .001)
    return ok, "%.3f; %.3f; %.3f; a tenth leaves %.4f" % (a, b, z, room(.1))
@q
def q09(K):
    """a side 1 in 100 brighter: 1,000 km/s; during the write (10 ms; 2 s) that is 10; 2,000 km. So old GATHER, even to 1
    in 100, doesn't give «at rest»"""
    v = .01*c/K['ways']; return near(v, 1e6, .01), "%.0f km/s, %.0f; %.0f km" % (v/1e3, v*.01/1e3, v*2/1e3)
@q
def q10(K):
    """what a hole holds already counts. Lean's how_many_pairs with the old bits kept in: told + shared + old <= M,
    out <= shared + pairs, N told, N out at the least. At own size, M = N, one old bit and no number of pairs does it;
    with room for N beside the old, N pairs, as for a blank one; each bit of room more spares a pair. So «room for N
    beside what it holds» is the demand"""
    def least(n, M, old):
        o = [p for p in range(3*n+1) for out in range(n, 3*n+1) for sh in range(out+1)
            if n+sh+K['old']*old <= M and out <= sh+p]
        return min(o) if o else None
    ok = all(least(n, n, 0) == n and all(least(n, n, x) is None for x in range(1, n+1)) and
        all(least(n, n+x+e, x) == n-e for x in range(n+1) for e in range(n+1)) for n in (2, 3, 4))
    return ok, "own size: blank N pairs, not blank none will do; room N beside the old: N pairs"
@q
def q11(K):
    """the growing way: full of its own or blank, at a thousandth: a stream 3.0000 or 2.9985 times as warm"""
    w = lambda s: (1-s)+m.sqrt((1-s)**2+K['heat']); ok = near(w(0), 3, 1e-9) and near(w(0)/w(.001)-1, 5e-4, .01)
    return ok, "%.5f; %.5f" % (w(0), w(.001))
@q
def q12(K):
    """a micro hole is no «hole with that room»: one least length wide 7 bits; the one that bears one line (record) 3e14;
    4e16, 4e13; 4e11 times too few. A bare hole of the README's own size is gone in 1.6 min; 0.65 h or more (CLOSEs)"""
    room = lambda x, l: 2*pi**2*x**3/(4*ln2*hb*G/c**3*l); a = [room(x, l) for x, l in zip((2.0e-22, 2.4e-20), ELL)]
    one = 2*pi**2/(4*ln2); t = [45*ln2*N/(106.75+2)*hole(N, l, K)[0]/c for l in ELL]
    ok = near(one, 7.1) and near(a[0], 3.3e14, .05) and near(a[1], 3.6e16, .05)
    return ok, "%.1f; %.1e; %.1e bits; %.0f s; %.2f h" % (one, *a, t[0], t[1]/3600)
@q
def q13(K):
    """the makers at a thousandth; light that makes pairs; the other flash"""
    ok, o = True, []
    for l, two, short, mass, star in zip(ELL, (7.9e16, 3.1e15), (1.27e21, 5e19), (476, 19), (3.4e30, 8.6e31)):
        r, w = hole(TH, l, K); a = .75*w; s = 2*a/eV/m.sqrt(2*3.2e20*9.382720813e8)
        q_ = m.sqrt(3.36*hb*hb/(G*l*w/c**2))*c*c/eV/1e9; z = 2*1.98841e30*c*c/w; o += [a, s, q_, z]
        ok = ok and near(a, two) and near(s, short, .3) and near(q_, mass) and near(z, star, .15)
    d = 20*pi*hb*c/(510998.95*eV); v = [d/hole(N, l, K)[0] for l in ELL]
    ok = ok and near(TH*ln2/2, 4.9e24) and near(v[0], 3.5e6, .05) and near(v[1], 1.4e5, .05)
    ok = ok and near(N**(2/9), 1.8e6) and near(N**(1/9), 1.3e3, .04)
    return ok, "%.2g J %.1g %.0f GeV %.0e; %.2g J %.1g %.0f GeV %.0e" % tuple(o)
# ---- my own search. Words: flash, gamma, burst, gather, first light. L leans on a gathered flash as worded; M tells of
# the flash as a maker, and stays true; H names GATHER for what is still asked; P the README in one flash;
# S any source's; O something else
WORDS = re.compile(r"flash|gamma|burst|gather\w*|first light", re.I)
MINE = {"STATEMENT-998.md": {24: "L", 25: "L", 26: "H", 43: "P", 50: "H", 57: "L", 59: "H", 71: "O", 76: "L", 77: "H",
  79: "P", 101: "M", 130: "M", 139: "M"}, "TABLE-998.md": {},
 "PREMISES-998.tsv": {12: "L", 22: "L", 24: "L", 31: "P", 32: "P"},
 "WARPTHEOREM.md": {37: "L", 38: "L", 40: "H", 57: "P", 65: "H", 72: "L", 74: "H", 87: "O", 92: "L", 93: "H", 95: "P",
  128: "H", 152: "M", 187: "M", 190: "M", 192: "O", 193: "O", 194: "O", 236: "M", 240: "M", 247: "L", 248: "S", 254: "P",
  267: "L", 277: "L", 279: "L"}}
ROWS = {"OURS": "M", "B3s": "M", "B4ds": "M", "B5a": "O", "B5cs": "O", "B5c": "O", "ARRIVALs": "M", "SETTLEs": "M",
 "SOURCEs": "L", "SOURCE": "S"}
def found():
    out = {}
    for f in MINE:
        t = open(D+f, encoding="utf8").read().split("\n")[:280 if f[0] == "W" else None]
        out[f] = [i for i, x in enumerate(t, 1) if WORDS.search(x)]
    rows = [x.split("\t") for x in open(D+"ROWS-998.tsv", encoding="utf8").read().split("\n")[1:] if x]
    out["rows"] = [x[0] for x in rows if any(WORDS.search(y) for y in x[1:4])]; return out, len(rows)
@q
def q14(K):
    f, n = found(); mine = {k: sorted(v)[K['drop']:] for k, v in MINE.items()}
    ok = all(f[k] == mine[k] for k in MINE) and sorted(f["rows"]) == sorted(ROWS) and n == 100
    return ok, "%d rows, %d with a word, one leans" % (n, len(ROWS))
# ---- old words that my proposals change; each has to stand just once in its file
OLD = [("STATEMENT-998.md", "If light (for a\n> body gamma rays) worth 1.01 times the lightest hole with room for "
  "N bits is gathered evenly along our plane, well\n> within that hole's width (GATHER), it makes a round hole with "
  "that room, by numbers and before quanta."),
 ("STATEMENT-998.md", "| (H) | light of energy 1.01·E(N), even, within a ≪ r_h(N) of one point, in τ ≤ 2β → ∃ H on our "
  "plane, M(H) ≥ N, round to 1/100 from 10β on | WORLD LAW ROOM GATHER | SOURCEs ARRIVALs SETTLEs |"),
 ("STATEMENT-998.md", "It proves (H)'s room, (W) and (R);"), ("STATEMENT-998.md", "nothing known; that is GATHER"),
 ("STATEMENT-998.md", "the flash is a premise;"),
 ("PREMISES-998.tsv", "Something gathers the README's energy, as light (for a body gamma rays), within r_h of one "
  "point, and then sends the README itself in there."),
 ("PREMISES-998.tsv", "The flash of gamma rays leaves none there."),
 ("PREMISES-998.tsv", "From soon after the hole begins, for as long as it has to stay,"),
 ("PREMISES-998.tsv", "(or with the hole itself, if no flash makes it)"),
 ("ROWS-998.tsv", "Something gathers light (for a body gamma rays) worth 1.01 E(N)"),
 ("ROWS-998.tsv", "Open: [GATHER], and nothing else."),
 ("ROWS-998.tsv", "that something gathers it: SOURCEs, by GATHER"),
 ("ROWS-998.tsv", "that the flash and the README are sent to one point: SOURCEs, by GATHER")]
@q
def q15(K):
    bad = [o[:40] for f, o in OLD if open(D+f, encoding="utf8").read().count(o) != 1]
    return not bad, "%d old texts, once each %s" % (len(OLD), bad or "")
LONG = ("The flash: light, for a body gamma rays, that comes in evenly all round, along our plane, and meets at one "
 "point, so much and so nearly at once that it shuts itself in: a hole. It brings the hole's energy, next to none of "
 "the README. Nothing known sends one; what follows needs a hole, not a flash.")
SHORT = ("a first hole held on our plane, however it came and whatever it holds already, with room for a thousandth of "
 "the README, and so a tenth as wide as a hole for all of it")
count = lambda s: len(re.findall(r"[A-Za-z0-9'’]+", s))
@q
def q16(K):
    """my two wordings stand in the corrected page, 59 and 36 words; no line of it over 121 signs, tables apart"""
    t = open(D+"FLASH-1090.md", encoding="utf8").read()
    u = re.sub(r"\s+", " ", t.replace("*", ""))
    ok = LONG in u and SHORT in u and all(len(x) < 122 or x[0] == "|" for x in t.split("\n"))
    return ok and (count(LONG), count(SHORT)) == (59, 36), "%d and %d words" % (count(LONG), count(SHORT))
MUT = [("room by the square", dict(power=2)), ("nothing comes back at 0.6 r", dict(loss=0)),
 ("light of two lobes", dict(lobe=2)),
 ("a weaker face", dict(barrier=.8)), ("spin as in four directions", dict(spin=1.)),
 ("old bits don't count", dict(old=0)),
 ("all of the flash stays in", dict(kept=1.)), ("a place left out", dict(drop=1)),
 ("one in eight of the kinds", dict(heat=8)),
 ("two ways along our plane", dict(ways=2))]
def main():
    a = sys.argv[1:]
    if "--mutants" in a:
        n = 0
        for w, ch in MUT:
            b = [f.__name__ for f in CH if not f(dict(K0, **ch))[0]]; n += bool(b)
            print("caught" if b else "MISSED", "-", w, b)
        print(n, "of", len(MUT)); return 0 if n == len(MUT) else 1
    if "--places" in a:
        for f, v in MINE.items(): print(f, " ".join("%d%s" % z for z in sorted(v.items())))
        print("rows", ROWS); return 0
    if "--start" in a:
        print("| sideways speed | full size | a thousandth |\n|---|---|---|")
        for v in (300, 1, 1e-3):
            w = ["%.2g; %.2g m" % tuple(hole(n, l)[0]*c/v for l in ELL) for n in (N, TH)]
            print("| %g m/s |" % v, " | ".join(w), "|")
        return 0
    R = [(f.__name__, *f(K0)) for f in CH]
    for x in R: print("ok " if x[1] else "BAD", x[0], x[2])
    print(sum(bool(x[1]) for x in R), "of", len(R)); return 0 if all(x[1] for x in R) else 1
if __name__ == "__main__": sys.exit(main())
