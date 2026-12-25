#!/usr/bin/env python3
"""lit_735.py -- item 735: the numbers and the quotations of LITERATURE-735.md (how long a wormhole lasts).

Words.  A clock is r_h/c, r_h the mouth's radius.  a is the throat's least radius.  An e-fold is the time in which a
small disturbance grows 2.7 times.  BB is the record's family (ONE-SURFACE-5D-726.md): f = 1 - r_h^2/(rho^2 + a^2).
QUOTES: every quotation of the page is looked up in the text fetched by the search (folder text/, spaces, signs and
formula mark-up taken out on both sides), and every quotation of three words or more in the page must be on the list.
  S  (from the record) the hole's size and its clock, from E and S (E = 3/2 T S, T = 1/2pi in clocks).
  A  (exact) the empty bridge: proper time at its middle, 4D and 5D.
  B  (computed from READ rates) growth times for wormholes held by a ghost field, from one quantum, 1/N, to the end.
  C  (computed from READ values) the charged family: the law for the time against the gap, and the gap a write needs.
  D  (computed from a READ formula) the long throat: length to hold ours open, and length to outlast a write.
  E  (computed from a READ formula, and by sizes) the vacuum's own push on a perfectly still throat.
  F  (computed) light stirred up in BB against a/r_h: |beta|^2 for one wave, the power, and how long E would last.
  G  (exact) light's phase across BB's trapped stretch is pi sqrt(l(l+1)) for any a; whole l is transparent there.
  H  (exact, by us) how wide the throat must start if it keeps its size while the README goes in.
ASSUMED: rates of 4D and of ghost or charge fields are carried to our size as they stand; F counts as STIRRED-734 D4
does: waves on a fixed shape, empty on our side, all that reaches position n's face.
READ: the values marked so in the page.  Recalled: constants of nature.
Run: python3 lit_735.py  |  --selftest  |  --mutants     (about 20 s; numpy)
"""
import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TEXT = os.environ.get("LIT735_TEXT", os.path.join(HERE, "text"))
PAGE = os.path.join(os.path.dirname(HERE), "LITERATURE-735.md")
HBARC, C, LP4 = 3.16153e-26, 2.99792e8, 1.61626e-35                                    # J m, m/s, m
N_BITS, S = 2.5e28, 2.5e28 * math.log(2)                                               # the record's README
E_J = (1.54e19, 6.1e17)                                                                # J, the two ends of l
WRITE = (4e25, 9e28)                                                                   # clocks, a body's write
RH_L5 = 1.52e9                                                                         # r_h in bulk Planck lengths

QUOTES = [
    ("web_Causality_and_Multiply_Connected_Space_T",
     "throat of the wormhole pinches off in a finite time and traps the signal in a region of infinite curvature"),
    ("1107.4871", "no particle or photon can pass from region I to III or vice versa"),
    ("gr-qc_0205041", "either explodes to form an inflationary universe or collapses to a black hole"),
    ("gr-qc_0205041", "For normal matter, such as a traveller traversing the wormhole, collapse to a black hole "
                      "always results"),
    ("gr-qc_0205041", "it would be a never-ending project"),
    ("0806.1370", "of the order of the areal radius of the wormhole throat divided by the speed of light"),
    ("0806.1370", "it is possible for a photon to travel from one universe to the other and back"),
    ("1309.2058", "The time scale of instability becomes shorter as n becomes large"),
    ("2510.11406", "the characteristic time of the instability can be arbitrarily long"),
    ("2510.11406", "the characteristic time of the instability would be around"),
    ("2610.38659", "therefore not stabilization, but a transition to an oscillatory instability"),
    ("2610.38659", "where its growth rate becomes strongly suppressed"),
    ("2610.29941", "so they bound growth only over that span; a slower mode could still emerge later"),
    ("2612.20890", "There is thus no global growing mode"),
    ("2612.20890", "and the black throat is stable in the same sense as its neighbors"),
    ("2612.20890", "a black universe with a single simple horizon"),
    ("2612.20890", "nonlinear effects, remain to be studied"),
    ("2612.23674", "this stability does not survive once the shell action determines the boundary conditions"),
    ("2611.08322", "cannot describe long-lived astrophysical objects"),
    ("2611.08322", "does not help: the growth rate decreases only as"),
    ("2604.00071", "The instability timescale is set by the throat light-crossing time"),
    ("1405.1283", "the renormalised Casimir energy-density is zero for null rays directed exactly parallel to the "
                  "throat"),
    ("1405.1283", "its lifetime growing without bound as the throat-length is increased"),
    ("1405.1283", "requires the ordinary matter to violate the null energy condition"),
    ("1405.1283", "it remains to be seen whether the light pulse can actually escape the wormhole completely"),
    ("1405.1283", "their extreme aspect ratios leave them open to the method of attack described in the introduction"),
    ("1705.05906", "This allows us to conjecture that a long throat does not stabilize wormholes with a scalar source"),
    ("1809.06202", "The latter seems unlikely"),
    ("2603.11724", "Depending on the choice of finite counterterms, the quantum effects can induce either negative or "
                   "positive angular pressure"),
    ("gr-qc_0507079", "its duration is determined by those parameters"),
    ("gr-qc_0507079", "which is of the order of minutes even for giant black holes"),
    ("2606.22404", "necessarily require a violation of the null convergence condition"),
    ("1909.06888", "negligibly small as compared to vacuum polarization"),
    ("1909.06888", "as a rough upper bound"),
    ("2009.06330", "stable under both quantum and classical perturbations"),
    ("gr-qc_9711034", "may be interpreted as the reflection and transmission coefficients for scalar-field modes "
                      "propagating from the event horizon to the Cauchy horizon"),
    ("1106.2846", "a quantum state with no particles at past infinity will evolve into a state with no particles in "
                  "the far future"),
    ("2105.06521", "We analyze and compute the semiclassical stress-energy flux components"),
    ("1306.6917", "Asymmetric wormhole is necessarily metastable, and hence the wormhole might collapse"),
    ("gr-qc_0406113", "if the radiation is switched off, it immediately collapses to a Schwarzschild black hole"),
    ("2602.13609", "the perturbative stability of these self-similar wormholes must be addressed"),
    ("0812.0702", "For smaller and smaller amplitude"),
    ("2512.16933", "any bound state of a traversable Klinkhamer wormhole inevitably collapses into a non-traversable "
                   "Einstein"),
]


def norm(s):
    s = re.sub(r"\]\([^)]*\)", "]", s)                                                 # links out of the fetched text
    return re.sub(r"[^a-z0-9]", "", s.replace("ﬁ", "fi").replace("ﬂ", "fl").lower())


def quotes():
    """how many quotations are found, and any quotation of the page that isn't on the list"""
    if not os.path.isdir(TEXT):
        return None
    bad, cache = [], {}
    for key, q in QUOTES:
        p = os.path.join(TEXT, key + ".txt")
        if key not in cache:
            cache[key] = norm(open(p, encoding="utf-8").read()) if os.path.exists(p) else ""
        if norm(q) not in cache[key]:
            bad.append((key, q))
    known, extra = [norm(q) for _, q in QUOTES], []
    if os.path.exists(PAGE):
        page = re.sub(r"\s+", " ", open(PAGE, encoding="utf-8").read())
        for q in re.findall(r'"([^"]+)"', page):
            if len(q.split()) >= 3 and not any(norm(q) in k for k in known):
                extra.append(q)
    return len(QUOTES) - len(bad), bad, extra


def sizes():
    out = []
    for e in E_J:
        rh = HBARC / (2 * math.pi * e / (1.5 * S))                                     # T = 1/(2 pi r_h) = 2E/(3S)
        out.append((rh, rh / C))
    return out


def bridge():
    """from birth to pinch at the middle: 2 int dr/sqrt(r_h^p/r^p - 1), in clocks; p = 1 (4D), 2 (5D)"""
    y = (np.arange(200000) + 0.5) / 200000 * math.pi / 2                               # r = sin^2 y (4D), sin y (5D)
    h = math.pi / 2 / 200000
    four = 2 * np.sum(np.sin(y) / np.cos(y) * 2 * np.sin(y) * np.cos(y)) * h
    five = 2 * np.sum(np.sin(y) / np.cos(y) * np.cos(y)) * h
    return four, five


def growth():
    folds = math.log(N_BITS)
    e4, e5 = 0.846, 1 / math.sqrt(2.98495893027790)                                    # READ: table; omega^2 for n = 5
    sv_far, sv_near = 1 / (2 * 0.1911), 1 / (2 * 0.10121)                              # READ: M rate; clock = 2M
    return dict(folds=folds, e4=e4, e5=e5, t4=folds * e4, t5=folds * e5, half4=folds * e4 / 2, half5=folds * e5 / 2,
                sv_far=sv_far, sv_near=sv_near, t_near=folds * sv_near, law=e4 / math.sqrt(2),
                nariai=folds)                                                          # long throat, k = 1/r0


def charged(sign=1):
    """READ: a throat of 10 km lasts 28 us, 0.13 s, 1.1 yr at Q/r_T = 0, 0.95, 0.9999"""
    clock = 1e4 / C
    t0, t1, t2 = 28e-6 / clock, 0.13 / clock, 1.1 * 3.156e7 / clock
    slope = math.log(t2 / t1) / math.log(0.05 / 1e-4)
    gap = [1e-4 * (t2 / T) ** (sign / slope) for T in WRITE]
    folds = math.log(N_BITS)
    loose = [1e-4 * (t2 * folds / T) ** (sign / slope) for T in WRITE]
    fill = [2 * g / w for g, w in zip(gap, (0.8, 0.8))]                                # part of the write; W = 0.8 E
    return dict(t0=t0, t2=t2, slope=slope, gap=gap, loose=loose, fill=fill)


def long_throat(k=360 * math.pi):
    """READ (eq. 68, 85): a^3 = L lP^2 ln/(360 pi); a(t) = a - t^2/(2L).  L is half the throat's length"""
    rh = sizes()[0][0]
    L4 = k * rh ** 3 / LP4 ** 2                                                        # ln = 1
    t4 = math.sqrt(2 * L4 / rh)
    L5 = RH_L5 ** 3                                                                    # by sizes: 1/(La) = l5^3/a^5
    t5 = math.sqrt(2 * L5)
    need = [T * T / 2 for T in WRITE]
    return dict(L4=L4, ly=L4 / 9.4607e15, t4=t4, s4=t4 * rh / C, cross=L4 / rh / t4, L5=L5, t5=t5, need=need,
                need_m=need[0] * rh, universe=need[0] * rh / 4.4e26, short=math.sqrt(2.0))


def push():
    rh = sizes()[0][0]
    four = math.sqrt(315 * math.pi / 2) * rh / LP4                                     # READ (eq. 89), m a = 1
    return four, RH_L5 ** 1.5                                                          # by sizes in 5D


def beta2(a, l, k, n=3000, eps=1e-9, lam=None):
    """|beta|^2 and the unitarity check for psi'' + (k^2 + lam |f|/R^2) psi = 0 across BB's trapped stretch"""
    k = np.atleast_1d(np.asarray(k, float))
    lam = l * (l + 1) if lam is None else lam
    top = math.atanh(1 - eps)
    s = math.asinh(math.sqrt(1 - a * a) / a) * np.tanh(np.linspace(-top, top, n + 1))  # rho = a sinh s
    m, ds = (s[1:] + s[:-1]) / 2, np.diff(s)
    ch = a * np.cosh(m)
    dx, v = ds * ch / (1 / ch ** 2 - 1), lam * (1 / ch ** 2 - 1) / ch ** 2
    y1 = np.ones(len(k), complex)
    y2 = -1j * k * y1
    for i in range(n):                                                                 # exact in each slab
        w = np.sqrt(k * k + v[i])
        c, z = np.cos(w * dx[i]), np.sin(w * dx[i]) / w
        y1, y2 = c * y1 + z * y2, -w * w * z * y1 + c * y2
    b, al = abs((y2 + 1j * k * y1) / (2 * k)) ** 2, abs((y2 - 1j * k * y1) / (2 * k)) ** 2
    return b, al - b


def stirred(a, lmax=12):
    """light's power at position n's face, hbar c/r_h a clock: l to lmax worked, then as 1/l to l = 1e9"""
    kap = math.sqrt(1 - a * a)
    k = np.geomspace(kap * 1e-3, 240 if a < 0.6 else 100 if a < 0.8 else 12 * kap, 50)
    p = []
    for l in range(1, lmax + 1):
        b = beta2(a, l, k)[0]
        y = b * k * k
        p.append(2 * (2 * l + 1) * float(np.sum((y[1:] + y[:-1]) / 2 * np.diff(np.log(k)))) / (2 * math.pi))
    tail = p[-1] * lmax * math.log(1e9 / lmax)
    return sum(p), tail


def phase(a, l, n=200000):
    """int sqrt(l(l+1)|f|)/R dx = sqrt(l(l+1)) int drho/sqrt(rho0^2 - rho^2), done by numbers in rho = rho0 sin y"""
    r0 = math.sqrt(1 - a * a)
    y = ((np.arange(n) + 0.5) / n - 0.5) * math.pi
    R2 = (r0 * np.sin(y)) ** 2 + a * a
    f = 1 / R2 - 1
    return math.sqrt(l * (l + 1)) * float(np.sum(np.sqrt(f / R2) / f * r0 * np.cos(y))) * math.pi / n


def widen():
    return [math.sqrt(1 + w) for w in (0.8, 1.5, 6.0, 15.0)]


def run(mut=None, quiet=False):
    ok, out = [], []

    def add(tag, cond, msg):
        ok.append(bool(cond))
        out.append(("ok  " if cond else "FAIL") + " " + tag + "  " + msg)

    s = sizes()
    add("S1", 8e-18 < s[0][0] < 9e-18 and 2.7e-26 < s[0][1] < 3e-26 and 7e-25 < s[1][1] < 7.4e-25,
        "r_h = %.2e and %.2e m; a clock is %.1e and %.1e s" % (s[0][0], s[1][0], s[0][1], s[1][1]))
    b = bridge()
    add("A1", abs(b[0] - math.pi) < 1e-3 and abs(b[1] - 2) < 1e-3, "empty bridge, birth to pinch: %.4f (4D), %.4f (5D) "
        "clocks" % b)
    g = growth()
    if mut == "rate":
        g["e5"] = math.sqrt(2.98495893027790); g["t5"] = g["folds"] * g["e5"]
    add("B1", 65 < g["folds"] < 66 and 54 < g["t4"] < 56 and 37 < g["t5"] < 39,
        "e-fold %.3f (4D), %.3f (5D) clocks; from one quantum, %.1f folds: %.0f and %.0f clocks; from the face's own "
        "jitter %.0f and %.0f" % (g["e4"], g["e5"], g["folds"], g["t4"], g["t5"], g["half4"], g["half5"]))
    add("B2", abs(g["law"] - 0.60) < 0.01, "the 2002 exponent 0.60 is the linear rate: 0.846/sqrt 2 = %.3f" % g["law"])
    add("B3", 2.6 < g["sv_far"] < 2.63 and 4.9 < g["sv_near"] < 5 and 320 < g["t_near"] < 326,
        "black bounce, phantom held: e-fold %.2f clocks (small throat), %.2f (near one surface), %.0f in all"
        % (g["sv_far"], g["sv_near"], g["t_near"]))
    c = charged(-1 if mut == "sign" else 1)
    add("C1", abs(c["t0"] - 0.84) < 0.01 and abs(c["slope"] - 3.1) < 0.05, "uncharged %.2f clocks; time goes as "
        "gap^-%.2f (printed: rate as gap^-3.1; the sign must be a slip)" % (c["t0"], c["slope"]))
    add("C2", 3e-9 < c["gap"][0] < 5e-9 and 2.5e-10 < c["gap"][1] < 4e-10, "one e-fold in a write: gap %.1e to %.1e; "
        "all %.0f folds: %.1e to %.1e" % (*c["gap"], g["folds"], *c["loose"]))
    add("C3", c["fill"][0] < 2e-8, "the README fills that gap after %.0e of the write (largest)" % c["fill"][0])
    d = long_throat(1.0 if mut == "casimir" else 360 * math.pi)
    add("D1", 2e5 < d["ly"] < 4e5 and 6e-7 < d["s4"] < 8e-7, "4D formula, our size: L = %.1e m = %.1e light years; "
        "shut in %.1e s = %.1e clocks; light needs %.0e times longer to cross" % (d["L4"], d["ly"], d["s4"], d["t4"],
                                                                                d["cross"]))
    add("D2", 3e27 < d["L5"] < 4e27 and 8e13 < d["t5"] < 9e13, "5D by sizes: L = %.1e r_h, shut in %.1e clocks"
        % (d["L5"], d["t5"]))
    add("D3", 1e7 < d["universe"] < 2e7, "to outlast the shortest write: L = %.0e r_h = %.0e m, %.0e times the visible "
        "universe; with L = r_h: %.1f clocks" % (d["need"][0], d["need_m"], d["universe"], d["short"]))
    e = push()
    add("E1", 1e19 < e[0] < 1.4e19 and 5e13 < e[1] < 7e13, "the vacuum's own push: %.1e clocks (4D formula), %.1e "
        "(5D by sizes)" % e)
    aa = (4.342e-5, 0.1, 0.5, 0.9, 0.99)
    bb = [beta2(a, 1, 1.0, n=6000) for a in aa]
    if mut == "opaque":                                                                # a potential that isn't light's
        bb = [beta2(a, 1, 1.0, n=6000, lam=3.0) for a in aa]
    vals = [float(x[0][0]) for x in bb]
    add("F1", max(abs(float(x[1][0]) - 1) for x in bb) < 1e-5 and 7e8 < vals[0] < 9e8 and 2e-4 < vals[3] < 3e-4
        and vals[4] < 1e-15, "one wave of light (l = 1, one radian a clock), quanta made: "
        + ", ".join("a = %.3g: %.1e" % (a, v) for a, v in zip(aa, vals)))
    law = vals[0] * aa[0] ** 2
    add("F4", 1.4 < law < 1.7 and 1.4 < float(beta2(1e-3, 1, 1.0, n=6000)[0][0]) * 1e-6 < 1.7,
        "for a small throat it goes as %.2f (r_h/a)^2: at a = 1e-33 r_h, %.0e" % (law, law * 1e66))
    if mut is None or mut == "f":
        E = 1.5 * S / (2 * math.pi)
        rows = []
        for a in (0.3, 0.5, 0.7, 0.9, 0.99):
            p, t = stirred(a)
            rows.append((a, p, t, E / (p + t), (p + t) / (1 - a * a) ** 3))
        add("F2", rows[0][3] < WRITE[0] < rows[1][3] < WRITE[1] and rows[4][3] > 1e30, "power (l to 12, then the rest) "
            "and how long E lasts: " + "; ".join("a = %.2g: %.1e + %.1e, %.0e clocks" % r[:4] for r in rows))
        add("F3", rows[4][4] < 12 and rows[4][4] / rows[3][4] < 1.2, "near one surface the power falls as kappa^6: "
            "P/kappa^6 = %.1f at 0.9, %.1f at 0.99" % (rows[3][4], rows[4][4]))
    ph = [phase(a, 2) / math.pi for a in (0.05, 0.5, 0.95)]
    add("G1", max(abs(x - math.sqrt(6)) for x in ph) < 1e-5, "light's phase across, over pi, l = 2: %.6f %.6f %.6f = "
        "sqrt 6 for any throat" % tuple(ph))
    nu = -0.5 + math.sqrt(0.25 + 3)
    add("G2", 0.6 < math.sin(math.pi * nu) ** 2 < 0.7, "a round wave of the bulk, l = 1: nu = %.3f isn't whole, "
        "sin^2 = %.2f, so not transparent" % (nu, math.sin(math.pi * nu) ** 2))
    w = widen()
    add("H1", 1.33 < w[0] < 1.35 and 1.57 < w[1] < 1.59, "a throat that keeps its size must start %.2f to %.2f times "
        "the mouth's width (light), %.1f to %.1f (with charges)" % tuple(w))
    q = quotes()
    if q is None:
        out.append("NOT RUN  Q  no folder of fetched text at " + TEXT)
    else:
        add("Q1", not q[1], "%d of %d quotations found in the fetched text %s" % (q[0], len(QUOTES), q[1] or ""))
        add("Q2", not q[2], "every quotation of the page is on the list %s" % (q[2] or ""))
        if mut == "quote":
            QUOTES.append(("1405.1283", "the wormhole is stable for ever"))
            q2 = quotes()
            QUOTES.pop()
            add("Q3", not q2[1], "a made-up quotation")
    if not quiet:
        print("\n".join(out))
    return all(ok), out


MUTANTS = ("rate", "sign", "casimir", "opaque", "quote")

if __name__ == "__main__":
    good, _ = run()
    if "--selftest" in sys.argv or "--mutants" in sys.argv:
        caught = 0
        names = [m for m in MUTANTS if m != "quote" or os.path.isdir(TEXT)]
        for name in names:
            g_, o_ = run(name, quiet=True)
            bad = [x.split()[1] for x in o_ if x.startswith("FAIL")]
            caught += not g_
            print("mutant %-8s %s %s" % (name, "caught by" if not g_ else "NOT CAUGHT", " ".join(bad)))
        good = good and caught == len(names)
    print("PASS" if good else "FAIL")
    sys.exit(0 if good else 1)
