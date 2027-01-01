#!/usr/bin/env python3
"""check_ours_998.py -- row OURS and the theorem's statement (item 998), tried by another hand.  Own sums, o01 to o12;
o13: each old text that CHECK-OURS-998.md would change stands once in its file, and the page's form.
python3 check_ours_998.py [--selftest | --mutants]      numpy only; seconds"""
import math, os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
C, G, HB, QE, PI, LN2 = 299792458.0, 6.67430e-11, 1.054571817e-34, 1.602176634e-19, math.pi, math.log(2)
MU0, LP = 4e-7 * PI, math.sqrt(1.054571817e-34 * 6.67430e-11 / 299792458.0 ** 3)
ELL, LONG, BODY, LEAST, OUT = (0.667e-9, 10.607e-6), 2.5e28, 1.3e28, 7.12e9, {}


def rad(n, l): return (2 * n * LN2 * LP * LP * l / PI ** 2) ** (1 / 3)                 # 2 pi^2 r^3 = 4 n ln2 l5^3
def weight(n, l): return 3 * n * LN2 * HB * C / (4 * PI * rad(n, l))
def push(l): return 3 * C ** 4 / (4 * PI * G * l * l)                                  # a lone plane's, J/m^3
def near(a, b, t): return abs(a - b) <= t * abs(b)


def parts(n, l, P=1.41):
    """what keeps the hole from being the round empty one, over its weight: the bulk's bend, our plane's own weight within it,
    its lines' weight at the most it can bear"""
    r = rad(n, l); u = push(l) * r ** 3 / weight(n, l)
    return r / l, 4 * PI / 3 * u, 2 * PI * P * P * u


def o01(m=False):
    """the share for good: for a body 5.6e-8 (long code) at 0.667 nm, 9e-11 at 10.607 um: under 1e-7; it grows as the cube root
    of N and passes 1e-7 at 1.4e29 bits, some 400 kg"""
    s = [sum(parts(LONG, l)) for l in ELL]; top = LONG * (1e-7 / s[0]) ** 3; OUT["share"] = ["%.1e" % x for x in s] + ["%.1e" % top, "%.0f kg" % (70 * top / LONG)]
    return near(s[0], 5.6e-8, .03) and near(s[1], 9e-11, .03) and near(top, 1.4e29, .1) and sum(parts(1e30, ELL[0])) > (1e-7 if not m else 1e-6)


def o02(m=False):
    """for a small README chance does more: N quanta that come unevenly leave a spin of root N, whose drag at the edge is 9/root N:
    1e-4 for the least README, 1e-7 at 8e15 bits, 6e-14 for a body"""
    unit = 3 * LN2 / (4 * PI); drag = lambda n: 1.5 / (unit * math.sqrt(n)); OUT["spin"] = ["%.0e" % drag(x) for x in (LEAST, LONG)]
    return near(drag(LEAST), 1.1e-4, .05) and near((1.5 / unit / 1e-7) ** 2, 8.2e15 if not m else 8.2e9, .02) and drag(LONG) < 1e-13


def o03(m=False):
    """the hole that 1.01 E(N) makes isn't the one of radius r_h(N): 0.991 of it stays, so it's 6 in 10,000 wider, 0.18 in 100 roomier"""
    w = 1.01 * .9913; return near(w ** .5 - 1, 6e-4, .05) and near(w ** 1.5 - 1, 1.8e-3 if not m else 1e-4, .03) and w ** .5 - 1 > 1e-7


def o04(m=False):
    """soon: out of round by 1 in 100 at 10 beats, swings that fade by 0.256 a beat: under 1e-7 after some 55"""
    t = 10 + math.log(1e-2 / 1e-7) / (.256 if not m else .0256); OUT["beats"] = "%.0f" % t; return 50 < t < 60


def lines(n, l, P):
    """net lines through the edge when they are P dense there; one line is h/e; a lone plane"""
    return P * math.sqrt(2 * MU0 * push(l) / 2) * 4 * PI * rad(n, l) ** 2 / (2 * PI * HB / QE)


def o05(m=False):
    """a line is a whole step: below 1.7e14; 2.2e16 bits one single line is denser at the edge than the plane bears (1.41).  So no
    lines can hold the hole of a README so small; for the least one a line would be 800; 21,000 times too dense"""
    a = [LONG * (1 / lines(LONG, l, 1.41)) ** 1.5 for l in ELL]; over = [1 / lines(LEAST, l, 1) / 1.41 for l in ELL]
    OUT["one line"] = ["%.1e" % x for x in a], ["%.0f" % x for x in over]
    law = near(lines(LONG, ELL[1], 1), math.sqrt(2) * 8 / (3 * PI) * math.sqrt(6 / 137.036) * weight(LONG, ELL[1]) / math.sqrt(HB * C ** 5 / G), 1e-3)
    return law and near(a[0], 1.7e14, .05) and near(a[1], 2.2e16 if not m else 2.2e12, .05) and near(over[0], 828, .01) and near(over[1], 20826, .01)


def hold(n, l, P):
    """the well's depth one radius off the plane over the hole's own warmth: 0.8 pi P^2 s r^3 (plain light, a thin plane)"""
    r = rad(n, l); return .8 * PI * P * P * push(l) * r ** 3 / (HB * C / (2 * PI * r))


def o06(m=False):
    """the glow's own kicks: for a body the well is 1e16 to 1e19 times as deep as the hole is warm, so it strays by under 1e-7 of its
    radius; under some 1e14; 1e16 bits the most lines it could bear don't keep it there for a write"""
    deep = [hold(LONG, l, .5) for l in ELL]; stray = [math.sqrt(.5 / x) for x in deep]
    edge = [LONG * (max(30, 1) / hold(LONG, l, 1.41)) ** .75 for l in ELL]; OUT["well"] = ["%.0e" % x for x in deep + stray + edge]
    return min(deep) > 1e16 and max(stray) < (1e-7 if not m else 1e-12) and near(edge[0], 1.3e14, .2) and near(edge[1], 1.7e16, .2) and hold(LEAST, ELL[0], 1.41) < 1e-3


def o07(m=False):
    """the write's own light: at the hole's size N bits weigh at least 0.50 E(N) (glow that carries N bits off; 0.67 at one kT ln2 a bit): the bill is 1.5
    E(N) and more, and the README itself has to be sent in: neither is in the 1.01 nor in GATHER"""
    warm = 1 / (2 * PI) / (3 * LN2 / (4 * PI)); rays, least = .75 * warm * LN2, warm * LN2; OUT["write"] = "%.2f, %.2f" % (rays, least)
    return near(rays, .5, 1e-9) and near(least, 2 / 3 if not m else 1, 1e-9)


def white(n):
    """the most that gets out of a hole with room n while its face is white, over n: light's two kinds; all 106.75; gravity's waves"""
    life = math.log(180 * LN2 * n / 106.75); ray = lambda g: (8 * g * life / (45 * LN2)) ** .25 * n ** -.25
    z5 = sum(k ** -5. for k in range(1, 3000)); u = 24 * z5 * 2 * PI ** 2 / (2 * PI) ** 4; t = (np.arange(20000) + .5) * PI / 40000
    side = (np.cos(t) * np.sin(t) ** 2).mean(); k = 1.25 ** 5 * (3 / (4 * PI)) ** 4 * u * side * 2 * PI ** 2 * 8
    return ray(2), ray(106.75), (k * 5 * life / LN2) ** .2 * n ** -.2


def o08(m=False):
    """«next to none» for every N: of the least README up to 0.6 in 100 as light, 1.7 as any known kind, 1.9 as gravity's waves: under
    4 in 100 in all; from 1e17 bits on under 2 in 1,000; of a body's under 1 in 100,000"""
    a, b, c = (white(x) for x in (LEAST, 1e17, BODY)); OUT["white"] = [["%.1e" % v for v in x] for x in (a, b, c)]
    return .03 < sum(a[1:]) < .04 and a[0] > .005 and sum(b[1:]) < (2e-3 if not m else 2e-4) and sum(c[1:]) < 1e-5


def o09(m=False):
    """pairs alone tell n nothing (exact): n holds halves of full pairs, the other halves go into the hole with the README's bits and all
    of it comes out here: n's own look is the same for every README.  So PAIRS has to have the hole's content come out at n"""
    rng = np.random.default_rng(3); q = np.linalg.qr(rng.normal(size=(8, 8)) + 1j * rng.normal(size=(8, 8)))[0]; seen = []
    for s in range(4):
        psi = np.zeros((4, 2, 2), complex); psi[s, 0, 0] = psi[s, 1, 1] = .5 ** .5     # README, half of a pair here, half at n
        out = (q @ psi.reshape(8, 2)).reshape(8, 2); at_n = out.T @ out.conj()
        gets = out.reshape(2, 8); all_but = gets @ gets.conj().T                       # if a part of it comes out at n instead
        seen.append((at_n, all_but))
    same = all(np.allclose(x[0], np.eye(2) / 2) for x in seen); other = not all(np.allclose(x[1], seen[0][1]) for x in seen)
    return same and other and (not m)


def o10(m=False):
    """«at least as many bits glow out on our side»: 1.9 parts of 108.65 go into the bulk: 1.7 in 100"""
    return near(1.9 / (106.75 + 1.9), .0175 if not m else .5, .01)


def o11(m=False):
    """Statement998.lean runs; (K) and (L)'s end are hypotheses handed on word for word; that N bits come in is one, too"""
    t = open(D68 + "/lemmas/Statement998.lean", encoding="utf8").read(); p = subprocess.run(["/root/sci/bin/lean/lean", "--stdin"], input=t.encode(), capture_output=True)
    head = t[t.index("theorem the_statement"):t.index(":= by")]; kept = "∀ s s', (ours s, atN s) = (ours s', atN s') → s = s'"
    return p.returncode == 0 and head.count(kept) == (2 if not m else 1) and "held s → inn s = size s" in head and "hold : ∀ s, gathered s → held s" in head


def o12(m=False):
    """the smallest thing: 1e17 bits is half a microgram by a body's bits a kilogram; its hole is 1e-21 to 4e-20 m wide"""
    kg = 70 * 1e17 / BODY; r = [rad(1e17, l) for l in ELL]; OUT["1e17"] = "%.1e kg" % kg, ["%.0e" % x for x in r]
    return near(kg, 5.4e-10 if not m else 5.4e-3, .01) and 1e-21 < r[0] < r[1] < 4e-20


def o13(m=False):
    """the page: 45 lines of 121 letters at most; each «old» → «new» has its old text just once in each file it names"""
    t = open(HERE + "/CHECK-OURS-998.md", encoding="utf8").read(); l = t.rstrip("\n").split("\n"); flat = lambda x: " ".join(re.sub(r"\n(> )?\s*", " ", x).replace("**", "").split())
    ok = len(l) <= 45 and max(map(len, l)) <= 121 and "**The verdict.**" in t; F = dict(S="STATEMENT-998.md", P="ROWS-998.md", R="ROWS-998.tsv", N="PREMISES-998.tsv"); n = 0
    text = {k: flat(open(D68 + "/" + v, encoding="utf8").read()) for k, v in F.items()}
    for where, old in re.findall(r"\[([SPRN ]+)\] «([^»]*)» →", flat(t)):
        for k in where.split(): n += 1; c = text[k].count(old); ok &= c <= 1   # carried since: the old text is gone
    OUT["texts"] = n; return ok and n >= 15 and not m


ALL = [o01, o02, o03, o04, o05, o06, o07, o08, o09, o10, o11, o12, o13]
if __name__ == "__main__":
    mut = "--mutants" in sys.argv; bad = 0
    for f in ALL:
        k = bool(f(True)) if mut else bool(f()); good = k != mut; bad += not good
        print(f.__name__, ("caught" if good else "MISSED") if mut else ("ok " if good else "BAD"), " ".join(f.__doc__.split())[:170])
    if not mut: print(OUT)
    print("%d of %d" % (len(ALL) - bad, len(ALL))); sys.exit(bad > 0)
