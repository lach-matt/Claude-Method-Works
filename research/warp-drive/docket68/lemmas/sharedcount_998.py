#!/usr/bin/env python3
"""SHAREDCOUNT-998: how many bits the two sides of a hole made by light share (item 998, sum S8; row I1). Amounts only.
Shared bits: half of what two sides have in common (entropies, in bits); with nobody else in it that is the count of
full pairs. k: bits that the README's light shares with partners that stay here; g: bits glowed out on our side.

python3 sharedcount_998.py --selftest | --mutants | --words | --table      reads only; writes nothing; one thread"""
import csv
import math
import os
import re
import sys

sys.dont_write_bytecode = True
for v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ.setdefault(v, "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68"
PI, L2 = math.pi, math.log(2)
C, HB, G, EV = 299792458.0, 1.054571817e-34, 6.6743e-11, 1.602176634e-19
N = 2.5e28; ELLS = (0.667e-9, 10.607e-6)
near = lambda a, b, t=.01: abs(a / b - 1) < t

# ---------------------------------------------------------------- states of a few quantum bits

def haar(d, rng):
    z = (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) / math.sqrt(2)
    q, r = np.linalg.qr(z); return q * (np.diag(r) / abs(np.diag(r)))


class State:
    """a pure state of named quantum bits"""
    def __init__(s): s.v = np.ones(1, complex); s.names = []
    def add(s, names, amp):
        s.v = np.kron(s.v, np.asarray(amp, complex)); s.names += list(names); return s
    def zero(s, n): return s.add([n], [1, 0])
    def pair(s, a, b): return s.add([a, b], [1 / math.sqrt(2), 0, 0, 1 / math.sqrt(2)])
    def split(s, part):
        ax = [s.names.index(x) for x in part]; rest = [i for i in range(len(s.names)) if i not in ax]
        return np.transpose(s.v.reshape([2] * len(s.names)), ax + rest).reshape(2 ** len(ax), -1), rest
    def act(s, part, u):
        m, rest = s.split(part); s.v = (u @ m).reshape(-1); s.names = list(part) + [s.names[i] for i in rest]; return s
    def S(s, part):
        if not part: return 0.0
        p = np.linalg.svd(s.split(part)[0], compute_uv=False) ** 2; p = p[p > 1e-14]; return float(-(p * np.log2(p)).sum())
    def shared(s, a, b): return (s.S(a) + s.S(b) - s.S(list(a) + list(b))) / 2


def entropy(rho):
    p = np.linalg.eigvalsh(rho); p = p[p > 1e-13]; return float(-(p * np.log2(p)).sum())


def write(room, steps, pairs, rng, out=2):
    """a hole of `room` quantum bits, blank at first; each step takes in one bit of the README's light (half of a pair whose
    partner stays here, or blank) and out-1 blank ones, stirs all, and lets `out` glow away. Returns the state by steps"""
    s = State(); H = ["h%d" % i for i in range(room)]; P, g = [], []
    for h in H: s.zero(h)
    for t in range(steps):
        new = ["n%d.%d" % (t, i) for i in range(out)]
        if pairs: s.pair(new[0], "p%d" % t); P.append("p%d" % t)
        else: s.zero(new[0])
        for x in new[1:]: s.zero(x)
        s.act(H + new, haar(2 ** (room + out), rng)); g += H[:out]; H = H[out:] + new
        yield s, list(H), list(P), list(g)

# ---------------------------------------------------------------- the count

def most(k, g, room): return min(k + g, room)                                  # the ceiling: theorem and room
def parts(k, g, room=1.0):
    """a stirred hole: shared with all that stays; with the partners alone; with the glow alone"""
    h = min(k + g, room); glow = min(g, room + k); return h, (h + k - glow) / 2, (h + glow - k) / 2


def hole(l):
    l3 = HB * G / C ** 3 * l; r = (2 * N * L2 * l3 / PI ** 2) ** (1 / 3); return r, 3 * PI * C ** 4 * r * r / (8 * G * l)


def light_in(l, g):
    """bits of hot light of weight E in a ball as wide as the hole, over N"""
    r, E = hole(l); e = E * r / (HB * C); t = (e / (g * PI ** 2 / 30 * 4 * PI / 3)) ** .25; return 4 / 3 * e / t / L2 / N


def glow_rate(g, b=2.0):
    """bits a clock from a hole of five directions into our plane, by rays (aim b radii): an upper end"""
    T = 1 / (2 * PI); P = g * PI ** 2 / 120 * 4 * PI * b * b * T ** 4; return 4 / 3 * P / T / L2


LANE = PI / 6 / (2 * PI) / L2                                                    # bits a clock on one lane
def alone(kap, beta, p):
    """a hole left alone, k = kap N at first, glow beta bits for each bit lost, energy going so that room = (1-t)^p:
    the most it shares, over N, and when"""
    x = (kap + beta) / (1 + beta); return x, 1 - x ** (1 / p)


def numbers():
    r2 = math.sqrt(2); full = lambda gam, k: 1 / (gam + k)
    z3, z4 = 1.2020569031595942, PI ** 4 / 90
    grain = 4 * z4 / z3 / L2
    return dict(
        flash_light=light_in(ELLS[0], 2), flash_all=light_in(ELLS[0], 106.75), flat=2 * PI * hole(ELLS[0])[1] * hole(ELLS[0])[0] / (HB * C) / L2 / N,
        glow_young=67 * glow_rate(106.75), glow_roomy=100 * glow_rate(10.75), glow_lines=2 * 8 * 1.9e9 * LANE * 49, glow_lines_N=2 * 8 * 1.9e9 * LANE * 49 / N,
        gamma=r2, full_pairs=full(r2, 1), full_known=full(r2, 0), partners_end=parts(1, r2)[1], glow_end=parts(1, r2)[2], partners_peak=full(r2, 1),
        light19=parts(1, 1.9)[1], full19=full(1.9, 1), full40=full(4.0, 1), known19=full(1.9, 0), known40=full(4.0, 0),
        alone_x=alone(0, 4 / 3, .75)[0], alone_t=alone(0, 4 / 3, .75)[1], lines_x=alone(0, 2, 1.5)[0], lines_t=alone(0, 2, 1.5)[1],
        page_x=alone(0, 1.4847, 2 / 3)[0], page_t=alone(0, 1.4847, 2 / 3)[1],
        grain=grain, grains=N / grain, spin=1 / grain, half_way=min(.5 * 4 / 3, 1 + .5 * 4 / 3))

# ---------------------------------------------------------------- the checks

def c01(m=0):
    """light alone, in one known state: nought shared; whatever its own side does, still nought"""
    rng = np.random.default_rng(1); s = State()
    for x in "abcd": s.zero(x)
    if m: s.pair("e", "f")
    else: s.zero("e").zero("f")
    s.act(list("cdf"), haar(8, rng)); a = s.shared(list("abe"), list("cdf")); s.act(list("abe"), haar(8, rng))
    return abs(a) < 1e-9 and abs(s.shared(list("abe"), list("cdf"))) < 1e-9


def c02(m=0):
    """each grain with a partner here: as many as the partners hold, 3 for 3, and each side's own doings leave it so"""
    rng = np.random.default_rng(2); s = State()
    for i in range(3): s.pair("a%d" % i, "b%d" % i)
    A, B = ["a0", "a1", "a2"], ["b0", "b1", "b2"]; s.act(A, haar(8, rng)); s.act(B, haar(8, rng))
    return abs(s.shared(A, B) - 3 + m) < 1e-9


def c03(m=0):
    """what is shared can't grow by what one side does alone, loss included (40 states with a third party, half of them
    with nothing shared at first; chance doings)"""
    rng = np.random.default_rng(3); worst = -9
    ket = lambda d: (lambda z: z / np.linalg.norm(z))(rng.normal(size=d) + 1j * rng.normal(size=d))
    for i in range(40):
        s = State().add(list("aAbBe"), ket(32)) if i % 2 else State().add(["a", "A"], ket(4)).add(["b", "B", "e"], ket(8))
        x = s.shared(["a", "A"], ["b", "B"]); s.zero("w"); s.act(["a", "A", "w"] + (["b"] if m else []), haar(16 if m else 8, rng))
        worst = max(worst, s.shared(["a", "A"], ["b", "B"]) - x)
    return worst < 1e-9


def c04(m=0):
    """one bit that passes changes the count by one at the most, up or down (60 states); a half pair does just that"""
    rng = np.random.default_rng(4); d = 0
    for _ in range(60):
        n = list("abcdefg"); s = State().add(n, (lambda z: z / np.linalg.norm(z))(rng.normal(size=128) + 1j * rng.normal(size=128)))
        for cut in range(1, 7):
            x = s.shared(n[:cut], n[cut:]); y = s.shared(n[:cut - 1], n[cut - 1:]) if cut > 1 else 0; d = max(d, abs(x - y))
    p = State().pair("x", "y"); one = p.shared(["x"], ["y"]) - 0
    return d <= 1 + 1e-9 - m * .9 and abs(one - 1) < 1e-9


def c05(m=0):
    """a write in full order: hole of 4, 4 in, 8 glow out. At each step the count lies between the theorem's two bounds, and
    within 0.9 of min(k + g, room), the slack of so small a hole (half and half lacks 0.72 by itself)"""
    for pairs in (True, False):
        for t, (s, H, P, g) in enumerate(write(4, 4, pairs, np.random.default_rng(5)), 1):
            h, k, gg = s.S(H), len(P), s.S(g)
            if not (abs(k - gg) - 1e-9 <= h <= min(k + gg, 4) + 1e-9): return False
            if abs(h - most(k, 2 * t, 4 if not m else 99)) > .9: return False
    return True


def c06(m=0):
    """how the count falls to partners and glow: the formula against the same run (hole of 5; 4 in, 8 out), within 0.7"""
    for t, (s, H, P, g) in enumerate(write(5, 4, True, np.random.default_rng(6)), 1):
        h, p, gl = parts(t / 5, 2 * t / 5 * (1 - m * .6)); a, b = s.shared(H, P), s.shared(H, g)
        if abs(a - 5 * p) > .7 or abs(b - 5 * gl) > .7 or abs(a + b - s.S(H)) > 1e-9: return False
    return True


def c07(m=0):
    """a settled list of 3 bits on light in known states: what the hole by itself can tell and what it shares add up to its
    room at the most; when it is full it can tell next to nothing (all 8 lists)"""
    us = [haar(2 ** 6, np.random.default_rng(70 + t)) for t in range(3)]; tell = []
    rows = {0: [], 1: [], 2: []}
    for M in range(8):
        s = State(); H = ["h%d" % i for i in range(4)]; g = []
        for h in H: s.zero(h)
        for t in range(3):
            new = ["n%d.0" % t, "n%d.1" % t]; s.add([new[0]], [1 - (M >> t & 1), M >> t & 1]).zero(new[1])
            s.act(H + new, us[t]); g += H[:2]; H = H[2:] + new; a = s.split(H)[0]; rows[t].append(a @ a.conj().T)
    for t in range(3):
        sh = sum(map(entropy, rows[t])) / 8; told = entropy(sum(rows[t]) / 8) - sh; tell.append((told, sh))
        if told + sh > 4 - m * 1.5 + 1e-9: return False
    return tell[-1][1] > 3.1 and tell[-1][0] < .7


def c08(m=0):
    """a write on lines: in on one plane, out on both, as much energy in as out: 1.41 bits glow for each one in (the record's);
    full from 0.41 of the write with partners, 0.71 without; at its end 0.29 N with the partners, 0.71 N with the glow"""
    Tin = math.sqrt(2 - m); gam = 2 / Tin; n = numbers(); h, p, gl = parts(1, gam)
    return near(gam, 1.4142) and near(n["full_pairs"], .414) and near(n["full_known"], .707) and near(p, .293) and near(gl, .707) and h == 1


def c09(m=0):
    """a hole left alone: with no fresh light it never shares all its room. 4/7 N at 0.526 of its life by free waves, 2/3 N at
    0.237 along lines; the same sum gives print's 0.59754 and 0.53810 in four directions"""
    n = numbers(); return near(n["page_x"] + m * .01, .59754, 1e-4) and near(n["page_t"], .53810, 1e-4) and near(n["alone_x"], 4 / 7, 1e-9) and near(n["alone_t"], .526, 2e-3) and near(n["lines_x"], 2 / 3, 1e-9) and near(n["lines_t"], .237, 2e-3)


def c10(m=0):
    """the README's own hole: 8.5e-18; 2.1e-16 m, 1.5e19; 6.1e17 J; loose light of that weight and size holds 5e-8 N, all known
    kinds 1.4e-7; the bound proved in flat space is 1.5 N"""
    a, b = hole(ELLS[0]), hole(ELLS[1]); n = numbers()
    return near(a[0], 8.49e-18) and near(b[0], 2.135e-16) and near(a[1], 1.54e19) and near(b[1], 6.13e17) and near(n["flash_light"], 5.1e-8) and near(n["flash_all"] * (1 + m), 1.38e-7) and near(n["flat"], 1.5, 1e-9)


def c11(m=0):
    """a young hole's glow: some 230 bits at the most in 67 clocks; some 34 in 100 clocks of the roomier, cooler one; a lane has
    0.12 a clock; on the one hole's lines 2e11 in 49 clocks, 7e-18 N"""
    n = numbers(); return near(n["glow_young"] * (1 + m), 229) and near(n["glow_roomy"], 34.5) and near(LANE, .1202) and near(n["glow_lines"], 1.79e11) and near(n["glow_lines_N"], 7.2e-18)


def c12(m=0):
    """a grain of hot light has 5.19 bits of disorder, so N bits are 4.8e27 grains; spin alone, one bit a grain, gives 0.19 N"""
    n = numbers(); return near(n["grain"] - m, 5.19) and near(n["grains"], 4.81e27) and near(n["spin"], .193)


def c13(m=0):
    """the least cut, print's rule, and the stirred count are one: no cut costs k + g, a cut at the face costs the room"""
    for kap in (0, .3, 1):
        for gam in (1, math.sqrt(2), 1.9, 4):
            for i in range(101):
                s = i / 100; cuts = [kap * s + gam * s, 1.0 - m * .1]
                if abs(min(cuts) - parts(kap * s, gam * s)[0]) > 1e-12: return False
    return True


def c14(m=0):
    """two worlds: our side the same to the last number, its partner at n in the one and elsewhere in the other: nobody here can
    tell, so «a chosen n shares them beforehand» can't be had by a sum"""
    a = State().pair("us", "n").zero("else"); b = State().pair("us", "else").zero("n")
    r = [x.split(["us"])[0] for x in (a, b)]; same = np.allclose(r[0] @ r[0].conj().T, r[1] @ r[1].conj().T)
    return same and abs(a.shared(["us"], ["n"]) - 1) < 1e-9 and abs(b.shared(["us"], ["n"]) - m) < 1e-9


def c15(m=0):
    """a hole at rest with two outsides: what the sides share is just the heat's own disorder, by any levels; and it stays
    when the one clock runs forward and the other back"""
    lv = np.random.default_rng(15).uniform(0, 3, 16); w = np.exp(-lv); w /= w.sum(); M = np.diag(np.sqrt(w)).astype(complex)
    p = np.linalg.svd(M, compute_uv=False) ** 2; heat = -(w * np.log2(w)).sum(); t = 1.7
    turned = np.diag(np.exp(-1j * lv * t)) @ M @ np.diag(np.exp(1j * lv * t * (1 - 2 * m)))
    return abs(-(p * np.log2(p)).sum() - heat) < 1e-9 and np.allclose(turned, M)


def c16(m=0):
    """each new pair at an edge that looks nearly empty adds to the count (print's theorem): its two-line proof leans on the sum
    rule for three parts, S(AB) + S(BC) >= S(A) + S(C), tried on 60 states"""
    rng = np.random.default_rng(16); ok = True
    for _ in range(60):
        s = State().add(list("abcde"), (lambda z: z / np.linalg.norm(z))(rng.normal(size=32) + 1j * rng.normal(size=32)))
        ok &= s.S(["a", "b"]) + s.S(["b", "c"]) >= s.S(["a"]) + s.S(["c"]) + m * 1.5 - 1e-9
    return ok


def c17(m=0):
    """where the hole runs out half to each side what n has shares at least 0.67 N with ours, stirred; all to n: N"""
    f = lambda c, beta: min(c * beta, 1 + (1 - c) * beta, 1.0); return near(f(.5 - m * .1, 4 / 3), .667) and f(1, 4 / 3) == 1 and f(.5, 2) == 1


def c18(m=0):
    """the numbers of the .tsv are this program's own"""
    n = numbers(); R = rows(); seen = 0
    for r in R:
        if r["key"] in n: seen += 1; ok = near(float(r["value"]), n[r["key"]] * (1 + m), .03)
        elif r["key"] != "–": return False
        else: ok = True
        if not ok: return False
    return seen >= 24


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18]


def rows(): return list(csv.DictReader(open(os.path.join(HERE, "..", "SHAREDCOUNT-998.tsv"), encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE))


def words():
    print("the changes of words have been carried (WORDS-998-S8.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """the page's form; each old text stands just once in its file"""
    p = open(os.path.join(HERE, "SHAREDCOUNT-998.md"), encoding="utf8").read(); L = p.rstrip("\n").split("\n"); bad = []
    body = [l for l in L if not l.startswith("|")]; flat = " ".join(p.split()); last = flat.split("**For M, in plain words.**")[1]
    bad += ["%d lines" % len(body)] * (len(body) > 100) + ["%d long: %s" % (len(l), l[:60]) for l in body if len(l) > 121]
    bad += ["for M: %d words" % len(last.split())] * (len(last.split()) > 130) + ["a question"] * ("?" in last)
    bad += ["missing: " + x for x in ("No second reader yet.", "**The answer.**", "What goes against it, strongest first", "What it does for the rows", "Words to change", "Least sure") if x not in flat]
    bad += ["order"] * (not flat.index("**The answer.**") < flat.index("strongest first") < flat.index("What it does for the rows") < flat.index("Words to change"))
    bad += ["quotes in quotes"] * any("«" in q[1:] for q in re.findall(r"«[^»]*»", p))
    for name, old in re.findall(r"^\| `([^`]+)` \| «([^»]*)» →", p, re.M):
        f = next((x for x in (os.path.join(D68, name), os.path.join(HERE, "..", "P", name)) if os.path.exists(x)), None)
        n = open(f, encoding="utf8").read().count(old.replace("¦", "|")) if f else -1
        bad += ["%s: stands %d times: %s" % (name, n, old[:50])] * (n != 1)
    print("words: %d lines outside tables, %d words for M; %s" % (len(body), len(last.split()), bad or "all right")); return len(bad)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--table" in a: print("\n".join("%s\t%.4g" % x for x in numbers().items())); sys.exit(0)
    if "--mutants" in a:
        left = [f.__name__ for f in CHECKS if f(1)]; print("mutants caught %d/%d" % (len(CHECKS) - len(left), len(CHECKS)), left); sys.exit(bool(left))
    if "--words" in a: sys.exit(1 if words() else 0)
    bad = 0
    for f in CHECKS: ok = bool(f()); bad += not ok; print("[%s] %s %s" % ("ok" if ok else "FAIL", f.__name__, " ".join(f.__doc__.split())))
    print("selftest %d/%d" % (len(CHECKS) - bad, len(CHECKS))); sys.exit(bool(bad))
