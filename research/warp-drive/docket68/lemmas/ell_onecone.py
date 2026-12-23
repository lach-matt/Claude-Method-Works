#!/usr/bin/env python3
"""ell_onecone.py -- item 653 (M: "Yes, I accept the law, adopt the leak and recheck every row, but lets get as close to
proving it as possible... please review my paper in google drive - everything is relative").  The paper's one light cone
run on the leak of 650, the recheck of the 95 rows, and how far the paper's premises carry the law.
Worked in the conversation (computed, stdlib + scipy + sympy; READ where marked; deduced where marked; not verified by a
separate session); 2026-12-23.  Sources, READ: [EIR] M's Everything Is Relative, in full, on Drive (the repository's
paper/EVERYTHING-IS-RELATIVE.md); [HNP] Hinterbichler, Nicolis and Porrati, 0905.2359; [KTT] hep-th/0202037.

  N0 (read) M's words 653 and 328, verbatim.
  N1 (computed, exact) The leak gives the plane a wave of its own bending.  From Gauss, Codazzi and the junction, with
     the leak's length lam = q l and the plane's bending K_ab, its fronts obey [(3 - 2 lam K) h^ab + 2 lam K^ab] p_a p_b
     = 0.  That is [HNP] (37), found there for a flat bulk.  On an empty plane it is light's cone.  With no leak there is
     no such wave.
  N2 (computed) Near a small body those fronts outrun light.  Outside a body at rest on our plane the radial front is
     faster than light out to 1.4 l, for a leak of 7.4, and for any leak above zero close enough in.  Beside a dust grain
     half a micron in radius the excess is 6e-35.  Too small to measure, as [EIR] says of alpha; the rule is exact.
  N3 (computed) A negative leak is no way out: between -1/2 and 0 gravity gains a mode that grows, and below -1/2 our
     gravity repels.
  N4 (deduced) So under M's one light cone (328) the leak is zero, by the argument of [EIR] Theorem 2 that makes alpha
     zero.  B8 stands on that ruling, so the leak cannot be adopted while B8 stands.  And B6', sigma G l^2 = 3/(4 pi),
     holds only at q = 0, as at 325 for alpha.
  N5 (computed; READ) The leak also removes the small end.  Gravity on the plane is then four-dimensional at every
     distance [KTT], within 9 % of Newton's.  The small end's five-dimensional hole asks for a flat slice, and the leak's
     junction bends it by q l/r_h = 5e17.  A README of fewer than 1.8e21 bits would sit in a hole smaller than l5.
  N6 (deduced, row by row) The 95 rows with the leak: 2 contradicted, 12 to be restated, 40 resting on the
     five-dimensional small end, 19 standing with figures moved, 22 untouched.  No status is changed.
  N7 (deduced) M's separate field of 649 passes.  Its leak b is a condition on the field at the plane with no more
     derivatives than the field's own law, so its fronts stay light's.  G5 = G l is kept, and with it every row.
  N8 (READ; computed; deduced) The law, on [EIR]'s premises.  (a) Everything uniform counts only through its total
     (Lemmas 1 and 3; 652).  (b) A universe's plane can have two constants of its own, its push and its leak (Lemma 4 in
     four dimensions), and N4 leaves one.  (c) The five quantities sigma, G5, hbar, c, l make one number free of hbar,
     sigma G5 l/c^4; with no other scale and no number chosen (P1, P4) it is the balanced 3/(4 pi), and any other is
     excluded by what we see, 1e-63.  (d) What is left carries hbar (P2).  So the law follows from premises M has
     already published.  They are premises, not theorems.
  N9 (computed; deduced) What the law then asks.  The push balances exactly when the empty plane is flat (computed, for
     any leak).  For what is left to be the same to every witness (610, 630), its running must vanish.  Gravity's is
     135/128 of the wrong sign, and no leak may cure it, so a second bulk field is needed: 649.

python3 ell_onecone.py [--selftest | --mutants]
"""
import math
import os
import re
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import kve

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ell_gravleak as eg  # noqa: E402

D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAPER = os.path.join(os.path.dirname(D68), "paper", "EVERYTHING-IS-RELATIVE.md")
MUT = {}
WORDS = {653: "Yes, I accept the law, adopt the leak and recheck every row, but lets get as close to proving it "
              "as possible", 328: "everything that can exist keeps the one light cone, every front, at every point"}
QUOTES = ("every front of every field, gravity's own included, at every point, on every background that can exist, lies "
          "on or inside the null cone of the one metric",
          "It couples to one metric with one strength, falling alike and gravitating (Lemma 3)",
          "**In four dimensions** the only field equations are Einstein's with a cosmological constant",
          "with a classical Λ₅ = −6/ℓ² (an anti-de Sitter radius ℓ) and no other scale",
          "Everything beyond it carries ħ and vanishes as ħ → 0", "No pure number is chosen")
ROWS = {
    "contradicted": "B8 B6'",
    "restated": "Z1q B1 B2 B2t Z1t Z2r M1 M1P2x B5a B5c E4r B3",
    "small end": "G1 G2 G3 H1 H2tu H2txs O1bs O1cs O2 O3s O3gs Z1ts Z2rs Z3bs B2ts B3s B4ds B5cs I3s E1us E2us E1xs "
                 "E2xs E3 E4rs M1s M1P2xs FARs WRITEs ARRIVALs G0s GMID SETTLEs SETTLEa CLOSEs FACE2s SOURCEs QB I3 Z3q",
    "figures move": "H3 H2tx O1b O1c O3 Z3b B4d E1u E2u E1x E2x FAR WRITE ARRIVAL SETTLE CLOSE FACE2 SOURCE R3",
    "untouched": "H2 O1a O3g Z3a Z3c Z3d B4a B5pu B5px B5b B6 B7 I1 I2 R0 R1 R2 R4 R5 R6 RECON ENCODE"}


def symbol():
    """The principal part of K^2 - K_ab K^ab - R = 12/l^2 under a conformal ripple phi of the plane's metric, with K_ab
    read from the junction; and [HNP] (37), 3 m^2 g + 2 m (K_ab - g K), over m^2 with m = 1/lam."""
    lam, eta = sp.symbols("lam"), sp.diag(-1, 1, 1, 1)
    p, k = sp.Matrix(sp.symbols("p0:4")), sp.zeros(4)
    for i in range(4):
        for j in range(i, 4):
            k[i, j] = k[j, i] = sp.Symbol("k%d%d" % (i, j))
    ku, p2, tr = eta * k * eta, (p.T * eta * p)[0], sum(eta[i, i] * k[i, i] for i in range(4))
    dg = p * p.T - eta * p2                                       # del G_ab of h_ab -> (1 + phi) h_ab
    t = sum(eta[i, i] * dg[i, i] for i in range(4))
    dk = lam * (dg - eta * t / (3 if not MUT.get("trace") else 4))
    form = 2 * (tr * sum(eta[i, i] * dk[i, i] for i in range(4)) - sum(ku[i, j] * dk[i, j] for i in range(4)
                                                                    for j in range(4))) + t
    z = (3 - 2 * lam * tr) * p2 + 2 * lam * (p.T * ku * p)[0]
    hnp = 3 * p2 + 2 * lam * ((p.T * ku * p)[0] - tr * p2)
    q, ell = sp.symbols("q ell", positive=True)
    empty = sp.simplify(z.subs({k[i, j]: -eta[i, j] / ell for i in range(4) for j in range(4)}).subs(lam, q * ell) / p2)
    return sp.expand(form + z), sp.expand(z - hnp), sp.simplify(empty - 3 * (1 + 2 * q))


def body(q, r):
    """(radial, tangential) (G_00 + G_nn) outside a point body at rest, over g_inf/(4 pi r^3) kappa^2 M/3, r in l."""
    def g(x):
        u = 2 * kve(1, x) / (x * kve(2, x)) if x > 1e-6 else 1.0
        return (1 - u) / (2 * q + u)
    top = 1 / (2 * q)

    def w(s):
        a = quad(lambda k: (g(k) - top) * (math.sin(k * s) / k if k > 0 else s), 0, 1 / s, limit=400)[0]
        a += quad(lambda k: (g(k) - top) / k, 1 / s, np.inf, weight="sin", wvar=s, limit=800)[0]
        return -top / (4 * math.pi * s) - a / (2 * math.pi ** 2 * s)
    h = 1e-2 * r
    v = [w(r + i * h) for i in (-2, -1, 0, 1, 2)]
    d1 = (v[0] - 8 * v[1] + 8 * v[3] - v[4]) / (12 * h)
    d2 = (-v[0] + 16 * v[1] - 30 * v[2] + 16 * v[3] - v[4]) / (12 * h * h)
    unit = top / (4 * math.pi * r ** 3)
    return (2 * d2 + 6 * d1 / r) / unit, (3 * d2 + 5 * d1 / r) / unit


def rows():
    out = {}
    for line in open(os.path.join(D68, "WARPTHEOREM.md"), encoding="utf-8"):
        if re.match(r"^\| [A-Z] \| ", line):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            n = c[1].split()[0]
            if n in out:                                          # the first table is the register as it stands
                break
            out[n] = c[2]
    return out


def compute():
    text = " ".join(open(PAPER, encoding="utf-8").read().split())
    o = {"words": [w in eg.el._item(n) for n, w in WORDS.items()], "quotes": [q in text for q in QUOTES],
         "symbol": symbol()}
    o["body"] = {(q, r): body(q, r) for q, r in ((7.4, 0.01), (7.4, 0.1), (7.4, 1), (7.4, 3), (7.4, 10), (0.5, 0.01),
                                                 (0.05, 0.001))}
    o["edge"] = brentq(lambda r: body(7.4, r)[0], 1, 2, xtol=1e-3)
    q, ell = 7.4, 8.24e-6
    m, r = 4 / 3 * math.pi * 0.5e-6 ** 3 * 3000, 0.6e-6
    lead = 1 / (2 * q) / (4 * math.pi * r ** 3) * body(q, r / ell)[0]
    o["grain"] = 2 * (q * ell) ** 2 / (3 * (1 + 2 * q)) * 8 * math.pi * eg.G / eg.C ** 2 * m / 3 * lead
    o["pole"] = [brentq(lambda x: 2 * v + 2 * kve(1, x) / (x * kve(2, x)), 1e-6, 1e4) for v in (-0.05, -0.2, -0.45)]
    s, h, k = sp.symbols("s h k", positive=True)                  # sigma/sigma_c = sqrt(1 + H^2 l^2) + q H^2 l^2
    o["flat"] = [sp.sqrt(1 + h) + 3 * h - 1, sp.diff(sp.sqrt(1 + h) + s * h, h)]
    o["definition"] = sp.solve(3 / (4 * sp.pi * (1 + 2 * k)) - 3 / (4 * sp.pi), k)
    o["near"] = 1 + 4 / 3 / (2 * q)
    l50, l5 = (eg.LP ** 2 * ell) ** (1 / 3), (eg.LP ** 2 * ell * (1 + 2 * q)) ** (1 / 3)
    o["slice"], o["bits"] = q * ell / (1000 * l50), math.pi * (l5 / eg.LP) ** 2 / math.log(2)
    x, a = sp.symbols("x a", positive=True)
    f = 1 - a ** 2 / x ** 2
    o["tangherlini"] = sp.simplify((x * sp.diff(f, x) + f - 1) / x ** 2 - a ** 2 / x ** 4)
    dims = sp.Matrix([[1, -1, 1, 0, 0], [-1, 4, 2, 1, 1], [-2, -2, -1, -1, 0]])          # sigma, G5, hbar, c, l
    n = dims.nullspace()
    combo = n[1] - 4 * n[0]
    o["number"] = (dims.rank(), list(combo))
    o["powers"] = [sp.Rational(3 - j, 3) for j in range(5)]
    o["rows"] = rows()
    o["class"] = {c: v.split() for c, v in ROWS.items()}
    return o


def checks(o):
    r = [("N0", "read", "M's words 653 and 328, and the paper's six passages, verbatim", all(o["words"]) and all(
        o["quotes"]))]
    r.append(("N1", "computed, exact", "the plane's bending wave: the form off the junction's own by %s, off [HNP] (37) "
              "by %s; on an empty plane off 3(1 + 2q) x light's by %s" % o["symbol"], o["symbol"] == (0, 0, 0)))
    b = o["body"]
    r.append(("N2", "computed", "radial front, leak 7.4: %s; faster than light inside %.2f l; leak 0.05 at 0.001 l: "
              "%+.2f; the grain: c^2 - 1 = %.0e" % (
                  ", ".join("%+.2f at %g l" % (b[7.4, x][0], x) for x in (0.01, 0.1, 1, 3, 10)),
                                             o["edge"], b[0.05, 0.001][0], o["grain"]),
              all(b[k][0] > 0 for k in ((7.4, 0.01), (7.4, 0.1), (7.4, 1), (0.5, 0.01), (0.05, 0.001)))
              and b[7.4, 3][0] < 0 and b[7.4, 10][0] < 0 and 1.1 < o["edge"] < 1.4 and 1e-35 < o["grain"] < 1e-33))
    r.append(("N3", "computed", "leaks -0.05, -0.2, -0.45: a growing mode at %s/l" % ", ".join("%.1f" % x for x in
              o["pole"]), len(o["pole"]) == 3 and all(x > 0 for x in o["pole"])))
    r.append(("N4", "deduced", "sigma G l^2 = 3/(4 pi) at positive leaks: %s" % (o["definition"] or "none"),
              o["definition"] == []))
    r.append(("N5", "computed; READ", "gravity close in is %.2f of Newton's; the small end's slice off by %.0e; bits "
              "whose hole is l5 in radius: %.1e" % (o["near"], o["slice"], o["bits"]), o["tangherlini"] == 0
              and o["near"] < 1.1 and 4e17 < o["slice"] < 6e17 and 1.7e21 < o["bits"] < 1.9e21))
    c = o["class"]
    flat = [x for v in c.values() for x in v]
    n = {k: len(v) for k, v in c.items()}
    r.append(("N6", "deduced", "%d rows, each in one class: %s" % (len(o["rows"]), ", ".join(
        "%s %d" % (k, v) for k, v in n.items())), len(o["rows"]) == 95 and sorted(flat) == sorted(o["rows"])
              and list(n.values()) == [2, 12, 40, 19, 22]))
    r.append(("N8", "computed", "rank %d; the number free of hbar: exponents of sigma, G5, hbar, c, l = %s; the pieces "
              "(l/a)^0 to (l/a)^4 carry hbar to %s when a is a few l5" % (
                  *o["number"], ", ".join(map(str, o["powers"]))),
              o["number"] == (3, [1, 1, 0, -4, 1]) and o["powers"][3] == 0 and o["powers"][4] < 0))
    h = sp.symbols("h", positive=True)
    e, d = o["flat"]
    r.append(("N9", "computed", "with the push balanced the only curvature is zero, and the push rises with it",
              sp.solve(e, h) == [] and e.subs(h, 0) == 0
              and bool(d.subs(sp.symbols("s", positive=True), 3).is_positive)))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("trace", "row_dropped"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        keep = ROWS["untouched"]
        if m == "row_dropped":
            ROWS["untouched"] = keep.replace("B7 ", "")
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        ROWS["untouched"] = keep
        caught += bool(bad)
        print("  mutant %-12s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
