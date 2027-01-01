#!/usr/bin/env python3
"""cannots_1057.py -- item 1057 (B): how far enough cannots give amounts.  Numbered checks k01 to k25.
python3.11 -B cannots_1057.py [--selftest | --mutants | --lean]   stdlib, numpy, mpmath.  Each run under a minute."""
import csv, glob, itertools, math, os, random, subprocess, sys, tempfile
from fractions import Fraction as Fr
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); sys.dont_write_bytecode = True
import inverse_1057 as inv, sort_1057 as srt
D68 = next(d for d in [os.path.dirname(HERE) + "/"] + glob.glob("/home/user/*/research/warp-drive/docket68/") if os.path.exists(d + "LAWS-962.tsv"))
MUT = None
def m(name): return MUT == name
OUT = []
def say(k, ok, txt): OUT.append((k, bool(ok), txt)); return bool(ok)

def rank(rows):
    a = [[Fr(x) for x in r] for r in rows]; r = 0
    for c in range(len(a[0])):
        p = next((i for i in range(r, len(a)) if a[i][c] != 0), None)
        if p is None: continue
        a[r], a[p] = a[p], a[r]
        for i in range(r + 1, len(a)):
            if a[i][c] != 0:
                f = a[i][c] / a[r][c]; a[i] = [x - f * y for x, y in zip(a[i], a[r])]
        r += 1
        if r == len(a): break
    return r
def rays(D):
    out = []
    for i in range(1, D):
        for s in (1, -1): v = [0] * D; v[0] = 1; v[i] = s; out.append(v)
    for i, j in itertools.combinations(range(1, D), 2):
        v = [0] * D; v[0] = 5 if not m("ray") else 6; v[i], v[j] = 3, 4; out.append(v)
    return out
def row(v): D = len(v); return [v[a] * v[b] * (1 if a == b else 2) for a in range(D) for b in range(a, D)]
def eta_vec(D): return [(-1 if a == 0 else 1) if a == b else 0 for a in range(D) for b in range(a, D)]

def k01():
    ok = True; t = []
    for D in (3, 4, 5, 8):
        R = [row(v) for v in rays(D)]; n = D * (D + 1) // 2; e = eta_vec(D)
        ok &= len(R) == n - 1 and rank(R) == n - 1 and all(sum(x * y for x, y in zip(r, e)) == 0 for r in R); t.append((D, n, rank(R)))
    return say("k01", ok, f"rays enough to fix the shape but for its size (ways, amounts, free rays): {t}")
def k02():
    R = [row(v) for v in rays(8)]; rk = [rank(R[:i] + R[i + 1:]) for i in range(len(R))]
    return say("k02", all(x == (34 if not m("idle") else 35) for x in rk), "none of the 35 rays is idle: any one out leaves 34")
def k03():
    # free fall in g and in w^2 g alike: (u.u) X - (X.u) u = 0 for X = slope of ln w, each timelike u
    eta = np.diag([-1.] + [1.] * 7); rng = np.random.default_rng(5); rk = []
    for n in (1, 2):
        M = []
        for _ in range(n):
            u = rng.normal(size=8) * .3; u[0] = 1.; M.append((u @ eta @ u) * np.eye(8) - np.outer(u, eta @ u))
        rk.append(np.linalg.matrix_rank(np.vstack(M), 1e-9))
    return say("k03", rk == [7, 8 if not m("fall") else 7], f"one way let go fixes {rk[0]} of the 8 slopes of the size, two ways all {rk[1]}: then the size is one number for the whole")
def k04():
    rng = random.Random(2); bad = 0
    for _ in range(4000):
        a = [rng.uniform(-3, 3) for _ in range(3)]; z = [rng.uniform(-2, 2) for _ in range(4)]; b = [rng.uniform(-3, 3) for _ in range(3)]
        t = math.dist(a + [0] * 4, [0.] * 3 + z) + math.dist([0.] * 3 + z, b + [0] * 4); direct = math.dist(a, b) * (1 if not m("short") else 1.2)
        bad += t < direct - 1e-12
    return say("k04", bad == 0, "class F: a signal through the bulk never beats light along the plane (4000 ways over, 0 quicker)")

def einstein(g, dg, ddg, ricci=False):
    gi = np.linalg.inv(g); dgi = -np.einsum('ab,bcm,cd->adm', gi, dg, gi)
    low = .5 * (dg + np.einsum('amb->abm', dg) - np.einsum('bma->abm', dg)); G = np.einsum('ae,ebm->abm', gi, low)
    dlow = .5 * (ddg + np.einsum('ambn->abmn', ddg) - np.einsum('bman->abmn', ddg))
    dG = np.einsum('aen,ebm->abmn', dgi, low) + np.einsum('ae,ebmn->abmn', gi, dlow)
    R = np.einsum('abdc->abcd', dG) - dG + np.einsum('ace,ebd->abcd', G, G) - np.einsum('ade,ebc->abcd', G, G)
    Ric = np.einsum('abad->bd', R); return Ric if ricci else Ric - .5 * g * np.einsum('bd,bd', gi, Ric)
def jetF(F0, dF, ddF, lam=1.):
    eta = np.diag([-1.] + [1.] * 7); O = F0 ** -2; dO = -2 * F0 ** -3 * dF; ddO = 6 * F0 ** -4 * np.outer(dF, dF) - 2 * F0 ** -3 * ddF
    return lam * O * eta, lam * np.einsum('ab,m->abm', eta, dO), lam * np.einsum('ab,mn->abmn', eta, ddO)
def readoff(g, T, hidden=4):
    """hill V and slopes' table P out of the shape's bend alone: -L is the value of T that comes back D - 4 times"""
    w = np.linalg.eigvals(np.linalg.inv(g) @ T); w = w.real; n = len(w) - hidden; best = []
    for x in w: best.append((sorted(abs(w - x))[n - 1], x))
    c = sorted(best)[0][0]; cand = []
    for s, x in best:
        if s < max(10 * c, 1e-7) and all(abs(x - y) > 1e-6 for y in cand): cand.append(x)
    res = []
    for x in cand:
        L = -x if not m("sign") else x; P = T + L * g; ev = np.linalg.eigvalsh(P)
        if ev.min() > -1e-6 * (1 + abs(ev).max()): res.append((L - .5 * np.trace(np.linalg.inv(g) @ P), P))
    return res
def randF(rng):
    dF = np.zeros(8); dF[4:] = rng.normal(size=4); M = rng.normal(size=(4, 4)); H = np.zeros((8, 8)); H[4:, 4:] = M @ M.T; return 1 + rng.random(), dF, H
def hillF(F0, dF, H): return 3 * (F0 * np.trace(H) - (7 if not m("seven") else 6) * dF @ dF)
def k05():
    rng = np.random.default_rng(9); A = randF(rng); B = randF(rng); g1, g2 = jetF(*A)[0], jetF(*B)[0]
    same = np.allclose(g1 / g1[1, 1], g2 / g2[1, 1]); v = [readoff(jetF(*X)[0], einstein(*jetF(*X)))[0][0] for X in (A, B)]
    return say("k05", same and abs(v[0] - v[1]) > (1 if not m("same") else 1e9), f"two bulks with every cone alike (those of bare flat space) and unlike hills: kappa V = {v[0]:.2f} and {v[1]:.2f}")
def k06():
    rng = np.random.default_rng(1); e = 0
    for _ in range(40):
        X = randF(rng); g, d, dd = jetF(*X); (V, P), = readoff(g, einstein(g, d, dd)) or [(9e9, 0 * g)]
        e = max(e, abs(V - hillF(*X)) / (1 + abs(V)), abs(P - 6 * X[2] / X[0]).max())
    return say("k06", e < 1e-8, f"class F, own bend code in eight: kappa V = 3(F lap F - 7|slope F|^2), kappa gamma slopes = 6 bend F/F, read off the shape alone; worst miss {e:.0e}")
def randg(rng):
    M = np.eye(8) + .25 * rng.normal(size=(8, 8)); return M @ np.diag([-1.] + [1.] * 7) @ M.T
def k07():
    rng = np.random.default_rng(3); e = 0; many = 0
    for _ in range(300):
        g = randg(rng); S = rng.normal(size=(8, 4 if not m("five") else 5)); P = S @ S.T; V = rng.normal() * 5
        T = P - g * (.5 * np.trace(np.linalg.inv(g) @ P) + V); r = readoff(g, T)
        if len(r) != 1: many += 1; continue
        e = max(e, abs(r[0][0] - V))
    return say("k07", many == 0 and e < 1e-5, f"any shape, four fields crooked at will: one reading each in 300 tries, worst miss {e:.0e}")
def k08():
    eta = np.diag([-1.] + [1.] * 7); P = np.diag([0.] * 4 + [2.5] * 4); V = 1.25; T = P - eta * (.5 * 10 + V)
    w = sorted(np.diag(np.linalg.inv(eta) @ T)); two = len(set(np.round(w, 9))) == 2; r = readoff(eta, T)
    return say("k08", two and len(r) == 1 and abs(r[0][0] - (V if not m("tie") else 0)) < 1e-9, "the one tie (all four slopes alike) is settled by time's sign: stiffness above nought leaves one reading")
def k09():
    rng = np.random.default_rng(4); g = randg(rng); S = rng.normal(size=(8, 4)); J = []
    iu = np.triu_indices(8)
    for a in range(8):
        for k in range(4):
            d = np.zeros((8, 4)); d[a, k] = 1; X = d @ S.T + S @ d.T; J.append(X[iu])
    J.append(g[iu]); r = np.linalg.matrix_rank(np.array(J), 1e-9)
    return say("k09", r == 27 and 36 - r == (9 if not m("nine") else 10), f"four fields and a hill fill {r} of 36 numbers a spot: {36 - r} sums of the bend must be nought")
def k10():
    rng = np.random.default_rng(8); X = randF(rng); g, d, dd = jetF(*X); lam = 9.; E1 = einstein(g, d, dd); E2 = einstein(lam * g, lam * d, lam * dd)
    v1 = readoff(g, E1)[0][0]; v2 = readoff(lam * g, E2)[0][0]
    return say("k10", np.allclose(E1, E2) and abs(v1 - v2 * (lam if not m("lam") else 3)) < 1e-8, "all three times as long: the same answers to every yes/no, the hill a ninth; V times length^2 is what falls out")
def k11():
    D = 8; a = Fr(D - 2, 4 * (D - 1)); return say("k11", a == (Fr(3, 14) if not m("314") else Fr(1, 6)), f"«can't feel size» gives one exact amount in eight: {a}; in four {Fr(2, 12)}")
mp = inv.mp
def pullset(N, F, h, r0): d, o = inv.jac(N, h, F); E, w = inv.measure(d, o); return E, w, inv.pulls(E, w, r0, 2 * N)
def k12():
    h = r0 = mp.mpf('0.5'); N = 8; E, w, s = pullset(N, inv.Fw, h, r0); q = inv.back(s if not m("lost") else s[:-1] + [s[-1] * (1 + mp.mpf(10) ** -12)], N, r0, h)
    if q is None: return say("k12", False, "no way back")
    F = [mp.re(x) ** (-mp.mpf(2) / 3) for x in q]; e = max(abs(F[j] - inv.Fw(j * h)) for j in range(N)); H = inv.hill(F, h)
    return say("k12", e < mp.mpf(10) ** -50, f"16 pulls felt on the plane give the pace at 8 depths and the hill there, kappa V = {[mp.nstr(a[0], 4) for a in H[:4]]}; miss {mp.nstr(e, 1)}")
def k13():
    h = r0 = mp.mpf('0.5'); need = []
    for N in (3, 4, 5, 6, 7, 8):
        E, w, s = pullset(N, inv.Fw, h, r0); H0 = inv.hill([inv.Fw(j * h) for j in range(N)], h); rng = random.Random(3)
        for dig in range(2, 60):
            ok = True
            for _ in range(4):
                q = inv.back([x * (1 + rng.choice([-1, 1]) * mp.mpf(10) ** -dig) for x in s], N, r0, h)
                if q is None or min(mp.re(x) for x in q) <= 0: ok = False; break
                H = inv.hill([mp.re(x) ** (-mp.mpf(2) / 3) for x in q], h)
                if max(abs(a[0] - b[0]) / abs(b[0]) for a, b in zip(H, H0)) > .01: ok = False; break
            if ok: need.append(dig); break
    bits = 16 * need[-1] * math.log2(10)
    return say("k13", all(a <= b for a, b in zip(need, need[1:])) and need[-1] >= (15 if not m("digits") else 30), f"figures each pull must have for the hill to 1 in 100, at 3 to 8 depths half a length apart: {need}; at 8: 16 pulls, {bits:.0f} yes/no")
def k14():
    rng = random.Random(6); ok = True; neg = 0
    for _ in range(500):
        n = rng.randint(1, 9); ws = [(rng.uniform(.1, 3), rng.uniform(.05, 4)) for _ in range(n)]; f = lambda r: sum(a * math.exp(-b * r) for a, b in ws)
        a, b, c = (f(1. + .7 * k) for k in range(3)); ok &= a * c >= b * b * (1 - 1e-12) if not m("convex") else a * c <= b * b
        g = lambda r: 2 * math.exp(-r) - 1.5 * math.exp(-1.3 * r); neg += g(1) * g(2.4) < g(1.7) ** 2
    return say("k14", ok and neg == 500, "extra pull times distance at three evenly spaced distances: first x third is never under second squared (500 mixes); a mix with one part under nought breaks it")
def k15():
    b = math.log2(100); q = math.ceil(b); d = .01 * .1 ** 2 / 4; b2 = math.log2(1 / d)
    ok = q == 7 and 35 * q == 245 and 8 * q == 56 and math.ceil(b2) == (16 if not m("sixteen") else 7)
    return say("k15", ok, f"1 in 100 is {b:.2f} bits, 7 yes/no: 245 a piece for reach, 56 for free fall, 7 once; for the bend to 1 in 100 at a tenth of a bend length the shape has to be known to {d:.1e}, {b2:.1f} bits, 16 yes/no: {35 * 16} + {8 * 16} = {43 * 16} a piece")
def k16():
    up = lambda N: 8 * N * math.log2(48 * N); N = 1e6; lo, hi = 1., 1e30
    for _ in range(300):
        x = math.sqrt(lo * hi); lo, hi = (x, hi) if up(x) < 2.5e28 else (lo, x)
    a = N * (N - 1) / 2
    ok = a / up(N) > 1000 and 3e25 < lo < (5e25 if not m("spots") else 1e20)
    return say("k16", ok, f"N spots in flat eight: N(N-1)/2 answers carry under 8 N log2(48 N) bits: for a million {a:.1e} answers, {up(N):.1e} bits; a README's 2.5e28 bits ask for {lo:.1e} spots at the least")
def k17():
    l = .667e-9; h1 = math.log2(10.607e-6 / l); h2 = math.log2(14.6e-6 / l); f = 4 ** h2; rate = math.log2(56 / 38.6) / 13.2
    ok = math.ceil(h1) == 14 and math.ceil(h2) == (15 if not m("halve") else 14) and abs(f / 4.79e8 - 1) < .01
    return say("k17", ok, f"halvings to 0.667 nm: {h1:.2f} from 10.607 um, {h2:.2f} from 14.6 um; weighing {f:.2g} times finer; at the pace of 2006 to 2020 (56 to 38.6 um) some {h2 / rate:.0f} years")
def k18():
    # grain s, walls' reach s, l s^3: own Planck length^2 = grain^6/(l a^3) stays
    e = 6 * 1 - (3 if not m("cube") else 1) - 3 * 1; return say("k18", e == 0, "grain and walls' reach times s, l times s^3: our gravity stays (942, L297), so not even with our gravity known do ratios tell l")
def k19():
    P = list(itertools.product((0, 1), repeat=4)); s = lambda p, r: (-1) ** (sum(a * b for a, b in zip(p, r)) % 2); pat = {tuple(s(p, r) for r in P) for p in P}
    closed = all(tuple(a * b for a, b in zip(x, y)) in pat for x in pat for y in pat)
    atoms = {tuple(s(p, r) for p in P) for r in P}; full = tuple(s((1, 1, 1, 1), r) for r in P)
    deaf = all(sum(a * b for a, b in zip(x, full)) == 0 for x in pat if x != full)
    return say("k19", closed and len(pat) == 16 and len(atoms) == (16 if not m("atoms") else 8) and deaf, "sixteen patterns, joined, stay sixteen: 4 bits; as doors laid over one another they part all 16 rooms: 2^16 patterns, 16 bits; the g's own sum is in none of the other fifteen")
def k20():
    l = [x['id'] for x in csv.DictReader(open(D68 + 'LAWS-962.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE) if x['grade'] == 'sound']
    r = [x['row'] for x in csv.DictReader(open(D68 + 'ROWS-998.tsv'), delimiter='\t', quoting=csv.QUOTE_NONE) if x['stands'] == 'stands']
    n = lambda d, k: sum(v[0] == k for v in d.values()); c = {k: (n(srt.LAWS, k), n(srt.ROWS, k)) for k in "SRNCQUA"}; tot = sum(a + b for k, (a, b) in c.items() if k != "A")
    ok = set(l) == set(srt.LAWS) and set(r) == set(srt.ROWS) and len(l) == 92 and len(r) == 61 and tot == 91 and len(srt.G_KIND) == (5 if not m("gshare") else 6) and all({**srt.LAWS, **srt.ROWS}[k][0] == "S" for k in srt.G_KIND)
    return say("k20", ok, f"92 laws and 61 rows by kind (laws, rows): {c}; cannots {tot}; of the hidden ways' own mirrors {len(srt.G_KIND)}; with a size {sum('z' in v for v in {**srt.LAWS, **srt.ROWS}.values())}")
def k21():
    # two arrangements at once: «can» if in either. Border rays of the union of two cones fit no single cone
    R = []
    for i in range(24):
        a = 2 * math.pi * i / 24; x, y = math.cos(a), math.sin(a); R.append([min(math.hypot(x, 2 * y), math.hypot(2 * x, y)) if not m("one") else math.hypot(x, 2 * y), x, y])
    rk = np.linalg.matrix_rank(np.array([row(v) for v in R]), 1e-9); return say("k21", rk == 6, "two shapes at once: what can be reached in either has a border that is no cone of any one shape (6 of 6 amounts ruled out)")
def k22():
    # time a ring of length T, flat: after enough rounds all reach all
    T, L = 1., 7.3; can = all(any(k * T + dt >= L * f for k in range(12 if not m("ring") else 1)) for dt in (0., .2, .9) for f in (0., .3, 1.)); return say("k22", can, "time as a ring: every spot reaches every other, every answer is 1, and no bit is left; within one patch the cones are there as ever")
def k23():
    # seven points, seven lines of three, 49 yes/no: two points one line; coordinates come out over the two numbers 0 and 1
    lines = [{1, 2, 3}, {1, 4, 5}, {1, 6, 7}, {2, 4, 6}, {2, 5, 7}, {3, 4, 7}, {3, 5, 6}]
    ok = all(sum({a, b} <= l for l in lines) == 1 for a, b in itertools.combinations(range(1, 8), 2)); vec = {p: tuple((p >> k) & 1 for k in range(3)) for p in range(1, 8)}
    ok &= all(not any(sum(vec[p][k] for p in l) % (2 if not m("fano") else 3) for k in range(3)) for l in lines)
    return say("k23", ok, "the least plane of points and lines: 49 yes/no give coordinates, and the numbers that fall out are just 0 and 1")
def k24():
    # size by counting grains thrown at random: n a piece, n^(1/2) off
    rng = np.random.default_rng(11); n = 156; x = rng.poisson(n, 20000); e = x.std() / n / 8
    return say("k24", abs(e - .01) < (.0005 if not m("count") else 1e-9), f"{n} grains a piece tell a length to {e:.4f} in eight (the room to 1/sqrt(n))")
def k25():
    # (B1) without light and matter: R_AB = kappa (slopes + V g/3).  So kappa V is three times the value of R that comes back four times
    rng = np.random.default_rng(12); e = 0
    for _ in range(40):
        X = randF(rng); g, d, dd = jetF(*X); w = np.sort(np.linalg.eigvals(np.linalg.inv(g) @ einstein(g, d, dd, True)).real)
        i = min(range(5), key=lambda i: w[i + 3] - w[i]); e = max(e, abs((3 if not m("three") else 2) * w[i:i + 4].mean() - hillF(*X)) / (1 + abs(hillF(*X))))
        e = max(e, 0 if i == 0 else 1)          # and it is the least of all: the slopes' part only adds
    return say("k25", e < 1e-8, f"kappa V = three times the bend's fourfold value, which is its least one while no field changes in time; worst miss {e:.0e}")
ALL = [v for k, v in sorted(globals().items()) if k[0] == "k" and k[1:].isdigit()]
MUTANTS = {"ray": "k01", "idle": "k02", "fall": "k03", "short": "k04", "same": "k05", "seven": "k06", "sign": "k06", "five": "k07", "tie": "k08", "nine": "k09", "lam": "k10",
           "314": "k11", "lost": "k12", "digits": "k13", "convex": "k14", "sixteen": "k15", "spots": "k16", "halve": "k17", "cube": "k18", "atoms": "k19", "gshare": "k20", "one": "k21", "ring": "k22", "fano": "k23", "count": "k24", "three": "k25"}
LEAN = [("2 * 7 + 7 * 6 / 2 = 8 * 9 / 2 - 1", "2 * 7 + 7 * 6 / 2 = 8 * 9 / 2"), ("h a b = (- h 0 0) * eta a b", "h a b = (h 0 0) * eta a b"), ("k₁ = 4 ∧ k₂ = 4", "k₁ = 3 ∧ k₂ = 5"),
        ("+ 1) = 9", "+ 1) = 10"), ("xor (sgn p r) (sgn q r)", "(sgn p r && sgn q r)"), (".sum = 16", ".sum = 8"), ("(same : ∀ s, ask (scale s) = ask s)", "(same : ∀ s, ask s = ask s)"), ("¬ (i = 1 ∧ j = 2)", "¬ (i = 1 ∧ j = 3)")]
def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "Cannots1057.lean")).read(); good = subprocess.run([exe, os.path.join(HERE, "Cannots1057.lean")], capture_output=True, timeout=50).returncode == 0; bad = 0
    with tempfile.TemporaryDirectory() as t:
        for i, (a, b) in enumerate(LEAN):
            assert src.count(a) == 1, a
            f = os.path.join(t, f"x{i}.lean"); open(f, "w").write(src.replace(a, b)); bad += subprocess.run([exe, f], capture_output=True, timeout=50).returncode != 0
    print(f"Lean: file {'passes' if good else 'FAILS'}; {bad} of {len(LEAN)} false copies refused"); return good and bad == len(LEAN)
def main():
    global MUT
    if "--lean" in sys.argv: sys.exit(0 if lean() else 1)
    if "--mutants" in sys.argv:
        n = 0
        for name, k in MUTANTS.items():
            MUT = name; OUT.clear()
            try: ok = globals()[k]()
            except Exception: ok = False
            n += not ok; print("caught" if not ok else "MISSED", name, k)
        MUT = None; print(f"{n} of {len(MUTANTS)} broken copies caught"); sys.exit(0 if n == len(MUTANTS) else 1)
    good = [f() for f in ALL]
    for k, ok, t in OUT: print(k, "ok  " if ok else "FAIL", t)
    print(f"{sum(good)} of {len(good)}"); sys.exit(0 if all(good) else 1)
if __name__ == "__main__": main()
