#!/usr/bin/env python3
"""flash_1090.py -- item 1090: what flash? Amounts of the flash of the theorem, at full size and for a first hole with
room for a thousandth of the README; which demands are the flash's own and which every maker's; the count of the word's
places. Own code; nothing of the record is run; f13 reads five of its files as they stood on 2027-01-02.
Pairs of numbers: l = 0.667 nm, an example; 10.607 um. Units: metres, seconds, joules. r, E: radius and weight of the
lightest round hole with that room, in five directions, G5 = G l.
Runs: no flag = checks; --table; --mutants; --places; --words. One process, one thread, seconds."""
import math as m, os, re, sys
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..") + os.sep
hb, c, G, ev = 1.054571817e-34, 299792458.0, 6.67430e-11, 1.602176634e-19; GeV = 1e9*ev; pi, ln2 = m.pi, m.log(2)
ELL = (0.667e-9, 10.607e-6); N = 1.4e28; THOU = 1e-3
# what a broken copy may change
K0 = dict(dim=3, quarter=4.0, extra=1.01, aim=0.6, beats=2.0, sides=3, pull=3, ball=9/4, edge=1, capture=2.0, miss=0,
    long=60, short=25)
near = lambda a, b, t=.02: abs(a/b-1) < t
def hole(bits, l, K=K0):
    """room = face/(4 G5) in natural units, told in bits; face 2 pi^2 r^3; weight by 8 G5 M/(3 pi c^2) = r^2"""
    G5 = G*l; A = K['quarter']*G5*hb/c**3*bits*ln2; r = (A/(2*pi*pi))**(1/K['dim'])
    if K['dim'] != 3: r = (A/(2*pi*pi))**(1/3)*(bits/N)**(1/K['dim']-1/3)
    M = 3*pi*c*c*r*r/(8*G5); return dict(r=r, M=M, E=M*c*c, beat=r/c, T=hb*c/(2*pi*r)/GeV, one=hb*c/r/GeV, G5=G5)
def flash(bits, l, K=K0):
    """the demands that ARRIVALs and clause (H) make: 1.01 E, aimed within 0.6 r, there within two beats"""
    h = hole(bits, l, K); e = K['extra']*h['E']; a = K['aim']*h['r']; t = K['beats']*h['beat']; x = floor(K)
    return dict(h, e=e, kg=e/c**2, a=a, t=t, W=e/t, least=x*h['one'], well=x/K['aim']*h['one'], n=e/(x*h['one']*GeV))
_F = {}
def floor(K=K0):
    """least mean energy of a quantum, in hbar c/r, if all of the light is to lie within r of a point at one instant.
    Flat space, waves on our plane (three directions), quanta counted as sum of energy over colour. Energy/number =
    |f|^2/<f,1/k f> for a field f that is nought outside r; light has no even-all-round wave, so its softest is a ring
    field of one lobe: kernel Q_1/pi. Rows of midpoints, the log's top averaged over a cell."""
    l = K['edge']
    if l not in _F:
        n = 1200; d = 1/n; r = (np.arange(n)+.5)*d; R, S = np.meshgrid(r, r, indexing='ij'); z = (R*R+S*S)/(2*R*S)
        with np.errstate(divide='ignore', invalid='ignore'): L = np.log((R+S)/abs(R-S))
        i = np.arange(n); L[i, i] = np.log(4*r/d)+1; Q = [L, z*L-1][l]; _F[l] = 1/np.linalg.eigvalsh(Q*d/pi)[-1]
    return _F[l]
CHECKS = []
def check(f): CHECKS.append(f); return f
@check
def f01(K):
    """the two holes at both l, against the record: 1.05e19; 4.2e17 J, 7.0e-18; 1.76e-16 m, 116; 4.6 kg, 4.5 TeV/1e3;
    0.18 GeV"""
    h = [hole(N, l, K) for l in ELL]; s = [hole(THOU*N, l, K) for l in ELL]
    ok = near(h[0]['E'], 1.05e19) and near(h[1]['E'], 4.2e17) and near(h[0]['r'], 7.0e-18) and near(h[1]['r'],
        1.76e-16) and near(h[0]['M'], 116) and near(h[1]['M'], 4.6) and near(h[0]['T'], 4.5) and near(h[1]['T'], .18)
    # second road: 3/2 heat x room
    ok = ok and all(near(3/2*(hb*c/(2*pi*x['r']))*b*ln2, x['E'], 1e-9) for x, b in zip(h+s, (N, N, THOU*N, THOU*N)))
    return ok, "r %.3g; %.3g m, E %.3g; %.3g J" % (h[0]['r'], h[1]['r'], h[0]['E'], h[1]['E'])
@check
def f02(K):
    """the flash at full size against the record: 1.06e19; 4.2e17 J, 4.2e-18; 1.1e-16 m, 4.7e-26; 1.2e-24 s, 2.2e44;
    3.5e41 W"""
    f = [flash(N, l, K) for l in ELL]
    ok = near(f[0]['e'], 1.06e19) and near(f[1]['e'], 4.2e17) and near(f[0]['a'], 4.2e-18) and near(f[1]['a'],
        1.06e-16, .03) and near(f[0]['t'], 4.7e-26) and near(f[1]['t'], 1.2e-24, .03) and near(f[0]['W'], 2.2e44,
        .04) and near(f[1]['W'], 3.5e41, .04)
    return ok, "%.3g; %.3g J, aim %.3g; %.3g m, in %.3g; %.3g s, %.3g; %.3g W" % tuple(f[i][k] for k in 'eatW'
        for i in (0, 1))
@check
def f03(K):
    """a thousandth of the room: a tenth of the width and the time, a hundredth of the energy, a tenth of the watts,
    and quanta
    ten times as hard; all from the cube alone. Record: 1.1e17; 4.2e15 J, 4.2e-19; 1.1e-17 m, 4.7e-27; 1.2e-25 s"""
    f = [flash(N, l, K) for l in ELL]; s = [flash(THOU*N, l, K) for l in ELL]
    ok = all(near(y['r']/x['r'], .1, 1e-6) and near(y['e']/x['e'], .01, 1e-6) and near(y['t']/x['t'], .1, 1e-6)
        and near(y['W']/x['W'], .1, 1e-6) and near(y['least']/x['least'], 10, 1e-6) for x, y in zip(f, s))
    ok = ok and near(s[0]['e'], 1.06e17) and near(s[1]['e'], 4.2e15) and near(s[0]['a'], 4.2e-19) and near(s[1]['t'],
        1.2e-25, .03)
    return ok, "%.3g; %.3g J = %.3g; %.3g kg, aim %.3g; %.3g m, in %.3g; %.3g s, %.3g; %.3g W" % tuple(s[i][k]
        for k in ('e', 'kg', 'a', 't', 'W') for i in (0, 1))
@check
def f04(K):
    """the least hardness: 3.45 hbar c/r on the mean, by a second road in colours. Record: 0.1 TeV; 4 GeV (99 in 100:
    0.11; 4.3)"""
    x = floor(K); k = np.arange(.01, 400, .02)
    def j1(y): return np.sin(y)/y**2-np.cos(y)/y
    rr = (np.arange(600)+.5)/600; P = [rr**(1+2*i) for i in range(5)]; J = j1(np.outer(k, rr))
    F = [J@(p*rr*rr)/600 for p in P]; A = np.array([[sum(p*q*rr*rr)/600 for q in P]
        for p in P]); B = np.array([[2/pi*sum(f*g*k)*.02 for g in F] for f in F])
    y = 1/max(np.linalg.eigvals(np.linalg.solve(A, B)).real); f = [flash(N, l, K) for l in ELL]
    return near(x, y, .002) and near(x, 3.4535, .001) and near(f[0]['least'], 97, .02) and near(f[1]['least'], 3.9,
        .02), "%.4f; by colours %.4f; %.3g; %.3g GeV, and within 0.6 r %.3g; %.3g" % (x, y, f[0]['least'],
        f[1]['least'], f[0]['well'], f[1]['well'])
@check
def f05(K):
    """near and quick are two demands. Light that is aimed within a and comes in over t lies, at its best instant,
    within
    root(a^2 + (ct/2)^2). Two beats aimed straight: just r. Two beats aimed at 0.6 r: 1.17 r. So 'within r at one
    instant'
    with 0.6 r asks 1.6 beats, and 'within a of one point' in clause (H) can only mean the aim"""
    far = m.hypot(K['aim'], K['beats']/2); t = 2*m.sqrt(1-K['aim']**2)
    return near(m.hypot(0, K['beats']/2), 1, 1e-9) and near(far, 1.166, .001) and near(t, 1.6,
        1e-9), "%.3f r; %.2f beats" % (far, t)
@check
def f06(K):
    """the rule for stuff nearly at rest: distance x sideways speed under r c. By the whole law: a grain from rest
    far out with
    spin j (in r c): (dR/ds)^2 = (1-j^2)/R^2 + j^2/R^4, r = 1: no turning point just if j <= 1. Run as a fall, too"""
    def falls(j):
        R = 50.; p = K['pull']
        if p == 3: return all((1-j*j)/x**2+j*j/x**4 > 0 for x in np.geomspace(1.0001, R, 4000))
        # four directions, for a broken copy
        return all(1/x-j*j/x**2+j*j/x**3 > 0 for x in np.geomspace(1.0001, R, 4000))
    lo, hi = 0., 5.
    for _ in range(40): mid = (lo+hi)/2; lo, hi = (mid, hi) if falls(mid) else (lo, mid)
    v = [hole(b, l, K)['r']*c for b in (N, THOU*N) for l in ELL]
    ok = near(lo, 1, .001) and near(v[0], 2.1e-9) and near(v[1], 5.3e-8) and near(v[2], 2.1e-10) and near(v[3], 5.3e-9)
    return ok, "%.4f r c: %.2g; %.2g m2/s, a thousandth %.2g; %.2g" % (lo, *v)
@check
def f07(K):
    """many grains by their own pull: motion under pull, v^2 < (r c)^2/2 <1/d^2>; an even ball has <1/d^2> = 9/(4
    b^2): 6 in 100 more"""
    g = np.random.default_rng(1090); n = 400000; u = lambda: (lambda w: w/np.linalg.norm(w, axis=1)[:,
        None]*g.random(n)[:, None]**(1/3))(g.normal(size=(n, 3)))
    d = np.sum((u()-u())**2, 1); q = np.mean(1/np.maximum(d, 1e-9)); return near(q, K['ball'],
        .02) and near(m.sqrt(K['ball']/2), 1.06, .002), "<1/d2> %.3f; %.4f r c" % (q, m.sqrt(K['ball']/2))
@check
def f08(K):
    """light near a hole that is there is caught if aimed within 2 r (least of R^2/sqrt(R^2-1)); and a side 1 in 100
    brighter pushes it to 1,000 km/s"""
    b = min(x*x/m.sqrt(x*x-1) for x in np.linspace(1.01, 4, 20000)); v = .01/K['sides']*c/1e3
    return near(b, K['capture'], 1e-4) and near(v, 999, .01), "%.4f r; %.0f km/s" % (b, v)
@check
def f09(K):
    """bits. The best light of this energy, aimed within b and there in two beats, tells 0.712 (b/r)^1/2 M^3/4 (at
    1.01 E): b = 2 r is the record's 1.01 M^3/4, 1.3e21 of 1.4e28; b = 0.6 r, as asked, 7.1e20. At waves of r/10
    places x quanta tell some 4e6 in two beats (record: 2e6 in one). All next to none"""
    def best(M, b): e = 3*ln2/(4*pi)*M*K['extra']; return 4/3*(2*pi**3/15)**.25*e**.75*m.sqrt(b)/ln2
    v = [best(N, 2), best(N, K['aim']), best(THOU*N, 2), best(THOU*N, K['aim'])]; out = []
    for M, l in ((N, ELL[0]), (N, ELL[1]), (THOU*N, ELL[1])):
        f = flash(M, l, K)
        x = 20*pi; places = 2*2/(6*pi)*K['beats']/2*x**3; q = f['e']/(x*f['one']*GeV)
        out.append(places*m.log2(m.e*q/places))
    ok = near(best(N, 2)/N**.75, 1.01, .01) and near(v[0], 1.3e21, .03) and near(v[2], 7.3e18,
        .03) and all(1e6 < y < 1e7 for y in out) and v[0]/N < 1e-7
    return ok, "%.2g, aimed as asked %.2g; a thousandth %.2g, %.2g; at waves of r/10 %.1e; %.1e; %.1e" % (*v, *out)
@check
def f10(K):
    """every maker at a thousandth, by scaling from the sums of its own kind: two bodies 1.5 E; a cold lump; pressed
    known stuff; the lightest star"""
    o = []
    for l in ELL:
        for M in (N, THOU*N):
            h = hole(M, l, K)
            lump = m.sqrt(3.36*hb**2/(G*l*h['M']))*c**2/GeV
            n = (h['E']*h['r']*4/3/(hb*c)*(2*45/(9*pi))**(1/3))**.75
            o.append(dict(two=.75*h['E'], lump=lump, v=h['r']*c/l, fall=l*l/(h['r']*c), press=h['E']/n/GeV,
                ring=h['E']/(2*pi*(1e9*GeV)**2/(hb*c)), r=h['r'], star=2*1.98841e30/h['M'], heat=M*ln2/2,
                grain=.75*h['E']*2/ev/m.sqrt(2*3.2e20*9.38272e8)))
    a, A, b, B = o
    ring = near(a['ring'], 2.1e-6, .03) and near(b['ring'], 8.2e-8, .03)        # string of 1e9 GeV, a round loop
    ring = ring and near(A['ring']/A['r']/(a['ring']/a['r']), .1, 1e-6)        # how much it has to shrink
    ok = near(a['two'], 7.9e18) and near(b['two'], 3.1e17) and near(a['lump'], 47.6, .01) and near(b['lump'], 1.89,
        .01) and near(a['v'], 3.1, .03) and near(b['v'], 5e-3, .02) and near(a['press'], 1.2e8,
        .03) and near(b['press'], 4.7e6, .03) and near(a['heat'], 4.9e27, .02) and near(a['grain'], 1.3e23,
        .05) and near(b['grain'], 5e21, .06)
    ok = ok and ring and near(A['lump']/a['lump'], 10, 1e-6) and near(A['v']/a['v'], .1, 1e-6)
    ok = ok and near(A['press']/a['press'],
        10**.25, 1e-6) and near(B['grain']/b['grain'], .01, 1e-6) and near(B['star']/b['star'], 100, 1e-6)
    say = ("two bodies %.2g; %.2g J each, %.0e; %.0e short; "
        "lump of quanta %.0f; %.1f GeV, under %.2g; %.2g m/s across l, falls in %.1g; %.1g s; "
        "pressed stuff %.1e; %.1e GeV; star %.0e; %.0e times too heavy; heat e^-%.1e")
    return ok, say % tuple([(A, B)[i][k] for k in ('two', 'grain', 'lump', 'v', 'fall', 'press', 'star') for i in (0, 1)]
        + [A['heat']])
@check
def f11(K):
    """where the flash stops being light: two of its quanta that pass the point within r, from sides 2 r/d apart,
    make a pair of
    electrons from d = e r/(m c^2) inward. With waves of r/10 that is 2.4e-11 m whatever the hole: 3e6; 1e5 r at full
    size (record), ten
    times as many for a thousandth"""
    d = 20*pi*hb*c/(510998.95*ev); v = [d/hole(b, l, K)['r'] for b in (N, THOU*N) for l in ELL]
    return near(v[0], 3e6, .2) and near(v[1], 1e5, .4) and near(v[2]/v[0], 10,
        1e-6), "%.2g m: %.1g; %.1g r, a thousandth %.1g; %.1g r" % (d, *v)
@check
def f12(K):
    """the other flash, FLASH's: the README itself in one go, into a hole with room for N^(4/3): two million times
    the energy (record), 1,300 times as wide"""
    a, b = hole(N, ELL[1], K), hole(N**(4/3), ELL[1], K); return near(b['E']/a['E'], 1.8e6,
        .05) and near(b['r']/a['r'], 1.3e3, .05), "%.2g E, %.0f r" % (b['E']/a['E'], b['r']/a['r'])
# ---- the word's places. T: the flash that makes the blank hole. R: the README as one flash (FLASH, ASONE). S: any
# source's flash (row SOURCE).
# X: some other flash. A: any flash at all. W: the maker of a hole with twice the room (the same kind of flash,
# another size)
PLACES = {
 "STATEMENT-998.md": {43: "R", 71: "A", 76: "TT", 79: "RRRR", 101: "TT", 130: "TTT", 139: "T"},
 "PREMISES-998.tsv": {12: "T", 22: "T", 31: "RR", 32: "R"},
 "ROWS-998.tsv": {2: "TTT", 37: "T"*8, 40: "T"*6, 86: "T"*5, 90: "TTTT", 94: "R", 96: "R", 97: "TT", 98: "S"*5,
 101: "RR"},
 "WARPTHEOREM.md": {57: "R", 87: "A", 92: "TT", 95: "RRRR", 152: "TT", 187: "TTTT", 190: "T", 236: "T", 240: "T",
 247: "T", 248: "SS", 254: "R", 267: "T", 277: "T"},
 "chainmap.html": {459: "T", 669: "T", 671: "R", 675: "T", 676: "T", 679: "TT", 695: "T", 705: "T", 716: "W",
 718: "W", 793: "T", 803: "T", 817: "T", 851: "T", 855: "TT", 890: "TTT", 893: "T", 939: "T", 943: "T", 950: "T",
 951: "SS", 990: "R", 991: "T", 1099: "S", 1100: "S", 1411: "T", 1412: "ST", 1429: "T", 1430: "SS", 1442: "TT",
 1457: "TT", 1466: "T", 1468: "T", 1473: "T", 1475: "TTTT", 1504: "T", 1685: "T", 1708: "T", 1763: "T", 1765: "T",
 1813: "T", 2047: "T", 2094: "T", 2826: "X", 2852: "X", 2963: "R", 3422: "T", 3423: "TT", 3424: "TT", 3428: "TT",
 3433: "T", 3490: "RR", 4013: "AA", 4267: "X", 6208: "X", 6399: "X", 6659: "X", 7211: "T", 7213: "RT", 7217: "T",
 7382: "X", 8056: "T", 8084: "T", 8123: "TT", 8794: "T", 8798: "T"}}
def places(K=K0):
    """each place where the word stands has one sense, and none is left out: my list against the files, line by line"""
    bad, tot = [], {}
    for f, d in PLACES.items():
        d = {i: x for i, x in d.items() if not (K['miss'] and (f, i) == ("PREMISES-998.tsv", 32))}
        t = open(D+f, encoding="utf8").read().split("\n"); seen = {i: len(re.findall("flash", x, re.I)) for i,
            x in enumerate(t, 1) if re.search("flash", x, re.I)}
        for i in sorted(set(seen) | set(d)):
            if seen.get(i, 0) != len(d.get(i, "")): bad.append((f, i, seen.get(i, 0), len(d.get(i, ""))))
        s = "".join(d.values()); tot[f] = {k: s.count(k) for k in "TWRSXA" if s.count(k)}
    return bad, tot
@check
def f13(K):
    bad, tot = places(K)
    return not bad and sum(sum(v.values()) for v in tot.values()) == sum(len(re.findall("flash", open(D+f,
        encoding="utf8").read(), re.I)) for f in PLACES), "; ".join("%s %s" % (f, " ".join("%s%d" % kv
        for kv in v.items())) for f, v in tot.items()) if not bad else str(bad[:12])
LONG = ("The flash: light, for a body gamma rays, that comes in evenly from all round along our plane "
 "and meets at one point, so much and so "
 "nearly at once that it shuts itself in: a blank hole. It brings the hole's energy "
 "and none of the README. Nothing known sends one; the theorem "
 "needs only the hole.")
SHORT = ("a blank first hole on our plane, however made, with room for a thousandth "
 "of the README and so a tenth as wide")
def count(s): return len(re.findall(r"[A-Za-z0-9'’]+", s))
@check
def f14(K): return count(LONG) <= K['long'] and count(SHORT) <= K['short'], "%d and %d words" % (count(LONG),
    count(SHORT))
MUT = [("room goes as the square of the width", dict(dim=2)), ("a whole face for each bit of room, not a quarter",
    dict(quarter=1.0)), ("the flash weighs twice the hole", dict(extra=2.0)),
 ("aimed at the whole width", dict(aim=1.0)), ("there in twenty beats", dict(beats=20.)),
 ("light with a wave that is even all round", dict(edge=0)), ("pull as in four directions", dict(pull=2)),
 ("an even ball counted as one grain", dict(ball=2.0)), ("caught only within r", dict(capture=1.0)),
 ("two ways along our plane, not three", dict(sides=2)), ("one place of the word left out", dict(miss=1)),
 ("a longer definition let in", dict(long=40))]
def run(K): return [(f.__name__, *f(K)) for f in CHECKS]
def main():
    a = sys.argv[1:]
    if "--table" in a:
        print("| | full size | a thousandth of the room |\n|---|---|---|"); F = [[flash(b, l) for l in ELL]
            for b in (N, THOU*N)]
        for name, k in (("hole's radius r, m", 'r'), ("lightest hole, J", 'E'), ("flash, J", 'e'), ("the same, kg",
            'kg'), ("aim, m", 'a'), ("time, s", 't'), ("watts", 'W'), ("least quantum (mean), all within r, GeV",
            'least'), ("the same within 0.6 r, GeV", 'well'), ("quanta at most", 'n')):
            print("| %s | %s |" % (name, " | ".join("%.3g; %.3g" % (x[0][k], x[1][k]) for x in F)))
    elif "--places" in a: bad, tot = places(); print("left out or wrong:", bad); [print(f, v) for f, v in tot.items()]
    elif "--words" in a: print(count(LONG), LONG); print(count(SHORT), SHORT)
    elif "--mutants" in a:
        good = all(x[1] for x in run(K0)); n = 0
        for name, ch in MUT:
            broke = [x[0] for x in run(dict(K0, **ch)) if not x[1]]; n += bool(broke); print("caught"
                if broke else "MISSED", "-", name, broke)
        print("%d of %d broken copies caught; the sound copy %s" % (n, len(MUT), "passes"
            if good else "FAILS")); return 0 if good and n == len(MUT) else 1
    else:
        R = run(K0); [print("ok " if x[1] else "BAD", x[0], x[2]) for x in R]; print("%d of %d" % (sum(bool(x[1])
            for x in R), len(R))); return 0 if all(x[1] for x in R) else 1
if __name__ == "__main__": sys.exit(main())
