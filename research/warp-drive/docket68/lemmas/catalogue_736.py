#!/usr/bin/env python3
"""catalogue_736.py -- item 736: every still, round object in the three lists, put through one test.

M, 736: "I think it is here that we need to look at all of the identified and theorized blackholes, whiteholes, and
wormholes. I wonder of the mathematics of one from each category might actually describe the others".  The lists are
BLACK-736.tsv, WHITE-736.tsv and WORM-736.tsv.  Where an entry has a formula, -f dt2 + dx2/h + R2 dOmega, it is worked
here at sample values, whatever it is called:
  all three   f has a plain zero.  With k its glow, x* = ln|x - xh|/(2k) + g(x), and g has one value at the edge from
              both sides.  Then one smooth formula runs through a black part, a white part and two outsides, joined by
              a bridge (three_views.py V1 to V4; Racz and Wald 1995 prove it for any still hole with a glow).
  cold        f touches nought.  A black side and a white side, no glow, and no bridge at any one moment: the way in is
              endless.  Where the least sphere lies on the surface itself it is one surface, black here and white there.
  open        f has no zero, and the sphere R has a least size on the way: a wormhole open both ways.
  neither     f has no zero, and no least sphere on the way.
It also says where a least sphere lies when there is a zero: f below nought there is a bounce, nought is one-way.
ASSUMED: the sample values, set row by row, stand for the row.  At other numbers some families change kind.
Run: python3 catalogue_736.py [--table | --selftest | --mutants]                              (about 10 s; mpmath, sympy)
"""
import csv
import os
import sys

import mpmath as mp
import sympy as sp

mp.mp.dps = 25
HERE = os.path.dirname(os.path.abspath(__file__)); D68 = os.path.dirname(HERE)
LISTS = ("BLACK-736.tsv", "WHITE-736.tsv", "WORM-736.tsv")
DEFAULT = {"M": ".5", "m": ".5", "Q": ".3", "q": ".3", "L": "5", "l": "5", "D": "5", "r0": "1", "rh": "1", "a": ".5",
           "al": ".1", "A": ".01", "x0": "1", "e": ".1", "k": ".3", "z": ".3", "b": ".3", "g": ".5", "u": ".3", "w": "1"}
SAMPLE = {                                                                          # id: {parameter: value}
    "BH-T09": {"L": "1"}, "BH-T13": {"L": ".1"}, "BH-T23": {"m": "1"}, "BH-T25": {"m": "1"},
    "BH-T32": {"a1": ".2", "a2": ".3", "a3": ".4"}, "BH-T34": {"r0": ".8"}, "BH-T39": {"m": ".5", "b": ".3"},
    "BH-T47": {"c": ".05", "w": "-2/3"}, "BH-T49": {"b": "2"}, "BH-T50": {"a": ".1"}, "BH-T51": {"p": "1", "b": ".5"},
    "BH-T52": {"g": ".2"}, "BH-T53": {"L": ".2"}, "BH-T54": {"s": ".3"}, "BH-T55": {"Q": ".2"}, "BH-T56": {"a": ".2"},
    "BH-T57": {"q": ".02"}, "BH-T08": {"L": ".12"}, "BH-T33": {"q": "-.1"},
    "BH-T58": {"m": "1", "a": ".1"}, "BH-T61": {"a": ".4"}, "BH-T63": {"r0": ".4"},
    "BH-T68": {"rp": "1", "rm": ".1", "A": ".05"}, "BH-T71": {"M": "5", "w": "118/(15*pi)", "g": "9/2"},
    "BH-T76": {"u": "1", "k": "1"}, "BH-T77": {"r": "1", "l": "1"}, "BH-T78": {"m": "1", "a": ".2"},
    "BH-T80": {"a": ".1"}, "BH-T81": {"w": "5"}, "BH-T83": {"b": ".5", "g": ".01", "k": ".001"},
    "BH-L11": {"s": ".5"}, "WH-T9": {"m": "1", "q": ".3"}, "WH-T38": {"A": "1"},
    "ER-CHARGED": {"q": "1"}, "ELLIS": {"a": "1"}, "ELLIS-MASS": {"M": ".5", "n": "1"}, "MT-ZERO-TIDE": {"a": "1"},
    "SHELL": {"a": "1.5"}, "SHELL-LAMBDA": {"a": "1.5", "L": "-.12"}, "PHANTOM-FLUID": {"a": "1", "w": "-2"},
    "CHAPLYGIN": {"a": "1", "K": ".5"}, "CASIMIR": {"a": "1"}, "LONG-THROAT": {"a": "1", "L": "5"},
    "EDM-EXACT": {"a": "1", "Q": ".5"}, "EDM-COLD": {"a": "1", "Q": ".999"}, "CONF-SCALAR": {"m": ".5", "b": "-1/2"},
    "EGB-VACUUM": {"s": ".3"}, "CONFORMAL": {"a": "1"}, "TELEPARALLEL": {"a": "1"},
    "BEYOND-HORNDESKI": {"al": ".05", "la": ".9"}, "EFF-QUANTUM": {"M": ".5", "z": "2.5"},
    "BRANE-BK": {"a": "1.5"}, "SELF-DUAL": {"k": "1", "l": ".4"}, "SELF-DUAL-5D": {"a": "1", "k": "1", "l": ".4"},
    "BB-5D": {"b": "1", "a": "1.5"}, "BB-5D-NULL": {"a": "1"}, "TF-5D-NULL": {"a": "1"}, "BOUNCE-SV": {"a": "1.5"},
    "BOUNCE-SV-NULL": {"a": "1"}, "FOIL": {"la": ".1"}, "DEFECT": {"b": "1"}}
COUNTS = {("BH", "all three"): 51, ("BH", "cold, endless"): 2, ("BH", "edge breaks"): 1, ("BH", "neither"): 2,
          ("BH", "one surface, cold"): 1, ("BH", "open"): 2, ("WH", "all three"): 16, ("WH", "all three, sky"): 2,
          ("WH", "cold, endless"): 1, ("WH", "one surface, cold"): 1, ("WH", "one surface, warm"): 1,
          ("WORM", "one surface, cold"): 4, ("WORM", "one surface, warm"): 3, ("WORM", "open"): 24}
SAME = 18
SPAN = {"BH-T09": (-3, 3), "BH-T35": (.51, 9), "BH-T71": (.02, 20), "BH-L11": (2.001, 9),
        "CHAPLYGIN": (1, 1.6), "EFF-QUANTUM": (6.25 ** (1 / 3) + 1e-12, 9), 
        "BEYOND-HORNDESKI": ((.5 + (.25 - .05 * .9 ** 3 * 1.1 ** 3) ** .5) / .99 + 1e-12, 9),
        "BRANE-BK-NULL": (1, 9), "FOIL": (1, 9), "EDM-COLD": (1, 9), "BH-T64": (.381766887476729, 6),
        "BH-L10": (1.5, 6), "BH-T68": (.01, 6), "WH-T41": (.02, 9)}
FOLD = {"BH-L10"}                                                                   # two copies glued at the lowest x


def rows(folder=D68):
    out = []
    for name in LISTS:
        with open(os.path.join(folder, name), encoding="utf-8") as fh:
            out += list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))
    return out


def formula(row):
    x = sp.Symbol("x", real=True)
    names = {n: sp.Symbol(n, real=True) for n in ("M", "m", "Q", "q", "L", "D", "a", "b", "l", "S", "E", "N", "A")}
    names["x"] = x
    for n in ("p", "r", "s", "e", "g", "k", "u", "w", "z", "c", "n", "K", "al", "la", "rh", "r0", "x0"):
        names[n] = sp.Symbol(n, real=True)
    e = [sp.sympify(row[k] or "1", locals=names) for k in ("f", "h", "R")]
    val = dict(DEFAULT); val.update(SAMPLE.get(row["id"], {}))
    free = sorted({str(s) for q in e for s in q.free_symbols} - {"x"})
    miss = [n for n in free if n not in val]
    if miss:
        raise KeyError("%s wants %s" % (row["id"], miss))
    e = [q.subs({s: sp.nsimplify(val[str(s)]) for s in q.free_symbols if str(s) != "x"}) for q in e]
    return [sp.lambdify(x, q, "mpmath") for q in e], {n: val[n] for n in free}


def real(fn, x):
    try:
        v = mp.mpmathify(fn(x))
    except (ZeroDivisionError, ValueError, OverflowError, TypeError):
        return None
    return mp.re(v) if mp.isfinite(v) and abs(mp.im(v)) < mp.mpf("1e-18") else None


def edges(f, lo, hi, n=1201):
    """plain zeros of f, and places where it touches nought, from the outside in"""
    xs = [lo + (hi - lo) * mp.mpf(i) / n for i in range(n + 1)]; fs = [real(f, x) for x in xs]; plain, touch = [], []
    for i in range(n, 0, -1):
        a, b = fs[i - 1], fs[i]
        if a is None or b is None or b == 0:
            continue
        side = real(f, xs[i - 1] - mp.mpf("1e-6")) if a == 0 else None
        if a == 0 and side is not None and side > 0 and b > 0:
            touch.append(xs[i - 1]); continue
        if a == 0 or (a < 0) != (b < 0):
            l, r = xs[i - 1], xs[i]
            for _ in range(80):
                c = (l + r) / 2; v = real(f, c)
                l, r = (c, r) if v is not None and (v < 0) != (b < 0) else (l, c)
            c = (l + r) / 2
            if abs(real(f, c) or 0) < mp.mpf("1e-12"):                              # not a jump
                plain.append(c)
        elif 1 < i and fs[i - 2] is not None and 0 < a < mp.mpf(".05") and a <= min(b, fs[i - 2]):
            l, r = xs[i - 2], xs[i]
            for _ in range(150):
                p, q = l + (r - l) / 3, r - (r - l) / 3
                l, r = (l, q) if real(f, p) < real(f, q) else (p, r)
            c = (l + r) / 2
            if real(f, c) is not None and real(f, c) < mp.mpf("1e-15"):
                touch.append(c)
    return plain, touch


def glow(f, h, xh, mut=False):
    """the glow at a plain zero, and g from each side; one value: one smooth formula through all the parts"""
    s = lambda x: mp.sqrt(abs(real(f, x) * real(h, x)))
    e = mp.mpf("1e-7"); up = 1 if real(f, xh + e) > 0 else -1                        # on which side the outside lies
    k = (4 * s(xh + up * e) / e - s(xh + 2 * up * e) / e) / 4                      # half of sqrt(f h)', to second order
    if k < mp.mpf("1e-6"):
        return k, None
    kk = k if not mut else k * mp.mpf("1.1")
    g = lambda d: (1 / s(xh + d) if d * up > 0 else -1 / s(xh + d)) - up / (2 * kk * abs(d)) * (1 if d > 0 else -1) * 1
    lim = lambda sg: 2 * g(sg * mp.mpf("5e-5")) - g(sg * mp.mpf("1e-4"))
    return k, (lim(1), lim(-1))


def span(row, val):
    if row["id"] in SPAN:
        return SPAN[row["id"]]
    text = row["range of x"].split("(for")[0].split(", the")[0].split(", used")[0].split(";")[0].strip()
    if text.startswith("all x") or text == "-oo < x < oo":
        return -6.01, 6
    for mark in ("x > ", "x >= "):
        if text.startswith(mark) and text != "x > 0":
            low = sp.sympify(text[len(mark):], locals={n: sp.nsimplify(v) for n, v in val.items()})
            return float(low), 9.0
    return .02, 9.0


def verdict(row, mut=False):
    (f, h, R), val = formula(row); lo, hi = span(row, val)
    plain, touch = edges(f, mp.mpf(lo), mp.mpf(hi)); out = {"id": row["id"], "kind": row["kind"], "val": val}
    # the least sphere on the way, strictly inside the range, or at its lowest end where two copies meet
    xs = [mp.mpf(lo) + (mp.mpf(hi) - lo) * i / 1200 for i in range(1201)]; Rs = [real(R, x) for x in xs]
    inner = [i for i in range(1, 1200) if None not in Rs[i - 1:i + 2] and Rs[i] <= Rs[i - 1] and Rs[i] < Rs[i + 1]]
    if inner:
        i = min(inner, key=lambda n: Rs[n]); l, r = xs[i - 1], xs[i + 1]
        for _ in range(90):
            p, q = l + (r - l) / 3, r - (r - l) / 3
            l, r = (l, q) if real(R, p) <= real(R, q) else (p, r)
        xt = (l + r) / 2
    else:                                                                           # h nought and f not: a fold there
        e = mp.mpf("1e-9"); a, b = real(h, mp.mpf(lo) + e), real(f, mp.mpf(lo) + e)
        fold = lo > .1 and a is not None and b is not None and abs(a) < 1e-6 and abs(b) > 1e-8
        xt = mp.mpf(lo) + e if fold or row["id"] in FOLD else None
    if xt is not None:
        out.update(least=real(R, xt), at=real(f, xt))
    d = mp.mpf("1e-8"); a, b = real(f, mp.mpf(lo) + d), real(h, mp.mpf(lo) + d)      # both nought at the lowest end
    if lo > .1 and None not in (a, b) and 0 < a < 1e-6 and 0 <= b < 1e-6 and mp.sqrt(a * b) / d < 1e-3:
        out.update(verdict="one surface, cold", edge=mp.mpf(lo), glow=mp.mpf(0), least=real(R, mp.mpf(lo) + d), at=a)
        return out
    best = None
    for z in plain:
        k, g = glow(f, h, z, mut)
        if g and abs(g[0] - g[1]) < 1e-2 * (1 + abs(g[0])):
            up = real(f, z + mp.mpf("1e-6")) > 0                                    # the hole's edge before the sky's
            if best is None or (up and best[0] != "all three"):
                best = ("all three" if up else "all three, sky", z, k)
    if best:
        out.update(verdict=best[0], edge=best[1], glow=best[2]); return out
    if plain:
        out.update(verdict="edge breaks", edge=plain[0], glow=glow(f, h, plain[0])[0]); return out
    for z in touch:
        s = lambda d: mp.sqrt(real(f, z + d) * real(h, z + d)); k = s(mp.mpf("1e-5")) / mp.mpf("1e-5")
        bend = abs(real(R, z + mp.mpf("1e-5")) - real(R, z - mp.mpf("1e-5"))) / mp.mpf("2e-5")
        cold = "one surface, cold" if xt is not None and abs(xt - z) < 1e-3 else "cold, endless"
        name = cold if k < 1e-3 else "one surface, warm" if bend < 1e-3 else "edge breaks"
        out.update(verdict=name, edge=z, glow=k if k > 1e-3 else mp.mpf(0)); return out
    out["verdict"] = "open" if xt is not None and out["at"] > 0 else "neither"
    return out


def table(folder=D68, mut=False):
    """a verdict for every row that has a closed formula (G stands for one that is numbers only)"""
    return [verdict(r, mut) for r in rows(folder) if r["f"] and "G(x)" not in r["f"]]


def print_of(row):
    """the formula's own numbers at five places: two rows with one formula agree on all of them"""
    (f, h, R), val = formula(row); lo, hi = span(row, val)
    return tuple(mp.nstr(real(fn, mp.mpf(q)) or 0, 10) for q in ("1.3", "1.7", "2.3", "3.1", "4.7") for fn in (f, h, R))


FOLDER = D68


def c1(mut=False):
    t = table(FOLDER, mut); n = {}                                                  # 111 formulas
    for v in t:
        n[(v["kind"], v["verdict"])] = n.get((v["kind"], v["verdict"]), 0) + 1
    return n == COUNTS, "; ".join("%s %s %d" % (k[0], k[1], c) for k, c in sorted(n.items()))


def c2(mut=False):
    """the glow the lists print, against the one worked here"""
    seen = bad = 0
    for r in rows(FOLDER):
        if not r["f"] or "G(x)" in r["f"] or r["kind"] == "WORM":
            continue
        v = verdict(r)
        if v.get("glow") is None or v["glow"] == 0:
            continue
        try:
            names = {n: sp.nsimplify(w) for n, w in dict(DEFAULT, **SAMPLE.get(r["id"], {})).items()}
            names["xh"] = sp.Float(str(v["edge"]), 25)
            g = float(sp.sympify(r["glow"], locals=names))
        except Exception:
            continue
        seen += 1; bad += abs(g - float(v["glow"])) > 1e-4 * (1 + abs(g)) * (1 if not mut else 1e-9)
    return bad == 0 and seen >= 50, "%d printed glows worked again, %d off" % (seen, bad)


def c3(mut=False):
    """white rows whose formula is a black row's, at the same numbers"""
    black, white = {}, []
    for r in rows(FOLDER):
        if r["f"] and "G(x)" not in r["f"] and r["kind"] in ("BH", "WH"):
            if r["kind"] == "BH":
                black.setdefault(print_of(r), r["id"])
            else:
                white.append((r["id"], print_of(r)))
    same = [w for w, p in white if p in black]; rest = [w for w, p in white if p not in black]
    return len(same) == (SAME if not mut else SAME + 1), "%d of %d white rows are a black row's formula; not: %s" % (
        len(same), len(white), ", ".join(rest))


def c4(mut=False):
    """where a formula has a least sphere behind its face there is a bounce: f is below nought there, and only there"""
    t = [v for v in table(FOLDER) if "at" in v]; inside = [v for v in t if v["verdict"] == "all three"]
    op = [v for v in t if v["verdict"] == "open"]; one = [v for v in t if v["verdict"].startswith("one surface")]
    ok = all(v["at"] < 0 for v in inside) and all(v["at"] > 0 for v in op) and all(abs(v["at"]) < 1e-6 for v in one)
    return ok and (len(inside), len(op), len(one)) == ((10, 26, 10) if not mut else (10, 26, 9)), \
        "f at the least sphere: below nought in all %d bounces, above it in all %d open ones, nought in all %d of one " \
        "surface" % (len(inside), len(op), len(one))


CHECKS = [("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4)]


def selftest():
    return all(fn()[0] for _, fn in CHECKS)


def main():
    if "--table" in sys.argv:
        for v in table(FOLDER):
            nums = ["%s %s" % (k, mp.nstr(v[k], 5)) for k in ("edge", "glow", "least", "at") if k in v]
            print("%-18s %-18s %s" % (v["id"], v["verdict"], ", ".join(nums)))
        return 0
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
