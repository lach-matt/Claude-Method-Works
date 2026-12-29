#!/usr/bin/env python3
"""Item 968, second reader FK, on FIND-968-F.md and FIND-968-K.md. Own code, nothing taken from theirs (numpy, scipy).
  --selftest   every check, one line each      --mutants   a broken copy of each must fail
  --words      the numbers that CHECK-968-FK.md uses, the page's form, and that its old texts stand once
  --lean       Check968FK.lean, and broken copies of it refused
Plane sums: the heavy field's mass is 1, its size 1, so the bare push is 2. s: light's weight in the filling."""
import functools, itertools, math, os, re, subprocess, sys, tempfile
from fractions import Fraction as Fr
import numpy as np
from scipy.integrate import quad
from scipy.linalg import solveh_banded
from scipy.optimize import brentq, minimize
HERE = os.path.dirname(os.path.abspath(__file__))
BAD, HP = None, np.pi / 2
def bad(n): return BAD == n
C, G, HB, Q, MU = 2.99792458e8, 6.6743e-11, 1.054571817e-34, 1.602176634e-19, 1.25663706212e-6
SMALL, LARGE, ALPHA = 0.667e-9, 10.607e-6, 1 / 137.036
BODY, OLD = 2.5e28, 1.088e29                        # a body's bits: today's count, and the one 679 and 684 used

# ------------------------------------------------ a filling, by least energy (no differential equation solved)
def depth(n, L, a): return L * np.sinh(a * np.linspace(0, 1, n)) / np.sinh(a)
def cells(z):
    h = np.diff(z); w = np.zeros(len(z)); w[:-1] += h / 2; w[1:] += h / 2; return h, w
def wave(m2, s, h, w):                              # light's own wave for lines of strength one in the middle
    d = w * m2; d[:-1] += 1 / h; d[1:] += 1 / h; d[-1] += s
    ab = np.zeros((2, len(m2))); ab[1] = d; ab[0, 1:] = -1 / h; b = np.zeros(len(m2)); b[0] = 1
    return solveh_banded(ab, b)
def energy(v, B2, s, own, z, h, w):
    """own = None: the filling goes as sin u. own = (stiffness, hold): it has a field of its own, drawn to sin u."""
    n = len(z); u = np.concatenate([[0], v[:n - 1]]); S = np.sin(u)
    f = S if own is None else np.concatenate([[0], v[n - 1:]])
    c = wave(s * s * f * f, s, h, w); gu, du = np.zeros(n), 2 * np.diff(u) / h
    W = np.sum(np.diff(u)**2 / h) + np.sum(w * np.cos(u)**2) + (HP - u[-1])**2
    gu[1:] += du; gu[:-1] -= du; gu -= w * np.sin(2 * u); gu[-1] -= 2 * (HP - u[-1])
    if own is None:
        gu -= B2 * w * s * s * np.sin(2 * u) * c * c; g = gu[1:]
    else:
        e, k = own; q = f * f - S * S; gf, df = np.zeros(n), 2 * e * np.diff(f) / h
        W += e * np.sum(np.diff(f)**2 / h) + e * k * k / 4 * np.sum(w * q * q) + e * k * (1 - f[-1])**2
        gu -= w * e * k * k / 2 * q * np.sin(2 * u)
        gf[1:] += df; gf[:-1] -= df; gf += w * e * k * k * q * f; gf[-1] -= 2 * e * k * (1 - f[-1])
        gf -= 2 * B2 * w * s * s * f * c * c; g = np.concatenate([gu[1:], gf[1:]])
    return W + B2 * c[0], g, W, 2 * c[0]
def settle(B2, s, own, z, v):
    h, w = cells(z)
    r = minimize(lambda q: energy(q, B2, s, own, z, h, w)[:2], v, jac=True, method="L-BFGS-B",
                 options=dict(maxiter=20000, maxfun=40000, ftol=1e-15, gtol=1e-9, maxcor=40))
    _, _, W, N = energy(r.x, B2, s, own, z, h, w); return W, N, r.x
@functools.lru_cache(None)
def filling(s, own=None):
    """the field (x: the lines' weight over the push) at which the pull across turns into a push; light on light, cos^2
    = 1; does the lines' own answer rise all along?"""
    n = 260 if own else 400 if s <= 20 else 500
    z = depth(n, 14, 3.5 if s <= 5 or own else math.asinh(14 * math.sqrt(s)) + 1.5)
    v = 2 * np.arctan(np.tanh(z / 2)); v = v[1:] if own is None else np.concatenate([v[1:], np.sin(v)[1:]])
    W0, N0, v0 = settle(0, s, own, z, v); st = [v0]; seen = []
    def across(x):
        B2 = 2 * W0 * x / N0; W, N, st[0] = settle(B2, s, own, z, st[0]); seen.append((x, math.sqrt(B2) * N))
        return (W - B2 * N / 2) / W0
    lo, hi = .7, 1.1
    while across(hi) > 0:
        lo, hi = hi, hi * 1.35
        if hi > 60: return None, None, None
    x = brentq(across, lo, hi, xtol=2e-3); weak = None
    if own is None:
        e = 2e-3; a, b = (settle(2 * W0 * q / N0, s, own, z, v0)[1] / N0 for q in (e,
            2 * e)); weak = -(4 * a - b - 3) / 2 / e
    seen.sort(); return x, weak, all(p[1] < q[1] for p, q in zip(seen, seen[1:]))
def r_hole(bits, ell): return (2 * bits * math.log(2) / math.pi**2 * HB * G / C**3 * ell)**(1 / 3)
def charges(x, ell,
    r): return 4 * math.pi * r * r * math.sqrt(2 * MU * x * 3 * C**4 / (4 * math.pi * G * ell**2)) / (2 * math.pi
        * HB / Q)

def k01():
    """F's fields for a filling tied to the angle, again by least energy: 1.18; 1.31; 1.54; 2.00"""
    r = {s: filling(s)[0] for s in (1, 2, 5, 20)}; want = {1: 1.181, 2: 1.310, 5: 1.537, 20: 2.003}
    if bad("k01"): want[5] = 1.6
    return all(abs(r[s] - want[s]) < 4e-3 for s in r), r
def k02():
    """but the field goes on rising with light's weight in the filling, and light on light passes cos^2's at 20"""
    a, b, c = filling(5), filling(20), filling(300)
    top = c[0] if not bad("k02") else 1.9
    n = [charges(q[0], LARGE, r_hole(BODY, LARGE)) for q in (a, b, c)]
    return top > 3 and a[1] < .5 and .95 < b[1] < 1.05 and c[1] > 3, dict(field=(a[0], b[0], c[0]), light=(a[1], b[1],
        c[1]), charges=n)
def k03():
    """a filling with a field of its own: still a most, but anywhere from 1.6 to over 10"""
    r = {p: filling(p[0], p[1:])[0] for p in ((2, 10, 1), (2, 1, 1), (2, .1, 2), (5, .1, .3))}
    if bad("k03"): r["x"] = None
    v = list(r.values())
    return None not in v and min(v) < 1.7 and max(v) > 9, r
def k04():
    """strength that goes by the field's value, any four of them: a pull across at every field up to 1e8"""
    low = 9
    for D in (lambda u: np.cos(u)**2, lambda u: np.cos(u)**4, lambda u: np.cos(u)**2 * (1 + 5 * np.sin(u)**2),
        lambda u: np.cos(u)**2 * (1.2 + np.sin(u))):
        for x in (.1, 1, 10, 1e4, 1e8):
            low = min(low,
                quad(lambda u: np.cos(u)**2 / np.sqrt(np.cos(u)**2 + x * D(u)) - (0 if not bad("k04") else x * D(u)
                    / np.sqrt(np.cos(u)**2 + x * D(u))), -HP, HP, limit=200)[0])
    return low > 0, dict(least=low)
def k05():
    """684's 130 million belong to an older, larger body: a fifth of the push; its own most lies at 3.0 to 4.2e8"""
    r = r_hole(OLD if not bad("k05") else BODY, LARGE)
    n, most = charges(.2, LARGE, r), (charges(1, LARGE, r), charges(2, LARGE, r)); now = r_hole(BODY, LARGE)
    return abs(n / 1.326e8 - 1) < .01 and most[0] > 2 * n, dict(left=n, most=most, today_left=charges(.2, LARGE, now),
        today_most=(charges(1, LARGE, now), charges(2, LARGE, now)))
def k06():
    """a body's hole never comes near a most: it gives up charges as it shrinks, till it is as thin as our plane"""
    out = []
    for heavy in (410e12, 454e12):
        r = r_hole(BODY, LARGE); held = heavy * Q * 4 * ALPHA * r / (HB * C)
        x = (held / charges(1, LARGE, r))**2; out.append(r * math.sqrt(x))        # held goes as r, so x as 1/r^2
    thick = HB * C / (8.86e12 * Q); start = (15800 / charges(1, LARGE, r_hole(BODY, LARGE)))**2
    if bad("k06"): thick = 1e-22
    return all(q < 1.5 * thick for q in out) and start < 3e-8, dict(meets_at=out, thick=thick, now=start)
def k07():
    """the squeezed bundle of 679 (4 of its units, so x = 8) is over the most for any filling up to 300"""
    x = 4.0**2 / 2 if not bad("k07") else .5
    return x > filling(300)[0], dict(bundle=x, most=filling(300)[0])
def k08():
    """the lines don't bunch before the most is met: the answer to more lines rises all along"""
    r = [filling(s)[2] for s in (1, 2, 5, 20)]
    if bad("k08"): r.append(False)
    return all(r), r
def k09():
    """one place of rest is enough for 761's pairs, if the partners change places in the turn; not for a lone copy"""
    u = np.linspace(-7, 7, 101); one, two = (1 + np.sin(u)) / 2, (1 - np.sin(u)) / 2
    on = (1 + np.sin(u + np.pi)) / 2, (1 - np.sin(u + np.pi)) / 2
    swap = np.allclose(on[0], two) and np.allclose(on[1], one); lone = np.allclose(on[0], one)
    if bad("k09"): swap = lone
    hand = np.allclose(-np.sin(u + np.pi), np.sin(u))                             # a mirror turns a mass's sign too
    return swap and not lone and hand, dict(pair=swap, lone=lone, hand=hand)
def k10():
    """a slant from the start, by print's eq. 18: at most a tenth of the growth at 1 MeV, now some 1e-53"""
    H = 1.66 * math.sqrt(10.75) * 1e-6 / 1.2209e19 / 6.582e-25; now = 2 * H * LARGE / C * math.sqrt(.1) * (2.348e-10)**4
    if bad("k10"): now **= .5
    return now < 1e-52, dict(now=now)

# ------------------------------------------------ K
KINDS = [(6, Fr(1, 6), 3, 2, Fr(1, 3), 0), (3, Fr(-2, 3), 3, 1, Fr(-1, 3), 0), (3, Fr(1, 3), 3, 1, Fr(-1, 3), 0),
         (2, Fr(-1, 2), 1, 2, 0, 1), (1, Fr(1), 1, 1, 0, -1), (1, Fr(0), 1, 1, 0, -1)]   # parts, Y, colour, weak, B, L
def six(hands):
    s = [Fr(0)] * 6
    for m, y, c, w, b, l in KINDS[:6 if hands else 5]:
        x = b - l; s[0] += w * x * (c == 3); s[1] += c * x * (w ==
            2); s[2] += m * y * y * x; s[3] += m * y * x * x; s[4] += m * x**3; s[5] += m * x
    return s
def k11():
    """a light of the count: six sums; all nought with the hand, two short by one a family without"""
    a, b = six(True), six(False)
    if bad("k11"): b = six(True)
    return not any(a) and b == [0, 0, 0, 0, -1, -1], dict(without=[str(3 * q) for q in b])
def k12():
    """new uncharged kinds: one or two never, whatever their steps; three in whole steps two ways, in fractions
    endless"""
    two = 9 - 4 * Fr(27 - 3, 9)                     # x + y = 3 and x^3 + y^3 = 3 give xy = 24/9: under the root
    whole = {tuple(sorted((a, b, 3 - a - b))) for a in range(-200, 201) for b in range(-200,
        201) if a**3 + b**3 + (3 - a - b)**3 == 3}
    many = set()
    for p, q in itertools.product(range(-15, 16), range(1, 16)):
        t = Fr(p, q)
        if t not in (0, -1):
            a = -2 * (1 + t + t * t) / (t * (1 + t)); v = tuple(sorted((1 - a, 1 - t * a, 1 + (1 + t) * a)))
            assert sum(v) == 3 and sum(i**3 for i in v) == 3; many.add(v)
    sixths = [v for v in many if all((6 * i).denominator == 1 for i in v)] + [(1, 1, 1)]
    if bad("k12"): whole.add((0, 0, 3))
    return two < 0 and whole == {(1, 1, 1), (-5, 4,
        4)} and len(many) > 50 and len(sixths) == 4, dict(fractions=len(many), sixths=len(sixths))
def k13():
    """like sides pay twice a whole number, by a plain mirror and by one that turns the light's sign as well"""
    pay = set()
    for k in range(-20, 21):                        # levels of the two sides; the plane gets right less left, sign in
        for turned in (False, True):
            left = -k if not turned else k; sign = 1 if not turned else -1
            pay.add(k - sign * left if not bad("k13") else k)
    return 3 not in pay and 2 in pay, dict(odd=[p for p in pay if p % 2][:3])
def a_sums(d, hands):
    s = [Fr(0)] * 3
    for g in range(3):
        for i, (m, y, c, w, b, l) in enumerate(KINDS):
            if i == 5 and not hands[g]: continue
            q = y + d[g] * l; s[0] += c * q * (w == 2); s[1] += m * q**3; s[2] += m * q
    return s
def k14():
    """a(n): with every hand the row of ways is endless; their 47 is the box's; with one missing the kind without it
    is the free one"""
    h = Fr(1, 2); box = lambda n: [Fr(i, 4) for i in range(-4 * n, 4 * n + 1)]
    count = lambda n: sum(not any(a_sums((h, m, -h - m), (1, 1, 1))) for m in box(n) if abs(-h - m) <= n)
    row = [count(n) for n in (6, 12, 24)]; free = [m for m in box(6) if not any(a_sums((h, m, -h - m), (1, 0, 1)))]
    none = sorted(m for m in box(6) for t in box(6) if not any(a_sums((h, m, t), (0, 0, 0))))
    if bad("k14"): row[1] = 47
    return row[0] == 47 and row[0] < row[1] < row[2] and free == [0] and none == [-h, 0], dict(row=row, free=free)
def ends(charge, turns, kinds, most=6):
    """ways for (charge, half turns) to end in up to `most` of the lighter kinds and their opposites, heavies kept"""
    k = [(q, 1) for q in kinds] + [(-q, 1) for q in kinds if q]; k = list(dict.fromkeys(k))
    return [c for n in range(2, most + 1) for c in itertools.combinations_with_replacement(k, n)
            if sum(i[0] for i in c) == charge and (n - turns) % 2 == 0]
def k15():
    """pieces: two quarters last only where no kind without a charge is lighter; a spinless half is marked, one with half
    a turn isn't; one of -3/2 can end only as three electrons (and more)"""
    q, h = Fr(-1, 4), Fr(1, 2)
    paid = ends(-h, 0, [-h, h]); muon = ends(-h, 0, [-h, h, Fr(0)]); spinless = ends(-h, 0, [-h, h]); spin = ends(-h,
        1, [-h, h])
    three = ends(Fr(-3, 2), 1, [-h, h], 3)
    if bad("k15"): paid = muon
    return paid == [] == spinless and ((-h, 1), (Fr(0), 1)) in muon and spin != [] and three == [((-h, 1),
        ) * 3], dict(muon=len(muon), first=[str(i[0]) for i in muon[0]], three=len(three))
def k16():
    """if our heavies were there before 131.7 GeV the count isn't nought: heavies are 28/79 of it"""
    # per family, all kinds light; unknown muH, muL for muQ = 1 from the hot rule 3Q + L = 0 and from charge = 0
    l, n = Fr(-3), 3
    # Y: n[ q + 2(q+h) - (q-h) - l - (l-h) ] + 2h = 0
    f = lambda h: n * (1 + 2 * (1 + h) - (1 - h) - l - (l - h)) + 2 * h
    h = -f(Fr(0)) / (f(Fr(1)) - f(Fr(0))); B = Fr(n, 3) * (6 + 3 * (1 + h) + 3 * (1 - h)); L = n * (2 * l + l - h)
    if bad("k16"): L = -L
    return B / (B - L) == Fr(28, 79), dict(share=str(B / (B - L)), times=float((B - L) / B))
def k17():
    """splitting marks: lead 1, thorium 1.08, plutonium 1.14; 240 at 0.32 to 0.33 and 0.37 to 0.38 by the plainest
    drop"""
    m = lambda z, a: z * z / a; lead = m(82, 208); marks = [m(90, 232) / lead, m(94, 240) / lead]
    def light(mark, z=240):                         # charge's push and the pull to even numbers settle the weight
        def miss(q):
            a = brentq(lambda a: z / a - .5 / (1 + q * .711 * a**(2 / 3) / (4 * 23.7)), 400,
                1500); return q * z * z / a - mark * lead
        return brentq(miss, .1, .9)
    r = light(1), light(marks[1]); lo = .3 if not bad("k17") else .36
    return abs(marks[0] - 1.08) < .01 and abs(marks[1]
        - 1.14) < .01 and lo < r[0] < .35 and .35 < r[1] < .39, dict(marks=marks, light=r)
ALL = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17]
def selftest():
    good = 0
    for f in ALL:
        ok, _ = f(); good += bool(ok); print(f.__name__, "ok  " if ok else "FAIL", " ".join(f.__doc__.split())[:112])
    print(f"{good}/{len(ALL)} checks pass"); return good == len(ALL)
def mutants():
    global BAD; caught = 0
    for f in ALL:
        BAD = f.__name__
        try: ok = f()[0]
        except Exception: ok = False
        caught += not ok; print(BAD, "caught" if not ok else "MISSED")
    BAD = None; print(f"{caught}/{len(ALL)} broken copies caught"); return caught == len(ALL)
def words():
    for f in ALL: print(f.__name__, f()[1])
    t = open(os.path.join(os.path.dirname(HERE), "CHECK-968-FK.md"),
        encoding="utf-8").read(); lines = t.rstrip("\n").split("\n")
    long = [i + 1 for i, q in enumerate(lines) if len(q) > 121 and not q.startswith("|")]
    text = [q for q in lines if not q.startswith("|")]; m = t.split("**For M, in plain words.**")[-1]
    print("lines", len(lines), "without tables", len(text), "too long", long, "| words for M", len(m.split()))
    ok = not long and len(text) <= 90 and len(m.split()) <= 120
    for page, row in re.findall(r"^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$", t, re.M):
        body = open(os.path.join(os.path.dirname(HERE), page), encoding="utf-8").read()
        for old in re.findall(r"«([^»]*)» → «", row): ok &= body.count(old) == 1; print(page, body.count(old), old[:70])
    return ok
BREAK = [("(squeeze : ∀ b, b * b ≤ e b)", "(squeeze : ∀ b, b ≤ e b)"), ("D 0 = 0 ∧ D (0 + turn) = 1", "D 0 = 0 ∧ D (0 "
    "+ turn) = 2"),
         ("(s : x + y = 3 * n)", "(s : x + y = 2 * n)"), ("k - (-k) ≠ 3", "k - (1 - k) ≠ 3"),
             ("mark (-2) 0 0 % 4 ≠ 0", "mark (-2) 1 0 % 4 ≠ 0"),
         ("(0 : Int) + 0) = (-2, 2, 0)", "(0 : Int) + 0) = (-2, 1, 0)")]
def lean():
    src = open(os.path.join(HERE, "Check968FK.lean"), encoding="utf-8").read()
    def runs(t):
        with tempfile.NamedTemporaryFile("w", suffix=".lean", delete=False, encoding="utf-8") as h: h.write(t)
        r = subprocess.run(["/root/sci/bin/lean/lean", h.name], capture_output=True,
            text=True); os.unlink(h.name); return r.returncode == 0
    ok = runs(src); no = 0
    for a, b in BREAK: assert src.count(a) == 1, a; no += not runs(src.replace(a, b))
    print("Lean passes:", ok, "| theorems:", len(re.findall(r"^theorem", src, re.M)), f"| broken copies refused: "
        f"{no}/{len(BREAK)}"); return ok and no == len(BREAK)
if __name__ == "__main__":
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    sys.exit(0 if {"--selftest": selftest, "--mutants": mutants, "--words": words, "--lean": lean}[a]() in (True,
        None) else 1)
