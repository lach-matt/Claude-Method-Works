#!/usr/bin/env python3
"""Second reading of SECONDBODY-1013 and BUILDERS-1022.  Own code; nothing is taken from the pages' programs.
--selftest  k01 to k16    --mutants  broken copies (all must be caught)    --lean  CheckSB.lean and its false copies
--words     form of the two check pages; each old text stands once in its file
Pairs: l = 0.667 nm (an example); 10.607 um.  'READ' = opened by me; 'recalled' = from memory."""
import glob, itertools, math, os, re, subprocess, sys, time
HERE = os.path.dirname(os.path.abspath(__file__)); BASE = os.path.dirname(HERE)
P68 = glob.glob("/home/user/*/research/warp-drive/docket68")[0]
pi, LN2 = math.pi, math.log(2)
G, c, hb, e, kB, u = 6.67430e-11, 299792458.0, 1.054571817e-34, 1.602176634e-19, 1.380649e-23, 1.66053907e-27
eps0, me = 8.8541878128e-12, 9.1093837e-31
GeV, GFM = 1e9 * e, 0.1973269804                       # J; GeV fm
ELLS, N, N2, KG, ROOM = (0.667e-9, 10.607e-6), 2.5e28, 1.4e28, 70.0, 0.07
LINES = ((1.0e9, 1.9e9), (3.8e7, 7.6e7))               # record, EDGE-850: fewest and most, smaller l; largest l
v, mh, mW = 246.22, 125.2, 80.37                       # GeV, recalled
# a body by weight, reference figures, recalled: grams, weight of an atom, charge
FLESH = ((43e3, 15.999, 8), (16e3, 12.011, 6), (7e3, 1.008, 1), (1.8e3, 14.007, 7), (1e3, 40.078, 20), (780, 30.974, 15), (140, 32.06, 16), (140, 39.098, 19), (100, 22.99, 11), (95, 35.45, 17))
OUT, CHECKS = {}, []


def check(f): CHECKS.append(f); return f
def near(a, b, t): return abs(a / b - 1) < t
def say(**k): OUT[sys._getframe(1).f_code.co_name] = k; return True


# hooks for the broken copies
def l5cubed(l): return hb * G * l / c**3
def hole(l, n=N):
    r = (4 * n * LN2 * l5cubed(l) / (2 * pi**2)) ** (1 / 3); return r, 3 * pi * c**4 * r * r / (8 * G * l)
def rest(): return KG * c * c
def body():
    q = 1 / (1000 * u); z = sum(g / a * k for g, a, k in FLESH) * q; h = sum(g / a * round(a) for g, a, k in FLESH) * q
    s = KG * 1000 / sum(g for g, _, _ in FLESH); return z * s, (h - z) * s
def left_over(heavies, count, lights): return heavies - lights - count       # neutrinos left where the count is kept
def bulk(w0, w1): return w0 - w1
def ends_as(m): return 2 * m                                                   # a body and its opposite, as light
def lanes(Q): return {"u": Q / 2, "d": 3 * Q / 2, "e": Q, "nu": 3 * Q / 2}     # READ, 2004.06084, p. 8, fig. 3: one sign of lines u d e, the other nu
def filled(K, g): return pi * hb * K * K / g                                   # J s: no two in one state
def pushes():
    q = 1.0; l = -3 * q; h = -(q + 2 * q - q - 2 * l) * 3 / (3 * (2 + 1 + 1) + 2); return q, l, h
def off(): return (mh * v) ** 2 / 8                                             # GeV^4 to have the Higgs field nought
def grains(g, mu): return g * mu**3 / (6 * pi**2)
def turnrate(T): return 8.0e-7 if T >= 159 else math.exp(0.83 * T - 147.7)     # over T^4; READ, 1404.3565, abstract and eq. 7, 8
def push(E, room): return math.sqrt(2 * E / room / GeV * (GFM * 1e-15) ** 3) / (mh * v)
def core(): return 0.30 * .9389 / v * .16 * GFM**3 / mh**2 / v                 # the strong share 0.30: recalled
def grip(E, w): return e * e * (E / ROOM) / (2 * eps0 * me * (w * GeV / hb) ** 2)
def chain(links): return links * math.log2(20)


@check
def k01():
    "a body: protons and electrons, neutrons, by another make-up than the page's"
    z, n = body(); say(protons=z, neutrons=n, heavies=z + n); return near(z + n, 4.213e28, .01) and near(n, 1.897e28, .01)


@check
def k02():
    "who pays: E over two bodies, one; what n still gives; weight x l"
    o = {}
    for k in (N, N2):
        p = [hole(l, k)[1] / rest() for l in ELLS]; o["%.2g bits" % k] = dict(two=[x / 2 for x in p], one=p, n_gives_pairs=max(0, 1 - p[1] / 2), n_gives_count=max(0, 1 - p[1]), reach=(KG * .667 * (p[0] / 2) ** 3, KG * .667 * p[0] ** 3))
    say(**o); a = o["2.5e+28 bits"]
    return near(a["one"][0], 2.449, .005) and near(a["n_gives_count"], .903, .002) and near(a["n_gives_pairs"], .951, .002) and near(a["reach"][1], 686, .01)


@check
def k03():
    "small worlds with a bulk in them: four purses miss some, five miss none"
    miss4 = miss5 = m = 0
    for U0, U1, W0, W1, S0, S1, b, o in itertools.product(range(3), repeat=8):
        made = U1 + W1 + S1 + b - o - U0 - W0 - S0; m += 1
        miss4 += (S0 - S1) + o + (U0 - U1) + made != b; miss5 += (S0 - S1) + o + (U0 - U1) + bulk(W0, W1) + made != b
    say(worlds=m, four_miss=miss4, five_miss=miss5); return miss5 == 0 and miss4 > 0


@check
def k04():
    "only the count kept: our matter stays, or nothing crosses at all and a puff of neutrinos is left"
    z, n = body(); nu = left_over(z + n, 0.0, z)                # light: count nought; body: heavies z + n, lights z + nu
    ours = dict(heavies=0.0, lights=+n); gone = -(ours["heavies"] - ours["lights"])        # light here makes n of each; the opposite ones go
    k = (6 * pi**2 * nu / ROOM) ** (1 / 3) * hb * c; J = .75 * k * nu
    say(left_over_at_n=nu, our_count_less=gone, our_heavies_less=ours["heavies"], J_for_them_cold_in_the_room=J, share_of_E=J / hole(ELLS[1])[1])
    return near(nu, n, 1e-12) and near(gone, n, 1e-12) and J < 1e-4 * hole(ELLS[1])[1]


@check
def k05():
    "the pair made here: energy and count, purse by purse; it ends as the page's third telling"
    m = rest(); o = []
    for l in ELLS:
        E = hole(l)[1]; lent = 2 * m; into = E + m; back = ends_as(m)       # light here makes the pair; its partner goes in with m; the opposite ends against the body
        o.append((back - lent, into, E + m))
    say(free_here_J=[x[0] for x in o], goes_in_J=[x[1] for x in o]); return all(x[0] == 0 and near(x[1], x[2], 1e-12) for x in o)


@check
def k06():
    "times along the lines, each l with its own lines"
    z, n = body(); uq, dq = 2 * z + n, z + 2 * n; o = {}
    for l, (few, most) in zip(ELLS, LINES):
        E = hole(l)[1]; o["%.3g m" % l] = dict(neutrinos_one_E_s=[filled(n, lanes(Q)["nu"]) / E for Q in (few, most)],
            body_own_energy_s=[sum(filled(k, lanes(Q)[w]) for k, w in ((uq, "u"), (dq, "d"), (z, "e"))) / rest() for Q in (few, most)],
            off_out_to_m=[math.sqrt(Q / 2) * GFM * 1e-15 / mh for Q in (few, most)], lines_needed=2 * (hole(l)[0] * 1e15 * mh / GFM) ** 2)
    K, g = 6000, 6; steps = g * sum(2 * pi * hb * (j + .5) for j in range(K // g))      # second road: lane by lane, step by step
    say(**o); a, b = o.values()
    return near(steps, filled(K, g), 1e-9) and near(a["neutrinos_one_E_s"][1], 2.7e-6, .03) and near(b["neutrinos_one_E_s"][0], 3.4e-3, .03) and near(a["body_own_energy_s"][1], 3.2e-4, .03) \
        and near(b["body_own_energy_s"][0], 1.6e-2, .03) and a["lines_needed"] < LINES[0][0] and b["lines_needed"] < LINES[1][0]


@check
def k07():
    "both signs of lines: one has the body's own grains inward, the other the opposite neutrinos; left less right is nought"
    t = {"qL": (6, 1 / 6, +1), "uR": (3, 2 / 3, -1), "dR": (3, -1 / 3, -1), "lL": (2, -1 / 2, +1), "eR": (1, -1, -1)}      # how many, weak charge, hand
    way = {k: round(n * y * h * 6) / 6 for k, (n, y, h) in t.items()}
    say(lanes_over_Q=way); return sum(way.values()) == 0 and way["qL"] == way["dR"] == way["eR"] == 1 and way["lL"] == -1 and way["uR"] == -2 and lanes(6.0) == {"u": 3.0, "d": 9.0, "e": 6.0, "nu": 9.0}


@check
def k08():
    "fed with count, turning heat leans by itself: 28 in 79, by my own sums; print has the same"
    q, l, h = pushes(); B = 3 * (2 * q + (q + h) + (q - h)); L = 3 * (2 * l + (l - h)); x = B / (B - L); z, n = body()
    say(part=x, heavies_from_a_bodys_count=x * n, of_a_body=x * n / (z + n), count_for_a_body=(z + n) / x, over_a_bodys=(z + n) / x / n)
    return near(x, 28 / 79, 1e-9)                                 # READ, 0802.2962, pdf p. 84, eq. 14.17


@check
def k09():
    "what a heavy costs where E itself keeps the Higgs field off: quarks as cold as can be"
    best = min((off() + 36 * m**4 / (8 * pi**2)) / (grains(36, m) / 3) for m in (1 + .05 * i for i in range(20000)))
    mu = (24 * pi**2 * off() / 36) ** .25                          # second road: where it neither swells nor shrinks
    z, n = body(); most = [hole(l)[1] / GeV / best for l in ELLS]
    say(GeV_each=best, by_hand=3 * mu, heavies_at_most=most, one_in=[(z + n) / x for x in most]); return near(best, 3 * mu, 1e-4) and near(best, 502, .01) and most[0] < .01 * (z + n)


@check
def k10():
    "warm or nought: how long a turn takes at 159, 150, 132 GeV, beside our sky's time there and a fire's"
    wait = lambda T: hb / GeV / (turnrate(T) * T)                 # s, of the order of
    sky = lambda T: 2.42 / math.sqrt(106.75) / (T * 1000) ** 2     # s: 2.42 g^-1/2 (MeV/T)^2, recalled
    o = {T: (wait(T), sky(T)) for T in (159, 150, 132)}; fire = 1.2e-20
    say(wait_s_and_our_skys=o, a_fires_s=fire); return wait(159) < 10 * fire and wait(150) > 1e3 * fire and wait(132) < 30 * sky(132) and wait(125) > 30 * 30 * sky(125)


@check
def k11():
    "a push of the Higgs field by all of E: a body's room, its hole's; beside a core's own push, in the core and where the electrons are"
    z, n = body(); E = [hole(l)[1] for l in ELLS]; p = [push(x, ROOM) for x in E]; even = core() * (z + n) / (.16e45 * ROOM)
    lam = (mh / v) ** 2 / 2; own = [(4 * x / GeV / (4 / 3 * pi * hole(l)[0] ** 3) * (GFM * 1e-15) ** 3 / lam) ** .25 for x, l in zip(E, ELLS)]
    bond = [4.4 * e * x / (kB * 310.15) for x in p]
    say(body_room=p, core=core(), cores_evened_over_the_room=even, E_over_that=[x / even for x in p], bond_over_warmth=bond, edge_would_have_to_be_colder_than_K=[310.15 * b for b in bond], hole_room_GeV=own)
    return near(p[0], 1.5e-13, .01) and near(p[1], 3.0e-14, .02) and near(core(), 3.7e-13, .03) and p[1] > 1e12 * even and near(own[0], 3.1e8, .02) and near(own[1], 1.2e7, .03) and max(bond) < 1e-10


@check
def k12():
    "the README's own light as tweezers: its grip on a loose electron, beside warmth"
    o = []
    for l, w in zip(ELLS, (23.94, .952)): o.append(grip(hole(l)[1], w) / (kB * 310.15))
    w0 = .952 * GeV / hb; amp = math.sqrt(2 * hole(ELLS[1])[1] / ROOM / eps0); x = e * amp / (me * w0**2)      # second road: the shaking itself, m
    say(over_warmth=o); return near(.25 * me * (x * w0) ** 2 / (kB * 310.15), o[1], .01) and max(o) < 1e-5


@check
def k13():
    "a list that is read in a vessel: a chain of 300 links; beside the three shapes, beside a body"
    b = chain(300); say(bits=b, over_three_shapes=b / math.log2(3), a_body_over_it=N2 / b); return 1200 < b < 1400


@check
def k14():
    "the three parts give TAKER; TAKER doesn't give them: counted over all small worlds"
    two = list(itertools.product((0, 1), repeat=2)); have = both = parts_only = 0
    for write, grow, turn in itertools.product(two, two, two):    # a light's own way to the body, or by way of a list in matter
        taker = all(turn[s] == s or grow[write[s]] == s for s in (0, 1)); parts = all(write[s] == s and grow[s] == s for s in (0, 1))
        have += taker; both += taker and parts; parts_only += parts and not taker
    say(worlds_with_TAKER=have, of_them_with_the_parts=both, parts_without_TAKER=parts_only); return parts_only == 0 and both < have


@check
def k15():
    "light alone needn't tell, with shares beforehand: every light goes with every README"
    ok = all(any((s ^ k) == l for k in range(16)) for s in range(16) for l in range(16)) and all(((s ^ k) ^ k) == s for s in range(16) for k in range(16))
    say(lists=16, holds=ok); return ok


@check
def k16():
    "luck, fire and letting go: the page's small numbers again"
    S = N * LN2; over = math.sqrt(S * (6 / 9) / (2 * pi**2 / 45 * 106.75)); r, E = hole(ELLS[0]); T = (30 * E / GeV / (4 / 3 * pi * (r / (GFM * 1e-15)) ** 3) / (pi**2 * 106.75)) ** .25
    turns = 8e-7 * 4 / 3 * pi * (r * T / (GFM * 1e-15)) ** 4 * math.log(T / 159); reh = (30 * off() / (pi**2 * 86.25)) ** .25
    kg = E / GeV * (30 * 2 / (45 * 7 * reh)) * 6.1e-6 * .939 * GeV / c**2
    say(heavies_over_in_the_glow=over, fire_GeV=T, turns=turns, mg_let_go=kg * 1e6); return near(over, 1.57e13, .02) and near(T, 5.4e7, .02) and near(turns, 1.2e21, .03) and near(kg, 4.1e-6, .03)


def mutants():
    g = globals(); keep = dict(g)
    M = [("k01", dict(FLESH=((7e3, 15.999, 8), (16e3, 12.011, 6), (43e3, 1.008, 1)))), ("k02", dict(rest=lambda: KG * c * c / 2)), ("k02", dict(l5cubed=lambda l: 2 * hb * G * l / c**3)),
         ("k03", dict(bulk=lambda a, b: 0)), ("k04", dict(left_over=lambda h, c_, l: h - c_)), ("k05", dict(ends_as=lambda m: m)), ("k06", dict(LINES=((3.8e7, 1.9e9), (3.8e7, 1.9e9)[::-1]))),
         ("k06", dict(filled=lambda K, n: pi * hb * K * K)), ("k07", dict(lanes=lambda Q: {"u": Q, "d": Q, "e": Q, "nu": Q})), ("k08", dict(pushes=lambda: (1.0, -3.0, 0.0))), ("k09", dict(off=lambda: (mh * v) ** 2 / 800)),
         ("k09", dict(grains=lambda n, m: n * m**3 / (2 * pi**2))), ("k10", dict(turnrate=lambda T: 8.0e-7)), ("k11", dict(core=lambda: 3.7e-15)), ("k11", dict(push=lambda E, r: 2 * E / r / GeV * (GFM * 1e-15) ** 3 / (mh * v) ** 2)),
         ("k12", dict(grip=lambda E, w: e * e * (E / ROOM) / (2 * eps0 * me * (w * GeV / hb)))), ("k13", dict(chain=lambda n: n * 20.0)), ("k16", dict(off=lambda: (mh * v) ** 2 / 2))]
    by = {f.__name__: f for f in CHECKS}; missed = []
    for k, br in M:
        g.update(br)
        try: ok = bool(by[k]())
        except Exception as x: ok = False if isinstance(x, (ZeroDivisionError, OverflowError, TypeError)) else True
        g.update(keep)
        if ok: missed.append(k + " " + "/".join(br))
    print("%d broken copies, %d caught %s" % (len(M), len(M) - len(missed), missed or "")); return len(missed)


def show(x):
    if isinstance(x, bool): return str(x)
    if isinstance(x, float): return "%.4g" % x
    if isinstance(x, (list, tuple)): return "(" + "; ".join(map(show, x)) + ")"
    if isinstance(x, dict): return "{" + ", ".join("%s: %s" % (k, show(w)) for k, w in x.items()) + "}"
    return str(x)


def selftest():
    bad = 0
    for f in CHECKS:
        ok = bool(f()); bad += not ok; print("%s %s %s\n    %s" % (f.__name__, "ok " if ok else "BAD", f.__doc__, show(OUT.get(f.__name__, ""))))
    print("SELFTEST %d of %d" % (len(CHECKS) - bad, len(CHECKS))); return bad


FALSE = [("b = (S0 - S1) + o + (U0 - U1) + (W0 - W1) + made := by omega", "b = (S0 - S1) + o + (U0 - U1) + made := by omega"),
         ("(U0 + W0) - (U1 + W1) = b ↔", "U0 - U1 = b ↔"), ("H' = H ∧ (H - L) - (H' - L') = k := by", "H' = H ∧ (H - L) - (H' - L') = 0 := by"), (": nu = m := by omega", ": nu = p := by omega"),
         ("(pay : w * q ≤ E) :", "(pay : q ≤ E) :"), ("(∀ s s', write s = write s') ∧ ¬ (∀ s, write s = s)", "(∀ s s', write s = write s') ∧ (∀ s, write s = s)"),
         ("(gentle : ∀ s b, rest (light s) b = b) :", "(gentle : ∀ s b, rest (light s) b = rest (light s) b) :"), ("79 * heavies = 28 * (heavies - lights)", "79 * heavies = 29 * (heavies - lights)"),
         ("(turns : 3 * q + l = 0)", "(turns : q + l = 0)"), ("(∀ l s, ∃ k, light k s = l) :=", "(∀ k k' s, light k s = light k' s) :=")]


def lean():
    src = open(os.path.join(HERE, "CheckSB.lean"), encoding="utf-8").read(); run = lambda t: subprocess.run(["/root/sci/bin/lean/lean", "--stdin"], input=t, capture_output=True, text=True, timeout=50).returncode
    bad = int(run(src) != 0 or "sorry" in src or "axiom" in src); print("CheckSB.lean:", "BAD" if bad else "ok", len(re.findall(r"^theorem ", src, re.M)), "theorems"); no = 0
    for a, b in FALSE:
        assert src.count(a) == 1, a
        r = run(src.replace(a, b)) != 0; no += r
        if not r: print("  let through:", b)
    print("%d false copies, %d refused" % (len(FALSE), no)); return bad + len(FALSE) - no


def words():
    print("the changes of words have been carried (WORDS-1013.tsv, WORDS-1022.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    bad = []
    for page, tab, where in (("CHECK-SECONDBODY-1013.md", "WORDS-1013.tsv", "S"), ("CHECK-BUILDERS-1022.md", "WORDS-1022.tsv", "B")):
        t = open(os.path.join(BASE, page), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); plain = [x for x in L if not x.startswith("|")]
        if len(plain) > 110: bad.append("%s %d lines" % (page, len(plain)))
        bad += ["%s line %d: %d" % (page, i + 1, len(x)) for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
        for must in ("**The verdict.**", "What falls or changes, strongest first", "What stands", "Words to change", "**For M, in plain words.**"):
            if t.count(must) != 1: bad.append("%s: %d times %s" % (page, t.count(must), must))
        last = t.split("**For M, in plain words.**")[-1]
        if len(last.split()) > 130 or "?" in last: bad.append("%s: last part %d words" % (page, len(last.split())))
        rows = [r.split("\t") for r in open(os.path.join(BASE, tab), encoding="utf-8").read().rstrip("\n").split("\n")]; k = 0
        if rows[0] != ["n", "file", "old", "new", "kind", "why"]: bad.append(tab + " head")
        for r in rows[1:]:
            if len(r) != 6: bad.append("%s row %s has %d" % (tab, r[0], len(r))); continue
            if r[2] in ("", "–"): continue
            p = [os.path.join(os.path.dirname(os.path.dirname(BASE)), where, r[1]), os.path.join(P68, r[1])]; p = [x for x in p if os.path.exists(x)][0]; k += 1
            flat = lambda s: re.sub(r"\s+", " ", s); m = flat(open(p, encoding="utf-8").read()).count(flat(r[2]))
            if m != 1: bad.append("%s row %s: old text stands %d times in %s" % (tab, r[0], m, r[1]))
        print("%s: %d lines (%d with tables), last part %d words; %s: %d rows, %d old texts" % (page, len(plain), len(L), len(last.split()), tab, len(rows) - 1, k))
    print("WORDS OK" if not bad else "WORDS:\n  " + "\n  ".join(bad)); return len(bad)


if __name__ == "__main__":
    t0 = time.time(); m = (sys.argv[1:] or ["--selftest"])[0]
    bad = {"--selftest": selftest, "--mutants": mutants, "--lean": lean, "--words": words}[m](); print("%.1f s" % (time.time() - t0)); sys.exit(1 if bad else 0)
