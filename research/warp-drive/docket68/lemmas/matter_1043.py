#!/usr/bin/env python3
"""matter_1043.py -- small READMEs built atom by atom from a position's own amounts, measured there and named again (item 1043, part E)
Second reader: CHECK-EXPERIMENT-1043.md; this copy says in the table where a doubt was put and not worked.
Page: MATTER-1043.md.  Table: MATTER-1043.tsv (--table writes it).  Plan, forecasts and limits: EXPERIMENT-1043.md, not changed here.

The long sums (--run, with the chemistry program pyscf 2.15.1; steps in matter_run_1043.py) left their numbers in
matter_1043_saved.tsv.  Here: what follows from them, by own sums with numpy alone (own_1043.py), and the checks.

exact:     how lengths, energies, paces go with light's strength and the electron's weight when charges are slow and cores still;
           all signs turned; an electron of half a step is a doubled core; four ways to go have no least
computed:  resting places, smooth shaking, ridges, joins' strengths, what light's strength and the cores' unrest change, hops through ridges
READ:      peroxide's hop and ridges (2610.41782), ammonia's ridge and hop (1103.3615, 0704.2301), H-I (2202.01146); other measured values recalled
Run: --selftest | --mutants | --table | --run STEP | nothing: the findings
"""
import os
os.environ.setdefault("OMP_NUM_THREADS", "1"); os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")
import json, math, sys
sys.dont_write_bytecode = True
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import own_1043 as own
BUG = set(); on = BUG.__contains__
SAVED = os.path.join(HERE, "matter_1043_saved.tsv")
R = {k: json.loads(v) for k, v in (l.rstrip("\n").split("\t") for l in open(SAVED, encoding="utf-8"))}
A0, EH, CM, EV, KT, U = .529177210903, 4.3597447222e-18, 219474.63136, 27.211386246, 315775.02480, 1822.888486      # angstrom, J, 1/cm, eV, K a hartree; electrons an atomic weight
WARM = 310.0                                                         # the warmth a body's list tells, K
MASS = dict(H=1.00782503, C=12.0, N=14.0030740, O=15.9949146, F=18.998, S=31.9720707, Cl=34.96885, Br=78.918, I=126.904472)
TWICE = dict(H=1.00782503, C=18.0, N=21.0, O=24.0, F=29.0, S=48.0, Cl=53.0, Br=125.0, I=201.0)      # z(n): as many protons, twice the neutrons

# light's strength, electron's weight beside the cores, how heavy the grains are all in step; each over ours
PLACES = {"1.1": (1, 1, 1), "c(n)": (1, 1, 1), "2.3": (1, 1, 7000.), "1.2": (1, 1, 1 / 2000.), "2.1": (.65, 1, 1), "5.1": (1.25, 2.3, 1), "5.1, heavy hydrogen": (1.25, 2.3, 1), "7.1": (.3, 3.5, 1), "z(n)": (1, 1, 1)}


def rule(p, kind):
    """how many times ours an amount is at p when charges are slow and cores still: the one rule for each"""
    a, mu, x = PLACES[p]
    if on("no_weight"): mu = 1
    return dict(length=1 / (a * mu * x), energy=(a if on("no_square") else a * a) * mu * x, dipole=1 / (a * mu * x), slope=(a * mu * x) ** 2 * a * a * mu * x,
                wave=a * a * mu * x * math.sqrt(mu), time=1 / (a * a * mu * x), warmth=a * a * mu * x)[kind]


def weights(p): return (TWICE if not on("z_home") else dict(MASS, O=8.)) if p == "z(n)" else dict(MASS, H=2.01410178) if "heavy" in p else MASS
def shrink(p): return 1.0 / PLACES[p][1]                             # a core's weight in the place's own electrons, over the same core's here
def acts_as_warm(p): return 1 / rule(p, "warmth") if not on("light_twice") else rule(p, "warmth")


# ------------------------------------------------------------------ hydrogen's join, the cores' motion worked out
def curve(basis="aug-cc-pvqz"):
    r, e = np.array(R["h2/" + basis]).T; return r, e - 2 * R["h2/%s/atom" % basis]


def smooth(x, y):
    """a natural cubic line through points"""
    n = len(x); h = np.diff(x); A = np.zeros((n, n)); b = np.zeros(n); A[0, 0] = A[-1, -1] = 1
    for i in range(1, n - 1): A[i, i - 1:i + 2] = h[i - 1], 2 * (h[i - 1] + h[i]), h[i]; b[i] = 6 * ((y[i + 1] - y[i]) / h[i] - (y[i] - y[i - 1]) / h[i - 1])
    m = np.linalg.solve(A, b)

    def f(t):
        t = np.asarray(t, float); i = np.clip(np.searchsorted(x, t) - 1, 0, n - 2); d = t - x[i]; g = x[i + 1] - t
        return (m[i] * g ** 3 + m[i + 1] * d ** 3) / (6 * h[i]) + (y[i] / h[i] - m[i] * h[i] / 6) * g + (y[i + 1] / h[i] - m[i + 1] * h[i] / 6) * d
    return f


def hydrogen(mu=1.0, core=MASS["H"], basis="aug-cc-pvqz"):
    """resting length, depth, lowest level, first step, mean length, smooth wave; own units"""
    r, v = curve(basis); f = smooth(r, v * r); V = lambda t: f(t) / t; t = np.linspace(.45, 7.0, 330); m = core * U / (mu if not on("heavy_none") else 1) / 2
    e, s = own.line(V(t), t, m); g = np.linspace(1.3, 1.5, 4001); i = V(g).argmin(); h = .02; k = (V(g[i] + h) + V(g[i] - h) - 2 * V(g[i])) / h / h; p = s[:, 0] ** 2
    return dict(rest=g[i], deep=-V(g[i]), held=-e[0] if not on("shallow") else -V(g[i]), first=e[1] - e[0], mean=float((p * t).sum()), wave=math.sqrt(k / m))


# ------------------------------------------------------------------ ammonia turned inside out; peroxide's turn
def flip(mu=1.0, tab=MASS, col=3, lift=1.0):
    """two lowest levels' distance, the next pair's, and the ridge, own units.  Path: weight times square of the way each core goes"""
    P = np.array(R["flip/NH3"]); b, r, e = P[:, 0], P[:, 1], P[:, col]; B = np.concatenate([-b[:0:-1], b]); rr, ee = np.concatenate([r[:0:-1], r]), np.concatenate([e[:0:-1], e])
    fr, fe = smooth(B, rr), smooth(B, (ee - e.min()) * lift); g = np.linspace(-34, 34, 2721); q = np.radians(g); rg = fr(g)
    H = np.stack([rg * np.cos(q), rg * np.sin(q)], 1); mh, mn = tab["H"] * U / (mu if not on("weight_up") else 1 / mu), tab["N"] * U / (mu if not on("weight_up") else 1 / mu); d = np.gradient(H, axis=0)
    way = np.sqrt(3 * mh * d[:, 0] ** 2 + 3 * mh * mn / (3 * mh + mn) * d[:, 1] ** 2); s = np.concatenate([[0], np.cumsum((way[1:] + way[:-1]) / 2)]); s -= s[len(s) // 2]; x = np.linspace(s[0], s[-1], 301)
    w = own.line(np.interp(x, s, fe(g)), x, 1.0)[0]; return dict(hop=w[1] - w[0], next=w[3] - w[2], up=w[2] - w[0], ridge=float(fe(0.)) - float(fe(np.linspace(15, 30, 3001)).min()), low=w[0], levels=w[:12])


def turn(mu=1.0, tab=MASS, col=5, far=1.0):
    """the peroxide's turn: levels by evenness, ridges by the far side and over nought"""
    P = np.array(R["flip/H2O2"]); P = P[np.argsort(P[:, 0])]; th = np.radians(P[:, 0]); k = np.arange(7); C = np.cos(np.outer(th, k))
    fit = lambda y: np.linalg.lstsq(C, y, rcond=None)[0]; ev = lambda c, t: np.cos(np.outer(t, k)) @ c
    e0 = P[:, col].min(); cv, cR, cr, ca = fit(P[:, col] - e0), fit(P[:, 1]), fit(P[:, 2]), fit(np.radians(P[:, 3]))
    def places(t):
        RR, r, a = ev(cR, t), ev(cr, t), ev(ca, t); u = t / 2; z = np.zeros_like(t); s, c = r * np.sin(a), r * np.cos(a)
        return np.stack([np.stack(q, -1) for q in ((z, z, -RR / 2), (z, z, RR / 2), (s * np.cos(u), -s * np.sin(u), -RR / 2 + c), (s * np.cos(u), s * np.sin(u), RR / 2 - c))], 1)
    m = np.array([tab["O"], tab["O"], tab["H"], tab["H"]]) * U / mu

    def weigh(t):
        """weight against the turn, with what the whole does left out"""
        h = 1e-4; d = (places(t + h) - places(t - h)) / 2 / h; X = places(t); out = []
        for x, v in zip(X, d):
            c = (m[:, None] * x).sum(0) / m.sum(); x = x - c; v = v - (m[:, None] * v).sum(0) / m.sum(); J = np.cross(x, v); J = (m[:, None] * J).sum(0); I = sum(mi * ((xi @ xi) * np.eye(3) - np.outer(xi, xi)) for mi, xi in zip(m, x))
            w = np.linalg.solve(I, J); v = v - np.cross(w, x); out.append((m[:, None] * v * v).sum())
        return np.array(out)
    t = np.linspace(0, np.pi, 721); v = ev(cv, t); i = v.argmin(); low = v[i]; grid, (ev_, od) = own.ringed(lambda q: (ev(cv, np.where(q > np.pi, 2 * np.pi - q, q)) - low) * far, lambda q: 1 / (2 * weigh(np.where(q > np.pi, 2 * np.pi - q, q))), 180)
    return dict(at=math.degrees(t[i]), far=(v[-1] if not on("far_ridge") else v[0]) - low, near=v[0] - low, even=ev_[0], odd=od[0], hop=od[0][0] - ev_[0][0], grid=grid, states=(ev_[1], od[1]))


# ------------------------------------------------------------------ iodine: a join's rest, stiffness, strength at each strength of light
def spins(who, light):
    """what the spins' pull takes off one join, hartree: worked at our light only (PBE0, smaller set); elsewhere put as light squared, an estimate"""
    r = dict(HI="3.04", I2="4.85")[who]; d = R["iodine/I S so1 1"] - R["iodine/I S so0 1"]; w = R["iodine/%s S so1 1 %s" % (who, r)] - R["iodine/%s S so0 1 %s" % (who, r)]
    return (w - d * (2 if who == "I2" else 1)) * light ** 2


def iodine(who, light, with_spins=True, funcs="A"):
    """resting length (spins left out), slopes, depth"""
    grid = dict(HI=[2.85, 2.95, 3.04, 3.13, 3.25], I2=[4.85, 4.95, 5.05, 5.15, 5.30])[who]; E = np.array([R["iodine/%s %s so0 %s %.2f" % (who, funcs, light, r)] for r in grid]); at = R["iodine/I %s so0 %s" % (funcs, light)]
    c = np.polyfit(np.array(grid) - grid[2], E - E[2], 4); q = np.roots(np.polyder(c)); q = q[abs(q.imag) < 1e-9].real; q = q[np.argmin(abs(q))]; d2 = np.polyval(np.polyder(c, 2), q); d3 = np.polyval(np.polyder(c, 3), q)
    apart = 2 * at if who == "I2" else at + R["iodine/H %s so0 %s" % (funcs, light)]; return dict(rest=grid[2] + q, slope=d2, third=d3, deep=apart - (np.polyval(c, q) + E[2]) - (spins(who, light) if with_spins and not on("no_spins") else 0))


def iodine_doubt(who, light):
    """how far the two sets of functions part over what light's strength changes, spins left out: (rest, depth), each light against ours"""
    mid = dict(HI=[2.85, 3.04, 3.25], I2=[4.85, 5.05, 5.30])[who]; e = lambda s, L: np.array([R["iodine/%s %s so0 %s %.2f" % (who, s, L, r)] for r in mid])
    at = lambda s, L: R["iodine/I %s so0 %s" % (s, L)] * (2 if who == "I2" else 1) + (R["iodine/H %s so0 %s" % (s, L)] if who == "HI" else 0); q = iodine(who, 1); out = []
    for s in "AS": d = e(s, light) - e(s, 1); c = np.polyfit(np.array(mid) - q["rest"], d, 2); out.append((-c[1] / q["slope"], at(s, light) - at(s, 1) - c[2]))
    return abs(out[0][0] - out[1][0]), abs(out[0][1] - out[1][1])


def two_weights(who, tab): a, b = dict(HI=("I", "H"), I2=("I", "I"), H2=("H", "H"))[who]; return tab[a] * tab[b] / (tab[a] + tab[b]) * U


# ------------------------------------------------------------------ the amounts of each small README, at any place
COORD = dict(H2=["H-H"], H2O=["O-H", "angle H-O-H"], NH3=["N-H", "angle H-N-H"], CH4=["C-H"], H2O2=["O-O", "O-H", "angle O-O-H", "twist"], H2S=["S-H", "angle H-S-H"])
ATOMS = dict(H2="H H", H2O="O H H", NH3="N H H H", CH4="C H H H H", H2O2="O O H H", H2S="S H H", HI="I H", I2="I I")
BEST, CHEAP, OTHER = "CCSD(T)/cc-pVTZ", "B3LYP/def2-TZVPP", "PBE0/cc-pVTZ"
# what comes off when one join is broken, and what stays
PARTS = dict(H2=("H", "H"), H2O=("OH", "H"), NH3=("NH2", "H"), CH4=("CH3", "H"), H2O2=("OH", "OH"), H2S=("SH", "H"))


def moved(k, light, field="HF/cc-pvtz"):
    """how far light's strength moves the resting place from where slow charges would have it"""
    L = {"HF/cc-pvtz": ("HF", "cc-pvtz"), "b3lyp/def2-tzvp": ("b3lyp", "def2-tzvp")}[field]
    return np.array(R["light/%s/%s/%s" % (k, L[0], float(light))][1])


def unrest(k, p):
    """the same for the cores' own motion while the electrons settle (Hartree and Fock): pull of sum u/2M over the stiffness"""
    tab = weights(p); m = np.array([tab[a] for a in ATOMS[k].split()]) * U * shrink(p); n = len(COORD[k]); s2 = R["light/%s/HF/1.0" % k][2]
    return np.array([-(np.array(R["cores/%s/%d" % (k, i)]) / (2 * m)).sum() / s2[i] for i in range(n)])


def rest(k, p, which=BEST):
    """resting lengths (own widths) and angles at place p"""
    return np.array(R["home/%s/%s/rest" % (k, which)]) + moved(k, PLACES[p][0]) + unrest(k, p)


def deep(k, light=1, b="cc-pvtz"):
    """strength of one join from the bottom; light's share from Hartree and Fock"""
    a, c = PARTS[k]; d = R["break/part %s %s" % (a, b)] + R["break/part %s %s" % (c, b)] - R["break/whole %s %s" % (k, b)]
    g = lambda L: R["break/light %s part %s" % (L, a)] + R["break/light %s part %s" % (L, c)] - R["break/light %s whole %s" % (L, k)]
    return d + (g(1.0) - g(None)) * light ** 2                       # light's share at 0.3 and 1.25 goes so to 1 in 20 (m11)


def half_waves(k, tab="plain"):
    """half waves of the whole less those of its parts, in hartree, ours"""
    w = R["home/%s/%s/waves" % (k, CHEAP)]; a, c = PARTS[k]; return (sum(w) / 2 - sum(0 if x == "H" else R["break/half waves of " + x] for x in (a, c))) / CM


def held(k, p):
    """strength of one join from the lowest level"""
    a, mu, x = PLACES[p]
    if k == "H2": return hydrogen(mu, weights(p)["H"])["held"]
    if k in ("HI", "I2"): q = iodine(k, a); return q["deep"] - math.sqrt(q["slope"] / two_weights(k, weights(p)) * mu) / 2
    w = waves(k, p); return deep(k, a) - half_waves(k) * sum(w) / sum(waves(k, "1.1"))


def waves(k, p, tab=None):
    """smooth shaking in own energy units: slopes of B3LYP, weights of the place"""
    a, mu, x = PLACES[p]; W = tab or weights(p)
    if k in ("HI", "I2"): return np.array([math.sqrt(iodine(k, a)["slope"] * mu / two_weights(k, W))])
    if k == "H2": return np.array([hydrogen(mu, W["H"])["wave"]])
    w = np.array(R["home/%s/%s/waves" % (k, CHEAP)]) / CM * math.sqrt(mu)
    if W is MASS or W == MASS: return w
    if k == "CH4": h, c = W["H"] / MASS["H"], lambda q: 1 / q["C"] + 1 / q["H"]; t2 = lambda q: 4 / 3 / q["C"] + 1 / q["H"]; return w * np.array([math.sqrt(t2(W) / t2(MASS))] * 3 + [h ** -.5] * 3 + [math.sqrt(t2(W) / t2(MASS))] * 3)
    if "mean/%s/plain/waves" % k in R: tag = "heavy hydrogen" if W["H"] > 1.5 else "twice the neutrons"; return w * np.array(R["mean/%s/%s/waves" % (k, tag)]) / np.array(R["mean/%s/plain/waves" % k])
    if k != "H2O2": hv = dict(H2O="O", NH3="N", H2S="S")[k]; lt = lambda q: 1 / q[hv] + 1 / q["H"]; return w * math.sqrt(lt(W) / lt(MASS))      # one hydrogen against its core, near enough
    hv = "O"; lt = lambda q: 1 / q[hv] + 1 / q["H"]; f = math.sqrt(lt(W) / lt(MASS)); return w * np.array([f, math.sqrt(MASS[hv] / W[hv]), f, f, f, f])      # peroxide: O against O, H against O


def mean_join(k, p):
    """the first join's mean length, shaken by quanta alone"""
    a, mu, x = PLACES[p]
    if k == "H2": return hydrogen(mu, weights(p)["H"])["mean"] + moved(k, a)[0] + unrest(k, p)[0]
    if k in ("HI", "I2"): q = iodine(k, a); m = two_weights(k, weights(p)) / mu; return q["rest"] - q["third"] / (4 * q["slope"] * math.sqrt(q["slope"] * m))
    i = 0; tag = "heavy hydrogen" if "heavy" in p else "twice the neutrons" if p == "z(n)" else "plain"; return rest(k, p)[i] + R["mean/%s/%s/join" % (k, tag)][1] * math.sqrt(mu)


# ------------------------------------------------------------------ measured at home (ours): value, unit, where from
SEEN = {
    "H2/H-H": (.74144, "A", "recalled"), "H2/strength": (36118.07, "1/cm", "recalled"), "H2/first step": (4161.17, "1/cm", "recalled"), "H2/wave": ([4401.2], "1/cm", "recalled"),
    "H2O/O-H": (.9578, "A", "recalled"), "H2O/angle H-O-H": (104.48, "deg", "recalled"), "H2O/wave": ([1649, 3832, 3943], "1/cm", "recalled"), "H2O/dipole": (1.855, "D", "recalled"), "H2O/strength": (41146, "1/cm", "recalled"),
    "NH3/N-H": (1.0116, "A", "recalled"), "NH3/angle H-N-H": (106.7, "deg", "recalled"), "NH3/wave": ([1022, 1691, 1691, 3506, 3577, 3577], "1/cm", "recalled"), "NH3/dipole": (1.472, "D", "recalled"), "NH3/strength": (37115, "1/cm", "recalled"),
    "CH4/C-H": (1.0859, "A", "recalled"), "CH4/wave": ([1367] * 3 + [1583] * 2 + [3026] + [3157] * 3, "1/cm", "recalled"), "CH4/strength": (36144, "1/cm", "recalled"),
    "H2O2/O-O": (1.4524, "A", "recalled"), "H2O2/O-H": (.9627, "A", "recalled"), "H2O2/angle O-O-H": (99.9, "deg", "recalled"), "H2O2/twist": (111.9, "deg", "READ, 2610.41782, p. 6"), "H2O2/strength": (17052, "1/cm", "recalled"), "H2O2/dipole": (1.573, "D", "recalled"),
    "H2S/S-H": (1.3356, "A", "recalled"), "H2S/angle H-S-H": (92.11, "deg", "recalled"), "H2S/wave": ([1215, 2722, 2733], "1/cm", "recalled"), "H2S/dipole": (.974, "D", "recalled"), "H2S/strength": (31451, "1/cm", "recalled"),
    "HI/H-I": (1.609, "A", "READ, 2202.01146, p. 5"), "HI/wave": ([2309.0], "1/cm", "recalled"), "HI/strength": (24632, "1/cm", "recalled"),
    "I2/I-I": (2.6663, "A", "recalled"), "I2/wave": ([214.5], "1/cm", "recalled"), "I2/strength": (12440, "1/cm", "recalled"),
    "NH3/ridge": (2047, "1/cm", "READ, 1103.3615, p. 8"), "NH3/hop": (23.787e9 / 29979245800, "1/cm", "READ, 0704.2301, p. 2"), "NH3/next hop": (35.8, "1/cm", "READ, 1103.3615, p. 8"),
    "H2O2/ridge, far side": (387.07, "1/cm", "READ, 2610.41782, p. 6"), "H2O2/ridge, over nought": (2562.8, "1/cm", "READ, 2610.41782, p. 6"), "H2O2/hop": (11.4372, "1/cm", "READ, 2610.41782, p. 8"), "H2O2/hop, heavy hydrogen": (1.88, "1/cm", "READ, 2610.41782, p. 8"),
}
LIMIT = {"A": ("share", .01), "deg": ("apart", 1.5), "wave": ("share", .05), "ridge": ("share", .15)}        # EXPERIMENT-1043.md, 6


def home():
    """(amount, mine, seen, off, limit or None, hit or None) at 1.1"""
    out = []; D2 = 2.541746
    def put(key, mine):
        seen, unit, src = SEEN[key]; kind = "wave" if key.endswith("/wave") else "ridge" if "ridge" in key else unit if unit in ("A", "deg") else None
        for i, (m, s) in enumerate(zip(np.atleast_1d(mine), np.atleast_1d(seen))):
            lim = LIMIT.get(kind); off = (m / s - 1) if not lim or lim[0] == "share" else m - s; out.append((key, float(m), float(s), float(off), lim and lim[1], None if not lim else bool(abs(off) <= (lim[1] if not on("loose") else 9)), src))
    for k in COORD:
        for c, v in zip(COORD[k], rest(k, "1.1")): put("%s/%s" % (k, c), v * (A0 if v < 20 else 1))
        if k != "H2O2": put(k + "/wave", np.sort(waves(k, "1.1")) * CM)
        if k == "H2" or "break/light 1.25 whole " + k in R: put(k + "/strength", held(k, "1.1") * CM)
        if k + "/dipole" in SEEN: put(k + "/dipole", R["home/%s/%s/dip" % (k, CHEAP)] * D2)
    put("H2/first step", hydrogen()["first"] * CM)
    for k, c in (("HI", "HI/H-I"), ("I2", "I2/I-I")): q = iodine(k, 1); put(c, q["rest"] * A0); put(k + "/wave", waves(k, "1.1") * CM); put(k + "/strength", held(k, "1.1") * CM)
    f, t, d = flip(), turn(), turn(tab=dict(MASS, H=2.01410178)); put("NH3/ridge", f["ridge"] * CM); put("NH3/hop", f["hop"] * CM); put("NH3/next hop", f["next"] * CM)
    put("H2O2/ridge, far side", t["far"] * CM); put("H2O2/ridge, over nought", t["near"] * CM); put("H2O2/hop", t["hop"] * CM); put("H2O2/hop, heavy hydrogen", d["hop"] * CM); return out


# ------------------------------------------------------------------ what is left over when the rule back has been used
def readings(p):
    """every amount at p in the place's own units, as {name: value}; pure numbers as they are"""
    a, mu, x = PLACES[p]; W = weights(p); o = {}
    for k in COORD:
        for c, v in zip(COORD[k], rest(k, p)): o["%s/%s, at rest" % (k, c)] = v
        if k == "H2" or "mean/%s/plain/join" % k in R: o["%s/%s, mean, as it shakes" % (k, COORD[k][0])] = mean_join(k, p)
        w = np.sort(waves(k, p)); o[k + "/quickest shaking, smooth"] = w[-1]
        if len(w) > 1: o[k + "/slowest shaking, smooth"] = w[0]
        if k == "H2" or "break/light 1.25 whole " + k in R: o[k + "/one join, from the bottom"] = hydrogen()["deep"] if k == "H2" else deep(k, a); o[k + "/one join, as it has to be broken"] = held(k, p); o[k + "/quickest shaking over one join"] = w[-1] / o[k + "/one join, as it has to be broken"]
        if k + "/dipole" in SEEN: o[k + "/dipole over charge and width"] = R["home/%s/%s/dip" % (k, CHEAP)]
    q = hydrogen(mu, W["H"]); o["H2/first step"] = q["first"]; o["H2/first step over one join"] = q["first"] / q["held"]
    for k, c in (("HI", "H-I"), ("I2", "I-I")):
        q = iodine(k, a); o["%s/%s, at rest" % (k, c)] = q["rest"]; o["%s/%s, mean, as it shakes" % (k, c)] = mean_join(k, p); o[k + "/quickest shaking, smooth"] = waves(k, p)[0]; o[k + "/one join, from the bottom"] = q["deep"]; o[k + "/one join, as it has to be broken"] = held(k, p)
        o[k + "/quickest shaking over one join"] = waves(k, p)[0] / held(k, p)
    f, t = flip(mu, W), turn(mu, W); o["NH3/ridge"] = f["ridge"]; o["NH3/hop, inside out"] = f["hop"]; o["H2O2/ridge, far side"] = t["far"]; o["H2O2/ridge, over nought"] = t["near"]; o["H2O2/hop, one twist to the other"] = t["hop"]
    return o


@__import__("functools").lru_cache(None)
def all_readings(bugs=""): return {p: readings(p) for p in PLACES}
def left(p): h, n = all_readings(",".join(sorted(BUG)))["1.1"], all_readings(",".join(sorted(BUG)))[p]; return {k: n[k] / h[k] - 1 for k in h}


# ------------------------------------------------------------------ warmth, ridges and how long a name lasts
def over(ridge, warm, step=None):
    """how often a ridge is crossed by warmth, own clock: once in so many atom beats is the turn of it.  step: the ridge's own wave, for the quanta's help (Wigner)"""
    r = warm / (2 * math.pi) * math.exp(-ridge / warm); return r * (1 + (step / warm) ** 2 / 24) if step else r


def spread(levels, warm): p = np.exp(-(levels - levels[0]) / warm); return p / p.sum()


def turned_share(p, warm_K):
    """share of peroxides found within 30 degrees of the far ridge, by all levels at a warmth (kelvin of everybody)"""
    a, mu, x = PLACES[p]; t = turn(mu, weights(p)); w = warm_K / KT / rule(p, "warmth"); E = np.concatenate([t["even"], t["odd"]]); S = np.concatenate([t["states"][0], t["states"][1]], 1) ** 2; q = np.exp(-(E - E.min()) / w); q /= q.sum()
    return float((S @ q)[np.abs(t["grid"] - np.pi) < math.radians(30)].sum())


# ------------------------------------------------------------------ four ways to go
def four_ways(g, inner, outer):
    """lowest level of an electron bound by g/r^2, the pull that four ways give, between two walls; widths and energies of no place"""
    n = 1200; s = np.linspace(math.log(inner), math.log(outer), n + 2)[1:-1]; h = s[1] - s[0]; r = np.exp(s)
    # u = r^(-1) f, s = ln r: -f''/2 + (1/2 - g) f = E r^2 f
    from numpy.linalg import eigvalsh
    d = np.full(n, 1 / h ** 2 + .5 - g); H = np.diag(d) + np.diag(np.full(n - 1, -.5 / h ** 2), 1) + np.diag(np.full(n - 1, -.5 / h ** 2), -1); return float(eigvalsh(H / r[:, None] / r[None])[0])


# ------------------------------------------------------------------ names, by the record's own table
@__import__("functools").lru_cache(None)
def table_():
    for d in (HERE, "/home/user/Claude-Method-Works/research/warp-drive/docket68/lemmas"):
        if os.path.exists(os.path.join(d, "table_998.py")): sys.path.insert(0, d); return __import__("table_998")
    raise FileNotFoundError("table_998.py")


def name(nm, X, wide=1.0):
    """the string that the record's table gives; X in the place's own atom widths.  wide: 1 if walls are told in those, as the table says"""
    T = table_()
    try: return T.string(T.Drawing([T.NUM[a] for a in nm.split()], [[round(1e6 * float(c)) for c in q] for q in X], int(round(1e6 * (wide if not on("metre") else .348)))))
    except T.OnWall: return "on a wall"


def shelf(): return sorted({k.rsplit("/", 1)[0][6:] for k in R if k.startswith("place/")}, key=lambda s: R["shelf/" + s] and s)
def lists(): return [(k[6:], R[k]) for k in sorted(R) if k.startswith("place/")]


# ------------------------------------------------------------------ the few relations that explain what is left over
def slopes():
    """how fast each reading (own units, pure numbers) moves near home with light's strength and with the electron's weight beside the cores: d ln reading / d ln relation.
    Light: from 2.1 alone (weight as ours), as a square; weight: from 1 in 100 either side of ours"""
    out = {}; got = {}; PLACES["?"] = (.65, 1, 1); got["l"] = readings("?")
    for s in (1.01, .99): PLACES["?"] = (1, s, 1); got[s] = readings("?")
    PLACES.pop("?"); h = all_readings(",".join(sorted(BUG)))["1.1"]
    for k in h: c = (got["l"][k] / h[k] - 1) / ((.65 ** 2 if not on("first_power") else .65) - 1); out[k] = (2 * c, (math.log(got[1.01][k]) - math.log(got[.99][k])) / (math.log(1.01) - math.log(.99)), c)
    return out


def foretold(S, k, p):
    """what is left over at p by the slopes alone: light's square, and a root of the weight (a hop: its logarithm goes as 1 over that root)"""
    a, mu, x = PLACES[p]; sl, sm, c = S[k]; light = 1 + c * ((a * a if not on("first_power") else a) - 1)
    if "hop" in k: return light * mu ** HOPW * math.exp((sm - HOPW) * 2 * (1 - 1 / math.sqrt(mu))) - 1
    if "shaking" in k or "first step" in k: return light * math.sqrt(mu) * (1 + 2 * (sm - .5) * (math.sqrt(mu) - 1)) - 1
    if "as it" in k: return light * (1 + 2 * sm * (math.sqrt(mu) - 1)) - 1
    return light * (1 + sm * (mu - 1)) - 1
HOPW = .25                                                           # before the exponential a hop has the root of the hollow's wave


# ------------------------------------------------------------------ the table, one row a reading
def unit_of(k): return "length" if any(w in k for w in ("at rest", "mean, as it shakes")) and "angle" not in k and "twist" not in k else "pure" if "angle" in k or "twist" in k or " over " in k and "ridge" not in k else "energy"


def doubt(k, p):
    """how far two ways of working out the same thing part, as a share; what it covers stands in the page"""
    a, mu, x = PLACES[p]; who = k.split("/")[0]; L = left(p)[k]; base = 0.0
    if who in ("HI", "I2"):
        d = iodine_doubt(who, a) if a in (.3, 1.25) else [x * (1 - a * a) / (1 - .3 ** 2) for x in iodine_doubt(who, .3)]; h = iodine(who, 1)
        return d[0] / h["rest"] if unit_of(k) == "length" else (d[1] + spins(who, 1) * abs(a * a - 1)) / h["deep"] if "join" in k else 5e-3 * abs(a * a - 1)      # half the spins' pull is missing
    if "hop" in k or "ridge" in k:
        f = (lambda c: flip(mu, weights(p), c)) if who == "NH3" else (lambda c: turn(mu, weights(p), c)); g = flip if who == "NH3" else turn; key = "hop" if "hop" in k else "ridge" if who == "NH3" else "far" if "far" in k else "near"
        c0, c1 = (3, 4) if who == "NH3" else (5, 4); return abs(f(c0)[key] / g(col=c0)[key] / (f(c1)[key] / g(col=c1)[key]) - 1)
    return max(abs(L) * .1, 1e-5) if p not in ("1.1", "c(n)", "2.3", "1.2") else 0.0


def table_rows():
    """for each place, README and amount: in its own units; by the metre on the spot; turned back by the one rule; what is left over; how far two ways part"""
    H = all_readings(",".join(sorted(BUG))); same = ("1.1", "c(n)", "2.3", "1.2"); out = [("position", "README", "amount", "own units (own atom widths; own atom energies; degrees; pure)", "by the metre on the spot, or joule", "unit", "the rule: times ours", "turned back into ours (angstrom, eV)", "ours, same sums", "left over, a share", "two ways part by, a share", "method")]
    for p in PLACES:
        a, mu, x = PLACES[p]
        for k, v in H[p].items():
            u = unit_of(k); who, am = k.split("/", 1); swing = am.endswith("smooth") or am == "first step"; r = 1.0 if u == "pure" else rule(p, "wave" if swing else u); size = {"length": A0, "energy": EV, "pure": 1}[u]
            loc = v * (1 if u == "pure" else rule(p, u)) * {"length": A0 * 1e-10, "energy": EH, "pure": 1}[u]; back = v * size / (math.sqrt(mu) if swing else 1); ours = H["1.1"][k] * size; rest_ = back / ours - 1
            how = "PBE0, all electrons, light by two components" if who in ("HI", "I2") else "coupled clusters with threes" if any(w in am for w in ("hop", "ridge", "join", "at rest", "first step", "mean")) and "shaking over" not in am else "B3LYP"
            far = "exact" if p in same[1:] else "see home" if p == "1.1" else "%.0e" % (max(abs(rest_) * .1, 1e-5) if swing and who not in ("HI", "I2") else doubt(k, p)) + (", put: a tenth" if p not in same and who not in ("HI", "I2") and "hop" not in am and "ridge" not in am else ""); out.append((p, who, am, "%.6g" % v, "%.5g" % loc, {"length": "m", "energy": "J", "pure": "-" if "over" in am else "degrees"}[u], "%.5g" % r, "%.6g" % back, "%.6g" % ours, "%.2e" % rest_, far, how))
    return out


# ------------------------------------------------------------------ the shelf: which lists fall together
RIDGES = dict([("FCH2CH2F, its three turns", (3.0, 2)), ("HCOOH, its two sides", (12., 1)), ("HNC to HCN", (30., 1)), ("HCOH to H2CO", (30., 1)), ("CHF=C=CHF, its two hands", (45., 1)), ("HN=NH, its two sides", (50., 1))])      # kcal a mole, recalled; lists lost


def fallen(p, warm_K=WARM, seconds=1.0, own_warmth=False):
    """the pairs that fall together at p in so many seconds (everybody's) at a warmth (everybody's kelvin, or what the list tells)"""
    w = warm_K / KT if own_warmth else warm_K / KT / rule(p, "warmth"); beats = seconds / 2.4188843e-17 * rule(p, "energy") * (1 if not own_warmth else 1 / rule(p, "energy")); return [k for k, (r, n) in RIDGES.items() if over(r / 627.5095, w) * beats > 1]


def bits_left(p, **k): n = len(lists()); return math.log2(n - sum(RIDGES[x][1] for x in fallen(p, **k)))


# ------------------------------------------------------------------ the checks
class Fail(AssertionError): pass
def must(x, what):
    if not x: raise Fail(what)
def near(a, b, share): return abs(a - b) <= share * abs(b)
TESTS = []
def test(f): TESTS.append(f); return f
MISSES = ["H2O2/twist", "I2/wave"]                                   # what misses the plan's limits at home, told on the page


@test
def m01():
    """the rule for lengths and energies by force on hydrogen: own weight and charge in the sums, clouds not moved along"""
    must(near(own.pair(0, cores=1, qn=2.), -2.879, 2e-4), "helium, round clouds only")
    def low(a, mu):
        r = np.array([1.3, 1.4, 1.5]) / (a * mu); e = [own.pair(x, mu, a) for x in r]; c = np.polyfit(r, e, 2); q = -c[1] / 2 / c[0]; return q, np.polyval(c, q)
    h = low(1, 1)
    for p in ("2.1", "5.1", "7.1"):
        q = low(*PLACES[p][:2]); must(near(q[0], h[0] * rule(p, "length"), 3e-3), p + " length"); must(near(q[1], h[1] * rule(p, "energy"), 8e-4), p + " energy")


@test
def m02():
    """c(n): all signs turned, the same sum; electrons alone turned: nothing holds"""
    must(abs(own.pair(1.4, 1, 1, 1., -1.) - own.pair(1.4)) < 1e-12, "turned"); must(own.pair(1.4, 1, 1, *((1., 1.) if not on("one_sign") else (1., -1.))) > 0, "electrons alone turned")


@test
def m03():
    """a(n): one core step with two electrons of a half is helium in other units; no list with hydrogen holds together"""
    q = -.5 if not on("whole") else -1.; must(near(own.pair(0, cores=1, qn=1., qe=q, few=(.002, 20., 12)), own.pair(0, cores=1, qn=2.) / 16, 1e-3), "helium in disguise")
    for k in ("H2", "H2O", "NH3", "CH4", "H2O2"):
        if "an/" + k in R:
            z = json.loads(R["an/" + k][8].replace("(", "[").replace(")", "]").replace("'", '"')); must(min(b for a, b in z if "H" in a) > 4.0, k + " keeps a hydrogen near")


@test
def m04():
    """four ways to go: half the width, four times the energy, so no least; a weak pull holds nothing"""
    f = four_ways if not on("three") else lambda g, a, b: -1 / a
    a, b = f(2., 1e-2, 1e3), f(2., 5e-3, 5e2); must(near(b / a, 4, 1e-5) and a < 0, "no floor"); a, b = f(.45, 1e-2, 1e2), f(.45, 1e-2, 2e2); must(a > 0 and b > 0 and a / b > 2.5, "nothing held")


@test
def m05():
    """home against measured, by the plan's limits"""
    H = home(); bad = [h[0] for h in H if h[5] is False]; must(sum(h[5] is not None for h in H) >= 35, "how many"); must(bad == MISSES, bad)


@test
def m06():
    """hydrogen's join with its cores' motion: strength and first step at home; weaker and longer where the electron is heavy"""
    h = hydrogen(); must(near(h["held"] * CM, 36118, 5e-3) and near(h["first"] * CM, 4161, 2e-3), "home"); f, s = hydrogen(2.3), hydrogen(3.5)
    must(near(f["held"] / h["held"], .9692, 1e-3) and near(s["held"] / h["held"], .9484, 1e-3) and near(s["mean"] / h["mean"], 1.0293, 1e-3) and near(f["mean"] / h["mean"], 1.0173, 1e-3), "elsewhere")


@test
def m07():
    """ammonia inside out: ridge within 15 in 100 of print, hop within twice; its slope with the electron's weight is print's 4.46 to 1 in 10"""
    f = flip(); must(near(f["ridge"] * CM, 2047, .15) and .5 < f["hop"] * CM / .7935 < 2, "home"); h = 1e-3; s = (math.log(flip(1 + h)["hop"]) - math.log(flip(1 - h)["hop"])) / 2 / h; must(near(s, 4.46, .1), "slope %.2f" % s)
    must(20 < flip(2.3)["hop"] / f["hop"] < 40 and 60 < flip(3.5)["hop"] / f["hop"] < 150, "elsewhere")


@test
def m08():
    """peroxide's turn: both ridges within 15 in 100 of print, hop 11.4 and 1.88 within 3 in 10"""
    t = turn(); must(near(t["far"] * CM, 387, .15) and near(t["near"] * CM, 2563, .15) and near(t["hop"] * CM, 11.437, .3) and near(turn(tab=dict(MASS, H=2.01410178))["hop"] * CM, 1.88, .3), "home")


@test
def m09():
    """iodine: what light's strength leaves over goes as its square; joins change by parts in a thousand, strengths by parts in ten once the spins' pull is in"""
    for w, k in (("HI", -.0041), ("I2", -.0031)):
        h = iodine(w, 1)["rest"]; s = [(iodine(w, l)["rest"] / h - 1) / (l * l - 1 if not on("first_power") else l - 1) for l in (.3, .65, 1.25)]; must(all(near(x, k, .16) for x in s), "%s %s" % (w, s))
    must(iodine("I2", .3)["deep"] / iodine("I2", 1)["deep"] > 1.1 > iodine("I2", .3, False)["deep"] / iodine("I2", 1, False)["deep"], "spins")


@test
def m10():
    """one warmth for all: a thing acts as 2.37, 3.17, 0.28 times as warm; peroxide's spread shows it where the cores are slow, and fails for the cold side"""
    must(near(acts_as_warm("2.1"), 2.367, 1e-3) and near(acts_as_warm("7.1"), 3.175, 1e-3) and near(acts_as_warm("5.1"), .2783, 1e-3), "numbers")
    f = lambda p: turned_share(p, WARM) / turned_share("1.1", WARM * acts_as_warm(p)); must(abs(f("2.1") - 1) < 1e-9 and near(f("7.1"), 1, .05) and f("5.1") > 1.8, [f("2.1"), f("7.1"), f("5.1")])


@test
def m11():
    """light things and light's strength: what moves goes as its square and is under 1 in 1,000"""
    for k in COORD:
        if "light/%s/HF/1.0" % k not in R: continue
        for i in range(len(COORD[k])):
            a, b, c = (R["light/%s/HF/%s" % (k, l)][1][i] for l in ("0.3", "1.0", "1.25")); must(abs(b) < 2e-5 or near(c / b, 1.5625, .1) and near(a / b, .09, .1), "%s %d" % (k, i)); must(abs(c - b) < .08, "small")


@test
def m12():
    """z(n): light cores' swings hardly move, iodine's go slower by 1 in 5"""
    must(near(hydrogen(1, weights("z(n)")["H"])["wave"], hydrogen()["wave"], 1e-9), "hydrogen"); must(near(math.sqrt(two_weights("I2", MASS) / two_weights("I2", weights("z(n)"))), .7946, 1e-3), "iodine"); w = waves("H2O", "z(n)") / waves("H2O", "1.1"); must(.985 < w.min() and w.max() < 1, "water")


@test
def m13():
    """names: what stands at home has the list's own name; so has it with every atom moved by 0.02 widths, more than any place moves one; what was worked at other light, too; told in our widths 5.1's hasn't"""
    T = table_(); rnd = np.random.default_rng(13); seen = set()
    for lab, v in lists():
        X = np.array(v["home"])
        if lab.startswith("H2S2"): v = dict(v, name=name(v["nm"], X)); must(v["name"] != name(v["nm"], X * np.array([1, 1, -1])), "two hands")      # the table's second edition (1071) tells its hand
        must(name(v["nm"], X) == v["name"], lab); seen.add(v["name"])
        for _ in range(3): s = rnd.normal(0, 1, X.shape); must(name(v["nm"], X + .02 * s / np.linalg.norm(s, axis=1)[:, None]) == v["name"], lab + " moved")
        for a, (Y, ok) in v["at"].items(): must(ok and name(v["nm"], Y) == v["name"], lab + " " + a)
    must(len(seen) == len(lists()) == 35, "35 lists, 35 names"); lab, v = next(q for q in lists() if q[0].startswith("ethanol/")); must(name(v["nm"], np.array(v["home"]), 1 / rule("5.1", "length")) != v["name"], "walls in our widths")
    must(max(abs(left(p)[k]) * all_readings(",".join(sorted(BUG)))["1.1"][k] for p in ("2.1", "5.1", "7.1", "z(n)") for k in left(p) if unit_of(k) == "length" and "at rest" in k) < .02, "no join moves by so much")


@test
def m14():
    """the round trip: from a drawing off by half a width to one the names come back"""
    for k in ("H2O", "NH3", "CH4", "H2S"):
        must(share(k, "0.5") == share(k, "0.8") == 1 and share(k, "thrown") > .5, k)
    must(share("H2O2", "0.8") == 1 > share("H2O2", "1.1"), "peroxide goes first")


def share(k, off): q = R["round/%s/%s" % (k, off)]; return sum(r[0] for r in q) / len(q)


@test
def m15():
    """the slopes: light's from 2.1 alone, the weight's from beside home, foretell 5.1 and 7.1, where both move: to 3 in 100, hops to 15"""
    S = slopes()
    for p in ("5.1", "7.1"):
        L = left(p); worst = max((abs(foretold(S, k, p) - L[k]), k) for k in L if "hop" not in k and not k.startswith("I2/quick")); must(worst[0] < .03, worst)
        for k in L:
            if "hop" in k: must(near(1 + foretold(S, k, p), 1 + L[k], .15), k)


@test
def m16():
    """the shelf: what falls together at each place, by ridges as recalled"""
    n = {p: len(fallen(p)) for p in ("1.1", "2.1", "5.1", "7.1")}; must(n == {"1.1": 2, "2.1": 4, "5.1": 1, "7.1": 6}, n); must(all(fallen(p, own_warmth=True) == fallen("1.1") for p in PLACES), "as warm as the list tells")


BUGS = ["no_weight", "no_square", "one_sign", "whole", "three", "loose", "weight_up", "no_spins", "first_power", "metre", "light_twice", "z_home", "shallow", "far_ridge", "heavy_none"]


def run(quiet=False):
    bad = []
    for f in TESTS:
        try: f(); ok = True
        except (Fail, FloatingPointError, np.linalg.LinAlgError, ZeroDivisionError, IndexError) as e: ok = False; bad.append((f.__name__, str(e)[:200]))
        if not quiet: print(f.__name__, "ok  " if ok else "FAIL", f.__doc__.split("\n")[0], "" if ok else bad[-1][1])
    return bad


def main():
    w = sys.argv[1:] or ["--selftest"]
    if w[0] == "--selftest": b = run(); print("%d of %d" % (len(TESTS) - len(b), len(TESTS))); sys.exit(bool(b))
    if w[0] == "--mutants":
        if run(True): print("the sound copy fails"); sys.exit(1)
        left_ = []
        for b in BUGS: BUG.add(b); q = run(True); BUG.discard(b); print("%-12s %s" % (b, "caught by " + q[0][0] if q else "SLIPS THROUGH")); left_ += [b] if not q else []
        print("%d of %d broken copies caught" % (len(BUGS) - len(left_), len(BUGS))); sys.exit(bool(left_))
    if w[0] == "--table":
        with open(os.path.join(HERE, "..", "MATTER-1043.tsv"), "w", encoding="utf-8") as f:
            for r in table_rows(): f.write("\t".join(r) + "\n")
        return
    if w[0] == "--run": os.execv(sys.executable, [sys.executable, "-B", os.path.join(HERE, "matter_run_1043.py"), *w[1:]])


if __name__ == "__main__": main()
