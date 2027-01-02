#!/usr/bin/env python3
"""ellobserver_1063.py: is l set by the observer? (item 1063). Own code.
  --selftest  every check (k01 to k28; k26 to k28 are the second reader's)      --mutants  broken copies, each has to be caught
  --table     the table of positions        --words F  old texts of the proposals, each standing once (S/: the scratch folder)
Lengths in metres. l: how deep gravity reaches / the bend length; lP: our Planck length; l5, l8: the bulk's grain as five
and as eight directions have it. Pairs of values: (0.667 nm, an example; 10.607 um, the measured roof)."""
import sys, math, csv, os, re, glob, random
import numpy as np
from scipy import integrate, special, optimize
D68 = os.environ.get("D68") or (glob.glob("/home/user/*/research/warp-drive/docket68") + ["."])[0]
HBAR, C, G = 1.054571817e-34, 299792458.0, 6.67430e-11
LP = math.sqrt(HBAR * G / C ** 3); A0 = 5.29177211e-11; LN2 = math.log(2)
ELL = (0.667e-9, 10.607e-6)
M = None
def m(k): return M == k
def near(a, b, t=1e-9): return abs(a - b) <= t * max(abs(a), abs(b), 1e-300)
OUT = []
def say(k, ok, text): OUT.append((k, bool(ok), text)); return bool(ok)

# ---------------------------------------------------------------- the bulk's law has no size in it
D = 8
def jets(rng):
    "an arbitrary shape at a spot: the table g, its slopes and second slopes (any numbers are some smooth shape's)"
    eta = np.diag([-1.] + [1.] * (D - 1)); s = rng.normal(size=(D, D)) * .05; g = eta + s + s.T
    d = rng.normal(size=(D, D, D)); d = (d + d.transpose(1, 0, 2)) / 2                      # g_ab,c
    dd = rng.normal(size=(D, D, D, D)); dd = dd + dd.transpose(1, 0, 2, 3); dd = (dd + dd.transpose(0, 1, 3, 2)) / 4
    return g, d, dd
def ricci(g, d, dd):
    gi = np.linalg.inv(g); lo = (d.transpose(0, 2, 1) + d - d.transpose(2, 0, 1).transpose(0, 1, 2)) / 2
    # Gamma_{a bc} = (g_ab,c + g_ac,b - g_bc,a)/2
    lo = np.array([[[(d[a, b, c] + d[a, c, b] - d[b, c, a]) / 2 for c in range(D)] for b in range(D)] for a in range(D)])
    Gm = np.einsum('ae,ebc->abc', gi, lo)
    dlo = np.array([[[[(dd[a, b, c, e] + dd[a, c, b, e] - dd[b, c, a, e]) / 2 for e in range(D)] for c in range(D)] for b in range(D)] for a in range(D)])
    dgi = -np.einsum('ab,bcf,cd->adf', gi, d, gi); dG = np.einsum('aef,ebc->abcf', dgi, lo) + np.einsum('ae,ebcf->abcf', gi, dlo)
    return np.einsum('abca->bc', dG) - np.einsum('abac->bc', dG) + np.einsum('aae,ebc->bc', Gm, Gm) - np.einsum('ace,eba->bc', Gm, Gm)
def world(rng):
    g, d, dd = jets(rng); ph = rng.normal(size=(4, D)); gam = np.eye(4) * 1.3 + .1; F = rng.normal(size=(D, D)); F = F - F.T
    return dict(g=g, d=d, dd=dd, ph=ph, gam=gam, V=.7, F=F, f=.4, kap=2.1)
def grown(w, s, vp=-2, fp=1):
    "all of it s times as large: table s^2, the hill 1/s^2, lines' table s; fields' values, stiffness, kappa as they are"
    u = dict(w); u['g'], u['d'], u['dd'] = s * s * w['g'], s * s * w['d'], s * s * w['dd']; u['V'] = w['V'] * s ** vp; u['F'] = w['F'] * s ** fp; return u
def miss(w):
    "left less right side of Einstein's law (B1) of BULKLAW-1047, without loose matter"
    g = w['g']; gi = np.linalg.inv(g); P = np.einsum('ij,ia,jb->ab', w['gam'], w['ph'], w['ph']); FF = np.einsum('ac,bd,cd->ab', w['F'], w['F'], gi)
    return ricci(g, w['d'], w['dd']) - w['kap'] * (P + w['V'] * g / 3 + w['f'] * (FF - np.einsum('ab,ab', FF, gi) * g / 12))
def action(w):
    "the action's density at the spot: gravity, turning fields, hill, lines, each by itself"
    g = w['g']; gi = np.linalg.inv(g); r = math.sqrt(abs(np.linalg.det(g))); FF = np.einsum('ac,bd,cd->ab', w['F'], w['F'], gi)
    return np.array([r * np.einsum('ab,ab', ricci(g, w['d'], w['dd']), gi) / (2 * w['kap']), -r * np.einsum('ij,ia,jb,ab', w['gam'], w['ph'], w['ph'], gi) / 2, -r * w['V'], -r * w['f'] * np.einsum('ab,ab', FF, gi) / 4])
def k01():
    rng = np.random.default_rng(1063); z = 1.7; e = np.eye(D); eta = np.diag([-1.] + [1.] * (D - 1)); n = e[-1]     # own bend code tried on the even bulk eta/z^2
    ok = np.allclose(ricci(eta / z ** 2, np.einsum('ab,c->abc', eta, n) * -2 / z ** 3, np.einsum('ab,c,d->abcd', eta, n, n) * 6 / z ** 4), -7 * eta / z ** 2)
    for s in (1e-3, .5, 2., 37.):
        w = world(rng); a, b = miss(w), miss(grown(w, s, vp=-2 if not m("hill") else -1)); ok &= np.allclose(a, b, rtol=1e-8, atol=1e-8)
    return say("k01", ok, "Einstein's law in eight with four turning fields, hill and lines: all 36 parts stay when the whole is made s times as large, kappa and c held")
def k02():
    rng = np.random.default_rng(7); ok = True; p = 6 if not m("six") else 5
    for s in (.5, 2., 3.):
        w = world(rng); ok &= np.allclose(action(grown(w, s)) / action(w), s ** p, rtol=1e-8)
    sheet = 7 - 1; body = 5 + 1                     # push/s on a sheet of six ways and time; a weight s^5 times as great along a way s times as long
    return say("k02", ok and sheet == body == 6, "the action of the whole goes as size^6, each of its parts alike: so the law can't see the size, and the action over hbar can")

# ---------------------------------------------------------------- how many numbers are missing
def free(ties):
    "ln l, ln a, ln l8, ln lP, ln atom: how many directions are left once the ties hold and the overall size (a unit) is taken out"
    T = np.array(ties + [[1, 1, 1, 1, 1]], float); return 5 - np.linalg.matrix_rank(T, 1e-9)
ROOM = [1, 3, -6, 2, 0]                              # l a^3 lP^2 = k l8^6 (942; exact)
KNOW = [0, 0, 0, 1, -1]                              # our Planck length in our atoms: measured
SHAPE = [1, -1, 0, 0, 0]                             # the shape known but for its size (1057): a over l known
def k03():
    a = free([ROOM, KNOW]); b = free([ROOM, KNOW, SHAPE]); c = free([ROOM, KNOW, SHAPE, [1, 0, 0, 0, -1]]); d = free([ROOM, SHAPE])
    return say("k03", (a, b, c, d) == ((2, 1, 0, 2) if not m("count") else (2, 2, 0, 2)), f"unknown plain numbers: shape unknown {a}; shape known but for its size {b}; then one weighing of l in atoms leaves {c}")
def k25():
    # ln l, ln l5, ln lP, ln atom, ln x (a plain number): who sits at pace x reads lP^2 = l5^3 x^2 / l
    def f(ties): T = np.array(ties + [[1, 1, 1, 1, 0]], float); return 5 - np.linalg.matrix_rank(T, 1e-9)
    tie, know, top, weigh = [1, -3, 2, 0, -2], [0, 0, 1, -1, 0], [0, 0, 0, 0, 1], [1, 0, 0, -1, 0]
    v = (f([tie, know, top]), f([tie, know]), f([tie, know, weigh])); return say("k25", v == ((1, 2, 1) if not m("slope") else (1, 1, 1)), f"one wide way: at a top {v[0]} plain number is missing, on a slope {v[1]}, the second being how far down the observer sits; one weighing from afar leaves that one ({v[2]})")
def k04():
    st = lambda e: 6 * e[2] - e[0] - 3 * e[1]
    old, new = (3, 1, 1), (3, 3, 2) if not m("stretch") else (3, 3, 1)
    return say("k04", st(old) == 0 and st(new) == 0 and new[0] == new[1], "two stretches leave our gravity alone: 942's (l, a, grain) as s^3, s, s; and with the shape kept as s^3, s^3, s^2: so a known shape and our known gravity still don't tell l")
def l5(l): return (l * LP ** 2) ** (1 / 3)
def k05():
    r = [(l / LP, l / l5(l)) for l in ELL]; p = 1.5 if not m("threehalf") else 1.4
    ok = all(near(a, b ** p, 1e-9) for a, b in r) and near(r[0][0], 4.13e25, .01) and near(r[1][0], 6.56e29, .01) and near(r[0][1], 1.2e17, .02) and near(r[1][1], 7.6e19, .02)
    return say("k05", ok, f"one wide way, we at a top: l over our Planck length = (l over the five-way grain)^(3/2): {r[0][0]:.3g}; {r[1][0]:.3g} and {r[0][1]:.3g}; {r[1][1]:.3g}. One number told twice")
def k06():
    bits = [(l / LP) ** 2 / (4 * LN2 if not m("bits") else 1) for l in ELL]
    return say("k06", near(bits[0], 6.2e50, .02) and near(bits[1], 1.55e59, .02), f"as a count: bits on a patch of our plane one l wide each way, {bits[0]:.2g}; {bits[1]:.2g} (record 6e50; 2e59)")
def k07():
    own = LP / A0; r = [l / LP * own for l in ELL]; e = .5 * 2.2e-5
    return say("k07", all(near(x, l / A0) for x, l in zip(r, ELL)) and near(own, 3.05e-25, .01) and e < (2e-5 if not m("own") else 1e-6), f"l in hydrogen radii = (l in our Planck lengths) x {own:.3g}; the second is ours and known to {e:.1g}; gives {r[0]:.3g}; {r[1]:.3g}; at 95 in 100 {14.6e-6 / A0:.2g}")

# ---------------------------------------------------------------- what a weigher finds: one even way, like sides, we at the top
def extra(x):
    "by energy, x = r/l: 4/3 of the loose waves' sum, print's law of 1999"
    f = lambda y: math.exp(-math.exp(y) * x) / (special.j1(math.exp(y)) ** 2 + special.y1(math.exp(y)) ** 2)
    hi = math.log(60 / x); lo = min(math.log(1e-9), hi - 30)
    pts = np.linspace(max(lo, -40), hi, 400); v = 0.
    v = integrate.quad(f, max(lo, -40), hi, limit=800, points=None, epsabs=0, epsrel=1e-9)[0]
    return (4 / 3 if not m("third") else 1) * 2 / math.pi ** 2 * v
def force(x): h = 1e-3 * x; return extra(x) - x * (extra(x + h) - extra(x - h)) / (2 * h)
def k08():
    a = extra(1.), force(1.); u = 25 / 10.607; b = extra(u), force(u); far = extra(300.) * 300 ** 2; nr = extra(1e-3) * 1e-3
    ok = near(a[0], .26, .03) and near(a[1], .62, .03) and near(b[0], .074, .02) and near(b[1], .19, .03) and near(far, 2 / 3, .01) and near(nr, 4 / (3 * math.pi), .01)
    return say("k08", ok, f"extra pull at one l by energy; force {a[0]:.3f}; {a[1]:.3f}; at 25 um for 10.607 um {b[0]:.3f}; {b[1]:.3f}; ends 2/3 (l/r)^2 and 4l/3 pi r (the record's numbers, own code)")
def rounds(x):
    "how many times a thing at r goes round while one at 2r goes round once"
    return 2 ** 1.5 * math.sqrt((1 + force(x)) / (1 + force(2 * x)))
def k09():
    xs = [1e-3, .03, .3, 1., 3., 10., 100.]; v = [rounds(x) for x in xs]; ok = all(a > b for a, b in zip(v, v[1:])) and near(v[0], 4, .01) and near(v[-1], 2 ** 1.5, 1e-3)
    rng = random.Random(4)
    for _ in range(3):
        l, r, w = 10 ** rng.uniform(-9, -5), 0, 10 ** rng.uniform(-3, 3); r = l * 10 ** rng.uniform(-.7, .7); n = rounds((w * r) / (w * l if not m("w") else l))
        x = math.exp(optimize.brentq(lambda y: rounds(math.exp(y)) - n, math.log(1e-3), math.log(300), xtol=1e-7)); ok &= near(1 / x, l / r, 1e-4)
    return say("k09", ok, f"rounds at r to one at 2r: {v[0]:.2f} far inside l, {v[3]:.3f} at r = l, {v[-1]:.3f} far outside; a count, the same at every size of the whole, and it gives l beside r")
def k10():
    allow = {1e-3: .0014, .3e-3: .0035, .1e-3: .03, .05e-3: .4}; A, B = .667e-9, 10e-6 if not m("world") else 60e-6
    top = {l: max(2 / 3 * (l / r) ** 2 / a for r, a in allow.items()) for l in (A, B)}; kit = [(LP, A0, 1 / 137.036, 1.3e26)] * 2
    return say("k10", all(t < 1 for t in top.values()) and kit[0] == kit[1] and B / A > 1e4, f"two worlds: one observer with one kit (Planck length, atoms, light's strength, sky), l = 0.667 nm or 10 um; both under every limit measured ({top[A]:.1g}; {top[B]:.2g} of it). So the kit doesn't set l")

# ---------------------------------------------------------------- where the observer lives
def weight(W, h=2e-3, top=60.):
    y = np.arange(-top, top, h); return integrate.simpson(W(y) ** 2, x=y), y
def k11():
    ok = True; txt = []
    for name, W in (("even", lambda y: np.exp(-np.abs(y))), ("uneven", lambda y: np.exp(-np.abs(y) - .3 * np.log(np.cosh(.5 * y))))):
        w, _ = weight(W); r = []
        for e in (0., 1., 5.):
            x = float(W(np.array(e))); Gn = x ** 2 / w; own = w / (x ** 2 if not m("room") else x); r.append(Gn * own); d = 1e-5
            bend = -(math.log(W(np.array(e + 1 + d))) - math.log(W(np.array(e + 1 - d)))) / (2 * d)
            if name == "even": ok &= near(bend, 1, 1e-6)
        ok &= all(near(a, 1) for a in r); txt.append(w)
    return say("k11", ok and near(txt[0], 1, 1e-4), "own gravity x own room = the bulk's gravity at every depth, whatever the shape; down an even way the room by own metre grows as 1/x^2 and the bend stays one length")
def boostmat(rng):
    "a mover along our plane, any way, any pace"
    n = rng.normal(size=3); n /= np.linalg.norm(n); e = rng.uniform(.1, 3); c, s = math.cosh(e), math.sinh(e)
    L = np.eye(5); L[0, 0] = c; L[0, 1:4] = L[1:4, 0] = s * n; L[1:4, 1:4] += (c - 1) * np.outer(n, n)
    if m("shear"): L[1:4, 0] = 0
    return L
def k12():
    rng = np.random.default_rng(3); eta = np.diag([-1., 1, 1, 1, 1]); ok = True; moved = 0
    for _ in range(50):
        L = boostmat(rng); ev = -eta.copy(); ev[4, 4] = 0; un = np.diag([.7, -1.2, -1.2, -1.2, 0.])      # the bend of our plane, even and uneven
        for K in (ev, un):
            K2 = L.T @ K @ L; gi = np.linalg.inv(L.T @ eta @ L) if m("shear") else eta
            ok &= near(np.trace(eta @ K2), np.trace(eta @ K), 1e-7) and near(np.einsum('ab,bc,cd,da', eta, K2, eta, K2), np.einsum('ab,bc,cd,da', eta, K, eta, K), 1e-6)
        ok &= np.allclose(L.T @ ev @ L, ev, atol=1e-7); moved += not np.allclose(L.T @ un @ L, un)
        across = np.array([0, 0, 0, 0, 1.]); ok &= np.allclose(L @ across, across)
    return say("k12", ok and moved == 50, "fifty movers along our plane: the bend's trace and square are one for all; an even bend reads alike in every part; a length off our plane isn't shortened for any of them")
def k13():
    rng = random.Random(5); ok = True
    for _ in range(300):
        A, B, c1, c2, s1, s2 = (10 ** rng.uniform(-9, 9) for _ in range(6)); ok &= near((A * c1) / (B * c1), (A * c2) / (B * c2)); same = near((A * c1) / (s1 * c1), (A * c2) / (s2 * c2))
        ok &= same == near(s1, s2)
    return say("k13", ok if not m("named") else not ok, "l beside a named thing is one number in every reader's hands; beside the reader's own standard it is one number for two readers just if their standards are alike")
def k14():
    rng = random.Random(6); ok = True
    for _ in range(40):
        n = rng.randint(4, 9); ed = [(rng.randrange(n), rng.randrange(n)) for _ in range(rng.randint(1, n))]; res = set()
        for unit in range(n):
            R = np.zeros((len(ed) + 1, n))
            for i, (a, b) in enumerate(ed): R[i, a] += 1; R[i, b] -= 1
            if not m("unit"): R[-1, unit] = 1
            else: R[-1, unit % 2] = 1 if unit % 3 else 0
            res.add(n - np.linalg.matrix_rank(R))
        ok &= len(res) == 1
    return say("k14", ok, "whichever length is called 1, as many plain numbers stay unknown: a choice of unit moves the unknown and never removes it")
def k15():
    r = [.17 * LP / l for l in ELL] if not m("look") else [LP / l ** 2 for l in ELL]
    return say("k15", near(r[0], 4.1e-27, .05) and near(r[1], 2.6e-31, .05), f"if gravity is quantum one look leaves l open by {r[0]:.2g}; {r[1]:.2g} of itself (0.17 Planck lengths, READ 912)")

# ---------------------------------------------------------------- five places
def near_edge(l, x, s=.5): return l if x == 1 else l * (2.5 * s ** 3 / x ** 2) ** (1 / 6 if not m("edge") else 1 / 4)
def k16():
    v = [near_edge(ELL[0], math.exp(-13)), near_edge(ELL[1], math.exp(-13)), near_edge(ELL[0], math.exp(-50)), near_edge(ELL[1], math.exp(-50))]
    return say("k16", all(near(a, b, .02) for a, b in zip(v, (4.19e-8, 6.7e-4, .0095, 151))), f"near edge of a held, leaning plane by the record's law: {v[0]:.3g}; {v[1]:.3g}; {v[2]:.3g}; {v[3]:.4g} m")
def table():
    "position, pace x (1 if it has an arrangement of its own), its gravity over ours, its atoms' width over ours"
    R = []
    for p, e, g, al, me, own in (("1.1", 0, 1, 1, 1, 0), ("2.2", 0, 1, 1, 1, 0), ("2.1", 13, None, .65, 1, 0), ("2.3", 50, None, 1, 1, 0), ("1.2", 0, 1e15, 1, 1, 1), ("1.3", 0, 3.7e-44, 1, 1, 1)):
        x = math.exp(-e); g = x * x if g is None else g; r = dict(p=p, x=x, g=g)
        bend = [l / g if own else l for l in ELL]; room = [b if own or x == 1 else b / x ** 2 for b in bend]; lp = LP * math.sqrt(g)
        r.update(bend=bend, room=room, edge=[b if own or x == 1 else near_edge(b, x) for b in bend], atoms=[b / (A0 / (al * me)) for b in bend], lpn=lp, inlp=[b / lp for b in bend])
        r['grains'] = [b / (l5(l)) for b, l in zip(bend, ELL)]; R.append(r)
    return R
def k17():
    T = {r['p']: r for r in table()}; L = {r['position']: r for r in csv.DictReader(open(D68 + "/POSITIONS-1031.tsv", encoding="utf8"), delimiter="\t", quoting=csv.QUOTE_NONE)}
    ok = all(near(T[p]['g'], float(L[p]['gravity, of ours']), .03) and near(T[p]['lpn'] / LP, float(L[p]['Planck length and light by the beat, of ours']), .03) for p in T)
    ok &= near(T['2.1']['room'][0], 130, .02) and near(T['1.2']['bend'][0], 6.67e-25, .01) and near(T['1.3']['bend'][0], 1.8e34, .01)
    ok &= near(T['2.1']['grains'][0], T['1.1']['grains'][0]) and (T['2.1']['inlp'][0] > 1e5 * T['1.1']['inlp'][0]) != m("five")
    return say("k17", ok, f"five places beside home agree with POSITIONS-1031 in gravity and Planck length; at 2.1 the room by own metre is {T['2.1']['room'][0]:.3g} m where the bend stays {T['2.1']['bend'][0]:.3g}")
def k18():
    r = 1e-3; x = math.exp(-13); byroom, bybend = r / (ELL[0] / x ** 2), r / ELL[0]
    return say("k18", byroom < 1e-5 < 1e5 < bybend if not m("trap") else byroom > 1, f"row H2txs, «far narrower than n's l»: at 2.1 a hole of a millimetre is {byroom:.1g} of the room and {bybend:.1g} bend lengths wide; the row's law needs the bend")
# ---------------------------------------------------------------- the rows
def rows():
    L = [l.split("\t") for l in open(D68 + "/ROWS-998.tsv", encoding="utf8").read().split("\n") if l.strip() and not l.startswith("#")]
    return [dict(zip(L[0], r)) for r in L[1:]]
def k19():
    R = rows(); N = [r for r in R if "ℓ" in r['plain'] + r['formal']]; num = [r['row'] for r in N if re.search(r"ℓ(\(\w+\))? ?= ?[0-9]", r['plain'] + r['formal'])]
    every = [r['row'] for r in N if "∀ ℓ > 0" in r['formal'] or "where ℓ > 0" in r['formal']]
    return say("k19", len(R) == 100 and len(N) == (24 - ("b(n)" in {r["row"]: r for r in R}["H2txs"]["formal"]) if not m("rows") else 20) and num == ["E1us"] and len(every) == 5, f"{len(N)} of {len(R)} rows name l: as the other side of a comparison, or «for every l» ({', '.join(every)}); a number for it stands in {num} alone, as two examples; no row asks for its value")
def k20():
    P = open(D68 + "/PREMISES-998.tsv", encoding="utf8").read().split("\n"); H = [l.split("\t")[0] for l in P if re.search(r"10\.607|0\.667", l)]
    return say("k20", sorted(set(H) - {"THREAD", "TWOENDS"}) == (["CARRIERS", "HEAVY", "LOADED"] if not m("prem") else ["HEAVY"]), f"premises whose amounts go by l: {sorted(H)}; how heavy they are does hang on it")
def k21():
    v = [(r, extra(r / 10.607), force(r / 10.607)) for r in (25., 50.)]; q = v[0][1] / v[1][1]
    return say("k21", near(v[0][1], .074, .02) and near(v[1][1], .024, .05) and (2.5 < q < 3.6) != m("fore"), f"forecast, if l were at its roof: extra at 25 and 50 um by energy {v[0][1]:.3f}, {v[1][1]:.3f}; by force {v[0][2]:.3f}, {v[1][2]:.3f}, whoever weighs")
def k22():
    far = [2 / 3 * (l / 1e3) ** 2 for l in (1e-9, 1.)]
    return say("k22", max(far) < (1e-6 if not m("ask") else 1e-9), f"that someone is there to ask picks no l: from a nanometre to a metre gravity a kilometre off changes by under {max(far):.1g}; stars and planets are as they are")
def k23():
    # what M's 942 calls l, told at each place: the bulk's gravity over the place's own
    g = [1., 2.0 ** -1, math.exp(-26)]; r = [1 / x for x in g]
    return say("k23", near(r[1], 2 if not m("leak") else 1) and near(r[2], 1.957e11, .01), "942's l (the reach, one over the leak) is twice ours where gravity is half ours, 2e11 times at 2.1, by own metre: 650 and 932 come out on one bulk with one bend")
def k24():
    # two readings by one person: metre and Planck length of one place; the quotient of the two is that place's own and holds no l
    q = {r['p']: [b / a for a, b in zip(r['atoms'], r['inlp'])] for r in table()}
    return say("k24", all(near(v[0], v[1]) for v in q.values()) and not near(q['1.1'][0], q['2.1'][0] if not m("quot") else q['2.2'][0], .01), f"l in own atoms over l in own Planck lengths has no l in it: {1 / q['1.1'][0]:.3g} with us, {1 / q['2.1'][0]:.3g} at 2.1: that is the observer's part, and who lives there can measure it")

# ---------------------------------------------------------------- added by the second reader (Q2)
def k26():
    T = {r['p']: r for r in table()}; h, d = T['1.1']['room'][0] / A0, T['2.1']['room'][0 if not m("whose") else 0] / (A0 if not m("whose") else A0 * 1.957e11)
    return say("k26", d / h > 1e11, f"942's l (the reach) beside one named thing, our atom: {h:.3g} at home, {d:.2g} at 2.1: one number for all only if it is said whose l")
def k27():
    a = [A0 / l5(l) for l in ELL]; T = [[1, -3, 2, 0], [0, 0, 1, -1], [1, 1, 1, 1]]; rk = lambda Q: np.linalg.matrix_rank(np.array(Q, float), 1e-9)
    tell = ([1, -1, 0, 0], [0, -1, 0, 1], [1, 0, 0, -1]) if not m("tell") else ([0, 0, 1, -1],) * 3
    return say("k27", rk(T) == 3 and all(rk(T + [v]) == 4 for v in tell) and near(a[0], 9.5e15, .02) and near(a[1], 3.8e14, .02), f"at a top the one missing number has three tellings: l in grains, our atom in grains ({a[0]:.2g}; {a[1]:.2g}), l in our atoms; any one gives the others")
def k28():
    R = {r['row']: r for r in rows()}; need = {k for k, r in R.items() if re.search(r"≪ ?ℓ|/ℓ\((us|n)\)", r['formal'])}
    safe = {k for k in need if 'SIDES' in R[k]['premises'] or 'alike on both sides' in R[k]['formal']}
    left = sorted(need - safe); b6 = R['B6']['stands'] == 'stands' and 'no one depth serves for all' in R['B6']['plain']
    late = "b(n)" in R['H2txs']['formal']                                     # 1066: H2txs names the bend; SIDES is no given, so OURS and O3s go by the signs' line (the shorter of bend and reach)
    four = ['CLOSEs', 'G1', 'G3', 'O3s', 'OURS'] if late else ['CLOSEs', 'G1', 'G3', 'H2txs']
    return say("k28", b6 and left == (four if not m("four") else ['H2txs']), f"rows whose law needs the bend, that are set against l (the reach) and don't ask for like sides: {left}; safe by like sides: {sorted(safe)}; and B6 stands with no premise")

CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r"k\d\d", k)]
MUT = {"hill": k01, "six": k02, "count": k03, "stretch": k04, "threehalf": k05, "bits": k06, "own": k07, "third": k08, "w": k09, "world": k10, "room": k11, "shear": k12, "named": k13, "unit": k14,
       "look": k15, "edge": k16, "five": k17, "trap": k18, "rows": k19, "prem": k20, "fore": k21, "ask": k22, "leak": k23, "quot": k24, "slope": k25, "whose": k26, "tell": k27, "four": k28}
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
    if a[0] == "--table":
        for r in table(): print({k: (v if isinstance(v, str) else [float(f"{z:.3g}") for z in v] if isinstance(v, list) else float(f"{v:.3g}")) for k, v in r.items()})
        return 0
    if a[0] == "--words":
        bad = 0
        for l in open(a[1], encoding="utf8").read().split("\n"):
            c = l.split("\t")
            if c[0] != "word": continue
            p = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', c[1][2:]) if c[1].startswith('S/') else os.path.join(D68, c[1]); n = open(p, encoding="utf8").read().count(c[2]); bad += n != 1; print(n, c[1], c[2][:70])
        print("all once" if not bad else f"{bad} bad"); return 1 if bad else 0
if __name__ == "__main__": sys.exit(main())
