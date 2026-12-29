#!/usr/bin/env python3
"""Second reader's own sums on QUANTUM-976 (item 976). Written before their program was read.
   --selftest  every check;  --mutants  every check has a broken copy that has to fail;  --words  form and quotes."""
import sys, os, math, csv, re
from fractions import Fraction as Fr
import numpy as np
hb, G, c = 1.054571817e-34, 6.67430e-11, 2.99792458e8
HERE = os.path.dirname(os.path.abspath(__file__))
Q = os.path.join(os.path.dirname(HERE), 'Q')
D68 = os.path.dirname(HERE)
LBIG, LEX = 10.607e-6, 0.667e-9
OUT = {}

def near(a, b, tol): return abs(a - b) <= tol * abs(b)

# ---------------------------------------------------------------- 1. in either, in both
def k01(bad=False):
    "held wave: [q,p] of the projected wave is the share-weighted quantum; a test here sees only a mean"
    y = np.linspace(0, 40, 200001); dy = y[1] - y[0]
    psi2 = np.exp(-2 * y); psi2 /= psi2.sum() * dy
    q = np.where(y < 1.0, 1.0, 0.0)                  # quantum down to one l by a ruler, plain below
    s = (psi2 * q).sum() * dy
    if bad: s = (np.sqrt(psi2) * q).sum() * dy
    ok = near(s, 1 - math.exp(-2), 1e-3)
    y7 = 7 * math.log(10) / 2                        # a miss of 1e-7 (the best sameness on record) hides all below
    OUT['blind_depth'] = y7
    return ok and 8.0 < y7 < 8.1, f"ours {s:.4f} of hbar if plain below l; by share alone "\
        f"a miss of 1e-7 hides all under {y7:.1f} l"

def k02(bad=False):
    "a join of quantum and plain: least noise sqrt(D D') = hbar g/4"
    g, lo = 0.7, []
    for f in (0.99, 1.01):
        d = f * g / 4 * (2 if bad else 1)
        r = 3.0; DA, DB = d * r, d / r
        m = np.array([[2 * DA, 1j * g / 2], [-1j * g / 2, 2 * DB]])
        lo.append(np.linalg.eigvalsh(m)[0])
    return lo[0] < 0 < lo[1], f"least eigenvalue at 0.99 and 1.01 of it: {lo[0]:.4f}, {lo[1]:.4f}"

def k03(bad=False):
    "the join's heat, and how deep a join is still shut: it hangs on the join's width and on what is counted"
    l, b = LBIG, 52e-6
    w = hb * c**2 / (2 * l**2) * (1 / (6 * math.pi**2 * b**3))
    H0 = 67.7e3 / 3.0857e22; rho = 3 * H0**2 / (8 * math.pi * G)
    have = rho * c**2 / (13.8e9 * 3.156e7)
    p = math.log(w / have)
    if bad: p = math.log(w / have) / 2
    depth = {k: p / k for k in (2, 3, 4)}
    # width l by a ruler at depth y is l e^(y/l) by light's count: heat a wave falls as e^(-2y/l); the held share as
    # e^(-2y/l)
    OUT.update(join=w, have=have, powers=p / math.log(10), d2=depth[2], d3=depth[3], d4=depth[4])
    return near(w, 5.06e3, .01) and near(depth[4], 17.6, .01) and near(depth[3], 23.4, .01) and near(depth[2], 35.1,
        .01), \
        f"{w:.3g} W/m3, {p/math.log(10):.1f} powers; shut down to {depth[4]:.1f} l (l wide there, held wave's part), " \
        f"{depth[3]:.1f} l (join ever thinner), {depth[2]:.1f} l (all heat counted)"

# ---------------------------------------------------------------- 2. the tremble
_T = {}
def ratio(x):
    "K0/K1, own integral over cosh, tabled once; its known tail far out"
    if not _T:
        t = np.linspace(0, 22, 4401); xs = np.logspace(-7, 2.4, 380)
        e = np.exp(-np.outer(xs, np.cosh(t) - 1)); _T['x'] = np.log(xs)
        _T['r'] = np.trapezoid(e, t, axis=1) / np.trapezoid(e * np.cosh(t), t, axis=1)
    x = np.asarray(x, float); far = 1 - 1 / (2 * np.maximum(x, 1)) + 3 / (8 * np.maximum(x, 1)**2)
    return np.where(x > 200, far, np.interp(np.log(np.maximum(x, 1e-300)), _T['x'], _T['r']))

def pullfac(x):
    return 1 + (4 / 3) * (x / 2) * ratio(x)          # own: loose over held = (2/3)/(1/2) * [K0/(k K1)]/[2/(k^2 l)]

def heat(R, l, wide=True):
    u = np.linspace(1e-4, 7, 1400)                   # u = kR
    f = pullfac(u / R * l) if (l and wide) else 1.0
    return hb / 2 * 4 * math.pi * G / (2 * math.pi**2) * np.trapezoid(u**2 * np.exp(-u**2) * f, u) / R**3

def solve(line, l, h=heat):
    a, b = 1e-13, 1e-3
    for _ in range(70):
        m = math.sqrt(a * b)
        if h(m, l) > line: a = m
        else: b = m
    return math.sqrt(a * b)

def k04(bad=False):
    "least heat of the tremble, own integral; the grains"
    line = heat(4.5e-10, 0)
    h = (lambda R, l: heat(R, l, wide=False)) if bad else heat
    x = [solve(line, l, h) for l in (0, LEX, LBIG)]
    cu = [solve(1.02e-11, l, h) for l in (0, LEX, LBIG)]
    left = [math.log10(4e-5 / a) for a in x]
    big = (line * 3 * math.pi * (4e-5)**4 / (hb * G))
    up = heat(5.19e-9, LBIG) / heat(5.19e-9, 0)
    OUT.update(line=line, xr=x, cu=cu, left=left, big=big, up=up)
    ok = near(line, 1.09e-17, .01) and near(x[1], 5.4e-10, .01) and near(x[2], 5.19e-9, .01) and near(left[2], 3.89,
        .01) \
        and near(cu[2], 1.67e-10, .02) and near(big, 3.73e10, .02) and near(up, 1537, .02)
    return ok, f"line {line:.3g} W/kg; X-rays {x[0]:.2g}, {x[1]:.2g}, {x[2]:.3g} m; " \
               f"copper {cu[0]:.2g}, {cu[1]:.2g}, {cu[2]:.3g}; " \
               f"left {left[0]:.2f}, {left[1]:.2f}, {left[2]:.2f}; all shut from l = {big:.3g} m; {up:.0f} times"

def k05(bad=False):
    "X-ray beats against light's time across the grain: 1 to 140 keV (print), slowest beat"
    w1 = 1e3 * 1.602176634e-19 / hb                  # beats (angle a second) at 1 keV
    if bad: w1 = 1e11
    fast = [w1 * R / c for R in (4.5e-10, 5.19e-9)]
    deaf = c / w1                                    # deaf above c/R: X-rays shut nothing wider
    soft = ((5.19e-9)**4 * deaf**2)**(1 / 6)         # least tremble falls as (c/(R w))^2 beyond the cone
    top = max(deaf, OUT.get('cu', [0, 0, 1.67e-10])[2])
    OUT.update(fast=fast, deaf=deaf, soft=soft, leftcone=math.log10(4e-5 / top), leftsoft=math.log10(4e-5 / soft))
    ok = near(fast[0], 2.28, .01) and near(fast[1], 26.3, .01) and near(deaf, 1.97e-10, .01) and near(soft, 1.74e-9, .02)
    return ok, f"slowest X-ray beat is {fast[0]:.1f} and {fast[1]:.0f} times faster "\
               f"than light crosses the grain; kept inside the cone: " \
               f"{deaf:.2g} m (deaf) or {soft:.2g} m (falls off), "\
               f"{OUT['leftcone']:.1f} or {OUT['leftsoft']:.1f} powers left"

def k06(bad=False):
    "pull's change per metre close up, own sum: 1 + (4 l/pi r)-like growth, 1.11 at 52 um, 14 at 1 um"
    def d2(r, l):
        # V = -(G/r)(1 + (4/3)*int dm m-part): held wave plus loose, weight from the kernel, by a smooth cut-off
        eps = r * 0.02
        k = np.linspace(1e-6, 12 / eps, 400000)
        ff = np.exp(-(k * eps)**2 / 2)
        x = k * l
        ex = pullfac(x) - 1
        s, co = np.sin(k * r), np.cos(k * r)
        j = (-(k**2) * s / r - 2 * k * co / r**2 + 2 * s / r**3) / k
        base = -np.trapezoid(j * ff, k); extra = -np.trapezoid(j * ff * ex, k)
        return 1 + (0 if bad else extra / base)
    a, b = d2(52e-6, LBIG), d2(1e-6, LBIG)
    OUT.update(g52=a, g1=b)
    return near(a, 1.11, .02) and near(b, 14.2, .04), f"{a:.3f} at 52 um, {b:.1f} at 1 um"

# ---------------------------------------------------------------- 3. the two laws
def newton(q, s): return -1.0 / math.hypot(q[0] - s[0], q[1] - s[1])
def grad(q, s):
    d = np.array([q[0] - s[0], q[1] - s[1]]); return d / np.linalg.norm(d)**3

def fall(q0, w=(0.5, 0.5), T=0.9, n=4000):
    s1, s2 = (0.0, 0.5), (0.0, -0.5)
    q, v = np.array(q0, float), np.zeros(2); h = T / n
    acc = lambda q: -(w[0] * grad(q, s1) + w[1] * grad(q, s2))
    f = lambda y: np.concatenate([y[2:], acc(y[:2])])
    y = np.concatenate([q, v])
    for _ in range(n):
        a = f(y); b = f(y + h / 2 * a); d = f(y + h / 2 * b); e = f(y + h * d)
        y = y + h / 6 * (a + 2 * b + 2 * d + e)
    q, v = y[:2], y[2:]; kin = v @ v / 2
    E0 = (newton(q0, s1), newton(q0, s2)); E = (kin + newton(q, s1), kin + newton(q, s2))
    return q, E0, E

def k07(bad=False):
    "against the box: a plain weight on the middle plane falls on the mean pull, and both sums stay what they were"
    q, E0, E = fall((1.2, 0.3 if bad else 0.0))
    moved = 1.2 - q[0]
    miss = max(abs(E[0] - E0[0]), abs(E[1] - E0[1]))
    q2, F0, F = fall((1.2, 0.3)); off = abs((F[0] - F[1]) - (F0[0] - F0[1]))
    OUT.update(moved=moved, miss=miss, off=off)
    return moved > 0.2 and miss < 1e-9 and off > 1e-2, \
        f"moved {moved:.2f} of 1.2, both energies right to {miss:.1e}; off that plane the difference shifts by {off:.3f}"

def k08(bad=False):
    "what may never change is the difference; any plain purse drops out (exact, 40,000 cases)"
    rng = np.random.default_rng(5); n = 0; hit = 0
    for _ in range(40000):
        E1, E2, Kin, V1, V2, P = (Fr(int(a), 2) for a in rng.integers(-3, 4, 6))
        P2 = P + 1 if bad else P                     # broken copy: the purse hangs on the place
        n += 1
        if Kin + V1 + P in (E1, E2) and Kin + V2 + P2 in (E1, E2):
            hit += 1
            if abs(V1 - V2) not in (abs(E1 - E2), 0): return False, "a plain purse changed the difference"
    return hit > 500, f"{hit} of {n} cases keep both sums; "\
        f"in each the difference is the old one, turned round, or nought"

def k09(bad=False):
    "a quantum purse with open energy: the weight moves, the place stays open, the whole's chances don't change at all"
    N = 400; n = np.arange(N); e = 1.0
    amp = np.exp(-(n - 200.0)**2 / (4 * 20**2)); amp /= np.linalg.norm(amp)
    a = np.array([0.6, 0.8]); V0 = np.array([-3.0, -9.0])
    def spread(shift, V, kin):
        d = {}
        for i in (0, 1):
            pc = np.roll(amp, shift[i])**2
            for k in np.nonzero(pc > 1e-25)[0]:
                E = round(kin + V[i] + e * k, 6); d[E] = d.get(E, 0) + a[i]**2 * pc[k]
        return d
    V1, kin = np.array([-5.0, -14.0]), 2.0           # weight moved: the difference went from 6 to 9
    pay = [int(V0[i] - V1[i] - kin) for i in (0, 1)]
    if bad: pay = [0, 0]
    A, B = spread([0, 0], V0, 0.0), spread(pay, V1, kin)
    diff = sum(abs(A.get(k, 0) - B.get(k, 0)) for k in set(A) | set(B))
    fringe = float(np.dot(np.roll(amp, pay[0]), np.roll(amp, pay[1])))
    OUT.update(purse=diff, fringe=fringe)
    return diff < 1e-12 and fringe > .99, f"chances off by {diff:.1e}; the thing "\
        f"keeps {fringe:.4f} of its fringes; purse paid {pay}"

def k10(bad=False):
    "the same door in 910's proof (T4): with such a purse a plain record can show where a moving thing is"
    def show(width):
        N = 200; n = np.arange(N)
        amp = np.exp(-(n - 100.0)**2 / (4 * width**2)) if width else (n == 100).astype(float)
        amp = amp / np.linalg.norm(amp)
        # A = (|0>+|1>)/sqrt2 with energy step 1; purse steps of 1; turn inside each shell of one whole energy
        psi = np.outer(np.ones(2) / math.sqrt(2), amp); s = 1 / math.sqrt(2); out = np.zeros_like(psi)
        out[0, 0] += psi[0, 0]; out[1, -1] += psi[1, -1]
        x, y = psi[0, 1:], psi[1, :-1]               # |0,m>, |1,m-1>: one energy
        out[0, 1:] += s * (x + y); out[1, :-1] += s * (x - y)
        def en(p):
            z = np.zeros(N + 1); z[:-1] += p[0]**2; z[1:] += p[1]**2; return z
        return (out[0]**2).sum(), np.abs(en(psi) - en(out)).sum()
    p, d = show(0 if bad else 20); p0, d0 = show(0)
    OUT.update(t4=p, t4bare=p0)
    return p > .999 and d < 1e-12 and near(p0, .5, .02), \
        f"record right {p:.4f} of the time, whole's chances off by {d:.0e}; with a purse of one sure energy {p0:.2f}"

def k11(bad=False):
    "both laws together: the mean pull moves the difference unless both places pull equally hard"
    rng = np.random.default_rng(3); worst = 0
    for _ in range(2000):
        g1, g2 = rng.normal(size=3), rng.normal(size=3)
        F = -(g1 + g2) / (2 if not bad else 3) - (0 if not bad else g1 / 3)
        worst = max(worst, abs(F @ (g1 - g2) + (g1 @ g1 - g2 @ g2) / 2))
    return worst < 1e-12, f"rate of the difference = -(pull1^2 - pull2^2)/2 to {worst:.0e}"

def k12(bad=False):
    ("'no outcome drops out' doesn't shut a tremble: every outcome kept, one law for all, chances whole, and it "
     "can't run back")
    L = 41; z = np.arange(L) - L // 2; w = 3.0
    m = [np.exp(-(z - s)**2 / (4 * w**2)) for s in (+1, -1)]
    m = [k / np.linalg.norm(k) for k in m]
    def step(rho):                                   # rho[z] = 2x2 block for each plain place z
        out = np.zeros_like(rho)
        for j, zz in enumerate(z):
            A = np.diag([m[0][j], m[1][j]])
            for i in range(L):
                k = i + zz
                if 0 <= k < L: out[k] += A @ rho[i] @ A
                else: out[i] += A @ rho[i] @ A
        return out
    psi = np.array([.6, .8]); rho = np.zeros((L, 2, 2)); rho[L // 2] = np.outer(psi, psi)
    r = step(step(rho)); tot = np.trace(r.sum(0))
    mean = sum(z[i] * np.trace(r[i]) for i in range(L)); left = 1.0 if bad else r.sum(0)[0, 1] / .48
    OUT.update(kept=tot, coh=left, drift=mean)
    return near(tot, 1, 1e-12) and left < .95 and abs(mean - 2 * (.36 - .64)) < .1, \
        f"all {L} outcomes there, chances add to {tot:.12f}; "\
        f"the plain place follows ({mean:.3f}); fringes down to {left:.3f} for good"

def follow(real, T=1.5, n=1500, back=True):
    "a plain weight pulled by a wave's mean place (real=False) or by its guided real place (real=True); then run back"
    N = 512; Lx = 40.0; x = (np.arange(N) - N // 2) * Lx / N; k = 2 * np.pi * np.fft.fftfreq(N, Lx / N)
    p = np.exp(-(x - 3)**2 / 2) + .8 * np.exp(-(x + 3)**2 / 2) * np.exp(.5j
        * x); p = p / np.linalg.norm(p); p0 = p.copy()
    X, q, v = 3.3, 0.0, 0.0; h = T / n; g = .6
    def drift(p, X):
        d = np.fft.ifft(1j * k * np.fft.fft(p)); u = np.imag(np.conj(p) * d); r = np.abs(p)**2
        return np.interp(X, x, u) / np.interp(X, x, r)
    def run(p, X, q, v):
        for _ in range(n):
            q += v * h / 2; X = X + drift(p, X) * h / 2
            for _ in (0,):
                p = np.fft.ifft(np.exp(-.25j * h * k**2) * np.fft.fft(p))
                pull = X if real else float((x * np.abs(p)**2).sum())
                p = p * np.exp(1j * h * g * q * x); v += g * pull * h
                p = np.fft.ifft(np.exp(-.25j * h * k**2) * np.fft.fft(p))
            for _ in range(4):                       # same step told from its far end, so that it runs back
                Y = X; X1 = X
                for _ in range(3): X1 = Y + drift(p, X1) * h / 2
            X = X1; q += v * h / 2
        return p, X, q, v
    p1, X1, q1, v1 = run(p, X, q, v)
    p2, X2, q2, v2 = run(np.conj(p1), X1, q1, -v1)
    return q1, max(abs(q2 - q), abs(v2 + v), np.abs(np.conj(p2) - p0).max(), abs(X2 - X) if real else 0)

def k13(bad=False):
    "'runs back' alone doesn't shut averages, nor a gravity that follows the thing's real place"
    a, ea = follow(False); b, eb = follow(True)
    if bad: ea += 1
    OUT.update(meanq=a, meanback=ea, realq=b, realback=eb)
    return ea < 2e-3 and eb < 2e-2 and abs(a) > .1 and abs(b) > .5, \
        f"mean: weight went {a:.3f}, back to {ea:.0e}; real place: went {b:.3f}, back to {eb:.0e}"

def k14(bad=False):
    "a gravity that follows the real place keeps the energy of a held thing right in every run: the box doesn't reach it"
    worst = 0; spread = []
    for wgt in ((1, 0), (0, 1)):
        q, E0, E = fall((1.2, .3), w=(.5, .5) if bad else wgt)
        i = 0 if wgt[0] else 1; worst = max(worst, abs(E[i] - E0[i])); spread.append(tuple(q))
    return worst < 1e-8 and abs(spread[0][1]
        - spread[1][1]) > .05, f"energy off by {worst:.0e} a run; ends {spread[0][1]:.2f} or {spread[1][1]:.2f}"

def k15(bad=False):
    "how narrow a place must be for the box to say anything: 1e-14 kg twice, 0.45 mm, 0.25 mm wide"
    m, r, d = 1e-14, .45e-3, .25e-3
    F = G * m * m / r**2; seen = 2.8e-49 if not bad else 2.8e-30
    w = seen / F
    OUT.update(narrow=w, F=F)
    return near(w, 8.5e-18,
        .03), f"pull {F:.2g} N: the pull's own spread inside one place hides 2.8e-49 J unless it is under {w:.1g} m wide"

# ---------------------------------------------------------------- 4, 5. rows and numbers
def rd(f): return open(os.path.join(D68, f), encoding='utf-8').read()

def k16(bad=False):
    "QB: quantum as worded (H3, row); the watch's law carries a plain spread by the very same rule, without hbar"
    bp, wt = rd('lemmas/BOUNCE-PROOF.md'), rd('WARPTHEOREM.md')
    a = "Quantum mechanics holds for the interior's geometry" in bp
    b = "quantised from general relativity's own Hamiltonian" in wt
    rng = np.random.default_rng(1); worst = 0
    # i dpsi/dt = H psi, H = (i k/3) d_Y - i (6-2LY) d_k ; psi = e^S, S complex
    for _ in range(200):
        k, Y, Lam = rng.normal(size=3); cf = rng.normal(size=5) + 1j * rng.normal(size=5)
        SY = cf[0] + 2 * cf[1] * Y + cf[2] * k; Sk = cf[3] + 2 * cf[4] * k + cf[2] * Y
        lhs = 2 * ((k / 3) * SY - (6 - 2 * Lam * Y) * Sk).real                       # d ln|psi|^2/dt
        rhs = (k / 3) * 2 * SY.real - (6 - 2 * Lam * Y) * 2 * Sk.real                # Liouville for Y'=-k/3, k'=6-2LY
        if bad: rhs += .1 * SY.real**2
        worst = max(worst, abs(lhs - rhs))
    return a and b and worst < 1e-12, f"H3 and the row say it; "\
        f"the spread goes by the plain paths' own law to {worst:.0e}"

def k17(bad=False):
    "who names L002; who names the three quantum laws; what the record means by 'drops out' and by 'quantum'"
    n2, nq = [], []
    for f in 'ACDEF':
        for x in list(csv.reader(open(f'{D68}/ROWS-971-{f}.tsv', encoding='utf-8'), delimiter='\t'))[1:]:
            g = ' '.join(x[2:5])
            if 'L002' in g: n2.append(x[0])
            if re.search('L010|L046|L059', g): nq.append(x[0])
    rows = [r for r in n2 if r != 'Opening 2']
    op = rd('OPEN-971.tsv')
    q = 'one law for all states, energy the same in each run' in op
    w = 'a piece of matter drops into one place by itself' in op
    if bad: rows = n2
    return len(n2) == 31 and len(rows) == 30 and nq == ['(B) sixteen parts'] and q and w, \
        f"L002: {len(rows)} rows and one piece; quantum laws: {nq}"

def k18(bad=False):
    "the two roads' numbers"
    M = 1.928; fl = 2 * math.sqrt(4 * math.pi / 3 * G * hb * (M / .046**3) / M)      # two cubes, one-sided
    a = 1.74e-15 / fl
    r = 7.6e-6 / (2.86e-22 if not bad else 2.86e-21)
    OUT.update(r1=a, r2=r)
    return near(a, 5.0e4, .01) and near(r, 2.66e16, .01), f"{a:.3g}; {r:.3g}"

def k19(bad=False):
    "M on the bulk as a superposition: 820's question has its answer on record"
    m = re.sub(r'\s+', ' ', rd('M-RULINGS-2026-10-03.md'))
    say = ["nothing needs to be because, again, the bulk is everything everywhere all at once",
           "the bulk is never at rest because it is a superposition",
           "where it can only exist as a superposition",
           "the bulk is and always will be a stillness of all motion as a superposition"]
    if bad: say.append("nothing ever drops out of the whole, said M")
    return all(s in m for s in say), f"{sum(s in m for s in say)} of {len(say)} quotes stand in the rulings"

def k20(bad=False):
    "two wide ways: print's 4 um can be a turn-over, a width or a radius (its p. 5); the shut grain for each"
    # turn-over: coef*room/r^2 = 1, skin of a 5-ball 8pi^2/3
    N = 5; L = 4e-6; coef = 8 * math.pi / (4 * 8 * math.pi**2 / 3)
    shake = lambda R, room: 4 * math.pi * 1.5 * room * 3 / N * (4 * math.pi * R * R)**(-N / 2)
    line = 1 / (2 * math.sqrt(math.pi) * 4.5e-10**3); out = []
    for room in (L**2, L**2 / coef, (2 * math.pi * L)**2):
        out.append((shake(1.0, room) / line)**(1 / N))
    if bad: out = out[::-1]
    OUT['two'] = out
    return near(out[0], 1.01e-8, .02) and near(out[1], 1.34e-8, .02) and near(out[2], 2.1e-8, .02), \
        "width, turn-over, radius: " + ", ".join(f"{a:.3g} m ({math.log10(4e-5/a):.1f} left)" for a in out)

CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14, k15, k16, k17, k18, k19, k20]

def words():
    ok = True
    p = os.path.join(D68, 'CHECK-QUANTUM-976.md'); t = open(p, encoding='utf-8').read(); L = t.rstrip('\n').split('\n')
    prose = [l for l in L if not l.startswith('|')]                # tables excepted
    longest = max(len(l) for l in prose)
    print('lines beside tables', len(prose), 'all', len(L), 'longest',
        longest); ok &= len(prose) <= 80 and longest <= 121
    m = t.split('**For M, in plain words.**')[1]; n = len(m.split()); print('for M:', n, 'words'); ok &= n <= 120
    src = {}
    for row in re.findall(r'^\| \*\*In `([^`]+)`:\*\* \| (.*) \|$', t, re.M):
        f = os.path.join(Q, row[0]) if os.path.exists(os.path.join(Q, row[0])) else os.path.join(D68, row[0])
        s = open(f, encoding='utf-8').read()
        for old, new in re.findall(r'«(.*?)» → «(.*?)»', row[1]):
            o = old.replace(' ⏎ ', '\n').replace('¦', '|'); k = s.count(o.replace(' ⇥ ', '\t'))
            if k != 1: print('NOT ONCE', k, row[0], old[:70]); ok = False
            else: src[row[0]] = src.get(row[0], 0) + 1
    print('old texts that stand once:', src)
    print('WORDS', 'pass' if ok else 'FAIL'); return ok

def main():
    a = sys.argv[1:] or ['--selftest']; good = True
    if '--selftest' in a:
        for k in CHECKS:
            ok, s = k(); good &= ok; print(('ok  ' if ok else 'FAIL'), k.__name__, '-', k.__doc__, '|', s)
        print('SELFTEST', 'pass' if good else 'FAIL', len(CHECKS))
    if '--mutants' in a:
        n = 0
        for k in CHECKS: k()
        for k in CHECKS:
            try: ok = k(bad=True)[0]
            except Exception: ok = False
            n += (not ok)
            if ok: print('NOT CAUGHT', k.__name__); good = False
        print('MUTANTS caught', n, 'of', len(CHECKS))
    if '--words' in a: print('switched off: the words are carried (WORDS-976.tsv)')
    sys.exit(0 if good else 1)
if __name__ == '__main__': main()
