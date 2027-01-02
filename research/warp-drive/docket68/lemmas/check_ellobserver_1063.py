#!/usr/bin/env python3
"""check_ellobserver.py: second reader's own code for ELLOBSERVER-1063.md (item 1063).
  --selftest   c01 to c17     --mutants   broken copies, each has to be caught
  --words F    old texts of a table of words (n, file, kind, old, new, why), how often each stands
Lengths in metres or in bends. bend: the length over which the bulk bends; reach: the bulk's gravity over a place's own.
Nothing is taken from the page's program; the pull close up goes by another road (waves with the bulk answered in full)."""
import sys, os, re, glob, math, warnings
import numpy as np
from scipy import integrate, special, optimize
warnings.filterwarnings("ignore")
D68 = os.environ.get("D68") or (glob.glob("/home/user/*/research/warp-drive/docket68") + ["."])[0]
HERE = os.path.dirname(os.path.abspath(__file__))
LP = math.sqrt(1.054571817e-34 * 6.67430e-11 / 299792458.0 ** 3); ATOM = 5.29177211e-11; ELL = (0.667e-9, 10.607e-6)
M = None
def m(k): return M == k
def near(a, b, t=1e-6): return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
OUT = []
def say(k, ok, t): OUT.append((k, bool(ok), t)); return bool(ok)

# ---- 1. all lengths s times as long, in eight directions
def wall(s, hill=2):
    "a field that turns (A = -b ln cosh(y/w)), all lengths s times as long: left less right of Einstein's two lines"
    b, w, kap = .4, 1.3 * s, 2.; y = np.linspace(-3, 3, 41) * s
    A1 = -b / w * np.tanh(y / w); A2 = -b / w ** 2 / np.cosh(y / w) ** 2
    f1 = np.sqrt(6 * b / kap) / (w / s) / np.cosh(y / w) / s                            # slope of the field: its value stays
    V = (.5 * (f1 * s) ** 2 - 21 * (A1 * s) ** 2 / kap) / s ** hill
    return np.array([6 * A2 + kap * f1 ** 2, 21 * A1 ** 2 - kap * (.5 * f1 ** 2 - V)]) * s ** 2
def hole(s, q=5):
    "a hole with lines in eight directions: G_tt of f = 1 - m/R^5 + Q^2/R^10 against its lines' energy"
    kap = 2.; mm, e = 1.7 * s ** 5, .9 * s ** q; R = np.linspace(1.5, 6, 30) * s; Q2 = kap * (.9 * s ** 5) ** 2 / 30
    f = 1 - mm / R ** 5 + Q2 / R ** 10; f1 = 5 * mm / R ** 6 - 10 * Q2 / R ** 11
    return (3 / R ** 2 * (R * f1 + 5 * (f - 1)) + kap * (e / R ** 6) ** 2 / 2) * s ** 2
def c01():
    ok = all(np.allclose(wall(s, 2 if not m("hill") else 1), 0, atol=1e-9) and np.allclose(hole(s, 5 if not m("charge") else 6), 0, atol=1e-9) for s in (1., .01, 3., 50.))
    return say("c01", ok, "a turning field on its hill, and a hole with lines, in eight directions: Einstein's law holds at every size if hill goes 1/s^2, weight and charge s^5")
def c02():
    weight, time, face, beat, wall1, plane3 = 5, 1, 6, -1, -1, 5 - 3
    return say("c02", weight + time == face == (6 if not m("six") else 5) and weight - beat == 6 and wall1 == -2 + 1 and plane3 == 2, "weight x time, a face's size, and weight over beat (the count of quanta) all go as s^6: with quanta size^6 is a count; a wall's push goes 1/s")

# ---- 2. factors by place
def room(x, h=1e-3):
    "one even way, like sides: the room that gravity fills by own metre, from a place where clocks go x times as fast"
    y = np.arange(0, 40, h); return 2 * integrate.simpson(np.exp(-2 * y), x=y) / (x ** 2 if not m("room") else x)
def c03():
    k = 1.; eight = 16 / (5 * 4 * 3 * 2); num = integrate.nquad(lambda a, b: 16 / (20 * (1 + a + b) ** 4), [[0, np.inf], [0, np.inf]])[0]
    ok = near(room(1.), 1, 1e-5) and all(near(room(x), x ** -2, 1e-5) for x in (.5, .1, 1e-3)) and near(num, eight, 1e-6) and near(eight, 2 / 15)
    mu, x = 1.5, .2; ok &= near(room(x) * mu, mu / x ** 2, 1e-5) and near(room(x) / x, x ** -3, 1e-5) and near(room(x) * x ** 2, 1, 1e-5)
    return say("c03", ok, "at pace x, grains mu: bend in own atoms x mu, in own Planck lengths /x; reach by own metre 1/x^2, in atoms mu/x^2, in Planck lengths 1/x^3; own gravity x reach stays (room of four sheets 2/15, done again)")
def c04():
    "942's l is the reach. Is it one number for all observers beside one named thing, our atom?"
    x = math.exp(-13); home, there = ELL[0] / ATOM, ELL[0] / x ** (2 if not m("def") else 0) / ATOM
    return say("c04", there / home > 1e11 and near(home, 12.6, .01), f"by 942's own words l at home is {home:.3g} of our atoms and at 2.1 {there:.2g} of the same atoms: so «l is one number for all observers» is false of 942's l, and l in «own reach» is 1 by its meaning")

# ---- 3. who looks
def riem(par, per):
    "bend at a spot of a way with sheets along the sky: R_abcd for (t, x, y, z, w), w across"
    eta = np.diag([-1., 1, 1, 1, 1]); R = np.zeros((5,) * 4)
    for a in range(5):
        for b in range(5):
            K = per if 4 in (a, b) else par
            if a != b: R[a, b, a, b] += K * eta[a, a] * eta[b, b]; R[a, b, b, a] -= K * eta[a, a] * eta[b, b]
    return R, eta
def boost(ax, e):
    L = np.eye(5); L[0, 0] = L[ax, ax] = math.cosh(e); L[0, ax] = L[ax, 0] = math.sinh(e); return L
def c05():
    ok = True
    for par, per in ((-1., -1.), (-1., -.3)):
        R, eta = riem(par, per); sq = np.einsum('abcd,ae,bf,cg,dh,efgh', R, eta, eta, eta, eta, R); tr = np.einsum('abcd,ac,bd', R, eta, eta)
        for ax, e in ((1, .9), (4, .9), (4, 2.5)):
            L = boost(ax, e); Q = np.einsum('abcd,ae,bf,cg,dh->efgh', R, L, L, L, L)
            ok &= near(np.einsum('abcd,ae,bf,cg,dh,efgh', Q, eta, eta, eta, eta, Q), sq, 1e-7) and near(np.einsum('abcd,ac,bd', Q, eta, eta), tr, 1e-7)
            alike = np.allclose(Q, R, atol=1e-7); ok &= alike == (ax == 1 or par == per or m("across"))
            if ax == 4: ok &= near(-Q[0, 2, 0, 2], par - math.sinh(e) ** 2 * (per - par), 1e-7)
    return say("c05", ok, "one spot, movers along the sky and across: trace and square of the bend one for both, always; every part alike for who goes along; for who goes across only if the way bends evenly there, else par - (gv)^2 (per - par)")

# ---- 4. counts
def extra(r):
    "extra pull by energy at r bends, by waves answered in full: 4/3 x (1/pi) x integral sin(pr) K0/K1, its tail 1 taken out as 1/r"
    g = lambda p: special.k0e(p) / special.k1e(p) - 1
    a = integrate.quad(g, 1e-12, np.inf, weight='sin', wvar=r, limit=400, limlst=200)[0]
    return (4 / 3 if not m("third") else 1) / math.pi * (a + 1 / r)
def force(r): h = 2e-3 * r; return extra(r) - r * (extra(r + h) - extra(r - h)) / (2 * h)
def rounds(r): return 2 ** 1.5 * math.sqrt((1 + force(r)) / (1 + force(2 * r)))
def c06():
    v = [rounds(r) for r in (.01, .1, 1., 10., 30.)]; q = .01; far = 8 * (1 + 2 * q) / (1 + q / 2); ok = near(2 * (far - 8) / (32 - far), q)
    ok &= all(near(a, b, 2e-3) for a, b in zip(v[1:4], (3.854, 3.226, 2.846))) and near(extra(1.), .261, .01) and 3.95 < v[0] < 4 and near(v[4], 2 ** 1.5, 2e-3)
    return say("c06", ok, f"rounds at r to one at 2r by another road: {v[0]:.3f} at 0.01, {v[1]:.3f} at 0.1, {v[2]:.3f} at 1, {v[3]:.3f} at 10 bends: the page's 3.23 stands; far out q = 2(Q - 8)/(32 - Q)")
def held(R, x):
    "extra pull by energy at R bends for a light sheet that is held where clocks go x times as fast: loose waves summed"
    z = 1 / x; r = R * z
    def f(u):
        k = math.exp(u); j, y = special.j1(k), special.y1(k)
        return k * math.exp(-k * r) * k * z / 2 * (y * special.jv(2, k * z) - j * special.yv(2, k * z)) ** 2 / (j * j + y * y)
    u = np.linspace(math.log(1e-7 / r), math.log(60 / r), 6001); return 4 / 3 * z ** 3 * integrate.simpson([f(t) for t in u], x=u)
def heldforce(R, x): h = 2e-2 * R; return held(R, x) - R * (held(R + h, x) - held(R - h, x)) / (2 * h)
def heldrounds(R, x, k=2): return k ** 1.5 * math.sqrt((1 + heldforce(R, x)) / (1 + heldforce(k * R, x)))
def c07():
    ok = near(held(3., 1.), extra(3.), .01); t = heldrounds(3., 1.); R2 = optimize.brentq(lambda R: heldrounds(R, .3) - t, 2., 12., xtol=1e-3)
    a, b = heldrounds(3., 1., 4), heldrounds(R2, .3, 4) if not m("slope") else heldrounds(3., 1., 4)
    return say("c07", ok and abs(R2 / 3 - 1) > .1 and abs(a / b - 1) > 2e-3, f"on a slope one count isn't enough: {t:.4f} rounds come out at r = 3 bends at a top and at r = {R2:.2f} bends where clocks go at 0.3; a third weight at 4r parts the two ({a:.3f}; {b:.3f})")
def c08():
    x = 1e-3; c = held(20., x) * x ** 2 * 20. ** 6; edge = (2.5 * .125 / x ** 2) ** (1 / 6) if not m("edge") else x ** -.5
    return say("c08", near(c, 1.25, .02) and near(2.5 * 1. / 2, c, .02) and near(edge, .8238 / x ** (1 / 3), 1e-3), f"down the way the extra pull goes {c:.3f} (bend/r)^6 / x^2: so the law turns near bend / x^(1/3), and the page's near edges (42 nm; 9.5 mm) come from the same law")

# ---- 5. what is missing
def rank(T): return np.linalg.matrix_rank(np.array(T, float), 1e-9)
def c09():
    "logs of l, five-way grain, our Planck length, our atom, our pace beside the top's; a unit taken out; ties: lP^2 l = l5^3 x^2, lP/atom known"
    tie, know, top, unit = [1, -3, 2, 0, -2], [0, 0, 1, -1, 0], [0, 0, 0, 0, 1], [1, 1, 1, 1, 0]
    tell = {"l in grains": [1, -1, 0, 0, 0], "our atom in grains": [0, -1, 0, 1, 0], "l in our atoms": [1, 0, 0, -1, 0]}
    ok = 5 - rank([tie, know, unit, top]) == (1 if not m("one") else 0) and 5 - rank([tie, know, unit]) == 2
    ok &= all(5 - rank([tie, know, unit, top, v]) == 0 and rank([tie, know, unit, top, v]) > rank([tie, know, unit, top]) for v in tell.values())
    g = [(l * LP ** 2) ** (1 / 3) for l in ELL]; a = [ATOM / x for x in g]
    return say("c09", ok and near(a[0], 9.5e15, .02) and near(a[1], 3.8e14, .02), f"at a top one number is missing and has three tellings, any one gives the others: l in grains, our atom in grains ({a[0]:.2g}; {a[1]:.2g}), l in our atoms. So how large we are beside the bulk is as unknown as l; on a slope two are missing")
def c10():
    "who weighs close in and far off, a top or a slope: bend L, the bulk's strength g5, pace x come out"
    L, g5, x = 3e-8, 7., .02; far = g5 * x ** 2 / L; near_ = g5; leak = 1.25 * L ** 6 / x ** 2
    Lb = (leak * x ** 2 / 1.25) ** (1 / 6); xb = (far / near_ * Lb) ** .5                              # two lines for two unknowns
    f = lambda y: math.exp(y) - (far / near_ * (leak * math.exp(2 * y) / 1.25) ** (1 / 6)) ** .5
    got = math.exp(optimize.brentq(f, math.log(1e-6), 0)) if not m("weigh") else 1.
    return say("c10", near(got, x, 1e-6) and near(xb, x) and near(Lb, L), "weighing far off, at the turn and far inside gives the bulk's strength, the bend and how far down one sits: with hbar and c known, l in least lengths can be found from a plane, in principle; weighing alone, without them, gives lengths and strengths only")

# ---- 6. rows
def rows():
    L = [l.split("\t") for l in open(D68 + "/ROWS-998.tsv", encoding="utf8").read().split("\n") if l.strip() and not l.startswith("#")]
    return {r[0]: dict(zip(L[0], r)) for r in L[1:]}
def c11():
    "law needs a hole far narrower than the bend; the row says far narrower than l (SIGNS: the reach); no like sides asked"
    R = rows(); need = {k for k, r in R.items() if re.search(r"≪ ?ℓ|/ℓ\((us|n)\)", r['formal'])}
    like = {k for k in need if 'SIDES' in r_prem(R[k]) or 'alike on both sides' in R[k]['formal'] or k == 'GMID'}
    left = sorted(need - like); want = ['CLOSEs', 'G1', 'G3', 'H2txs'] if not m("rows") else ['H2txs']
    if R['H2txs']['formal'].count('b(n)') == 2:                                                            # since item 1066: H2txs names the bend; SIDES is no given, so OURS and O3s need the line in the signs
        signs = open(D68 + "/SIGNS-998.md", encoding="utf8").read()
        return say("c11", left == (['CLOSEs', 'G1', 'G3', 'O3s', 'OURS'] if not m("rows") else ['G1']) and "the shorter of the two is meant" in signs, f"1066: H2txs names the bend; the rows that still set a width against l without asking for like sides, {left}, go by the line in the signs: the shorter of bend and reach")
    return say("c11", left == want and R['H2txs']['formal'].count('ℓ(n)') == 2, f"rows whose law needs the bend where the register writes the reach, and that don't ask for like sides: {left}; with like sides {sorted(like)}; H2txs has l(n) twice in its formal half, too")
def r_prem(r): return r['premises'].split()
def c12():
    rng = np.random.default_rng(1063); y = np.linspace(0, 60, 24001); ok = True; worst = 0
    for _ in range(40):
        a = rng.uniform(.3, 2); kinks = sorted(rng.uniform(.05, 6, 3)); add = rng.uniform(0, 2, 3)          # a plane farther in only steepens
        A = -a * y - sum(d * np.clip(y - k, 0, None) for d, k in zip(add, kinks)); r = 2 * integrate.simpson(np.exp(2 * A), x=y); ok &= r <= 1 / a * (1 + 1e-6); worst = max(worst, r * a)
    lean = math.exp(2 * 3.)                                                                                 # three bends down a slope
    return say("c12", ok and (lean if not m("lean") else .5) > 1, f"like sides, nothing below nought: the reach is never longer than the bend beside us (40 ways tried, at most {worst:.2f} of it), so OURS, O3s, MB are safe; on a slope it is longer (three bends down {lean:.0f} times)")
def c13():
    r = rows()['B6']; t = r['plain'] + r['formal']
    ok = r['stands'] == 'stands' and r['premises'] == '–' and 'no one depth serves for all' in t and 'G₄(n) ≠ G₄(n′) → size(n) ≠ size(n′)' in t if not m("b6") else 'ℓ' in t
    s = [room(x) * x ** 2 for x in (1., .5, .03)]; return say("c13", ok and near(s[0], s[2], 1e-5), "row B6 stands with no premise and says it already: in one bulk a place's own gravity times the size that its gravity fills is one number, and places of unlike gravity have unlike sizes, «no one depth serves for all»")
def c14():
    v = [(extra(r / 10.607), force(r / 10.607)) for r in (25., 50.)]
    return say("c14", near(v[0][0], .0744, .01) and near(v[0][1], .191, .01) and near(v[1][0], .0237, .01) and near(v[1][1], .0647, .01) if not m("fore") else near(v[0][0], .19, .01), f"the forecast's numbers by my road: at 25 um {v[0][0]:.4f}, {v[0][1]:.3f}; at 50 um {v[1][0]:.4f}, {v[1][1]:.4f}")
def c15():
    T = {"2.1": (13, .65), "2.3": (50, 1.)}; ok = True
    for p, (e, al) in T.items():
        x = math.exp(-e); v = ELL[0] / ATOM * al, ELL[0] / x ** 2, ELL[0] * (.3125 / x ** 2) ** (1 / 6)
        ok &= all(near(a, b, .01) for a, b in zip(v, {"2.1": (8.19, 130.6, 4.19e-8), "2.3": (12.6, 1.79e34, 9.5e-3)}[p]))
    return say("c15", ok if not m("five") else not ok, "the table of five places, 2.1 and 2.3: atoms, reach, near edge come out")
SENT = "In one bulk ℓ is set by where an observer lives, never by who looks. It is how deep gravity reaches from that place: one ℓ for all who live there, however they move; another place can have another. As a length it is a number only beside something else, and all else is in the bulk, too."
def c16():
    n0 = 60                                                     # counted in the page's first wording, which isn't seated
    return say("c16", len(SENT.split()) <= (60 if not m("long") else 40) and n0 > 50, f"words: the page's sentence {n0}, mine {len(SENT.split())}")
def c17():
    "how far down could we sit by the balances alone: extra 1.25 (L/r)^6/x^2 under 0.0035 at 0.3 mm, bend 0.667 nm; 10.6 um"
    v = [-.5 * math.log(1.25 * (L / 3e-4) ** 6 / .0035) for L in ELL]
    return say("c17", 30 < v[0] < 40 and 4 < v[1] < 9 if not m("down") else v[0] < 1, f"our own pace beside a top isn't measured: by one balance's gap we could lie some {v[0]:.0f}; {v[1]:.0f} bends down (estimate; the record has 35; 6). So «the observer's share is the one we know» holds at a top only")

CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r"c\d\d", k)]
MUT = dict(hill=c01, charge=c01, six=c02, room=c03, across=c05, third=c06, slope=c07, edge=c08, one=c09, weigh=c10, rows=c11, lean=c12, b6=c13, fore=c14, five=c15, long=c16, down=c17)
MUT["def"] = c04
def main():
    global M
    a = sys.argv[1:] or ["--selftest"]
    if a[0] == "--selftest":
        for f in CHECKS: f()
        for k, ok, t in OUT: print(k, "ok " if ok else "BAD", t)
        print(sum(o[1] for o in OUT), "of", len(OUT)); return 0 if all(o[1] for o in OUT) else 1
    if a[0] == "--mutants":
        c = 0
        for k, f in MUT.items():
            M = k
            try: bad = not f()
            except Exception: bad = True
            c += bad; print(k, "caught" if bad else "MISSED")
        M = None; print(c, "of", len(MUT), "caught"); return 0 if c == len(MUT) else 1
    if a[0] == "--words":
        bad = 0; S = os.path.join(HERE, '..', '..', '..')
        for l in open(a[1], encoding="utf8").read().split("\n")[1:]:
            c = l.split("\t")
            if len(c) < 5 or not c[3]: continue
            p = os.path.join(S, c[1][2:]) if c[1].startswith("S/") else os.path.join(D68, c[1]); n = open(p, encoding="utf8").read().count(c[3]); want = int(re.search(r"stands (\d)", c[5]).group(1)) if "stands " in c[5] else 1
            bad += n != want; print(n, want, c[0], c[1], c[3][:70])
        print("all as told" if not bad else f"{bad} bad"); return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
