#!/usr/bin/env python3
"""ell_second.py -- item 640 (M: "We need a second bulk constant. Do you think we can derive it from what we have?").
Whether the offset's constant follows from what the record holds, tested in the 8D bulk adopted at 638.
Worked in the conversation (computed, stdlib + sympy, numpy and scipy through ell_scale.py; READ where marked; deduced
where marked; not verified by a separate session); 2026-12-23.  Sources, READ: [BP] Bousso and Polchinski,
hep-th/0004134; [GT] Garriga and Tanaka, hep-th/9911055; Will's review through b6p_scale.py; DESI DR2 through
b1_matter.py.

  S0 (read) M's words 640, verbatim.
  S1 (deduced; the record) What "derive" would mean.  The offset is measured.  A formula for it in our other lengths
     (l_P, l, the walls' reach a) would therefore fix l at once: this is sigma's question from the other side.  The
     bulk's shape gives no such formula (639, exact); the simple ones put l 2.0 to 8.3 times above the window (379); the
     quantum energy alone has the wrong sign (629-638).
  S2 (computed, exact) The constant's step.  The four-index field of 639 comes in whole steps [BP].  In 8D its strength g
     is a pure number and the bulk's bending drops out of its energy, so one cell's energy is g^2 n^2/(2V) for n steps
     along the cell and (2 pi m)^2/(2 g^2 V) for m steps through the outside, V the cell's share of the outside in our
     own rulers.  The 4+4 swap (611) exchanges the two; if it is a symmetry, g^2 = 2 pi and a step is pi n^2/V, which is
     [BP]'s own formula with 8D numbers.  No l, no a and no Planck length is left in it.
  S3 (computed) So the second constant is the share.  If one step is all of the dark energy, V = pi L_DE^4: 117 um each
     way, whatever l is.  A share one pixel wide (607) would then need l = 117 um, and two pixels, 59 um: 11 and 5.5
     times too large.  The share must be at least 11.1 l wide.
  S4 (computed, exact) The adopted shape does not supply it.  Its outside is endless, so V has no limit and a step is
     worth nothing.  Something would have to end each cell's share: a neighbour.
  S5 (computed) With the quantum part of 638 added, the two can balance.  c4 = 16 pi^3/k^4 - 0.1385 - (135/128) ln(q l/a)
     for a share k l wide, q of order one and not computed.  One step then gives the measured offset for k = 1.77 to
     1.91, for l at the record's three readings, a = 1.5 to 6 l5 and q = 0.1 to 10.  An ordinary number does what 1e-63
     did (639 N5): l/a is exponential in it, and 1 % in k moves l by a factor of about 12.  At k = 2 exactly, l would be
     1e-17 to 9e-14 m; at k = 1 no l in the window works.  Why the two nearly cancel, to 1 part in 1,300 or finer, is not
     explained.
  S6 (READ; computed) An even share has to be held.  A neighbour in the depth that is free to move adds a second pull of
     gravity, with omega = (3/2)(e^(2d/l) - 1) [GT].  Light bending past the Sun needs omega above 40,000, so d above
     5.1 l, a depth of 162 l in our rulers.  At S5's shares omega is about 4, at S3's about 117, if the share is as deep
     as it is wide.  So something must hold the distance, or the share must be long in the depth and narrower elsewhere.
  S7 (computed; deduced) If the share drifted, the offset would: w = -1 + (1/3) dlnV/dlna.  DESI's w0 = -0.838 (with
     Pantheon+) would be each side growing 12 % per e-fold now.  639's test would then test the share.
  S8 (computed; deduced) Neighbours do not space themselves.  The field pushes them apart with an energy that falls as
     1/d.  Gravity's quantum energy between two planes, c4 = 5 int x^3 ln(1 - I1(x)K1(xf)/(I1(xf)K1(x))) dx with f = 1 +
     d/l (computed), pulls them together and falls at least as 1/d^4.  The two always balance at one distance, and it is
     the top of a hill, not a valley: a little closer and they fall together, a little further and they run apart.  The
     walls' directions behave alike if their quantum energy also falls faster than 1/d (deduced).
  S9 (deduced) The answer.  Not from what we have: the step's form is derived, given the field and the swap, and its size
     is not.  What is missing is one number, the share, and what holds it.  The field is new too: its own waves would add
     to c4 and are not computed, and B8 has the graviton alone.  Until then the second constant stands as G does,
     measured.  No register row rests on this.

python3 ell_second.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys

import sympy as sp
from scipy.integrate import quad
from scipy.special import ive, kve

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT, _MOD = {}, {}
WORDS = "We need a second bulk constant. Do you think we can derive it from what we have?"
L_P, L_DE, TOP = 1.616255e-35, 88.097e-6, 10.607e-6           # m; ell_de.py D3


def _load(path, key):
    if key not in _MOD:
        saved = list(sys.path)
        sys.path[:0] = [os.path.dirname(path), HERE, D68]
        try:
            spec = importlib.util.spec_from_file_location(key, path)
            mod = importlib.util.module_from_spec(spec)
            with contextlib.redirect_stdout(io.StringIO()):
                spec.loader.exec_module(mod)
        finally:
            sys.path[:] = saved
        _MOD[key] = mod
    return _MOD[key]


def _item(n):
    m = re.search(r"^%d\. .*?(?=^\d{3}\. |\Z)" % n, open(RULINGS, encoding="utf-8").read(), re.M | re.S)
    return " ".join(m.group(0).split()) if m else ""


def record():
    """The graviton's law (A, B) and the record's three readings of l; slow, and no mutant touches them."""
    if "rec" not in _MOD:
        law = _load(os.path.join(HERE, "ell_scale.py"), "e640_es").graviton_law()
        _MOD["rec"] = law, _load(os.path.join(HERE, "ell_si.py"), "e640_si").readings()[0]
    return _MOD["rec"]


def step():
    """Energy per cell of n steps along the cell and m through the outside, from the action -(1/2 g^2) int |F|^2."""
    f, g, v, c, b, n, m = sp.symbols("f g V c b n m", positive=True)
    dim = 7 if MUT.get("seven") else 8
    along = sp.simplify(f ** -dim * f ** 8)                   # sqrt(g) (g^xx)^4 for four legs, metric f^-2 flat
    if along != 1:
        return along, None, None, None
    # along the cell: L = c^2 V/(2 g^2), momentum c V/g^2 = n, energy = momentum c - L
    cs = sp.solve(c * v / g ** 2 - n, c)[0]
    e_along = sp.simplify(n * cs - cs ** 2 * v / (2 * g ** 2))
    bs = sp.solve(b * v - 2 * sp.pi * m, b)[0]                # through the outside: b V = 2 pi m
    e_through = sp.simplify(bs ** 2 * v / (2 * g ** 2))
    g2 = [s for s in sp.solve(e_along.subs(n, 1) - e_through.subs(m, 1), g) if s.is_positive][0] ** 2
    big_m = sp.symbols("M", positive=True)                    # [BP]: e = 2 pi M^3, Z = 2 pi M^6 V, energy e^2 n^2/(2 Z)
    bp = sp.simplify((2 * sp.pi * big_m ** 3) ** 2 * n ** 2 / (2 * 2 * sp.pi * big_m ** 6 * v))
    return along, sp.simplify(g2), sp.simplify(e_along.subs(g, sp.sqrt(g2)) * v / n ** 2), sp.simplify(bp * v / n ** 2)


def pull(d):
    """Gravity's quantum energy between two planes a depth d apart, in c4, l = 1."""
    f = 1 + d

    def g(x):
        r = ive(1, x) * kve(1, x * f) / (ive(1, x * f) * kve(1, x)) * math.exp(-2 * x * d)
        return x ** 3 * math.log1p(-r)
    s = -1 if MUT.get("push") else 1
    return s * 5 * quad(g, 1e-9, 40 / d, limit=200, epsabs=0, epsrel=1e-10)[0]


def compute():
    o = {}
    (slope, b0), rd = record()
    a_run = -slope                                            # c4 falls as the log grows: 135/128
    o["step"] = step()
    coef = float(o["step"][2]) if o["step"][2] is not None else float("nan")
    o["share"] = coef ** 0.25 * L_DE
    o["pixels"] = [o["share"] / k / TOP for k in (1, 2)]
    o["least"] = o["share"] / TOP
    f, x, el, a = sp.symbols("f x ell a", positive=True)
    o["endless"] = sp.simplify(16 * el * a ** 3 * sp.integrate(x ** 3 / 6, (x, 0, f - 1)))     # outside up to f
    top = 16 * math.pi ** 2 * coef                            # one step in units of c4/k^4
    sign = 1 if MUT.get("quantum_sign") else -1
    ks, miss = [], []
    for tag in ("H", "D", "F"):
        ell = rd[tag]
        l5 = (L_P ** 2 * ell) ** (1 / 3)
        want = 16 * math.pi ** 2 * (ell / L_DE) ** 4
        for q in (0.1, 1, 10):
            for nu in (1.5, 6):
                quantum = b0 + sign * a_run * math.log(q * ell / (nu * l5))
                miss.append((want - quantum) / want)
                ks.append((top / (want - quantum)) ** 0.25 if want > quantum else float("nan"))
    o["k"], o["miss"] = (min(ks), max(ks)), min(miss)
    mid = (min(ks) + max(ks)) / 2
    o["lever"] = math.exp(1.5 * 4 * top / mid ** 4 / a_run * 0.01)                            # l per 1 % in k
    at2 = math.exp((top / 16 + b0) / a_run)                                                   # q l/a at k = 2
    o["two"] = [(at2 * r) ** 1.5 * L_P for r in (0.15, 60)]
    o["one"] = L_DE * ((top + min(b0 - a_run * math.log(10 * rd[t] / (1.5 * (L_P ** 2 * rd[t]) ** (1 / 3)))
                                  for t in ("H", "D", "F"))) / (16 * math.pi ** 2)) ** 0.25
    sc = _load(os.path.join(HERE, "b6p_scale.py"), "e640_sc")
    omega = 1 / (2 * sc.GAMMA_SIG - sc.GAMMA_M1) - 2          # 1 - gamma = 1/(2 + omega), two sigma
    need = 0.5 * math.log(1 + 2 * omega / 3)
    o["omega"], o["need"], o["rulers"] = omega, need, math.exp(need) - 1
    o["at"] = [1.5 * ((1 + half) ** 2 - 1) for half in (mid / 2, o["share"] / 2 / rd["D"])]
    ds = [0.05 * 1.35 ** i for i in range(22)]                 # 0.05 to 27 l
    o["flat"] = pull(1e-3) * 1e-12 / (-5 * 6 * float(sp.zeta(5)) / 16)                        # the flat 1/d^4 limit
    o["force"] = [d * d * (pull(d * 1.001) - pull(d * 0.999)) / (0.002 * d) for d in ds]      # against the push, 1/d
    b1 = " ".join(open(os.path.join(HERE, "b1_matter.py"), encoding="utf-8").read().split())
    o["desi"] = "-0.838 +- 0.055" in b1
    o["grow"] = 3 * (1 - 0.838) / 4
    de = " ".join(open(os.path.join(HERE, "ell_de.py"), encoding="utf-8").read().split())
    o["ties"] = "Each lies 2.03 to 8.3 times above the ceiling" in de
    return o


def checks(o):
    r = [("S0", "read", "M's words 640 verbatim", WORDS in _item(640))]
    r.append(("S1", "read", "379's ties, 2.03 to 8.3 times above the window, as ell_de.py holds them", o["ties"]))
    w, g2, own, bp = o["step"]
    r.append(("S2", "computed", "bending left in the energy: %s; swap gives g^2 = %s; step x V = %s, [BP]'s %s"
              % (w, g2, own, bp), w == 1 and g2 == 2 * sp.pi and own == sp.pi and bp == sp.pi))
    r.append(("S3", "computed", "share %.1f um each way; one pixel %.1f, two %.1f times above the top; at least %.1f l"
              % (o["share"] * 1e6, *o["pixels"], o["least"]), abs(o["share"] - 117.29e-6) < 5e-8
              and o["pixels"][1] > 5.5 and 11 < o["least"] < 11.1))
    f = sp.symbols("f", positive=True)
    r.append(("S4", "computed", "the outside up to bending f holds %s: no limit" % o["endless"],
              sp.limit(o["endless"], f, sp.oo) == sp.oo))
    k = o["k"]
    r.append(("S5", "computed", "k = %.2f to %.2f; cancel to 1 part in %.0f at least; 1 %% in k is x %.0f in l; k = 2: "
              "l = %.0e to %.0e m; k = 1: l = %.0f um" % (*k, o["miss"], o["lever"], *o["two"], o["one"] * 1e6),
              1.76 < k[0] < 1.78 and 1.90 < k[1] < 1.92 and o["miss"] > 1300 and 11 < o["lever"] < 13
              and 0.9e-17 < o["two"][0] < 1.2e-17 and 8e-14 < o["two"][1] < 9.5e-14 and o["one"] > 10 * TOP))
    r.append(("S6", "computed", "omega above %.0f needs d = %.2f l, %.0f l in our rulers; at the shares, %.1f and %.0f"
              % (o["omega"], o["need"], o["rulers"], *o["at"]), 39000 < o["omega"] < 41000 and 5.0 < o["need"] < 5.2
              and max(o["at"]) < 200))
    r.append(("S7", "computed", "w0 = -0.838 would be each side growing %.0f %% per e-fold" % (100 * o["grow"]),
              o["desi"] and abs(o["grow"] - 0.1215) < 1e-3))
    h = o["force"]
    r.append(("S8", "computed", "flat limit %.4f of its exact value; pull over push falls steadily with distance, "
              "%.1e to %.1e: one balance, unstable" % (o["flat"], h[0], h[-1]), abs(o["flat"] - 1) < 3e-3
              and h[-1] > 0 and all(x > y for x, y in zip(h, h[1:]))))
    r.append(("S9", "deduced", "form derived, size not: one number, the share, is missing", own == sp.pi))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("seven", "quantum_sign", "push"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-13s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
