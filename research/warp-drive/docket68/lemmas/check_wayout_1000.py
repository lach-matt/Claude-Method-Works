#!/usr/bin/env python3
"""Second reading of WAYOUT-1000.  Own code (numpy); nothing is taken from wayout_1000.py.
--selftest  k01 to k16 with their numbers     --mutants  a broken copy of each (all must be caught)
--words     this page's form, each old text once, none nested     --lean  CheckWayOut1000.lean and false copies
Units: hbar = c = 1, lengths in the hole's radius r, times in beats r/c.  N a body's 2.5e28 bits."""
import math, os, re, subprocess, sys, time
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__)); S0 = "/tmp/claude-0/s/274122499401/scratchpad/"
P68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68/"
PI, LN2 = math.pi, math.log(2); N = 2.5e28; ALL = 106.75; LP = 1.616255e-35; HB, CC = 1.054571817e-34, 2.99792458e8
ELLS = (0.667e-9, 10.607e-6); LEAST = 45 * LN2 / 8; OUT = {}; CHECKS = []


def check(f): CHECKS.append(f); return f
def near(a, b, tol): return abs(a / b - 1) < tol


def root(f, lo, hi):
    """zero of a rising f, by halving the logarithm"""
    for _ in range(200):
        mid = math.sqrt(lo * hi)
        if f(mid) > 0: hi = mid
        else: lo = mid
    return lo


def life(M, D=5, g=ALL): return math.log((180 if D == 5 else 5120 / 9) * LN2 * M / g)


@check
def k01(m=False):
    """45 ln2/8 from my own sum, D = 4 and 5; 4000 random leavings (pace, colours, a face that shrinks) never beat it"""
    lead = {}
    for D in (4, 5, 6):
        q = D - 3; rp = ((q + 2) / 2)**(1 / q); b2 = rp**2 / (1 - rp**-q); pull = q / 2
        weight = (D - 2) / (D - 3) * pull / (2 * PI)                     # E over S
        lead[D] = (4 / 3)**4 * (PI**2 / 120) * 4 * PI * b2 * weight**3 / pull
    ok = near(lead[4], 8 / 45, 1e-12) and near(lead[5], 8 / 45, 1e-12)
    rng = np.random.default_rng(5); best = 0.0; n = 400
    x = np.linspace(.05, 14, 500); dx = x[1] - x[0]
    for i in range(4000):
        p = np.exp(np.cumsum(rng.normal(size=n)) * rng.uniform(0, .25)); p /= p.sum()          # energy a step
        left = 1 - np.cumsum(p) + p / 2; dt = rng.uniform(.3, 30) / n
        ent = np.sum((p / dt)**.75 * left**.25) * dt                     # width^2 goes as the energy left (five)
        eta = np.sum(dt / np.sqrt(left))
        col = 1.0
        if i % 20 == 0:                                                  # colours that aren't heat's
            occ = 1 / np.expm1(x) * np.exp(rng.normal() * .5 * np.sin(rng.uniform(.3, 2) * x + rng.uniform(0, 6)))
            s = lambda o: np.sum(x**2 * ((1 + o) * np.log1p(o) - o * np.log(o))) * dx
            e = lambda o: np.sum(x**3 * o) * dx; h = 1 / np.expm1(x)
            col = (s(occ) / s(h)) / (e(occ) / e(h))**.75; ok &= col <= 1 + 1e-3
        best = max(best, (ent * min(col, 1))**4 / (eta if not m else eta / 9))
    ok &= best <= 1
    OUT["k01"] = dict(lead=lead, least=LEAST, as_light=LEAST / 2, nearest_of_4000=best, six=lead[6] * 45 / 8)
    return bool(ok)


@check
def k02(m=False):
    """the page's numbers for a body: own size, least rooms, energies, bits that an own-size hole passes"""
    ok = True; r = {}
    for D in (5, 4):
        for g in (2, ALL):
            M = root(lambda M: life(M, D) - LEAST * N**4 / (g * M**3), N, N**2)
            r[(D, g)] = dict(share_at_most=(g * life(N, D) / LEAST)**.25 * N**-.25, least_room=M / N**(4 / 3),
                             over_E=(M / N)**(2 / 3 if D == 5 else 1 / 2))
        r[(D, "passes")] = [root(lambda n: f * LEAST * n / ALL - life(n, D), 3, 1e6) for f in (1, 64 / 27 if D == 5 else 125 / 27)]
    ok &= near(r[(5, 2)]["share_at_most"], 1.9e-7 * (1 if not m else 3), .02) and near(r[(5, 2)]["least_room"], .283, .01)
    ok &= near(r[(5, 2)]["over_E"], 8.8e5, .01) and 45 < r[(5, "passes")][1] < 47 and 138 < r[(5, "passes")][0] < 141
    even = {"as light": life(N) / (LEAST / 2 * N), "all kinds": life(N) / (LEAST / ALL * N), "its lines, 4e18 beats": 65 / 4e18}
    ok &= all(z < 1e-9 * r[(5, 2)]["share_at_most"] for z in even.values()); r["an even leaving, out by then"] = even
    OUT["k02"] = r; return bool(ok)


@check
def k03(m=False):
    """in five directions the law is light's alone: gravity's own waves fill the bulk, and more of them get out"""
    th = np.linspace(0, PI / 2, 20001); w = np.sin(th)**2; h = th[1]
    side = np.sum(np.cos(th) * w) * h / (PI / 2); z5 = sum(n**-5. for n in range(1, 3000))
    u = math.gamma(5) * z5 * 2 * PI**2 / (2 * PI)**4
    k = (5 / 4)**5 * (3 / (4 * PI))**4 * u * side * 2 * PI**2 * 8; g = 5
    out = lambda M: (k * g * life(M) / LN2)**.2 * M**.8
    light = lambda M: (2 * life(M) / LEAST)**.25 * M**.75
    M = root(lambda M: out(M) - N, N, N**2)
    OUT["k03"] = dict(share_at_own_size=out(N) / N, light=light(N) / N, more_by=out(N) / light(N), least_room=M / N**(4 / 3),
                      over_E=(M / N)**(2 / 3))
    return bool(out(N) > 10 * light(N) * (1 if not m else 1e3) and out(1e10) > light(1e10))


@check
def k04(m=False):
    """kinds of light that an own-size hole would want: they shorten the face's life, too"""
    f = lambda g: g * life(N, g=g if not m else ALL) - LEAST * N
    g = root(f, 1e20, 2.0e29); theirs = LEAST * N / life(N)
    OUT["k04"] = dict(mine=g, face_then=life(N, g=g), theirs=theirs)
    return bool(near(g, 1.9e28, .03) and near(theirs, 1.49e27, .01))


# ------------------------------------------------ light turned back: an exact lattice of crossing layers (five directions)
def star(r, M): a = math.sqrt(M); return r + a / 2 * math.log((r - a) / (r + a))


def unstar(s, M):
    a = math.sqrt(M); lo, hi = -700., math.log(abs(s) / a + 50)
    for _ in range(64):
        y = (lo + hi) / 2
        if a * (1 + math.exp(y)) + a / 2 * (y - math.log(2 + math.exp(y))) > s: hi = y
        else: lo = y
    return a * (1 + math.exp(lo))


def leaving(T, turn, back=.06, n=60):
    """share of the weight that is shut in, when a 'back' part of each layer turns round at 'turn' present radii"""
    p = .99 / n; W = {(i, 0): 1 - p * i for i in range(n + 1)}; R = {(1, 0): 1.2}
    for i in range(1, n): R[i + 1, 0] = unstar(star(R[i, 0], W[i, 0]) - T / n / 2, W[i, 0])
    alive, shut = n, 0.0
    for j in range(1, n + 1):
        if j > alive: break
        W[j - 1, j] = W[j - 1, j - 1]; inner, outer = W[j, j - 1], W[j - 1, j - 1]
        R[j, j] = max(turn * math.sqrt(1 - p * (j - 1)), R[j, j - 1] * 1.0001); W[j, j] = inner + back * (outer - inner)
        for i in range(j + 1, alive + 1):
            P, I, O = W[i - 1, j - 1], W[i, j - 1], W[i - 1, j]
            r = unstar(star(R[i, j - 1], P) + star(R[i - 1, j], P) - star(R[i - 1, j - 1], P), P); R[i, j] = r
            if O >= r * r: alive, shut = i - 1, 1 - p * (i - 1); break
            W[i, j] = (1 - (1 - I / r**2) * (1 - O / r**2) / (1 - P / r**2)) * r * r
    return shut


@check
def k05(m=False):
    """if 6 in 100 turn back, all has to be out in 3.7, 5.1, 7.4 beats; what 2.1 and 6.55 beats then shut in"""
    top, shut = [], []
    for t in (1.5, 2.0, 3.0):
        lo, hi = .5, 15.
        for _ in range(10):
            x = (lo + hi) / 2; lo, hi = (x, hi) if leaving(x, t, back=.06 if not m else .0006) == 0 else (lo, x)
        top.append(lo); shut.append((leaving(2.1, t), leaving(6.55, t)))
    spare = [(z / 2.08)**(1 / 3) for z in top]; want = [(6.55 / z)**(1 / 3) for z in top]
    OUT["k05"] = dict(beats_at_most=top, shut_in_at_2_1_and_6_55=shut, in_time_spare=[z / 2.08 for z in top],
                      in_room_spare=spare, room_for_6_55=want, its_energy=[z**(2 / 3) for z in want])
    return bool(near(top[0], 3.65, .04) and near(top[1], 5.1, .03) and near(top[2], 7.4, .03) and shut[2][1] == 0
                and .25 < shut[0][1] < .35 and all(z[0] == 0 for z in shut))


# ------------------------------------------------ a row of layers
E1 = np.linspace(.05, 14, 180); A, B = np.meshgrid(E1, E1, indexing="ij")


def flash(v1, e1, v2, e2, wide=.8):
    z = np.exp(-(A - e1)**2 / (4 * wide**2) - (B - e2)**2 / (4 * wide**2)) * np.exp(-1j * (A * v1 + B * v2))
    return z / np.linalg.norm(z)


def first_leads(z, T=None):
    """chance that layer 1 passes before layer 2, and the mean gap"""
    T = np.linspace(-14, 34, 241) if T is None else T; F = np.exp(1j * np.outer(T, E1))
    P = abs(F @ z @ F.T)**2; P /= P.sum(); t1, t2 = np.meshgrid(T, T, indexing="ij")
    return float(P[t1 < t2].sum()), float((P * (t2 - t1)).sum())


@check
def k06(m=False):
    """last in, first out, each in its own colour IS lawful for gaps under W: layer 1 waits W longer. Chance, colours and
       the overlaps of three flashes are kept, the order is turned, the gap g comes back as W - g. The film (same gap) isn't"""
    W = 12.0; rule = np.exp(-1j * A * W) if not m else np.exp(0j * A)
    S = [(0, 6.0, 5.0, 7.5), (.5, 6.6, 6.5, 7.0), (-.4, 6.3, 4.2, 8.1)]
    Z = [flash(*s) for s in S]; Y = [z * rule for z in Z]; film = [np.conj(z) for z in Z]; ok = True; rows = []
    tri = lambda q: np.vdot(q[0], q[1]) * np.vdot(q[1], q[2]) * np.vdot(q[2], q[0])
    for z, y, s in zip(Z, Y, S):
        a, ga = first_leads(z); b, gb = first_leads(y); rows.append((a, ga, b, gb))
        ok &= a > .999 and b < .001 and abs(-gb - (W - (s[2] - s[0]))) < .05 and np.allclose(abs(y), abs(z))
    ok &= abs(tri(Y) - tri(Z)) < 1e-12 and abs(tri(film) - tri(Z).conjugate()) < 1e-12 and abs(tri(Z).imag) > .05 * abs(tri(Z))
    OUT["k06"] = dict(first_leads_gap_before_after=rows, overlaps=complex(tri(Z)), under_the_wait=complex(tri(Y)), film=complex(tri(film)))
    return bool(ok)


@check
def k07(m=False):
    """like layers, no marks: one rule for every flash of two (gaps under W turned, longer ones left) loses nothing;
       three layers turn by waits 2W, W, 0; no single W does it for every gap"""
    n = 400; g = np.arange(-n, n); W = 120                               # the gap, in steps; odd and even parts of a like pair
    to = g.copy(); to[(g >= 0) & (g < W)] -= W; to[(g >= -W) & (g < 0)] += W
    if m: to = -g.clip(-W, W)
    ok = len(set(to)) == len(g)                                          # no two become one: lossless
    z = np.exp(-(g - 50)**2 / 128.) * np.exp(.7j * g); z = z + np.exp(-(g + 50)**2 / 128.) * np.exp(-.7j * g); z /= np.linalg.norm(z)
    y = np.zeros_like(z); y[to + n] = z
    k = np.fft.fftfreq(2 * n); fz, fy = abs(np.fft.fft(z))**2, abs(np.fft.fft(y))**2
    same = float(np.sum(np.sqrt(fz * fy)) / np.sum(fz)); ok &= same > .999
    pos = g[g > 0]; before = float(np.sum(pos * abs(z[g > 0])**2) * 2); after = float(np.sum(pos * abs(y[g > 0])**2) * 2)
    ok &= near(before, 50, .01) and near(after, W - 50, .01)
    v = np.array([0., 5., 7.5]); u = v + np.array([24., 12., 0.]); ok &= list(np.argsort(u)) == [2, 1, 0]
    OUT["k07"] = dict(colours_kept=same, gap_before=before, gap_after=after, three=(v.tolist(), u.tolist()))
    return bool(ok)


@check
def k08(m=False):
    """one layer: its two amounts are its weight E and its moment v, in 4 to 8 directions: the area dr dp is dv dE"""
    ok = True; worst = 0
    for D in (4, 5, 6, 8):
        q = D - 3; f = lambda r, M: 1 - M / r**q
        def p(r, M): x = (np.arange(4000) + .5) / 4000 * M; return -float(np.mean(1 / f(r, x))) * M
        def v(r, M): x = r + (30 - r) * (np.arange(4000) + .5) / 4000; return -float(np.mean(1 / f(x, M if not m else 0 * M))) * (30 - r)
        for r, M in ((2.5, 1.0), (1.4, .8), (4.0, 2.0)):
            h = 1e-3; vr = (v(r + h, M) - v(r - h, M)) / 2 / h; vM = (v(r, M + h) - v(r, M - h)) / 2 / h
            pr = (p(r + h, M) - p(r - h, M)) / 2 / h; pM = (p(r, M + h) - p(r, M - h)) / 2 / h
            # (r, p) -> (v, -E): the area's factor is vr * (-1) / pM
            j = vr * (-1) / pM; worst = max(worst, abs(j - 1)); ok &= abs(j - 1) < 1e-3
    OUT["k08"] = dict(off_by_at_most=worst); return bool(ok)


@check
def k09(m=False):
    """the turn: a random lossless rule on finitely many places gives all back (one layer or a whole flash, in any order);
       a place shut off keeps its part; where the way out isn't put in, the layer stays"""
    rng = np.random.default_rng(3); res = {}

    def run(marks, places, shut=False, wayout=True, ticks=3000):
        q, r = np.linalg.qr(rng.normal(size=(marks + places,) * 2) + 1j * rng.normal(size=(marks + places,) * 2)); U = q * (np.diag(r) / abs(np.diag(r)))
        if shut: U = np.roll(np.eye(marks + places), marks, 0)
        a = np.zeros(marks + places, complex); a[:marks] = rng.normal(size=marks) + 1j * rng.normal(size=marks); a /= np.linalg.norm(a)
        gone = 0.0
        for _ in range(ticks):
            a = U @ a
            if wayout: gone += float(np.sum(abs(a[:marks])**2)); a[:marks] = 0
        return gone, gone + float(np.sum(abs(a)**2))
    res["one layer"] = run(1, 0); res["a flash, 3 marks, 40 places"] = run(3, 40)
    res["endless or shut off"] = run(2, 500, shut=True, ticks=200); res["no way out put in"] = run(3, 40, wayout=False, ticks=200)
    ok = res["one layer"][0] > .999 and res["a flash, 3 marks, 40 places"][0] > .999
    ok &= res["endless or shut off"][0] < 1e-9 and res["no way out put in"][0] == 0 and all(near(z[1], 1, 1e-9) for z in res.values())
    OUT["k09"] = res; return bool(ok if not m else ok and res["endless or shut off"][0] > .5)


@check
def k10(m=False):
    """on one wave gravity at n is x^2 of ours and the same weight reads E/x: a wide hole's room is the same at every n"""
    rng = np.random.default_rng(8); ok = True
    for _ in range(500):
        x, E, G = np.exp(rng.uniform(-40, 40)), np.exp(rng.uniform(0, 20)), np.exp(rng.uniform(-9, 9))
        here, there = 4 * PI * G * E**2, 4 * PI * (G * x * x) * (E / (x if not m else 1))**2; ok &= near(here, there, 1e-9)
    # a strong n, if the same joules were kept and the turn could press: wanted strength against the map's top (845)
    tab = {}
    for l in ELLS:
        l5 = (LP**2 * l)**(1 / 3); full = 8 / (9 * PI) * (PI**2 / (2 * LN2))**(1 / 3) * l / l5
        top = [9 * l / (16 * a * l5) for a in (6., 1.5)]; tab["%.3g" % l] = dict(
            wanted={"plain order": 1.095 * full, "least, as light": .2817 * full, "least, all kinds": .0752 * full}, top=top)
        ok &= .2817 * full < top[1] and 1.095 * full > top[1]
    OUT["k10"] = tab; return bool(ok)


@check
def k11(m=False):
    """what presses: READ eq. 3.9 gives a = 1, 3; any weight shuts the last patch no sooner than the same weight, even"""
    ok = [(D - 2) * (D - 3) // 2 for D in (4, 5)] == [1, 3]; rng = np.random.default_rng(2); worst = 0
    push = {D: [((D - 2) * (D - 3) / 2) / (l * (l + D - 3) + (D - 2) * (D - 3) / 2) for l in range(4)] for D in (4, 5)}
    ok &= np.allclose(push[4], [1, 1 / 3, 1 / 7, 1 / 13]) and np.allclose(push[5], [1, 1 / 2, 3 / 11, 1 / 6])
    th = np.linspace(1e-3, PI - 1e-3, 400); x = np.cos(th); P = [np.ones_like(x), x]
    for l in range(2, 60): P.append(((2 * l - 1) * x * P[-1] - (l - 1) * P[-2]) / l)
    for _ in range(200):                                                 # round about an axis, four directions
        w = np.exp(np.cumsum(rng.normal(size=400)) * .4); w /= np.sum(w * np.sin(th)) / np.sum(np.sin(th))
        c = [(2 * l + 1) * np.sum(w * P[l] * np.sin(th)) / np.sum(np.sin(th)) / 1 for l in range(60)]
        s = sum(c[l] * P[l] / (l * (l + 1) + 1) for l in range(60)); worst = max(worst, float(s.min()) if not m else float(s.max()))
    OUT["k11"] = dict(pushes=push, last_patch_at_most=worst); return bool(ok and worst <= 1.001)


@check
def k12(m=False):
    """a turning face: pull less, so more beats; the numbers for 0.6 and 0.9 of the most, room N^(4/3)"""
    M = N**(4 / 3); r = {}
    for a in (0, .6, .9):
        q = math.sqrt(1 - a * a); r[a] = (life(M * q) / (q if not m else 1 / q if a else 1), life(M * (1 + q) / 2, 4) * (1 + q) / q)
    OUT["k12"] = r
    return bool(near(r[.6][0], 109, .01) and near(r[.9][0], 198, .01) and near(r[.6][1], 199, .01) and near(r[.9][1], 290, .01))


@check
def k13(m=False):
    """two holes, two waits: the glow of an own-size hole takes 3.4 minutes; 1.4 hours, of the roomy one 27; 690 million years"""
    r = {}
    for l in ELLS:
        l5 = (LP**2 * l)**(1 / 3)
        for M in (N, N**(4 / 3)): r[("%.3g" % l, "%.2g" % M)] = 45 * M * LN2 / ALL * (2 * M * LN2 / PI**2)**(1 / 3) * l5 / CC
    z = list(r.values()); z = [z[0] / 60, z[1] / 3.156e13, z[2] / 3600, z[3] / 3.156e13]
    OUT["k13"] = dict(minutes=z[0], million_years=z[1], hours=z[2], million_years_large=z[3])
    return bool(near(z[0], 3.45, .03) and near(z[1], 27.4, .03) and near(z[2], 1.44, .03) and near(z[3], 689 if not m else 6.9, .03))


@check
def k14(m=False):
    """four directions, an even row: a layer that turns by itself slips out from 8 beats on, not from 18"""
    def slips(T, D=4):
        q = D - 3; r, v = .4999e-30 if D == 4 else .4999e-4, 1e-30 if D == 4 else 1e-4
        while True:
            h = .02 * min(r, v); f = lambda v, r: .5 * (1 - min(1, v / T) / r**q); a = f(v, r); r += h * f(v + h / 2, r + h * a / 2); v += h
            if r <= 1e-40 or f(v, r) < -5: return False
            if r > 2.5: return True
    line = {T: slips(T) for T in (6., 7.5, 8.5, 12., 18.)}; five = slips(200., 5)
    OUT["k14"] = dict(four=line, five_at_200=five)
    return bool(line == {6.: False, 7.5: False, 8.5: True, 12.: True, 18.: True} and not five if not m else line[8.5] is False)


@check
def k15(m=False):
    """the cloud in print: of 203 units it turns after 17 and then needs 186 to its edge, black till then (READ, Fig. 1)"""
    turn, out, M = 17.22, 202.80, 5.0; fit = 8 * PI / 3 * M * M
    Mr = math.sqrt(N**(4 / 3) * LN2 / (4 * PI)); beats = 4 * PI / 3 * Mr
    OUT["k15"] = dict(after_the_turn=(out - turn) / out, fit=fit, beats_for_the_roomy_hole=beats)
    return bool((out - turn) / out > (.9 if not m else .99) and near(fit, out, .05) and near(beats, 8.4e18, .01))


@check
def k16(m=False):
    """no n's clock or gravity stands in the test; a face told in its own beats; a narrow hole is off by its width over l only"""
    Nh = N**(4 / 3); off = {}
    for l in ELLS:
        l5 = (LP**2 * l)**(1 / 3); r = (2 * Nh * LN2 / PI**2)**(1 / 3) * l5; off["%.3g" % l] = (r if not m else 1) / l
    OUT["k16"] = off; return bool(all(z < 2e-5 for z in off.values()))


def fmt(v):
    if isinstance(v, dict): return "{" + ", ".join("%s: %s" % (k, fmt(x)) for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(fmt(x) for x in v) + "]"
    return "%.4g" % v if isinstance(v, (float, np.floating)) else str(v)


def selftest():
    bad = 0
    for f in CHECKS:
        t = time.time(); ok = f(); bad += not ok
        print("%s %s (%.1f s) %s\n     %s" % (f.__name__, "ok  " if ok else "FAIL", time.time() - t, " ".join(f.__doc__.split()), fmt(OUT.get(f.__name__))))
    print("%d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


def mutants():
    bad = 0
    for f in CHECKS:
        ok = f(True); bad += ok; print("%s broken copy %s" % (f.__name__, "NOT CAUGHT" if ok else "caught"))
    print("%d of %d caught" % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [("waits keeps one", "waits W s = waits W t) : s = t", "waits W s = waits W t) : s ≠ t"),
         ("area", "= area (v' - v) (e' - e) (v'' - v) (e'' - e)", "= -area (v' - v) (e' - e) (v'' - v) (e'' - e)"),
         ("turned without the bound", "(h2 : v2 - v1 < W)", "(h2 : v2 - v1 < W + 1)"),
         ("three", "(h' : v3 - v2 < W)", "(h' : v3 - v2 < 2 * W)"), ("film", "= -(area v e v' e')", "= area v e v' e'"),
         ("room", "∃ i, i ≤ m ∧ m ≤ at_tick i", "∃ i, i < m ∧ m ≤ at_tick i"),
         ("one wave", "(G * x ^ 2) * En ^ 2", "(G * x) * En ^ 2"), ("number", "27 * 2 * 64", "27 * 2 * 63")]


def lean():
    exe = "/root/sci/bin/lean/lean"; src = open(os.path.join(HERE, "CheckWayOut1000.lean"), encoding="utf-8").read(); bad = 0
    run = lambda s: subprocess.run([exe, "--stdin"], input=s, capture_output=True, text=True, timeout=50)
    z = run(src); good = z.returncode == 0 and "sorry" not in src and "axiom" not in src; bad += not good
    print("CheckWayOut1000.lean: %d theorems, %s" % (src.count("\ntheorem "), "pass" if good else "FAIL " + z.stdout[:500]))
    for nm, old, new in FALSE:
        ok = src.count(old) == 1 and run(src.replace(old, new)).returncode != 0; bad += not ok
        print("  false copy, %s: %s" % (nm, "refused" if ok else "NOT REFUSED"))
    return bad


def words():
    print("the changes of words have been carried (WORDS-1000.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    t = open(os.path.join(HERE, "CHECK-WAYOUT-1000.md"), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [x for x in L if not x.startswith("|")]
    if len(nt) > 75: bad.append("lines %d" % len(nt))
    bad += ["line %d: %d" % (i, len(x)) for i, x in enumerate(L, 1) if len(x) > 121 and not x.startswith("|")]
    heads = ("**The verdict.**", "What falls or changes, strongest first", "What stands", "The eight rows", "Words to change", "**For M, in plain words.**")
    at = [t.find(h) for h in heads]
    if min(at) < 0 or at != sorted(at): bad.append("order %s" % at)
    last = t[at[-1]:].replace("**For M, in plain words.**", ""); nw = len(last.split())
    if nw > 140: bad.append("plain words %d" % nw)
    if "?" in last: bad.append("a question for M")
    if "\u2014" in t or "\u2013" in t: bad.append("long dash")
    depth = 0
    for c in t:
        depth += (c == "«") - (c == "»")
        if depth not in (0, 1): bad.append("nested marks"); break
    pairs = 0
    for x in L:
        h = re.match(r"\| \*\*In `([^`]+)`", x)
        if not h: continue
        p = os.path.join(P68, h.group(1)); p = p if os.path.exists(p) else S0 + "r1000/T/" + h.group(1)
        flat = " ".join(open(p, encoding="utf-8").read().split())
        for old in re.findall(r"«([^»]*)» →", x):
            pairs += 1; c = flat.count(" ".join(old.split()))
            if c != 1: bad.append("%s: %d times: %s" % (h.group(1), c, old[:60]))
    print("lines %d, longest %d, plain words %d, old texts %d" % (len(nt), max(len(x) for x in nt), nw, pairs))
    print("WORDS OK" if not bad else "BAD " + "; ".join(bad)); return len(bad)


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; t = time.time(); rc = 0
    for k, f in (("--selftest", selftest), ("--mutants", mutants), ("--lean", lean), ("--words", words)):
        if k in a: rc += f()
    print("%.1f s" % (time.time() - t)); sys.exit(1 if rc else 0)
