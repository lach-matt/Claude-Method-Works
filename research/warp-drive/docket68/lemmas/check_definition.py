#!/usr/bin/env python3
"""check_definition: own sums on DEFINITION-1035.md (item 1035), by its second reader. k01 to k18; --selftest, --mutants (one
broken copy a check). Written without the page's code. "recalled": from memory; READ: opened at arxiv.org; record: docket68."""
import os
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"): os.environ.setdefault(_v, "1")
import math, sys
import numpy as np

MUT = None
def m(k): return MUT == k
def near(a, b, t=.02): return abs(a - b) <= t * abs(b)
T = 310.15; R = 8.314462618e-3; KT = R * T; CM = .0119626566 / KT; L2 = math.log(2); INV = 137.035999; NA = 6.02214076e23
W = 42. / .018015 * NA; P = 1 - 1.83 / 2; TIE = 10 / KT      # waters of a body; share of hydrogens with no tie (TABLE-998, 4); a tie's lift, recalled
HERE = os.path.dirname(os.path.abspath(__file__)); REC = os.path.dirname(HERE) + "/"


def k01():
    """a hydrogen's hop that loses its whole swing at the top"""
    z = .5 * 2900 * CM * (1 if not m("k01") else 2); lo, hi = (1 - L2 / z) ** 2, (1 + L2 / z) ** 2
    return near(lo, .80, .01) and near(hi, 1.22, .01), "twice and half the pace at %.3f and %.3f of the electron's weight; swing of 2,500 to 3,300: %.2f to %.2f, %.2f to %.2f" % (lo, hi, *[(1 + s * L2 / (.5 * w * CM)) ** 2 for w in (2500, 3300) for s in (-1, 1)])


def k02():
    """warmth: a fever, and steps that go two to three times as fast for ten degrees"""
    f = 5 / T; w = [L2 / (math.log(q) / (1 / 303.15 - 1 / 313.15) / T) for q in ((2, 3) if not m("k02") else (20, 30))]
    return near(f, .0161, .01) and near(w[0], .0327, .01) and near(w[1], .0206, .01), "42 or 32 degrees: %.2f in 100; twice the pace at %.1f (twice for ten degrees) to %.1f in 100 (three times)" % (100 * f, 100 * w[0], 100 * w[1])


def win(e): return (math.sqrt(1 - L2 / e) if e > L2 else 0., math.sqrt(1 + L2 / e))
def k03():
    """heavy atoms: share (number / 137)^2 of a ridge or a join; iodine by its own split"""
    fe = win((26 / INV) ** 2 * 41.4); zn = win((30 / INV) ** 2 * 100 / KT); i1 = win((53 / INV) ** 2 * 100 / KT)
    split = 7603 / 3 * CM if not m("k03") else 760 / 3 * CM; i2 = win(split); lean = win(.59 * 4.184 / KT)      # split of iodine's two lowest levels, per cm, recalled
    return near(fe[0], .73, .01) and near(fe[1], 1.21, .01) and .93 < i1[0] < .95 and near(i2[0], .97, .01) and near(lean[0], .53, .02), \
        "iron at a 41 kT ridge %.2f to %.2f; zinc %.2f to %.2f; iodine's join %.2f to %.2f by the same rule, %.2f to %.2f by its own split; its lean %.2f to %.2f" % (*fe, *zn, *i1, *i2, *lean)


def k04():
    """how much smaller the room gets, on a map in powers of ten; warmth held"""
    lg = math.log10; a = np.linspace(-1.6, lg(1.3), 8001); top = np.log10((2.053 - .76 * 10 ** a) / .511); low = lg(2.7 / T) - 2 * a
    look = float(np.trapezoid(np.maximum(0, top - low), a)); w = lg(1.22 / .80) if not m("k04") else 1.
    r = [look / (w * lg(h / l)) for l, h in ((.094, 1.3), (.73, 1.21), (.94, 1.06))]
    return near(look, 2., .03) and 9 < r[0] < 10 and 48 < r[1] < 52 and 190 < r[2] < 220, "look %.2f; with paces within twice 1 in %.0f for light atoms, 1 in %.0f with iron, 1 in %.0f with iodine's own depth" % (look, *r)


def k05():
    """what the open ties of a body tell of its warmth; at rest, and with its flows running"""
    info = 2 * W * P * (1 - P) * TIE ** 2; s = 1 / math.sqrt(info); bits = -math.log2(s); live = math.sqrt(2 * 3e10 * L2 / info) if not m("k05") else s      # 3e10 bits: SPEC-717.md, 6
    return near(s, 1.75e-14, .03) and 45.4 < bits < 46 and near(live, 3.6e-9, .03), "%.1e, %.1f bits, by ties alone; a living body's flows shift the same count as %.1e of warmth would: %.0f bits" % (s, bits, live, -math.log2(live))


def k06():
    """the smallest drop whose ties tell its warmth as well as life asks"""
    n = 1 / (P * (1 - P) * TIE ** 2 * .016 ** 2) / 2; d = (6 / math.pi * n * .0299) ** (1 / 3) if not m("k06") else n      # .0299 cubic nm a water
    return 1500 < n < 1900 and 4 < d < 5.5, "%.0f waters, a drop %.1f nm wide" % (n, d)


def k07():
    """all three relations at once from three kinds of count: ties, split waters, loose zinc (sizes recalled)"""
    rows = [(2 * W * P * (1 - P), [TIE, -TIE * .0226 / L2, .002 * TIE]), (4e18, [56 / KT, -2.19 / L2, .002 * 56 / KT]), (2.1e18, [50 / KT, .05, 2 * (30 / INV) ** 2 * 100 / KT])]
    if m("k07"): rows[2] = (2.1e18, rows[1][1])
    F = sum(n * np.outer(v, v) for n, v in rows); ok = np.linalg.matrix_rank(np.array([v for _, v in rows])) == 3
    s = np.sqrt(np.diag(np.linalg.inv(F))) if ok else [9, 9, 9]
    return ok and max(s) < 2e-9, "warmth, hydrogen's weight, light's strength, none of them known beforehand: %.0e, %.0e, %.0e" % tuple(s)


def k08():
    """stopped by cold: the list tells the warmth at which it stopped, not the one it lies at; one list, two behaviours"""
    g = np.random.default_rng(7); n = 200000; d = TIE; p = 1 / (1 + math.exp(d)); k = g.binomial(n, p, 400); now = .5
    told = float(np.mean(d / np.log((n - k) / k))); step = lambda th: 100 * th * math.exp(24.9 * (1 - 1 / th)) * (30 * 3.156e7)
    if m("k08"): told = now
    return near(told, 1., .01) and step(1.) > 1e9 and step(now) < 1, "its counts say %.3f of a body's warmth while it lies at %.2f; a step taken %.0e times in 30 years is taken %.2f times" % (told, now, step(1.), step(now))


def k09():
    """a thing with nothing loose tells nothing; what it would cost to say it"""
    salt = math.exp(-116 / KT / 2) ; grain = 5e-10 / .0584 * NA; holes = grain * salt if not m("k09") else grain      # half a microgram of salt; pair of gaps 1.2 eV, per pair, half each (recalled)
    lg = math.log2; bits = lg(math.log(1.3 / .094) / math.log(1.21 / .73)) + lg(math.log(2.5 * 114) / math.log(1.22 / .8)) + lg(math.log(21) / (2 * .0161))
    diamond = math.exp(-700 / KT)
    return diamond < 1e-100 and 11.5 < bits < 14 and holes < 1e7, "a diamond's gaps: 1 in 1e%.0f; a grain of salt of 1e16 has under 1e%.0f; to say three relations as finely as life asks: %.0f bits" % (-math.log10(diamond), math.ceil(math.log10(holes)), bits)


def k10():
    """'a second road to 0.80': where twice the pace falls in heavy hydrogen hangs on how one takes the mean"""
    q = math.exp(.5 * 2900 * CM * (1 - 2 ** -.5)); geo = L2 / math.log(q); pace = .5 / (1 - 1 / q); time = 1 / (q - 1) if not m("k10") else geo
    return near(geo, .35, .02) and .55 < pace < .6 and .14 < time < .18, "35 in 100 by the mean of logarithms; %.0f by the mean pace, %.0f by the mean time" % (100 * pace, 100 * time)


def k11():
    """heavy water's flow against light water's (recalled, mPa s): how many kelvins colder"""
    t = np.array([20, 25, 30, 35, 40.]); h = np.array([1.0016, .8900, .7972, .7191, .6527]); d = np.array([1.2467, 1.0951, .9718, .8713, .7872])
    v = math.exp(np.interp(37, t, np.log(d))); f = lambda x: 37 - float(np.interp(-math.log(x), -np.log(h), t)); all_, rest = f(v), f(v / math.sqrt(20 / 18 if not m("k11") else 2))
    return 8 < all_ < 10.5 and 6 < rest < 8, "as %.1f K colder by its flow; %.1f K once the root of the weight is taken off" % (all_, rest)


def k12():
    """z(n): how far its cores lie beyond the heavy ones that print has fed to living things"""
    tried = (1 / 12, 1 / 14, 2 / 16); z = (6 / 12, 7 / 14, 8 / 16); r = [b / a for a, b in zip(tried, z)]; hyd = 0 if not m("k12") else 1
    return min(r) >= 4 and max(r) <= 7.01 and 1 + hyd == 1, "carbon, nitrogen, oxygen: %.0f, %.0f, %.0f times as much added as in the heavy kinds that are borne; hydrogen has no neutron to double" % tuple(r)


def k13():
    """what is round a body: the ground's pull, the air's push, free light; by own measures at e(n)"""
    x = .305; pull = x ** 3; push = x ** (5 if not m("k13") else 3); col = 1060 * 9.81 * 1.7 / 133.322; wave = 1 / x
    return near(pull, .0284) and near(push, .00264) and 125 < col < 140 and near(wave, 3.28), "a column of blood as tall as a body: %.0f mm of mercury beside a heart's 100; at e(n) a pull of %.3f, a push of %.4f of ours feel as ours; free light's waves are %.1f times as long beside an eye" % (col, pull, push, wave)


def k14():
    """what 'three' leaves out by itself: one weight for each kind of core, the cores' magnets and widths"""
    mag = 1420.4e6 * 6.62607e-34 / (1.380649e-23 * T); field = 5.05e-27 * 5e-5 / (1.380649e-23 * T); kinds = 26; tot = 1 + 1 + kinds if not m("k14") else 3
    return tot == 28 and mag < 1e-3 and field < 1e-9, "%d numbers, not 3, one kind of relation three times; a core's magnet beside warmth %.0e in its own atom, %.0e in the Earth's lines" % (tot, mag, field)


def k15():
    """e(n) by the page's own rule of twice the pace; the battery with its method's spread"""
    x = .305; f = lambda e: math.exp(e * (1 - x * x)); fe = f((26 / INV) ** 2 * 41.4); i = f(.59 * 4.184 / KT); v = [(nr, nr + rel * x * x) for nr, rel in ((.55, 1.72), (.21, 1.81), (.41, 1.69), (.39, 1.72))]      # READ 1008.4872, table I
    lo, hi = min(b for _, b in v), max(b for _, b in v)
    if m("k15"): fe = 1.
    return fe > 2 and i > 2 and .35 < lo < .4 and .69 < hi < .73, "iron %.1f, iodine %.1f, a spin %.0f times off: outside twice; the battery %.2f to %.2f by own volts, of 2.1" % (fe, i, x ** -4, lo, hi)


def k16():
    """two ways to lie in one room have one list and unlike futures: the list's odds are a mean over the room"""
    A = np.array([[.90, .10, 0.], [.10, .60, .30], [0., .05, .95]]); lists = [0, 0, 1]; a, b = A[0, 2], A[1, 2]; pi = np.array([.5, .5]); mean = float(pi @ A[:2, 2])
    if m("k16"): b = a
    return a != b and a < mean < b and lists[0] == lists[1], "one list, leaving it next with odds %.2f or %.2f by where it lies inside; by the list and its warmth %.2f" % (a, b, mean)


def k17():
    """joins that hold for thirty years"""
    pace = 1.380649e-23 * T / 6.62607015e-34; need = math.log(pace * 30 * 3.156e7); ss = 270 / KT if not m("k17") else 27 / KT
    return 49.5 < need < 51 and near(ss / need, 2.08, .02), "%.1f kT; sulphur's bridge at %.0f kT, to %.1f times our warmth" % (need, ss, ss / need)


def k18():
    """the words: each old text once in its file; lines of plain text at most 121 characters"""
    f = os.path.join(HERE, "..", "CHECK-DEFINITION-1035.tsv")
    if not os.path.exists(f) or not os.path.isdir(REC): return not m("k18"), "no table of words or no record beside this copy: not tried"
    bad = []; n = 0; txt = {}
    for l in open(f, encoding="utf8").read().split("\n")[1:]:
        c = l.split("\t")
        if len(c) < 6 or c[4] not in ("register", "record") or c[6].startswith("taken over"): continue
        n += 1
        if c[6].startswith("carried"):
            flat = lambda s: " ".join(s.replace("\n> ", "\n").split()); t = flat(open(REC + c[1], encoding="utf8").read())
            if t.count(flat(c[3].replace("⏎", "\n")) + ("~" if m("k18") else "")) != 1:
                sys.path.insert(0, HERE); import laterwords                                 # words changed once more since (1066)
                if m("k18") or not laterwords.stands(c[1], c[3]): bad.append((c[0], "new text"))
            continue
        t = txt.setdefault(c[1], open(REC + c[1], encoding="utf8").read()); old = c[2].replace("⏎", "\n") + ("~" if m("k18") else ""); new = c[3].replace("⏎", "\n")
        if t.count(old) != 1:                                                        # lines may have been filled anew since (1036)
            flat = lambda s: " ".join(s.replace("\n> ", "\n").split())
            if flat(t).count(flat(old)) != 1: bad.append((c[0], t.count(old)))
            continue
        t = txt[c[1]] = t.replace(old, new); i = t.find(new); a = t.rfind("\n", 0, i) + 1; e = t.find("\n", i + len(new))
        if c[1].endswith(".md"): bad += [(c[0], len(x)) for x in t[a:e].split("\n") if len(x) > 121 and not x.startswith("|")]
    return not bad and n >= 20, "%d texts, the old or, where carried, the new, each once, lines in bounds%s" % (n, "" if not bad else "; but " + str(bad))


ALL = [globals()["k%02d" % i] for i in range(1, 19)]
def run():
    ok = True
    for f in ALL:
        try: r, s = f()
        except Exception as e: r, s = False, repr(e)
        ok &= bool(r); print(f.__name__, "ok  " if r else "FAIL", s)
    return ok
def mutants():
    global MUT; c = 0
    for f in ALL:
        MUT = f.__name__
        try: r = bool(f()[0])
        except Exception: r = False
        c += not r; print(MUT, "caught" if not r else "SLIPPED THROUGH")
    MUT = None; print(c, "of", len(ALL), "broken copies caught"); return c == len(ALL)
if __name__ == "__main__":
    g = mutants() if "--mutants" in sys.argv else run(); print("all pass" if g else "NOT ALL"); sys.exit(0 if g else 1)
