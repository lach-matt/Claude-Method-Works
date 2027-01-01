#!/usr/bin/env python3
"""check_anyn_1001.py -- second reading of item 1001 (ANYN-1001.md): own sums, none of the page's code used.
--selftest (c01 to c15), --mutants (one broken copy each), --lean, --words (this check page against its sums and the
page it mends).  Each under a minute, one process.  Labels: exact, computed, estimate, READ, recalled."""
import json, math, os, re, subprocess, sys
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = "/home/user/Claude-Method-Works/"
D68 = REPO + "research/warp-drive/docket68/"
AME = REPO + "extracted/archives/restore-point-2-13/captures/AME2020-TableI.tsv"
PAGE = os.path.join(HERE, "..", "..", "N", "ANYN-1001.md")
LEAN = "/root/sci/bin/lean/lean"
PI, LN2 = math.pi, math.log(2)
G, C, HB = 6.67430e-11, 299792458.0, 1.054571817e-34
LP = math.sqrt(HB * G / C ** 3)
BODY, ELLS = 2.5e28, (0.667e-9, 10.607e-6)
ME, NP, MPE = 0.51099895, 1.29333, 1836.15267          # MeV, MeV, weight of a proton in electrons
MUT, OUT = set(), {}
m = lambda k: k in MUT


# ------------------------------------------------------------------ holes
def hole(D, S, g=1.0):
    """an empty hole at rest in D directions from its face's count S (in quarters): width, weight; hbar = c = 1"""
    om = 2 * PI ** ((D - 1) / 2) / math.gamma((D - 1) / 2)
    r = (4 * g * S / om) ** (1 / (D - 2))
    return r, (D - 2) * om * r ** (D - 3) / (16 * PI * g)


def c01():
    """width x weight over N ln2 is (D-2)/4pi in four to eight directions, for any gravity; and heat's law agrees"""
    v, ok = [], True
    for D in range(4, 9):
        for g in (1e-9, .5, 1., 1e7):
            r, M = hole(D, 3.7, g)
            k = r * M / 3.7
            ok &= abs(k * 4 * PI / (D - (2 if not m("c01") else 3)) - 1) < 1e-12
            h = 1e-5; dM = (hole(D, 3.7 * (1 + h), g)[1] - hole(D, 3.7 * (1 - h), g)[1]) / (2 * h * 3.7)
            ok &= abs(dM / ((D - 3) / (4 * PI * r)) - 1) < 1e-8     # the slope of weight by count is the hole's warmth
        v.append((D - 2) / 2)
    OUT["factors"] = v
    return ok, "in units of N ln2 hbar c / 2pi: " + ", ".join("%g" % x for x in v)


def family(N):
    d = json.load(open(D68 + "lemmas/data/gmid_N%d.json" % N))
    a = np.array(sorted((float(k), v["R4"], v["AH"]) for k, v in d.items() if float(k) >= .12 - 1e-9))
    return a[:, 0], a[:, 1], a[:, 2] / 4


def c02():
    """the record's family weighed anew: how far off its first weight is, the middle's factor, the far end on both grids"""
    from scipy.interpolate import CubicSpline
    heavy, far, ends = [], [], []
    for N in (20, 24):
        b, R, S = family(N); w = (2 * S / PI ** 2) ** (1 / 3)
        cool = 1 - w / (2 * b) * (1 if not m("c02") else 1.1)      # 1 - T/T(plain five directions) at the same count
        for lo, hi, deg in ((0, 5, 1), (0, 6, 2), (1, 7, 2), (0, 8, 3)):
            c = np.polyfit(w[lo:hi], cool[lo:hi] / w[lo:hi], deg)[::-1]; q = w[0]
            E0 = 3 * PI / 4 * (q * q / 2 - sum(ck * q ** (k + 3) / (k + 3) for k, ck in enumerate(c)))
            heavy.append(3 * PI / 8 * q * q / E0 - 1)
        f = CubicSpline(np.log(b), np.log(S)); x = np.linspace(math.log(b[0]), math.log(b[-1]), 40001)
        s = np.exp(f(x)); t = 1 / (4 * PI * np.exp(x)); up = float(np.sum((t[1:] + t[:-1]) / 2 * np.diff(s)))
        far.append((E0 + up) / math.sqrt(S[-1] / (4 * PI)) - 1); ends.append(2 * PI * R[0] * E0 / S[0])
    OUT["heavy"], OUT["far"], OUT["middle"] = (min(heavy), max(heavy)), far, ends
    ok = .16 < min(heavy) and max(heavy) < .18 and abs(ends[0] - 1.33) < .01 and abs(ends[1] - 1.33) < .01
    ok &= -1.6e-3 < far[0] < -1.3e-3 and -1.1e-3 < far[1] < -7e-4
    return ok, "first weight %.1f to %.1f in 100 over; factor %.3f, %.3f at 0.2 l; far end %.1e (coarse), %.1e (fine)" % (
        100 * min(heavy), 100 * max(heavy), *ends, *far)


def c03():
    """a hole of N bits alone at n, in our bulk, n at gravity g: small, it is as ours at every g; wide, root g and 1/root g"""
    ok, S = True, BODY * LN2
    for g in (1e-6, .12, .5, 1., 3., 1e6):
        x = math.sqrt(g)
        r0, M0 = hole(5, S, 1.0); r, M = hole(5, S, 1.0 if not m("c03") else x ** 3)   # the bulk's own gravity has no g in it
        R0, W0 = hole(4, S, 1.0); R, W = hole(4, S, g)
        ok &= abs(r / r0 - 1) < 1e-12 and abs(M / M0 - 1) < 1e-12 and abs(R / R0 - x) < 1e-9 * x and abs(W / W0 * x - 1) < 1e-9
        if g == .5: OUT["page says"] = x
    return ok, "small: 1 and 1 at every gravity (the page's row has %.2f at half); wide: x and 1/x" % OUT["page says"]


def c04():
    """where both planes run into the README's hole, n's gravity is ours there; an n of half our gravity lies far off"""
    near, off = [], []
    for l in ELLS:
        r = (2 * BODY * LN2 / PI ** 2 * LP * LP * l) ** (1 / 3)
        near.append(math.expm1(2 * 2 * r / l)); off.append(.5 * LN2 * l / r * (1 if not m("c04") else .01))
        OUT.setdefault("r", []).append(r)
    OUT["near"], OUT["off"] = near, off
    return near[0] < 5.3e-8 and near[1] < 9e-11 and abs(off[0] / 2.7e7 - 1) < .03 and abs(off[1] / 1.7e10 - 1) < .03, \
        "gravity ours to %.0e; %.0e; half our gravity is 0.35 l down, %.1e; %.1e widths" % (*near, *off)


def c05():
    """the same face, the weight told in n's far sky of pace x: the product there is 1/x times the law's"""
    r, M = hole(5, 9.0); x = math.sqrt(.5); far = M / x if not m("c05") else M
    OUT["far sky"] = r * far / (r * M)
    off = [math.sqrt(1 - .6 ** 2), 1.0]                             # a round hole on our plane, cut 0.6 widths up: 0.8 wide
    return abs(OUT["far sky"] - 1.414) < 1e-3 and abs(off[0] - .8) < 1e-12, "%.2f at half our gravity; a cut 0.6 off the middle is %.1f wide at pace 1" % (OUT["far sky"], off[0])


def c06():
    """lines on a hole put the product up by 1 to 2; a growing sky takes it down to 2/3"""
    up = [1 + q * q for q in (0, .5, 1)]; u = np.linspace(0, 1 / math.sqrt(3), 1001)
    down = float(min(1 - u * u)) if not m("c06") else 0.5
    return up[0] == 1 and up[-1] == 2 and abs(down - 2 / 3) < 1e-9, "1 to %g; to %.3f" % (up[-1], down)


# ------------------------------------------------------------------ bodies
def c07():
    """the strong pull: loose grains at 0.90 by the printed sum; into helium cores as early as 0.99"""
    a, b, c = 82, 44, 30                                            # READ, 0712.2968, eq. 3: oxygen, MeV a grain
    zero = (b + c) / a if not m("c07") else b / a
    first = 1 - (92.162 - 3 * 28.296) / 12 / a, 1 - (127.619 - 4 * 28.296) / 16 / a      # if helium doesn't feel it
    OUT["strong"] = (zero, first)
    return abs(zero - .9024) < 1e-3 and all(.985 < x < .995 for x in first), "%.3f; carbon %.3f, oxygen %.3f at the earliest" % (zero, *first)


W = {}


def table():
    if not W:
        for ln in open(AME):
            if ln[0] != "#" and ln.strip():
                z, n, _, _, dm = ln.split("\t")[:5]; W[int(z), int(n)] = float(dm) / 1e3
    return W


def push(z, a):
    """a core's own electric push, MeV, from its measured width (a fit: 0.836 a^(1/3) + 0.570; helium 1.6755)"""
    if z < 2: return 0.0
    r = 1.6755 if a == 4 else .836 * a ** (1 / 3) + .570
    return .6 * 1.43996 * z * (z - 1) / (math.sqrt(5 / 3) * r)


def lasts(z, a, Q, k):
    """log10 of the half-life in seconds against sending out a helium core of energy Q"""
    if Q <= 0: return 999.
    mu = 3727.4 * (a - 4) * 931.5 / ((a - 4) * 931.5 + 3727.4); R = 1.2 * ((a - 4) ** (1 / 3) + 4 ** (1 / 3))
    b = 2 * (z - 2) * 1.43996 * k / Q
    if b <= R: return -21.
    x = R / b
    return -21.66 + 2 * math.sqrt(2 * mu * Q) / 197.327 * b * (math.acos(math.sqrt(x)) - math.sqrt(x * (1 - x))) / math.log(10)


def helium(z, n, k):
    return W[z, n] - W[z - 2, n - 2] - W[2, 2] + (k - 1) * (push(z, z + n) - push(z - 2, z + n - 4) - push(2, 4))


def has(z, k, split, years=9.5):
    """does element z have an isotope that lasts at light k and neutron less hydrogen atom = split"""
    T = table(); d = split - (T[0, 1] - T[1, 0])
    if z == 1: return split > 0
    for n in range(z // 2, 2 * z + 12):
        if not all(q in T for q in ((z, n), (z + 1, n - 1), (z - 1, n + 1), (z - 1, n), (z, n - 1), (z - 2, n - 2))): continue
        a = z + n; w = T[z, n]
        if w - T[z + 1, n - 1] - (k - 1) * (push(z + 1, a) - push(z, a)) + d >= 0: continue
        if w - T[z - 1, n + 1] + (k - 1) * (push(z, a) - push(z - 1, a)) - d >= 0: continue
        if T[z - 1, n] + T[1, 0] - w - (k - 1) * (push(z, a) - push(z - 1, a - 1)) <= 0: continue
        if T[z, n - 1] + T[0, 1] - w <= 0 or lasts(z, a, helium(z, n, k), k) < years: continue
        if (z, n) == (6, 6) and w - 3 * T[2, 2] + (k - 1) * (push(6, 12) - 3 * push(2, 4)) > 0: continue
        return True
    return False


TWELVE = (1, 6, 7, 8, 11, 12, 15, 16, 17, 19, 20, 26)


def c08():
    """light's strength: the sum first tried on seven known givers of helium cores; then iodine, and the twelve"""
    table(); worst = 0
    for z, n, seen in ((92, 146, 17.15), (90, 142, 17.64), (88, 138, 10.70), (62, 85, 18.52), (60, 84, 22.86), (84, 128, -6.5), (52, 54, -4.1)):
        worst = max(worst, abs(lasts(z, z + n, helium(z, n, 1), 1) - seen))     # recalled half-lives
    top = lambda z, lo, hi, y=9.5: next((k for k in np.arange(lo, hi, .01) if not any(has(z, k + i * .01, .7823 - 1.0 * (k - 1), y) for i in range(3))), None)
    i1, i2 = top(53 if not m("c08") else 20, 1.0, 2.0) or 9, top(53, 1.0, 2.0, 17) or 9
    plain = 1 + .7823
    main = all(has(z, k, .7823 - (k - 1)) for z in TWELVE[1:] for k in (1, 1.2, 1.4, 1.6, 1.78, 2.0, 2.2))
    OUT["iodine"] = (i2, i1)
    return worst < 1.3 and 1.25 < i2 <= i1 < 1.4 and main and abs(plain - 1.78) < .01, \
        "known ones within %.1f powers of ten; iodine gone from %.2f to %.2f; hydrogen from %.2f; the other eleven hold to 2.2" % (worst, i2, i1, plain)


def c09():
    """neutron less proton: from the electron's weight to where chlorine, and where iodine, has no lasting isotope"""
    off = {}
    for z, y in ((17, 9.5), (53, 9.5), (53, 17)):
        v = .7823
        while has(z, 1, v, y): v += .02
        off[z, y] = v + ME
    low = ME if not m("c09") else .3
    ok = all(has(z, 1, d) for z in TWELVE for d in (.01, 3, 6, 9, 12)) and has(1, 1, .001) and not has(1, 1, -.001)
    OUT["split"] = off
    return ok and abs(low - .511) < 1e-3 and abs(off[17, 9.5] - 12.92) < .05 and 7 < off[53, 17] < off[53, 9.5] < 9.3, \
        "0.511 to %.1f (chlorine); to %.1f or %.1f with iodine" % (off[17, 9.5], off[53, 17], off[53, 9.5])


def c10():
    """the electron's weight, all else as ours: hydrogen swallows it from 2.5 times ours; and each alone is not together"""
    top = NP / ME * (1 if not m("c10") else 10); one_in = MPE / top
    keeps = lambda light, el: NP - 1.00 * (light - 1) > ME * el
    water = (5.0 / (5.0 - 3.16)) ** 2                               # recalled: water's tie 5.0 deep, 3.16 kcal/mol left after the swing
    OUT["electron"] = (top, one_in, MPE / water)
    return 725 < one_in < 726 and keeps(1.5, 1) and keeps(1, 1.6) and not keeps(1.5, 1.6), \
        "%.2f times ours, 1 in %.0f; light 1.5 with 1.6 loses it; water's ties by 1 in %.0f" % (top, one_in, MPE / water)


def c11():
    """a bond's window: from hydrogen's own kinds (15, 18, 22, 26 levels, recalled), in the cores' weight; then other bonds"""
    u = lambda a, b: (a - 5.4858e-4) * (b - 5.4858e-4) / (a + b - 2 * 5.4858e-4)
    H, D, T = 1.00782503, 2.01410178, 3.01604928; lo, hi = 0, 99
    for a, b, n in ((H, H, 15), (H, D, 18), (D, D, 22), (T, T, 26)):
        s = math.sqrt(u(a, b) / u(H, H)); lo, hi = max(lo, (n - .5) / s), min(hi, (n + .5) / s)
    mid = (lo + hi) / 2; win = ((14.5 / mid) ** 2, (15.5 / mid) ** 2)
    if m("c11"): win = (1 / win[1], 1 / win[0])                      # the electron's window taken for the cores'
    k = 60; other = ((k + .5) / (k - .5)) ** 2 - 1
    rng = np.random.default_rng(1); room = []                        # forty sorts of bond, 20 to 100 levels: what stays alike
    for _ in range(400):
        n = rng.uniform(20, 100, 40); f = np.floor(n + .5)
        room.append(min(((f + .5) / n) ** 2) - max(((f - .5) / n) ** 2))
    OUT["bond"] = (win, other, float(np.median(room)))
    return abs(win[0] - .90) < .01 and abs(win[1] - 1.03) < .01 and .03 < other < .04 and np.median(room) < 3e-3, \
        "cores %.2f to %.2f, so the electron %.2f to %.2f; sixty levels: %.3f wide; forty bonds together: %.1e" % (*win, 1 / win[1], 1 / win[0], other, np.median(room))


def c12():
    """a body's own weight: its two halves' pull on flesh and bone, and the squeeze in its middle on the bonds"""
    M, L, rho = 70., 1.7, 1000.; a = math.sqrt(M / (rho * PI * L)); x = (np.arange(4000) + .5) * L / 8000
    F = G * (M / L) ** 2 * float(np.sum(1 / np.sqrt(x ** 2 + a * a) - 1 / np.sqrt((x + L / 2) ** 2 + a * a))) * L / 8000
    if m("c12"): F /= 1e5
    p, mid = F / (PI * a * a), PI * G * rho ** 2 * a * a
    OUT["weight"] = ((1e3 / p, 1e4 / p), (5e3 / F, 1e4 / F), (1e8 / mid, 2.2e9 / mid))
    return 1e8 < 1e3 / p < 3e8 and 1e10 < 5e3 / F < 5e10 and 1e13 < 1e8 / mid < 1e14, \
        "flesh gives at %.0e to %.0e; bones at %.0e to %.0e; bonds at %.0e to %.0e" % sum(OUT["weight"], ())


def c13():
    """two cores and one electron: the distance at rest, in n's own atom lengths, is one number for any light and weight"""
    def best(al, me):
        a0 = 1 / (al * me); R = np.linspace(1.5, 4, 20001) * a0; q = R / a0; s = np.exp(-q) * (1 + q + q * q / 3)
        j = 1 / q - np.exp(-2 * q) * (1 + 1 / q); k = np.exp(-q) * (1 + q)
        E = al * al * me * (-.5 - (j + k) / (1 + s) + 1 / q)          # a plain two-sided wave; in joules of n
        i = int(np.argmin(E)); return R[i] / (a0 if not m("c13") else 137.036), E[i] / (al * al * me)
    v = [best(al, me) for al, me in ((1 / 137.036, 1), (.2 / 137.036, 1), (1.3 / 137.036, .7), (1 / 137.036, 2.5))]
    OUT["shape"] = v[0]
    return max(abs(x[0] / v[0][0] - 1) + abs(x[1] / v[0][1] - 1) for x in v) < 1e-9, "%.3f atom lengths, %.4f of the atom's energy, at four n's" % v[0]


def c14():
    """kinds of light that the way out asks: the face's life falls by their logarithm, so K t(K) is what counts"""
    t = lambda K: 65.6 - math.log(K / 100)
    lo, hi = 1e27, 9e28
    for _ in range(200):
        mid = math.sqrt(lo * hi); lo, hi = (mid, hi) if mid * t(mid) < 1.5e27 * 64 else (lo, mid)
    K = lo if not m("c14") else 1.5e27
    return 1.5e28 < K < 2.5e28 and 4 < t(K) < 6, "%.1e kinds, %.1f clocks" % (K, t(K))


def c15():
    """by its place on the wave alone n differs in gravity and nothing else: the body's one condition is x^2 under a bound"""
    ok = True
    for x in (1e-5, .5, 1., 1e4, 2e6):
        e, mp, al = 1 * x, MPE * x, 1 / 137.036                      # every weight told in our clocks goes by x
        g = x * x if not m("c15") else 1.0
        ok &= abs(mp / e - MPE) < 1e-9 and (g < OUT.get("weight", ((2e8,),))[0][0]) == (x < 1.4e4)
    return ok, "weights' ratios and light stay; gravity goes as x^2, flesh holds to x of some 1e4"


CHECKS = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15]


def selftest():
    good = 0
    for f in CHECKS:
        ok, t = f(); good += bool(ok); print("%s %s  %s\n      %s" % ("ok  " if ok else "FAIL", f.__name__, f.__doc__, t))
    print("selftest: %d/%d" % (good, len(CHECKS))); return good == len(CHECKS)


def mutants():
    c12(); caught = 0
    for f in CHECKS:
        MUT.clear(); MUT.add(f.__name__); ok, _ = f(); MUT.clear(); caught += not ok
        if f is c12: c12()
        print("  [%s] %s" % ("caught" if not ok else "MISSED", f.__name__))
    print("mutants: %d/%d" % (caught, len(CHECKS))); return caught == len(CHECKS)


FALSE = (("r = r' ∧ E = E' := by", "r = r' ∧ E = E' + 1 := by"), ("x = 1 := by", "x = 2 := by"),
         ("x * (r * E') = r * E := by", "r * E' = r * E := by"), ("¬ (split * 10 - share * 5 > e * 16)", "(split * 10 - share * 5 > e * 16)"),
         ("h * a = q * (m * a * a) := by", "h * a = q * (m * a) := by"), ("u * u + 2 * (u * w) + w * w := by", "u * u + (u * w) := by"))


def lean():
    src = open(os.path.join(HERE, "CheckAnyN1001.lean"), encoding="utf-8").read()
    run = lambda t: subprocess.run([LEAN, "--stdin"], input=t.encode(), capture_output=True)
    a = run(src); clean = a.returncode == 0 and b"sorry" not in a.stdout
    n = sum(1 for o, w in FALSE if src.count(o) >= 1 and run(src.replace(o, w, 1)).returncode != 0)
    print("lean: %s, %d theorems; %d/%d false copies refused" % ("clean" if clean else "FAILS", src.count("\ntheorem "), n, len(FALSE)))
    return clean and n == len(FALSE)


def words():
    print("the changes of words have been carried (WORDS-1001.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    """this page's form, and each old text standing once in the page it mends; M's part, no question, 140 words"""
    page = open(os.path.join(HERE, "CHECK-ANYN-1001.md"), encoding="utf-8").read(); ok = True
    def say(c, t):
        nonlocal ok
        ok &= bool(c); print("%s %s" % ("ok  " if c else "FAIL", t))
    body = [x for x in page.split("\n") if not x.startswith("|")]
    say(len(body) <= 75, "%d lines beside the tables" % len(body)); say(max(map(len, body)) <= 121, "longest %d" % max(map(len, body)))
    n = 0
    for f, cell in re.findall(r"^\| \*\*In `([^`]+)`.*?:\*\* \| (.*) \|$", page, re.M):
        t = open({"ANYN-1001.md": PAGE, "ANYN-1001.tsv": PAGE[:-2] + "tsv"}.get(f, D68 + f), encoding="utf-8").read()
        pairs = re.findall(r"«([^«»]*)» → «([^«»]*)»", cell)
        for o, w in pairs:
            n += 1
            if t.count(o) != 1: say(False, "%s: stands %d times: %s" % (f, t.count(o), o[:80]))
        say(cell.count("«") == cell.count("»") == 2 * len(pairs), "%s: %d pairs whole" % (f, len(pairs)))
    say(n >= 10, "%d changes, each old text once in its file" % n)
    last = page[page.index("**For M, in plain words.**") + 26:].split(); say(len(last) <= 140 and "?" not in " ".join(last), "for M: %d words" % len(last))
    say(page.rstrip().endswith(" ".join(last[-3:])), "M's part is last"); print("words:", "ok" if ok else "FAILS"); return ok


if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    sys.exit(0 if {"--selftest": selftest, "--mutants": mutants, "--lean": lean, "--words": words}[a]() else 1)
