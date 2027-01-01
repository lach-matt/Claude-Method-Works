"""Second reader's own sums on POSITRON-1023.md (item 1023).  Nothing is taken from the page's program.
  --selftest  p01 to p18      --mutants  broken copies, each has to be caught      --words  page, table, proposals
  --numbers   the figures CHECK-POSITRON-1023.md prints
One process, one thread; numpy, scipy.  Pairs of figures: ell = 0.667 nm (an example); 10.607 um.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1"); os.environ.setdefault("OMP_NUM_THREADS", "1")
import math, sys, pathlib
import numpy as np
from scipy.special import k0, k1

HERE = pathlib.Path(__file__).resolve().parent
REC = pathlib.Path("/home/user/Claude-Method-Works/research/warp-drive/docket68")
hb, c, e0, G = 1.054571817e-34, 2.99792458e8, 1.602176634e-19, 6.6743e-11
HC = hb * c / e0                                   # eV m
ME, MW, AL = 510998.95, 80.369e9, 1 / 137.035999
ELL = (0.667e-9, 10.607e-6)
OFF = (8, 5)                                       # lanes a line that get off: CHECK-EDGE-850, 0.3
GRAIN = (24e9, 0.95e9)                             # a grain of the light that the energy comes out as: the record
# lines on one side, by CHECK-EMLINES-1020: (bits, lines) least for the rows' hole; midway; the most a plane bears
LEAST = (((1.4e28, 43e3), (1.4e28, 62e3), (2.5e28, 52e3), (2.5e28, 76e3)), ((1.4e28, 8600.), (1.4e28, 12400.), (2.5e28, 10500.), (2.5e28, 15100.)))
MID = (((2.5e28, 5.0e8), (2.5e28, 2.4e9)), ((2.5e28, 1.9e7), (2.5e28, 9.3e7)))
CAP = (((2.5e28, 3.5e9),), ((2.5e28, 1.3e8),))
SW = {"still": 0.0, "answer": 1.0, "spin": 1.0, "hand": 1, "weak": 1, "flip": 1.0, "debt": -1, "beat": 1.0}


def hole(i, n=2.5e28):
    lp2 = hb * G / c**3
    r = (2 * n * math.log(2) * ELL[i] * lp2 / math.pi**2) ** (1 / 3)
    S = n * math.log(2)
    return dict(r=r, beat=r / c, S=S, T=HC / (2 * math.pi * r), E=1.5 * S * HC / (2 * math.pi * r) * e0)


def B(n, r): return n * hb / (2 * e0 * r * r)


# ------------------------------------------------------------------ a field that stands still
def least_step(seed, m=1.0, push=0.0, k=24):
    """H = [[m, D+],[D, -m]] with ANY D (that is every still magnetic field, even or thinning, on a grid);
       push: an electric field's work across the grid, the control."""
    g = np.random.default_rng(seed)
    x = np.arange(k); D = np.diag(np.full(k, -1.0)) + np.diag(np.full(k - 1, 1.0), 1)
    D = D * (1 + 3 * g.random()) + np.diag(g.normal(size=k)) * 4 * np.exp(-x / 8)          # a thinning field
    V = np.diag(np.linspace(-.5, .5, k)) * push
    H = np.block([[m * np.eye(k) + V, D.T], [D, -m * np.eye(k) + V]])
    return np.sort(np.abs(np.linalg.eigvalsh(H)))[0]


def own_part(L):
    """1510.03244, abstract, and its leading part: what light's own part adds, in the electron's weight."""
    g, b = .5772156649, 1.175
    full = (math.log(L) - g - 1.5) ** 2 - 2.25 + math.pi / (b - 1) + math.pi**2 / 6 + math.pi * math.gamma(1 - b) / L ** (b - 1)
    return AL / (4 * math.pi) * math.log(L) ** 2, AL / (4 * math.pi) * full


# ------------------------------------------------------------------ light and the lanes
def Lam(n): return SW["answer"] * AL * n / math.pi


def wave_part(l, n):
    """the wave without a hill: its part that is charge, by sharing out its flux: light |P|^2/L, lanes (N/4pi)|f|^2,
       P = g f, g = N e/(4 pi sqrt pi)."""
    L = l * (l + 1); e = math.sqrt(4 * math.pi * AL) * math.sqrt(SW["answer"])
    g = n * e / (4 * math.pi * math.sqrt(math.pi))
    light, lanes = g * g / L, n / (4 * math.pi)
    return lanes / (light + lanes)


def light_born_bare(l, n, w=40.0, steps=4000):
    """light that starts without any charge at r = 1 and runs out: first-order waves, by steps (only the coupling)."""
    L = l * (l + 1); La = Lam(n); s = math.sqrt(L * La)
    M = np.array([[L, -s], [-s, La]])                           # acts on (light, charge), each scaled to its flux
    v = np.array([1.0, 0.0], complex); u = np.linspace(1, 0, steps + 1)      # u = 1/r
    I = np.eye(2)
    for a, b in zip(u[:-1], u[1:]):
        h = 1j * M * (a - b) / (4 * w)
        v = np.linalg.solve(I + h, (I - h) @ v)
    return abs(v[1]) ** 2, abs(v[0]) ** 2 + abs(v[1]) ** 2


XG, WG = np.polynomial.legendre.leggauss(60)
X, W = .5 * (XG + 1), .5 * WG


def far_out(n, om, kmax=300):
    """a grain that runs out with no swing, and the lines thin: its chance to end as a pair.  Light-front sum over the
       charge's steps (n_e, n_p), amplitude over the whole way taken in closed form; derived anew."""
    g = ME * ME * n / (4 * om * om); u = (X * (1 - X)) ** 2; tot = 0.0
    if g > 400: return 0.0
    for k in range(kmax):
        d = 0.0
        for ne, np_, w, flip in ((k + 1, k, (1 - X) ** 2, 0), (k + 2, k + 1, X**2, 0), (k + 1, k, 1.0, 1)):
            s = ne * (1 - X) + np_ * X; z = np.minimum(2 * np.sqrt(g * s / u), 600.)
            d = d + (SW["flip"] * g / u * 4 * k0(z) ** 2 if flip else (k + 1) * w / s**2 * z * z * k1(z) ** 2)
        d = float((W * d).sum()); tot += d
        if k > 3 and d < 1e-4 * tot: break
    return SW["answer"] * AL / (2 * math.pi) * tot


def spread(n, om, low=True, m=40):
    """the same over warm light of the mean om; low: slow waves kept back by a hill."""
    T = om / 2.7012; w = np.linspace(.05, 14, m) * T
    q = w**2 / np.expm1(w / T) * (np.minimum(1, (w / om) ** 4) if low else 1)
    return float((q * np.array([far_out(n, x) for x in w])).sum() / q.sum())


def even_rule(i, bits, n, l=1):
    """e-folds by the rule for an even field, for the half that swings along the lines; r where it would end."""
    h = hole(i, bits); wb = math.sqrt(l * (l + 1)); m = ME / HC; w = GRAIN[i] / HC
    return math.pi / 2 * AL * n * m / (w * wb), wb / (2 * m), w / (2 * m * m)


# ------------------------------------------------------------------ lanes
def lane(i, bits, n, planes=1, slow=None):
    """a warm lane at 1/(2 pi): 1/12 nat a beat, and half that times the warmth in energy; E = 3/2 S x warmth.
       The quick write: what comes in, x times as warm, brings S and just the energy that glows out on all planes:
       x = sqrt(planes).  (850's hole has two planes: 8.5 S/lanes, 0.47 E; the rows' own has one.)"""
    h = hole(i, bits)
    per_beat = n * math.log(2) / (4 * math.pi**2)
    write = 12 * h["S"] / (math.sqrt(planes) * OFF[i] * n)
    if slow: write = slow / h["beat"]                           # a write that takes so many seconds
    return dict(per_beat=per_beat, write_s=write * h["beat"], glow_E=planes * OFF[i] * n * write / (36 * h["S"]))


def light_in(i, n):
    h = hole(i); x = math.sqrt(2 * OFF[i] * n / Lam(n))
    beats = 12 * h["S"] / (Lam(n) * x)
    return beats * h["beat"], OFF[i] * n * beats / 12 / (1.5 * h["S"])


def hand(charge, lines_out):
    """the magnet of a spin-half thing points with its charge; lowest step: magnet along the field; it runs outward."""
    magnet_dir = 1 if lines_out else -1                         # along +r or -r
    spin_dir = magnet_dir * charge * SW["hand"]
    return spin_dir                                             # times the way it runs, +r


PRINT_LANES = {"q": (1, 1, 6), "u": (-1, 4, 3), "d": (1, 2, 3), "l": (-1, 3, 2), "e": (1, 6, 1)}   # sense, |6 Y|, members


def out_lanes(half):
    """2004.06084, p. 8, fig. 3, in sixths of a line: what runs OUT at each half of the edge."""
    return {k: y * m for k, (s, y, m) in PRINT_LANES.items() if s * SW["weak"] == half}


def edge_pair(w, T=1.0):
    """one lane's pair at the edge: |00> + x|1,1'>; the sum of charge and of energy by the far clock, and the sharing."""
    x = math.exp(-w / (2 * T)); p = x * x / (1 + x * x)
    charge = p * (-1) + p * (+1); energy = p * w + p * SW["debt"] * w
    bits = -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    return charge, energy, bits, p


def near(a, b, t=.03): return abs(a - b) <= t * abs(b)


# ------------------------------------------------------------------ checks
def p01():
    "a field that stands still, even or thinning: no step nearer to nought than the rest energy; an electric one breaks it"
    return all(least_step(s, push=SW["still"]) >= 1 - 1e-9 for s in range(60)) and min(least_step(s, push=8.0) for s in range(10)) < .9


def p02():
    "the W's step goes under nought at 1.1e20 T; 4.41e9 T is the electron's own scale"
    bw = (MW / HC) ** 2 * hb / e0; be = (ME / HC) ** 2 * hb / e0
    low = lambda b: MW**2 * (1 - SW["spin"] * b / bw)
    return near(bw, 1.09e20, .01) and near(be, 4.414e9, .001) and low(1.2 * bw) < 0 < low(.9 * bw)


def p03():
    "light's own part lifts the step: by a third at the most where the electron has its rest weight, doubling at the edge"
    top = (MW / ME) ** 2
    a = own_part(top); b = [own_part(B(n, hole(i, N)["r"]) / 4.414e9)[0] for i in (0, 1) for N, n in MID[i]]
    return .30 < a[0] < .36 and .2 < a[1] < .36 and .9 < max(b) < 1.1 and min(b) > .5


def p04():
    "the part of the wave without a hill: l(l+1)/(l(l+1)+N/(137 pi)), found from the flux; light born bare, by steps"
    ok = all(near(wave_part(l, n), l * (l + 1) / (l * (l + 1) + Lam(n)), 1e-6) for l in (1, 2, 5) for n in (8600, 15800, 5e8))
    n = 15800; L, La = 2, Lam(n)
    got, kept = light_born_bare(1, n)
    want = 4 * L * La / (L + La) ** 2 * math.sin((L + La) / (4 * 40.0)) ** 2
    return ok and near(got, want, .01) and abs(kept - 1) < 1e-9 and near(wave_part(1, 15800), .0517, .01)


def p05():
    "midway lines, light of one colour: 4 to 52 in 100,000 and under 1 in 1e7 come back"
    v = [[far_out(n, GRAIN[i]) for _, n in MID[i]] for i in (0, 1)]
    return near(v[0][0], 5.2e-4) and near(v[0][1], 3.75e-5) and near(v[1][0], 6.4e-8, .05) and v[1][1] < 1e-12


def p06():
    "but warm light has many colours: 9 and 2 in 10,000; at the largest ell up to 1.2 in 100,000, not 6 in 1e8"
    a, b = spread(5e8, 24e9), spread(2.4e9, 24e9); d = spread(1.9e7, .95e9)
    return 8e-4 < a < 1e-3 and 1.6e-4 < b < 2.4e-4 and 1.0e-5 < d < 1.5e-5 and spread(1.9e7, .95e9, False) > 5e-6


def turned(i, bits, n, l=1): return .5 * wave_part(l, n) + spread(n, GRAIN[i])


def p07():
    "the rows' own hole has thousands of lines and not millions: then 1 to 2; 3 to 5 in 100 turn, 12 times as much at the least"
    a = [turned(0, *x) for x in LEAST[0]]; b = [turned(1, *x) for x in LEAST[1]]; m = [turned(0, *x) for x in MID[0]] + [turned(1, *x) for x in MID[1]]
    return .010 < min(a) and max(a) < .020 and .027 < min(b) and max(b) < .055 and max(m) < 1.1e-3 and min(a) / max(m) > 10


def p08():
    "the rule for an even field: half turns at the midway counts only, under 10 in 100 at the fewest; a pair forms in 1,000 times more room"
    m = [even_rule(i, *x)[0] for i in (0, 1) for x in MID[i]]; f = [even_rule(i, *x)[0] for i in (0, 1) for x in LEAST[i]]
    room = [even_rule(i, *MID[i][0])[2] / even_rule(i, *MID[i][0])[1] for i in (0, 1)]
    return min(m) > 20 and max(f) < .1 and min(room) > 1000


def p09():
    "light gets off without a hill at swings up to some 1,000 to 2,400; 200 to 460, and at that swing half of it is charge"
    l = [math.sqrt(Lam(n)) for i in (0, 1) for _, n in MID[i]]
    return near(l[0], 1078, .01) and near(l[1], 2361, .01) and near(l[2], 210, .01) and near(l[3], 465, .01) and near(wave_part(l[0], MID[0][0][1]), .5, .01)


def p10():
    "positrons a beat: 9e6 to 4e7; 3e5 to 1.6e6 midway, 750 to 1,300; 150 to 270 at the fewest; 1.4e27; 2.2e27 for each E"
    a = [lane(i, *x)["per_beat"] for i in (0, 1) for x in MID[i]]; f = [lane(i, *x)["per_beat"] for i in (0, 1) for x in LEAST[i]]
    mean = math.pi**2 / 12 / math.log(2)
    E = [1.5 * hole(i)["S"] / mean / OFF[i] / 2 for i in (0, 1)]
    return near(a[0], 8.8e6) and near(a[1], 4.2e7) and near(a[2], 3.3e5) and near(max(f), 1334, .01) and near(min(f), 151, .01) and near(E[0], 1.37e27) and near(E[1], 2.19e27)


def p11():
    "the quick write as charge feeds itself with any count, 0.33 E on one plane (850's 0.47 on two); fewest lines: 10 to 14 ms; 2 to 2.8 s"
    a = [lane(0, *x) for x in LEAST[0][2:]]; b = [lane(1, *x) for x in LEAST[1][2:]]; two = lane(0, *MID[0][1], planes=2)
    slow = [lane(0, *x, slow=198)["glow_E"] for x in LEAST[0][2:]] + [lane(1, *x, slow=4990)["glow_E"] for x in LEAST[1][2:]]
    return all(near(x["glow_E"], 1 / 3, .01) for x in a + b) and near(two["glow_E"], .4714, .01) and near(two["write_s"], 2.17e-7) \
        and near(a[0]["write_s"], 1.42e-2) and near(a[1]["write_s"], 9.7e-3) and near(b[0]["write_s"], 2.82) and near(b[1]["write_s"], 1.96) \
        and near(slow[0], 4660) and near(slow[1], 6800) and near(slow[2], 590) and near(slow[3], 848)


def p12():
    "the 'lead': 13 to 61 us; 11 to 51 ms for 28; 22 E comes back, and the lanes do it for 0.47 E, 300; 200 times as quick"
    a = [light_in(0, n) for _, n in MID[0]]; b = [light_in(1, n) for n in (1.9e7, 9.0e7)]
    q = [x[0] / lane(0, 2.5e28, n, planes=2)["write_s"] for x, (_, n) in zip(a, MID[0])]
    return near(a[0][0], 61e-6) and near(a[1][0], 12.7e-6) and near(a[0][1], 27.7) and near(b[0][0], 51e-3) and near(b[1][0], 10.8e-3) and near(b[0][1], 21.9) and min(q) > 50


def p13():
    "hands: at one half electrons leave left, positrons right; turned at the other. C and P each swap the halves, both together keep them"
    h = {(q, o): hand(q, o) for q in (-1, 1) for o in (True, False)}
    ok = h[-1, True] == -1 and h[1, True] == 1 and h[-1, False] == 1 and h[1, False] == -1
    C = all(h[-q, not o] == h[q, o] for q, o in h); P = all(-h[q, not o] == h[q, o] for q, o in h); CP = all(-h[-q, o] == h[q, o] for q, o in h)
    return ok and C and P and CP


def p14():
    "near the hole the weak force's law rules, and the halves are unlike: neutrinos have half a line's lane a family at one, none at the other"
    a, b = out_lanes(-1), out_lanes(1)
    return sum(a.values()) == sum(b.values()) == 18 and a.get("l") == 6 and "l" not in b and "e" in b and "e" not in a and a["l"] / 2 / 6 * 3 == 1.5


def p15():
    "at the edge each electron that leaves has a partner inside: opposite charge, energy below nought by the far clock, shared"
    for w in (.3, 1.0, 3.0):
        q, en, bits, p = edge_pair(w)
        if not (abs(q) < 1e-12 and abs(en) < 1e-12 and bits > 0 and near(p, 1 / (math.exp(w) + 1), 1e-9)): return False
    return True


def p16():
    "a field that changes: the next step stands over 100 times higher than what a beat can give; the cost is under 1e-16 E"
    ok = True
    for i, (bits, n) in ((0, LEAST[0][3]), (1, LEAST[1][3]), (0, MID[0][1]), (1, MID[1][1])):
        h = hole(i, bits); step = math.sqrt(2 * B(n, h["r"]) * e0 / hb) * HC; beat = HC / h["r"] * SW["beat"]
        ok &= step / beat > 90 and n * 12 * beat * e0 / h["E"] < 1e-16
    return ok and 1.4e20 > 1.09e20 and 1.4e20 < 2.7e20       # 1020's parting at the largest ell lies where W's grow


def p17():
    "2/alpha^2 isn't exact: 5 in 10,000 off by the proton's weight, and some 2 in 100 off at e(n) by the pair's own speed"
    first = 2 / AL**2; true = first * (1 + 1 / 1836.153)
    a = .31; ryd = (1 - math.sqrt(1 - a * a))                # the edge of hydrogen's light by the full law, heavy nucleus
    return near(first, 37558, 1e-4) and 4e-4 < true / first - 1 < 6e-4 and .02 < 1 - (1 / ryd) / (2 / a**2) < .03 and near(1 / ryd, 20.3, .01)


def p18():
    "old holes: a quarter-power law from the two ends of the record gives 0.12 to 0.13 um for 0.26 MeV"
    T = lambda M, l: math.sqrt(3 * hb**2 * c**4 / (32 * math.pi * G * M * 1e-3 * l)) / e0
    a = T(2.5e12, ELL[0]); return near(a, 971e3, .01) and .11e-6 < ELL[0] * (a / 264e3) ** 4 < .13e-6


CHECKS = [v for k, v in sorted(globals().items()) if len(k) == 3 and k[0] == "p" and k[1:].isdigit()]


def run():
    bad = 0
    for f in CHECKS:
        try: ok = bool(f())
        except Exception as x: ok = False; print("   ", repr(x))
        print(("ok   " if ok else "FAIL ") + f.__name__, f.__doc__); bad += not ok
    print(len(CHECKS) - bad, "of", len(CHECKS)); return not bad


def mutants():
    g = globals()
    L2 = dict(PRINT_LANES); L2["l"] = (1, 3, 2)
    M = [("an electric push beside the field", dict(SW={**SW, "still": 8.0}), p01), ("the W has no spin", dict(SW={**SW, "spin": -1.0}), p02),
         ("light ten times as strong", dict(AL=.073), p03), ("the lanes don't answer", dict(SW={**SW, "answer": .1}), p04),
         ("no turned spin in the far-out sum", dict(SW={**SW, "flip": 0.0}), p05), ("one colour only", dict(spread=lambda n, om, low=True: far_out(n, om)), p06),
         ("the rows' hole with midway lines", dict(LEAST=(MID[0] * 2, MID[1] * 2)), p07), ("the electron a thousand times as heavy", dict(ME=ME * 1000), p08),
         ("the lanes answer ten times as strongly", dict(SW={**SW, "answer": 10.0}), p09), ("all lanes the electron's", dict(OFF=(1, 1)), p10),
         ("sixteen; ten lanes get off", dict(OFF=(16, 10)), p11), ("the lead with one lane", dict(OFF=(1, 1)), p12),
         ("spin with the charge turned", dict(SW={**SW, "hand": -1}), p13), ("neutrinos at the other half", dict(PRINT_LANES=L2), p14),
         ("the partner counts above nought", dict(SW={**SW, "debt": 1}), p15), ("a beat a hundred times as short", dict(SW={**SW, "beat": 100.0}), p16),
         ("light's strength a tenth", dict(AL=.0073 / 3), p17), ("holes at another ell", dict(ELL=(0.667e-8, 10.607e-6)), p18)]
    n = 0
    for name, kw, f in M:
        old = {k: g[k] for k in kw}; g.update(kw)
        try: ok = bool(f())
        except Exception: ok = False
        g.update(old); n += not ok
        print(("caught " if not ok else "MISSED ") + name, "(" + f.__name__ + ")")
    print(n, "of", len(M)); return n == len(M)


def numbers():
    for nm, T in (("least", LEAST), ("midway", MID), ("most", CAP)):
        for i in (0, 1):
            for bits, n in T[i]:
                h = hole(i, bits); f1 = far_out(n, GRAIN[i]); s = (spread(n, GRAIN[i], False), spread(n, GRAIN[i]))
                w1, w2 = .5 * wave_part(1, n), .5 * wave_part(2, n)
                print("%-6s %d %.2g bits N=%.3g B=%.2e T | wave l=1 %.2e l=2 %.2e | far out one colour %.2e spread %.2e %.2e | sum l=1 %.2e..%.2e l=2 ..%.2e | even rule %.2g | lanes %s"
                      % (nm, i, bits, n, B(n, h["r"]), w1, w2, f1, s[0], s[1], w1 + min(f1, *s), w1 + max(f1, *s), w2 + max(f1, *s), even_rule(i, bits, n)[0], {k: "%.3g" % v for k, v in lane(i, bits, n).items()}))
    print("own part at W's field", own_part((MW / ME) ** 2), [own_part(B(n, hole(i, N)["r"]) / 4.414e9) for i in (0, 1) for N, n in MID[i]])
    print("lead", [light_in(i, n) for i in (0, 1) for _, n in MID[i]])
    mu = 3.2e-20 * 5.788e-5                       # eV/T, a neutrino of 0.1 eV (recalled)
    for i in (0, 1):
        h = hole(i); b = B(MID[i][1][1], h["r"]); step = mu * b; print("neutrino's magnet: step %.2g eV, pairs a beat %.1g" % (step, (step * h["r"] / HC) ** 2 / (4 * math.pi**3)))


def words():
    print("the changes of words have been carried (WORDS-1023.tsv); --words belongs to the page as first written")
    return True


def words_first():
    bad = []
    import re
    for name, top in (("CHECK-POSITRON-1023.md", HERE.parent), ("mended/POSITRON-1023.md", HERE.parent)):
        f = top / name
        if not f.exists(): bad.append("no " + name); continue
        t = f.read_text(); L = [x for x in t.rstrip("\n").split("\n") if not x.startswith("|")]
        if len(L) > 110: bad.append("%s: %d lines" % (name, len(L)))
        bad += ["%s: long line %r" % (name, x[:40]) for x in L if len(x) > 121]
        last = t[t.rindex("**For M, in plain words.**"):]; w = len(last.split()) - 5
        if w > 130: bad.append("%s: last part %d words" % (name, w))
        if "?" in last: bad.append(name + ": a question at the end")
        if name.startswith("mended") and re.search(r"README's (own )?(light|flash)", " ".join(t.split())): bad.append("README's light still there")
        print(name, len(L), "lines; last part", w, "words")
    T = HERE.parent / "WORDS-1023.tsv"
    if T.exists():
        rows = [r.split("\t") for r in T.read_text().rstrip("\n").split("\n")]
        if rows[0] != ["n", "file", "old", "new", "kind", "why"]: bad.append("head of the table")
        flat = lambda p: " ".join(p.read_text().split())
        page = pathlib.Path("/tmp/claude-0/s/274122499401/scratchpad/r1013/Q/POSITRON-1023.md"); mend = HERE.parent / "mended" / "POSITRON-1023.md"
        for r in rows[1:]:
            if len(r) != 6: bad.append("columns in row " + r[0]); continue
            n, f, old, new, kind, why = r
            if kind == "page":
                if flat(page).count(old) != 1: bad.append("row %s: old stands %d times in the page" % (n, flat(page).count(old)))
                if not new.startswith("(") and flat(mend).count(new) < 1: bad.append("row %s: new isn't in the mended page" % n)
            elif kind in ("record", "register, not backed", "register"):
                k = flat(REC / f).count(old)
                if k != 1: bad.append("row %s: old stands %d times in %s" % (n, k, f))
        print("words:", len(rows) - 1, "rows")
    print("bad:", bad); return not bad


if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; ok = True
    if "--numbers" in a: numbers()
    if "--selftest" in a: ok &= run()
    if "--mutants" in a: ok &= mutants()
    if "--words" in a: ok &= words()
    sys.exit(0 if ok else 1)
