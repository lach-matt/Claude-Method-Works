#!/usr/bin/env python3
"""check_third_829.py -- second reader of what moved from the second edition of the one statement to the third (829).

Own code.  Of theirs it reads three data files and one page: warp_chain.json (third, and second), numbers_829.json,
STATEMENT-829.md.  It has its own reader of the little language, runs the trip step by step, and works the stroke (one
hole let go in a few clocks) by its own sum: the resting plane, the angle at which light leaves it, the tube in time.
Units: r = 1, light = 1, one plane's push = 1; P: the lines' count, b in the statement; D: the planes' distance.
exact: c1 to c6, on the file as written.  computed: c9.  estimate: c8 (the law's own pace, 2e18 clocks an e-fold, READ).
READ: O9's lines, 5.4e7 at b = 1 and largest depth, 73000 critical ones; the number 1.41.
Closed here: which partner, how shares are told apart, the reading at n.

  --selftest   c1 to c10, each has to come out as CHECK-THIRD-829.md says
  --mutants    each once more with one thing spoiled: it has to notice
  --edits      the changes asked for, old words -> new
The record's place: the variable DOCKET68, or the usual one."""
import json
import math
import os
import random
import re
import sys
import time

import numpy as np

sys.dont_write_bytecode = True
D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
DATA = os.path.join(D68, "lemmas", "data")
WORD = re.compile(r"\s*(\d+\.?\d*(?:e[+-]?\d+)?|\w+|\*\*|[<>=!]=|[-+*/()<>,])")


def load(*parts):
    with open(os.path.join(DATA, *parts), encoding="utf-8") as f:
        return json.load(f)


# ------------------------------------------------------------------------------------------ own reader of the language
class Reader:
    """text -> a function of the state.  From loosest to tightest: x if c else y; or; and; not; compare; + -; * /; **"""
    seen = {}

    def __new__(cls, text):
        if text not in cls.seen:
            me = object.__new__(cls)
            me.w, me.i = WORD.findall(text), 0
            cls.seen[text] = me.choice()
            if me.i != len(me.w):
                raise ValueError("can't read: " + text)
        return cls.seen[text]

    def at(self, *words):
        if self.i < len(self.w) and self.w[self.i] in words:
            self.i += 1
            return self.w[self.i - 1]

    def choice(self):
        a = self.either()
        if not self.at("if"):
            return a
        c = self.either()
        self.at("else")
        b = self.choice()
        return lambda s: a(s) if c(s) else b(s)

    def either(self):
        parts = [self.both()]
        while self.at("or"):
            parts.append(self.both())
        return parts[0] if len(parts) == 1 else lambda s: any(p(s) for p in parts)

    def both(self):
        parts = [self.no()]
        while self.at("and"):
            parts.append(self.no())
        return parts[0] if len(parts) == 1 else lambda s: all(p(s) for p in parts)

    def no(self):
        if self.at("not"):
            a = self.no()
            return lambda s: not a(s)
        a = self.sum()
        op = self.at("==", "<=", ">=", "<", ">")
        if not op:
            return a
        b = self.sum()

        def compare(s):
            x, y = a(s), b(s)
            if isinstance(x, bool) or isinstance(y, bool):
                return bool(x) == bool(y)
            if x is None or y is None:
                return False
            same = abs(x - y) <= 1e-6 * max(abs(x), abs(y))
            return same if op == "==" else (x < y and not same) if op == "<" else (x > y and not same) if op == ">" \
                else x < y or same if op == "<=" else x > y or same
        return compare

    def sum(self):
        a = self.times()
        while True:
            op = self.at("+", "-")
            if not op:
                return a
            a = (lambda p, q, k: lambda s: p(s) + k * q(s))(a, self.times(), 1 if op == "+" else -1)

    def times(self):
        a = self.power()
        while True:
            op = self.at("*", "/")
            if not op:
                return a
            a = (lambda p, q, k: lambda s: p(s) * q(s) if k == "*" else p(s) / q(s))(a, self.power(), op)

    def power(self):
        if self.at("-"):
            a = self.power()
            return lambda s: -a(s)
        a = self.atom()
        if self.at("**"):
            b = self.power()
            return lambda s: a(s) ** b(s)
        return a

    def atom(self):
        w = self.w[self.i]
        self.i += 1
        if w == "(":
            a = self.choice()
            self.at(")")
            return a
        if w == "min":
            self.at("(")
            a = [self.choice()]
            while self.at(","):
                a.append(self.choice())
            self.at(")")
            return lambda s: min(q(s) for q in a)
        if w[0].isdigit():
            v = float(w)
            return lambda s: v
        if w in ("yes", "no", "True", "False", "None"):
            v = None if w == "None" else w in ("yes", "True")
            return lambda s: v
        return lambda s: s[w]


names = lambda text: {w for w in WORD.findall(text) if w[0].isalpha()} - set(
    "and or not if else min yes no True False None".split())


class Trip:
    """one shape at one size and depth.  waits: a step is done only if all its needs are met, else the trip ends (the
    third edition's rule); if not, each change is done or left by its own `if` (second), or every one is done (asked)"""

    def __init__(self, chain, num, shape, depth, lack=(), put=None, bits="bits_body", waits=True, asked=False):
        Q, s = chain["quantities"], dict(num)
        s.update({k: k not in lack for k, q in Q.items() if q["group"] == "thing"})
        todo = {k: str(q["value"]) for k, q in Q.items() if "value" in q}
        for f in chain["given"]["facts"]:                                        # a yes/no amount is what its fact says
            m = re.match(r"(\w+) == (\(.*\))$", f["expr"])
            if m and Q.get(m[1], {}).get("unit") == "yes/no":
                todo[m[1]] = m[2]
        todo.update({k: str(v) for k, v in chain["shapes"][shape]["set"].items()})
        todo.update(bits=bits, depth=depth)
        todo.setdefault("m", "lump*e")
        for k, v in (put or {}).items():
            todo.pop(k, 0)
            s[k] = v
        while todo:
            ripe = [k for k, e in todo.items() if not names(e) & todo.keys()]
            if not ripe:
                raise ValueError("a circle: %s" % sorted(todo))
            for k in ripe:
                s[k] = Reader(todo.pop(k))(s)
        self.false = [f["id"] for f in chain["given"]["facts"] if not Reader(f["expr"])(s)]
        self.unmet, self.ends, self.done = [], None, 0
        for step in chain["steps"]:
            no = [n["id"] for n in step["need"] if not Reader(n["expr"])(s)]
            self.unmet += no
            if no and waits:
                self.ends = no[0]
                break
            new = {g["set"]: Reader(str(g["to"]))(s) for g in step["change"]
                   if asked or Reader(g.get("if", "yes"))(s)}
            s.update(new)
            self.done += 1
        self.s = s


NEW, OLD, NUM = load("warp_chain.json"), load("statement829_second", "warp_chain.json"), load("numbers_829.json")
ENDS = ("depth_lo", "depth_hi")
OWED = ("reader supplied writer balanced unsettled chosen_here gap_held drawn_here ends_ready filled stroke "
        "sharing_used throat_open let_out white_held to_n rest_out caught passes_by brought one_start entangler "
        "reaches_both").split()


# ---------------------------------------------------------------------------------------------------- the list, checked
def c1(mut):
    """with the 23 things (and the two amounts) the END is reached, at both ends of the depth and between, and all facts
    are true there; of the other 17 none is asked"""
    more = [k for k, q in NEW["quantities"].items() if q["group"] == "thing" and k not in OWED]
    lack = more + (["to_n"] if mut else [])
    t = [Trip(NEW, NUM, "M830", d, lack) for d in ENDS]
    t += [Trip(NEW, NUM, "M830", str(NUM["depth_lo"] * (NUM["depth_hi"] / NUM["depth_lo"]) ** f), lack) for f in
          (.2, .5, .8)]
    small = Trip(NEW, NUM, "M830", "depth_hi", more, bits="bits_example")
    ok = all(x.ends is None and x.done == 18 and not x.false for x in t) and len(OWED) == 23 and len(more) == 17
    return ok and small.ends == "S05.N3", "18 steps at 5 depths, facts false: 0.  The register's example README ends " \
        "at %s at the largest depth: %.2f of a line" % (small.ends, small.s["q"])


def without(x, d, mut):
    """is there any way to the END without the thing x, whatever the amounts are that the facts tie to it?"""
    near = {n for f in NEW["given"]["facts"] if x in names(f["expr"]) for n in names(f["expr"])}
    Q, full = NEW["quantities"], Trip(NEW, NUM, "M830", d).s
    free = [n for n in sorted(near) if n in Q and Q[n]["group"] == "worked out" and not (mut and n == "supply")]
    ways = [{}]
    for n in free:
        some = [True, False] if Q[n]["unit"] == "yes/no" else [full[n], 0., 1., NUM["K_stock"], NUM["K_rest_lo"]]
        ways = [{**w, n: v} for w in ways for v in some]
    for w in ways:
        t = Trip(NEW, NUM, "M830", d, (x,), w)
        if t.ends is None and not t.false:
            return w
    return None


def c2(mut):
    """each thing taken away in turn: 20 can't be missed in this shape, three can, if the amount is right all the same"""
    can = {d: {x: w for x in OWED for w in [without(x, d, mut)] if w is not None} for d in ENDS}
    ok = all(set(v) == {"supplied", "chosen_here", "passes_by"} for v in can.values())
    return ok, "can be missed, if this is right by itself: " + "; ".join("%s: %s" % (x, ", ".join(
        n for n in w if n in ("supply", "beside_us", "heat"))) for x, w in can["depth_lo"].items())


def c3(mut):
    """the second edition's rule: how many of the things stood in the way of the END"""
    end = {n["id"] for n in OLD["steps"][-1]["need"]}
    things = [k for k, q in OLD["quantities"].items() if q["group"] == "thing"]
    stop = [x for x in things if end & set(Trip(OLD, NUM, "M830", "depth_lo", (x,), waits=False, asked=mut).unmet)]
    return len(stop) == 9, "%d: %s" % (len(stop), " ".join(stop))


def c4(mut):
    """the seven clashes that fell away: they only said an earlier one again.  Mend that one, and they are gone"""
    gone = {}
    for shape, mend in (("M830f", {"leave": None}), ("T781", {"shuts": True}), ("M830t", {"shuts": True}),
                        ("M830b", {"shuts": True})):
        a = Trip(OLD, NUM, shape, "depth_lo", waits=False)
        b = Trip(OLD, NUM, shape, "depth_lo", waits=False, asked=True)
        if mend == {"leave": None}:
            mend = {"leave": a.s["T_out"]}
        c = Trip(OLD, NUM, shape, "depth_lo", waits=False, put={} if mut else mend)
        gone[shape] = (set(a.unmet) - set(b.unmet), set(a.unmet) - set(c.unmet))
    n = sum(len(v[0]) for v in gone.values())
    return n == 7 and all(v[0] and v[0] <= v[1] for v in gone.values()), "%d: %s" % (n, "; ".join(
        "%s %s" % (k, " ".join(sorted(v[0]))) for k, v in gone.items()))


def c5(mut):
    """but not every clash is now counted once: S14.N2 is S02.N2 over again, in any shape; S10.N2 of ROWS is S08.N2"""
    rnd, same = random.Random(829), 0
    for _ in range(60):
        e, m = rnd.choice([.3, .5, .9, 1.]), rnd.choice([.01, .1, .5, .7])
        t = Trip(NEW, NUM, "H823", "depth_lo", put={"e": e, "beside": m, "m": m}, waits=False, asked=True)
        same += ("S14.N2" in t.unmet) == ("S02.N2" in t.unmet)
    twice = [s for s in NEW["shapes"] if {"S02.N2", "S14.N2"} <= set(Trip(NEW, NUM, s, "depth_lo", waits=False).unmet)]
    rows = Trip(NEW, NUM, "ROWS", "depth_lo", waits=False)
    held = Trip(NEW, NUM, "ROWS", "depth_lo", waits=False, put={"centred": True} if not mut else {})
    ok = same == 60 and twice == ["L792", "H823"] and "S10.N2" in rows.unmet and "S10.N2" not in held.unmet
    return ok, "S14.N2 as S02.N2 in %d of 60 trips drawn, in the table for %s; ROWS' S10.N2 goes when S08.N2 is met" % (
        same, " and ".join(twice))


def c6(mut):
    """what else is left at the END, by 'all else stays as it was'"""
    s = Trip(NEW, NUM, "M830", "depth_lo").s
    lists = [k for k, q in NEW["quantities"].items() if q["unit"] == "list" and k not in ("object", "copy")]
    asked = set().union(*(names(n["expr"]) for n in NEW["steps"][-1]["need"]))
    moved = {g["set"] for t in NEW["steps"][1:] for g in t["change"]}
    old = Trip(OLD, NUM, "M830", "depth_lo", waits=False).s
    was = [k for k, q in OLD["quantities"].items() if q["unit"] == "list" and old[k] > 0]
    gap = s["gap"] if not mut else s["gap0"]
    ok = not any(s[k] for k in lists) and gap == 1 and s["gap0"] == 0 and s["poles_ours"] == s["q"] > 0
    ok = ok and not {"gap", "poles_ours"} & asked and "object" not in moved and len(was) == 8 and "object" in was
    return ok, "no list on the way; position n's plane still %g r beside ours, %.2g poles on each: no need asks.  " \
        "`object` is moved by no step.  The second edition's eight places: %s" % (gap, s["q"], " ".join(was))


def c7(mut):
    """no rest mass: how far out, by O9's own formula, for lines weaker than b = 1; and the window's corners"""
    far = lambda b: 1.41 * math.sqrt(5.4e7 * (b if not mut else b**4) / 73000)
    rows = [(b, far(b), NUM["K_zone"] * math.sqrt(b)) for b in (1., .8, .6)]
    bad = [(b, d, e) for b in ("0.6", "0.8", "1") for d in ("0.5", "1", "K_into") for e in ENDS
           if Trip(NEW, NUM, "M830", e, put={"b": float(b), "d": NUM.get(d) or float(d)}).ends]
    ok = all(abs(a / g - 1) < .02 and g > NUM["K_into"] for _, a, g in rows) and not bad
    return ok, "O9; G61: " + ", ".join("b %.1f: %.1f; %.1f" % r for r in rows) + ".  Trips at the corners that "\
        "fail: %d" % len(bad)


def c8(mut):
    """S12.T1: how far the edge leans follows the leaving, 4 of it over 2e18 clocks (e10's own sum).  So it hangs on b"""
    lean = lambda b, d: 4 * Trip(NEW, NUM, "M830", d, put={"b": b}).s["T_out"] / (2e18 if not mut else 2e19)
    lo, hi, at1 = lean(.8, "depth_lo"), lean(.8, "depth_hi"), lean(1., "depth_lo")
    blind = "T_out" not in next(f["expr"] for f in NEW["given"]["facts"] if f["id"] == "G60")
    ok = 14 < lo < 16.5 and 340 < hi < 680 and at1 > NUM["K_borne"] and abs(lo / at1 - 1.25) < 1e-6 and blind
    return ok, "at M's own lines (b 0.8, 8; 5 kinds) %.1f; %.0f e-folds, at b = 1 %.1f; 10 are borne.  The list has 8 " \
        "at the smallest depth whatever b is" % (lo, hi, at1)


# ------------------------------------------------------------------------------------------------ the stroke, own sum
def plane(T0, P, far=300., n=1500):
    """a resting plane that leaves the hole's face at latitude T0: its height far off, and its slope at the face.
    Its weight is the integral of m S dR, m = sqrt(x^4 + P^2), x = R cos T, S^2 = 1 + F R^2 T'^2, F = 1 - 1/R^2"""
    m = lambda x: math.sqrt(x**4 + P * P)
    x0 = math.cos(T0)
    slope = -x0**3 * math.sin(T0) / m(x0) ** 2
    slip = lambda R, T, A: A / (R * math.sqrt((1 - 1 / R**2)) * math.sqrt(max((m(R * math.cos(T)) * R) ** 2 * (
        1 - 1 / R**2) - A * A, 1e-300)))                                     # T' from A = m F R^2 T' / S

    def rate(R, T, A):
        t, x = slip(R, T, A), R * math.cos(T)
        return t, -2 * x**3 * R * math.sin(T) / m(x) * math.sqrt(1 + (R * R - 1) * t * t)
    y = 1e-4 * (far / 1e-4) ** (np.arange(n + 1) / n)
    T, A = T0 + slope * y[0], 2 * m(x0) * slope * y[0]
    for a, b in zip(y[:-1], y[1:]):
        R, h = 1 + a, b - a
        p = rate(R, T, A)
        q = rate(R + h / 2, T + h / 2 * p[0], A + h / 2 * p[1])
        r = rate(R + h / 2, T + h / 2 * q[0], A + h / 2 * q[1])
        s = rate(R + h, T + h * r[0], A + h * r[1])
        T, A = (v + h / 6 * (i + 2 * j + 2 * k + l) for v, i, j, k, l in zip((T, A), p, q, r, s))
    R, t = 1 + y[-1], slip(1 + y[-1], T, A)
    flat = (R + math.sqrt(R * R - 1)) / 2                                      # the flat drawing's distance
    grow = flat / math.sqrt(R * R - 1)
    dz, dx = grow * math.sin(T) + flat * math.cos(T) * t, grow * math.cos(T) - flat * math.sin(T) * t
    return flat * (math.sin(T) + math.cos(T) * dz / dx), slope


def edge(P, D):
    lo, hi = .05, .95
    for _ in range(26):
        t = (lo + hi) / 2
        lo, hi = (t, hi) if 2 * plane(t, P)[0] < D else (lo, t)
    return (lo + hi) / 2


def leaves(P, T0):
    """the slope, far off, of light that leaves the face along the plane; from the middle it is T0 itself"""
    k, u = plane(T0, P)[1], (np.arange(4000) + .5) / 4000
    return math.degrees(T0 + float((k / np.sqrt(1 - k * k * u * u * (1 - u * u))).mean()))


def stroke(P, T0, slope, ds=.03, tear=2.9, push=1.):
    """light leaves the edge at a slope and lays the plane behind it, straight and at rest; the middle is a tube at
    rest, its lines whole till they tear at 2.9.  A bit of the curve is drawn along its normal: dw/dt = (1 - w^2)
    (bend - 2 x^3 n_x/(x^4 + P^2)).  Opens or shuts?  After how many clocks?"""
    x0, z0, s0, t = math.cos(T0), math.sin(T0), .15, 0.
    c, s = math.cos(math.radians(slope)), math.sin(math.radians(slope))

    def lay(x, z, w):
        L = np.r_[0, np.cumsum(np.hypot(np.diff(x), np.diff(z)))]
        u = np.linspace(0, L[-1], max(int(L[-1] / ds), 8) + 1)
        return [np.interp(u, L, a) for a in (x, z, w)]

    def rate(x, z, w):
        X, Z = np.r_[x[1], x, 2 * x[-1] - x[-2]], np.r_[-z[1], z, 2 * z[-1] - z[-2]]
        ax, az, bx, bz = (X[2:] - X[:-2]) / 2, (Z[2:] - Z[:-2]) / 2, X[2:] - 2 * x + X[:-2], Z[2:] - 2 * z + Z[:-2]
        g = np.hypot(ax, az)
        nx, nz = -az / g, ax / g
        W = (1 - w * w) * ((ax * bz - az * bx) / g**3 - push * 2 * x**3 / (x**4 + P * P) * nx)
        dx, dz = w * nx, w * nz
        dx[-1] = dz[-1] = W[-1] = dz[0] = 0
        return dx, dz, W
    u = np.linspace(0, 1, 400)
    x, z = np.r_[x0 + 0 * u, x0 + s0 * u[1:] * c], np.r_[z0 * u, z0 + s0 * u[1:] * s]
    x, z, w = lay(x, z, 0 * x)
    for _ in range(3):                                                         # the corner is rounded over a step or two
        for a in (x, z):
            a[1:-1] = (a[:-2] + 2 * a[1:-1] + a[2:]) / 4
    h = .35 * ds
    while t < 20 and .12 < x[0] < 4:
        for _ in range(2):
            y = (x, z, w)
            k = [rate(*y)]
            for f in (h / 2, h / 2, h):
                k.append(rate(*(a + f * b for a, b in zip(y, k[-1]))))
            x, z, w = (a + h / 6 * (k[0][i] + 2 * k[1][i] + 2 * k[2][i] + k[3][i]) for i, a in enumerate(y))
            w = np.clip(w, -.9999, .9999)
            for a, odd in ((x, 1), (z, -1), (w, 1)):                              # what is finer than the step is calmed
                b = np.r_[odd * a[2], odd * a[1], a, 2 * a[-1] - a[-2], 3 * a[-1] - 2 * a[-2]]
                a -= .03 * (b[:-4] - 4 * b[1:-3] + 6 * b[2:-2] - 4 * b[3:-1] + b[4:])
            z[0], t = 0, t + h
        x, z, w = lay(np.r_[x, x0 + (s0 + t) * c], np.r_[z, z0 + (s0 + t) * s], np.r_[w, 0])
        z[0], P = 0, min(P, tear * x[0] ** 2)
    return "opens" if x[0] >= 4 else "shuts" if x[0] <= .12 else "hangs", t


def c9(mut):
    """S13.N2 for the stroke: the pages ran it at b 1.2 (D 1.2) and 1.35 (D 0.8), and there it opens both ways.  At the
    third edition's own place, b 0.8, D 1, it hangs on where the light leaves from"""
    out = []
    for P, D in ((1.2, 1.2), (1.35, .8), (1., 1.6), (.8, 1.)):
        T0 = edge(P, D)
        way = leaves(P, T0), math.degrees(T0)
        out.append((P, D, *way, *(stroke(P, T0, q if not mut else 8.)[0] for q in way)))
    fine = [stroke(.8, math.radians(out[-1][3]), q, ds=.02)[0] for q in (out[-1][2], out[-1][3] if not mut else 8.)]
    ok = [r[4:] for r in out] == [("opens",) * 2, ("opens",) * 2, ("shuts",) * 2, ("opens", "shuts")]
    ok = ok and fine == ["opens", "shuts"] and all(abs(a - b) < 1 for r, q in zip(out, ((14, 22), (9, 14), (19, 31)))
                                                   for a, b in zip(r[2:4], q))
    return ok, "b, D: light leaves along the plane, from the middle at: " + "; ".join(
        "%.2f, %.1f: %.0f, %.0f deg: %s, %s" % r for r in out)


# ------------------------------------------------------------------------------------------------------- the words
S829, LIST = "STATEMENT-829.md", "lemmas/data/warp_chain.json"
EDITS = [                                                                      # (file, old, new); old stands there once
    # a. what the machine showed, and what it didn't
    (S829, "So the END is reached with all 23 and both amounts, and not before.",
     "So with all 23 and both amounts the END is reached. 20 of them can't be missed; the other three only make an "
     "amount right."),
    (S829, "20 of the 23 no trip can do without (Lean);", "20 of the 23 no trip of this shape can do without (Lean);"),
    (S829, "So the\ntrip gets to its end only with everything there:",
     "The trip gets to its end with everything there:"),
    # b. the stroke at b = 0.8, D = 1
    (LIST, "K_tear and d <= K_near) or not shuts", "K_tear and d <= K_near and b >= 1.2) or not shuts"),
    (LIST, "than that, and the planes 1.2 or nearer, a tube is left that only gets wider.",
     "than that, planes 1.2 or nearer, lines at 1.2 or more, a tube is left that only gets wider. With fewer lines "
     "it hangs on where the light leaves from."),
    (S829, "| 59, 3, 25 | S12 | half to each; order left behind; stays open |",
     "| 59, 2, 26 | S12 | half to each; order left behind |"),
    (S829, "One is new: with the planes this near a stroke leaves a tube for good.",
     "Whether a stroke leaves a tube for good is open here."),
    (S829, "*Stays open:* {gone in 3 clocks; planes\n1.2 r apart or nearer; 390}. ", ""),
    # c. the table
    (S829, "*Each clash is now counted once, where it is.*",
     "*Each clash is told where it is* (S14.N2 only says S02.N2 again). *Holds is no score.*"),
    # d. the README's places, and the body that was read
    (S829, "The README is at one place at a time,\nand each step takes it along.",
     "Each step takes the README along and leaves no second one behind."),
    (S829, "it stood at eight places at the END. A joint asks\nfor it, S17.N4.",
     "it stood at all seven at the END. A joint asks for it, S17.N4. *It says nothing on the body that was read:* "
     "whether that still stands is left open (89) and doesn't matter to the trip (136); its matter stays here (137). "
     "*Against us:* if the list can't be copied, the body can't keep its last instant, and no joint says so."),
    (LIST, "the object, as the whole list of what it is (one number stands for the list)",
     "the object's whole list at the last instant, not the body that stands here (one number stands for it)"),
    # e. the one law found for 850
    (S829, "At the smallest, 8 to 16: it may just do.",
     "At the smallest, some 15 at this shape's lines: it may just do, for the sum is good to a factor of 2."),
    # f. 126, 127, 859 to 861
    (S829, "**126 (near only while the corridor exists) is met by no page.**",
     "**126 and 127 (n is realized in our very place, only while the corridor exists) are met by no page.**"),
    (S829, "what is owed is a law (859 to 861).", "what is owed is a law, by 860 one for both (859 to 861)."),
    (LIST, "is realized here, beside our plane (126, 859): by M the law",
     "is realized here: by 126 and 127 in our very place, by our sums a radius beside it. By M the law"),
    (S829, "One thing goes against us, and it is ours, not yours.",
     "Two things go against us, both ours, not yours. On our pages position n rests near us always; you say, only while "
     "the corridor exists. And this:"),
]


def c10(mut):
    """the changes asked for are worked in: the new words stand there, the old ones don't (blanks and line ends apart)"""
    flat, page, left = lambda s: " ".join(s.split()), {}, []
    for f, old, new in EDITS:
        with open(os.path.join(D68, f), encoding="utf-8") as h:
            page.setdefault(f, flat(h.read()))
    for k, (f, old, new) in enumerate(EDITS, 1):
        new = flat(new) + ("x" if mut else "")
        if new not in page[f] or (flat(old) in page[f] and flat(old) not in new):
            left.append(k)
    return not left, "%d of %d worked in%s" % (len(EDITS) - len(left), len(EDITS), left and "; not: %s" % left or "")


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10]


def main(argv):
    if "--edits" in argv:
        for f, old, new in EDITS:
            print("%s\n  old: %s\n  new: %s\n" % (f, old.replace("\n", " "), new.replace("\n", " ") or "(strike)"))
        return 0
    if not {"--selftest", "--mutants"} & set(argv):
        print(__doc__)
        return 0
    bad, t0 = 0, time.time()
    for mut in [m for m, a in ((False, "--selftest"), (True, "--mutants")) if a in argv]:
        for f in CHECKS:
            t = time.time()
            ok, say = f(mut)
            good = ok != mut
            bad += not good
            mark = ("ok" if good else "BAD") if not mut else "seen" if good else "MISSED"
            told = say if not mut else f.__doc__.split(":")[0].split("\n")[0]
            print("%-4s %-4s %4.1fs  %s" % (f.__name__, mark, time.time() - t, told), flush=True)
    print("%s, %.0f s" % ("all as told" if not bad else "%d BAD" % bad, time.time() - t0))
    return bad


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
