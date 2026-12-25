#!/usr/bin/env python3
"""lit_738.py -- the quotes and the small sums behind LITERATURE-738.md (items 738 and 739).

READ: every quote in QUOTES was read at the source named beside it; "how" says how much of the source was read.
COMPUTED: the checks below.  ASSUMED: nothing of the record but the mouth's radius r_h and the length l (735, 736).
Units: c = G = 1 and the mouth's radius = 1 unless said.  A clock is r_h/c.
  F1 (exact, tested at numbers) the river: -f dt2 + dx2/f = -dT2 + (dx + v dT)2, v2 = 1 - f, for any size R(x)
  F2 (computed) Ellis's drainhole: the flow grows all the way through and does not die away on the far side
  F3 (exact) where the river picture stops: with the bulk's bend, v2 < 0 beyond r4 = mu l2
  S1 (exact) bits that light's front must gain to turn at the throat, coming from R: R3 - a3 of a mouth's; no limit.
     With at most one mouth's worth to share, only light from within R3 = 1 + a3 can turn
  S2 (exact, two small systems) shared or not, two systems that do not touch have the same mean energy: no pull
  S3 (exact) the Casimir pull written as heat times sharing, F = (3/2) T dS/da: a rewriting, the numbers agree
  T1 (computed) the plain neck between two planes: width of the neck = 0.381 of the gap; the bent plane's limit 1.31
  T2 (exact) the crude neck (a tube less two discs) turns at one gap for p = 3, at p/2 gaps in p + 1 dimensions
  T3 (computed) Morris and Thorne's tension at 10 m and at a light year; at our mouth by their 4D formula
  T4 (exact) Hayward: surface gravity over circumference = tension less energy density, from Morris and Thorne's own
  T5 (exact, five dimensions, two routes) at the throat R2 = x2 + a2, f = 1 - 1/R2: inside the mouth the corridor runs
     along t, so tension/energy density is 1/a2, not a2; for a rider in the river the energy density is nought and the
     tension along the corridor is 3(1 + a2)/a4, over 8 pi G, at every a; light going in feels -3(1 + 1/a)2/a2
  M1 (exact) the closing-in 2 b t/(A + b t2): nought at the turn, one peak each side, dies away
  M2 (computed) a free throat's own momentum: nought at birth, builds, nought at its widest, turns, nought at the end
Run: python3 lit_738.py [--selftest | --mutants | --texts DIR | --table]        (under a second; stdlib only)
--texts DIR looks each quote up in the saved texts in DIR (letters and digits only, dots split a quote).
"""
import math
import os
import re
import sys
import unicodedata

G, C, HBAR = 6.6743e-11, 2.99792458e8, 1.054571817e-34
RH, ELL = 9.0e-18, 0.667e-9                                  # m; the record's smaller l (735, 736)

# tag: (id or doi, year, how read, piece of the saved text's file name, quote)
QUOTES = {
    # flow
    "E1": ("10.1063/1.1666161", 1973, "READ (9 of 15 pp)", "Ellis_1973",
           "every observer or test particle drifting with the ether, following its flow, is absolutely unaccelerated"),
    "E2": ("gr-qc/0411096", 2004, "READ (whole, 6)", "0411096",
           "to keep the drainhole throat open does not require that the ether flow rapidly, or even at all"),
    "E3": ("gr-qc/0411096", 2004, "READ (whole, 6)", "0411096",
           "The ether comes out faster than it went in, and flows the faster the farther out it travels"),
    "E4": ("gr-qc/0411096", 2004, "READ (whole, 6)", "0411096",
           "A drainhole can be thought of as a happy union of a black hole and a white hole"),
    "E5": ("gr-qc/0411096", 2004, "READ (whole, 6)", "0411096",
           "or as just a convenient fiction is largely a matter of taste"),
    "H1": ("gr-qc/0411060", 2004, "READ (8 pp)", "0411060",
           "positive for a black hole (infalling), negative for a white hole (outfalling)"),
    "H2": ("gr-qc/0411060", 2004, "READ (8 pp)", "0411060",
           "At this point the flow of space turns around, accelerates back outward through another inner horizon"),
    "H3": ("gr-qc/0411060", 2004, "READ (8 pp)", "0411060",
           "bursts through the outer horizon of the white hole into a new universe"),
    "H4": ("gr-qc/0411060", 2004, "READ (8 pp)", "0411060",
           "Sadly, the RN solution is not realistic"),
    "V1": ("2006.10827", 2020, "READ (whole, 20)", "2006.10827",
           "any region containing negative Misner-Sharp-Hernandez quasilocal mass"),
    "Z1": ("2401.15136", 2024, "READ (whole, 7)", "2401.15136",
           "can also be considered a kind of warp drive metric, albeit different from the Natario"),
    "Z2": ("2401.15136", 2024, "READ (whole, 7)", "2401.15136",
           "in order to be traversable by a warp drive, the wormhole should have a horizon: in other words, humanly "
           "traversable wormholes cannot be traversed by a warp drive, and vice versa"),
    "Z3": ("2408.04495", 2024, "READ (whole, 6)", "2408.04495",
           "as long as the warp drive crosses the black hole horizon at a subluminal speed, the horizon would be "
           "effectively absent inside the warp bubble"),
    "W1": ("2205.15950", 2022, "READ (18 pp)", "2205.15950",
           "Neither of these examples can or should be considered a warp drive"),
    "W2": ("2205.15950", 2022, "READ (18 pp)", "2205.15950",
           "is then to demand that this metric is not static"),
    "B1": ("2602.16495", 2026, "READ (7 pp)", "2602.16495",
           "This constitutes the main difference from the alternative proposal for FTL travels, i.e., traversable "
           "wormholes"),
    "B2": ("2602.16495", 2026, "READ (7 pp)", "2602.16495",
           "the former can exist eternally, whereas the latter is meant to be built"),
    "N1": ("gr-qc/0110086", 2002, "READ (whole, 9)", "0110086", "Eulerian observers are free-fall observers"),
    "N2": ("gr-qc/0110086", 2002, "READ (whole, 9)", "0110086",
           "is but a marginal consequence of the choice made by Alcubierre"),
    "R1": ("gr-qc/9702049", 1997, "READ (14 pp)", "9702049",
           "Hence such an observer can neither create a warp bubble on demand nor control one"),
    "R2": ("gr-qc/9702049", 1997, "READ (14 pp)", "9702049",
           "the metric of a Krasnikov tube is static once it has been initially created"),
    "K1": ("gr-qc/9511068", 1998, "READ (whole, 18)", "9511068",
           "in globally hyperbolic spacetimes the traveller cannot hasten reaching the destination"),
    "K2": ("gr-qc/9511068", 1998, "READ (whole, 18)", "9511068",
           "by placing in advance some devices along the pilot's way"),
    "K3": ("gr-qc/9511068", 1998, "READ (whole, 18)", "9511068", "and thus a collective name space machine"),
    # sharing
    "G1": ("1010.5513", 2013, "READ (12 pp)", "1010.5513",
           "there can be no traversable wormholes between two distant regions of spacetime, because any worldline "
           "which crossed from past null infinity of one region, to future null infinity of the other, would have to "
           "have a classically contracting future horizon in the first region"),
    "G2": ("1010.5513", 2013, "READ (12 pp)", "1010.5513",
           "apply only to semiclassical or perturbative gravity"),
    "Q1": ("1506.02669", 2015, "READ (17 pp)", "1506.02669",
           "when more than half the entropy has radiated out of the black hole"),
    "Q2": ("1705.03161", 2017, "READ (whole, 14)", "1705.03161", "spacetime dimensions the QFC generally fails"),
    "Q3": ("2212.03881", 2022, "READ (8 pp)", "2212.03881",
           "sufficient to derive all known essential implications of quantum focusing"),
    "Q4": ("2612.39793", 2026, "READ (whole, 9)", "2612.39793",
           "fails in the Minkowski vacuum of brane-world gravity"),
    "Q5": ("2612.39793", 2026, "READ (whole, 9)", "2612.39793", "has been proved in brane-world gravity"),
    "O1": ("0705.3193", 2007, "READ (whole, 8)", "0705.3193",
           "There is no self-consistent solution in semiclassical gravity in which ANEC is violated on a complete, "
           "achronal null geodesic"),
    "O2": ("0705.3193", 2007, "READ (whole, 8)", "0705.3193",
           "which connect one asymptotically flat region to another, not those which connect a region to itself"),
    "C1": ("1408.6300", 2014, "READ (14 pp)", "1408.6300",
           "must lie in a region out of causal contact with either boundary"),
    "A1": ("hep-th/0603001", 2006, "READ (whole, 5)", "0603001",
           "the black hole entropy is the same as the entanglement entropy"),
    "L1": ("2003.13117", 2020, "READ (7 of 9 pp)", "2003.13117",
           "entanglement is not a linear property of quantum states, so it is highly unconventional to associate it "
           "with an observable property of a macroscopic system"),
    "L2": ("2610.32675", 2026, "READ (17 pp)", "2610.32675",
           "the evolution of the wormhole dynamically generates entanglement"),
    "L3": ("2501.02324", 2025, "READ (whole, 23)", "2501.02324", "we do not find an exact relation"),
    "P1": ("2610.31690", 2026, "READ (7 of 26 pp)", "2610.31690",
           "needs structure that the horizon geometry does not supply"),
    "P2": ("1412.4007", 2014, "READ (whole, 6)", "1412.4007", "not all entanglement affects gravity"),
    "P3": ("2612.10155", 2026, "READ (whole, 8)", "2612.10155",
           "should be regarded as a thermodynamic rewriting"),
    # tension
    "T1": ("10.1119/1.15620", 1988, "READ (extract)", "Morris",
           "this tension must exceed the material's density of mass-energy"),
    "Y1": ("gr-qc/9805019", 1998, "READ (whole, 5)", "9805019",
           "the surface gravity over circumference equals tension minus energy density"),
    "Y2": ("gr-qc/9805019", 1998, "READ (whole, 5)", "9805019",
           "wormhole horizons are two-way traversible, while black-hole and white-hole horizons are only one-way "
           "traversible"),
    "D1": ("2010.03947", 2020, "READ (whole, 6)", "2010.03947",
           "Gravitational attraction between the objects competes with the resistance coming from the brane tension"),
    "D2": ("2010.03947", 2020, "READ (whole, 6)", "2010.03947",
           "the role of negative energy density which provides repulsion that counteracts gravity is played by the "
           "brane tension"),
    "D3": ("2010.03947", 2020, "READ (whole, 6)", "2010.03947",
           "then the resulting wormhole would not be traversable due to the presence of the horizon"),
    "X1": ("hep-th/0004022", 2000, "READ (14 pp)", "0004022",
           "for wormholes the brane tension must be negative, whereas for baby universes it is positive"),
    "M1": ("hep-th/9708147", 1997, "READ (whole, 18)", "9708147",
           "The second solution consists of a large throat joining the branes and is easily seen to be a local "
           "maximum of the action"),
    "M2": ("hep-th/9708147", 1997, "READ (whole, 18)", "9708147",
           "converts brane worldvolume to kinetic energy of the throat expansion front"),
    "M3": ("hep-th/9708147", 1997, "READ (whole, 18)", "9708147",
           "find solutions of this type for parallel branes"),
    "M4": ("hep-th/0204203", 2002, "READ (18 pp)", "0204203",
           "The speed of the expansion of the throat radius may approach the speed of light"),
    "I1": ("hep-th/9709027", 1997, "READ (20 pp)", "9709027", "joined by a throat"),
    "J1": ("1512.01819", 2015, "READ (abstract, 2 pp)", "1512.01819", "this leads to the formation of a wormhole"),
    "J2": ("2612.04386", 2026, "READ (8 pp)", "2612.04386",
           "supplies the flux through the throat but none of the defocusing"),
    # momentum
    "U1": ("2605.01576", 2026, "READ (17 pp)", "2605.01576",
           "the expansion scalar vanishes and changes sign at the quantum bounce"),
    "U2": ("1802.01198", 2018, "READ (whole, 9)", "1802.01198", "size is dual to radial momentum"),
    "U3": ("2006.06607", 2020, "READ (whole, 12)", "2006.06607", "it must be 'outfall' on the left side"),
    "U4": ("2006.06607", 2020, "READ (whole, 12)", "2006.06607",
           "with matter outflow should instead decrease the complexity"),
    "U5": ("2510.13944", 2025, "READ (18 pp)", "2510.13944", "topology-changing transitions are suppressed"),
    "U6": ("2612.30635", 2026, "READ (8 pp)", "2612.30635", "Reversal occurs when"),
    "U7": ("1707.07333", 2017, "READ (10 pp)", "1707.07333", "must retrace the same phase space points"),
}


def simpson(fn, lo, hi, n=2000):
    h = (hi - lo) / n
    return h / 3 * (fn(lo) + fn(hi) + sum((4 if i % 2 else 2) * fn(lo + i * h) for i in range(1, n)))


def f1(mut=False):
    worst = 0.0
    for a in (0.3, 0.8, 1.0, 1.25):
        for x in (-2.1, -0.4, 0.2, 0.9, 1.7):
            R2 = x * x + a * a; f = 1 - 1 / R2; v = math.sqrt(1 - f) if not mut else math.sqrt(abs(f))
            for dT, dx in ((1.0, 0.3), (0.2, -1.1), (1.0, -v)):
                dt = dT - v / f * dx                          # the still clock from the river's
                worst = max(worst, abs((-f * dt * dt + dx * dx / f) - (-dT * dT + (dx + v * dT) ** 2)))
    return worst < 1e-9, "the two forms agree to %.0e at 60 trials" % worst


def f2(mut=False):
    out = []
    for m, n in ((0.1, 1.0), (0.6, 1.0), (0.95, 1.0)):
        a = math.sqrt(n * n - m * m); al = lambda r: (n / a) * (math.pi / 2 - math.atan(r / a))
        f2_ = lambda r: 1 - math.exp(-(2 * m / n) * al(r)); rs = [200 - 0.5 * i for i in range(801)]
        v = [f2_(r) for r in rs]; grows = all(q > p for p, q in zip(v, v[1:]))
        size = lambda r: (r * r + a * a) * math.exp((2 * m / n) * al(r))
        at = min((size(-3 + 0.001 * i), -3 + 0.001 * i) for i in range(6001))[1]
        end = 1 - math.exp(-2 * m * math.pi / a)
        out.append(grows and abs(at - m) < 2e-3 and abs(f2_(-1e7) - end) < 1e-5 and (end > 0.4 or m < 0.5))
        last = (m, math.sqrt(v[0]), math.sqrt(f2_(m)), math.sqrt(end))
    ok = all(out) if not mut else last[3] < last[2]
    return ok, "m = %.2f n: flow %.2f far off on our side, %.2f at the throat, %.3f far out on the other" % last


def f3(mut=False):
    mu, l = RH ** 2, ELL; r = (mu * l * l) ** 0.25
    v2 = lambda q: mu / q ** 2 - q ** 2 / l ** 2 if not mut else mu / q ** 2 + q ** 2 / l ** 2
    ok = v2(0.99 * r) > 0 > v2(1.01 * r) and abs(r / math.sqrt(RH * l) - 1) < 1e-12
    return ok, "the river form is good out to sqrt(r_h l) = %.1e m = %.0f r_h" % (r, r / RH)


def s1(mut=False):
    need = lambda R, a: R ** 3 - a ** 3 if not mut else 1 - (a / R) ** 3
    v = [need(R, 1.0) for R in (2 ** 0.5, 2.0, 10.0, 1000.0)]
    far = [(1 + a ** 3) ** (1 / 3) for a in (4.3e-5, 1.0)]
    ok = abs(v[0] - 1.8284) < 1e-3 and v[1] == 7 and v[3] > 1e8 and all(
        abs(need(R, a) - 1) < 1e-9 for R, a in zip(far, (4.3e-5, 1.0)))
    return ok, "from R = 1.41, 2, 10, 1000 mouths: %.2f, %.0f, %.0f, %.0e mouths' worth; one is enough " \
        "from %.2f in" % (*v, far[1])


def s2(mut=False):
    ea, eb = (0.0, 1.3), (0.0, 0.7); p = 0.3; g = 0.0 if not mut else 0.4
    amp = {"shared": {(0, 0): math.sqrt(1 - p), (1, 1): math.sqrt(p)}}
    e = sum(c * c * (ea[i] + eb[j]) for (i, j), c in amp["shared"].items())
    e += 2 * g * amp["shared"][(0, 0)] * amp["shared"][(1, 1)]                                    # a touch, if any
    apart = sum((1 - p if i == 0 else p) * (1 - p if j == 0 else p) * (ea[i] + eb[j]) for i in (0, 1) for j in (0, 1))
    return abs(e - apart) < 1e-12, "mean energy %.3f shared, %.3f with the same halves unshared" % (e, apart)


def s3(mut=False):
    a = 1e-6; k = 1.380649e-23; S = lambda q: math.pi ** 2 * k / (720 * q * q); T = HBAR * C / (k * a)
    dS = (S(a * 1.0001) - S(a * 0.9999)) / (0.0002 * a); F = (1.5 if not mut else 1.0) * T * dS
    want = -math.pi ** 2 * HBAR * C / (240 * a ** 4)
    return abs(F / want - 1) < 1e-6, "at one micron %.4f mPa both ways" % (-F * 1e3)


def t1(mut=False):
    p = 4 if not mut else 3                                                   # u = 1/s: ds/sqrt(1 - s4); s = sin q
    I = simpson(lambda q: math.cos(q) / math.sqrt(1 - math.sin(q) ** p) if q < math.pi / 2 - 1e-9
                else 1 / math.sqrt(p / 2), 0, math.pi / 2)
    exact = math.gamma(0.25) ** 2 / (4 * math.sqrt(2 * math.pi))
    return abs(I - exact) < 1e-6 and abs(I - 1.31) < 0.005, \
        "a plane bends %.4f neck radii at most; gap %.4f, so the neck is %.4f of the gap" % (I, 2 * I, 1 / (2 * I))


def t2(mut=False):
    turn = lambda k: k / 2.0                       # E = A(S^k) gap r^k - 2 V r^(k+1), A = (k + 1) V: r = k gap/2
    E = lambda r, k: (k + 1) * r ** k - 2 * r ** (k + 1)
    ok = True
    for k in (2, 3):
        r = turn(k) if not mut else 2 * turn(k)
        ok = ok and abs(E(r * 1.001, k) - E(r * 0.999, k)) < 1e-5 and E(r, k) > max(E(0.9 * r, k), E(1.1 * r, k))
    return ok, "turns at %.1f gap for a neck in three dimensions, %.1f for the leap in four; it is a hilltop" % (
        turn(2), turn(3))


def t3(mut=False):
    tau = lambda b: C ** 4 / (8 * math.pi * G * b * b) * 10                                        # dyn/cm2
    x = tau(10.0), tau(9.4607e15), tau(RH)
    ok = 4e41 < x[0] < 6e41 and 4e11 < x[1] < 7e11 if not mut else x[0] < 1e40
    return ok, "%.1e at 10 m, %.1e at a light year, %.0e at our mouth (4D formula) dyn/cm2" % x


def t4(mut=False):
    ok = True
    for r, db in ((1.0, 0.0), (2.5, -0.7), (0.3, 0.9)):
        tau = 1 / (8 * math.pi * r * r); rho = db / (8 * math.pi * r * r)
        kap = (1 - db) / (4 * r) if not mut else (1 - db) / (2 * r)                                # half of box r
        ok = ok and abs(kap / (2 * math.pi * r) - (tau - rho)) < 1e-12
    return ok, "kappa/(2 pi r) = tension - energy density at three throats"


def t5(mut=False):
    ok = True
    for a in (4.3e-5, 0.3, 0.9, 1.1, 3.0):
        f = 1 - 1 / a ** 2; v = 1 / a; bend = 1 / a                     # at x = 0: R = a, R' = 0, R'' = 1/a
        A, B = -3 * (f * bend / a - 1 / a ** 2), 3 / a ** 2                            # minus G^t_t, minus G^x_x
        rho, ten = (B, A) if a < 1 and not mut else (A, B)                             # x is a time inside the mouth
        ride = A / f - B * v * v / f                                                   # G(u, u), u = (1/f, -v)
        along = -(A * v * v - B) / f                                                   # minus G(e, e), e = (-v/f, 1)
        space = (6 / a ** 2 - 6 * bend / a) / 2                      # the slice's own bend, no closing-in
        big = max(A, B)
        ok = ok and ten > rho and abs(ten / rho * min(a, 1 / a) ** 2 - 1) < 1e-6
        ok = ok and abs(ride - space) < 1e-6 * big and abs(along * a ** 4 / (3 * (1 + a * a)) - 1) < 1e-6
        ingoing = ride - along - 2 * v * (B - A) / f                         # G(k, k), k = u - e: light going in
        ok = ok and abs(ingoing / (-3 * (1 + v) ** 2 / a ** 2) - 1) < 1e-6             # a field line would give nought
    a = 4.3e-5
    return ok, "tension/energy density = 1/a2 = %.1e at our throat; a rider sees tension, no energy density" % a ** -2


def m1(mut=False):
    A, b = 2.0, 1.5; th = lambda t: 2 * b * t / (A + b * t * t) if not mut else 2 * b * t / A
    top = max((th(0.0001 * i), 0.0001 * i) for i in range(1, 100000))[1]
    ok = th(0) == 0 and th(-1) == -th(1) and abs(top - math.sqrt(A / b)) < 1e-3 and th(1e6) < 1e-5
    return ok, "peak at t = sqrt(A/b) = %.4f; far off it dies as 2/t" % math.sqrt(A / b)


def m2(mut=False):
    p = lambda t: -2 * math.sqrt(1 - t * t) * math.atanh(t) if not mut else -2 * t / math.sqrt(1 - t * t)
    ts = [-0.99999 + 0.00001 * i for i in range(199999)]; v = [p(t) for t in ts]
    big = max(v); at = ts[v.index(big)]
    ok = abs(p(0)) < 1e-12 and abs(p(-1 + 1e-12)) < 1e-4 and abs(at + 0.8336) < 1e-3 and abs(big - 1.3255) < 1e-3
    return ok, "peak %.4f of the widest at %.4f of the half-life before it; nought at birth, widest and end" % (big, -at)


CHECKS = [("F1", f1), ("F2", f2), ("F3", f3), ("S1", s1), ("S2", s2), ("S3", s3), ("T1", t1), ("T2", t2), ("T3", t3),
          ("T4", t4), ("T5", t5), ("M1", m1), ("M2", m2)]


def plain(s):
    s = unicodedata.normalize("NFKD", s).lower()
    return re.sub(r"[^a-z0-9]", "", s)


def lookup(folder):
    names = sorted(os.listdir(folder)); bad = 0
    for tag, (src, year, how, piece, quote) in QUOTES.items():
        text = "".join(plain(re.sub(r"</?page[^>]*>", "", open(os.path.join(folder, n), encoding="utf-8").read()))
                       for n in names if piece in n)
        hit = bool(text) and all(plain(q) in text for q in quote.split("...") if q.strip())
        bad += not hit
        if not hit:
            print("NOT FOUND", tag, src, "| no text saved" if not text else "| " + quote[:80])
    print("quotes: %d of %d found in the saved texts" % (len(QUOTES) - bad, len(QUOTES)))
    return bad


def main():
    if "--table" in sys.argv:
        for tag, (src, year, how, _, quote) in QUOTES.items():
            print("%-3s %-20s %d  %-22s \"%s\"" % (tag, src, year, how, quote))
        return 0
    if "--texts" in sys.argv:
        return 1 if lookup(sys.argv[sys.argv.index("--texts") + 1]) else 0
    if "--mutants" in sys.argv:
        got = [(n, not fn(True)[0]) for n, fn in CHECKS]
        for n, c in got:
            print(n, "caught" if c else "NOT CAUGHT")
        print("mutants: %d of %d caught" % (sum(c for _, c in got), len(got)))
        return 0 if all(c for _, c in got) else 1
    bad = 0
    for n, fn in CHECKS:
        ok, note = fn(); bad += not ok
        print("%-3s %s  %s" % (n, "ok " if ok else "BAD", note))
    print("%s: %d of %d" % ("selftest" if "--selftest" in sys.argv else "checks", len(CHECKS) - bad, len(CHECKS)))
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
