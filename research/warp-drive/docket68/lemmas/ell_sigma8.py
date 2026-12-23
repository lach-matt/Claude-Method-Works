#!/usr/bin/env python3
"""ell_sigma8.py -- item 638 (M: "Yes, adopt this shape and recompute sigma in it").  Sigma, our plane's one free
number, in the 8D bulk of item 637: our plane and three walls crossing at our place, the outside directions endless.
Worked in the conversation (computed, stdlib + numpy + scipy + sympy; READ where marked; deduced where marked; not
verified by a separate session); 2026-12-23.  Source: [ADDK2], hep-th/9907209, as ell_perspective.py (item 637).

  Q0 (read) M's words 637 and 638, verbatim.
  Q1 (computed) Gravity at the scale of l is the theorem's.  The graviton's equation is solved on the full two-direction
     problem, our plane and one wall, with a/l from 1e-1 to 1e-4 and momenta 0.3 to 10 in 1/l.  Read across the wall as
     the 5D graviton is, the response is the 5D one, K_2/(p K_1), to 1e-3, and the difference shrinks with the grid.
     The three walls act alike and add the same way (637 P3), but only one is solved.
  Q2 (deduced; READ) So the light content is the graviton alone, five polarizations, as B8 has it.  A closed thin side
     would add three vectors and six scalars.  Here the walls' reflections remove the vectors, and there are "no very
     light moduli" [ADDK2].  The endless directions hold massless waves too, but the walls keep them away from us.
  Q3 (computed) Sigma.  With the power-law terms classical, c4 = -0.1385 - (135/128) ln(k l/a): the running stops at the
     walls' reach a, k a number of order one that is not computed.  For a = 1.5 to 6 l5, l across the window and k from
     0.1 to 10, c4 runs from -37 to -50: anti-de Sitter.  It would turn positive only for a larger than l.
  Q4 (deduced) The witness does not change that.  One who resolves more coarsely than a sees AdS5, where item 632 found
     every offset negative; one who resolves more finely meets the freeze of Q3.
  Q5 (computed, exact) The walls enter the same condition.  Small detunings of the tensions add up in one 4D offset:
     (a^3/15) for our plane's, (a^2 l/30) for each wall's.  Per unit of tension a wall counts l/(2a) times more, about
     1e19.  "No classical offset" is still one condition, but it now binds four tensions together.
  Q6 (computed) The walls' own quantum energy is of order hbar c/a^4, 1e65 to 1e79 in c4 across
     the window.  Its sign and size are not
     computed.  It would have to vanish or be classical for Q3 to be the answer, as for the closed sides of item 632.
  Q7 (computed, exact) A fermion of the 8D bulk is not held at our place.  To stay there it needs one spin direction that
     every wall reflects alike, and four crossing walls ask for four that exclude each other.  A fermion that lives on
     the walls' own crossing is a 5D one of any mass, and item 633 applies to it unchanged: the right sign, and l at
     21.5 um or more.
  Q8 (deduced) What it says.  The shape keeps 5+3, 4+4 and B8 together, and gives sigma no better a value: the sign is
     still wrong, and a is a second number the record does not fix.  Adopted as M's 8D bulk; no register row rests on
     it, and none changes.

python3 ell_sigma8.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import re
import sys

import numpy as np
import sympy as sp
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from scipy.special import kve

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
MUT, _MOD = {}, {}
WORDS = ((637, "they appear small to us"), (638, "adopt this shape and recompute σ in it"))
L_P = 1.616255e-35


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


def grid(first, r, top):
    x, h = [0.0], first
    while x[-1] < top:
        x.append(x[-1] + h)
        h *= r
    return np.array(x)


def response(p, a, r=1.045, first=0.02):
    """The graviton's response at the crossing over the 5D one, l = 1: -div(W grad h) + p^2 W h = source, W = f^-4,
    f = 1 + z + w/a, finite volumes; source and reading spread over w as the 5D graviton is."""
    z, w = grid(first * min(1, 1 / p), r, 25 / p), grid(first * a, r, 25 / p)
    nz, nw = len(z), len(w)
    dz, dw = np.diff(z), np.diff(w)
    vz = np.r_[dz[0] / 2, (dz[:-1] + dz[1:]) / 2, dz[-1] / 2]
    edge = np.r_[0, (w[:-1] + w[1:]) / 2, w[-1]]
    k = 4 if not MUT.get("wrong_weight") else 5

    def cell(zz):                                             # the w-integral of f^-k over each cell, exact
        q = (1 + zz[..., None] + edge / a) ** (1 - k)
        return a / (k - 1) * (q[..., :-1] - q[..., 1:])
    idx = np.arange(nz * nw).reshape(nz, nw)
    rows, cols, vals = [], [], []

    def link(i, j, g):
        rows.extend([i, j, i, j])
        cols.extend([i, j, j, i])
        vals.extend([g, g, -g, -g])
    link(idx[:-1].ravel(), idx[1:].ravel(), (cell((z[:-1] + z[1:]) / 2) / dz[:, None]).ravel())
    mid = (1 + z[:, None] + (w[:-1] + w[1:]) / 2 / a) ** -k
    link(idx[:, :-1].ravel(), idx[:, 1:].ravel(), (mid * vz[:, None] / dw[None, :]).ravel())
    rows.append(idx.ravel())
    cols.append(idx.ravel())
    vals.append((p * p * cell(z) * vz[:, None]).ravel())
    mat = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(nz * nw,) * 2)
    s = np.zeros(nz * nw)
    prof = cell(np.array(0.0))
    s[idx[0]] = prof / prof.sum()
    return float(s @ splu(mat.tocsc()).solve(s)) / (3 / a * kve(2, p) / kve(1, p) / p)


def compute():
    o = {}
    o["ratio"] = {(a, p): response(p, a) for a in (1e-1, 1e-2, 1e-4) for p in (0.3, 1, 3, 10)}
    o["grid"] = [abs(response(1, 1e-2, r, h) - 1) for r, h in ((1.09, 0.04), (1.045, 0.02), (1.03, 0.0133))]
    es = _load(os.path.join(HERE, "ell_scale.py"), "e8s_es")
    A, B = es.graviton_law()
    if MUT.get("running_sign"):
        A = -A
    rd = _load(os.path.join(HERE, "ell_si.py"), "e8s_si").readings()[0]
    vals = {}
    for tag in ("H", "D", "F"):
        el = rd[tag]
        l5 = (L_P ** 2 * el) ** (1 / 3)
        for k in (0.1, 1, 10):
            for n in (1.5, 6):
                vals[tag, k, n] = A * math.log(k * el / (n * l5)) + B
    o["c4"], o["turn"] = vals, math.exp(-B / A)                # c4 = 0 at k l/a = exp(-B/A)
    el = rd["D"]
    l5 = (L_P ** 2 * el) ** (1 / 3)
    o["heavy"] = [(rd[t] / (n * (L_P ** 2 * rd[t]) ** (1 / 3))) ** 4 for t, n in (("H", 6), ("F", 1.5))]
    x, s, ell, a = sp.symbols("x s ell a", positive=True)      # weights f^-7 over each wall
    plane = 8 * sp.integrate(s ** 2 / 2 * (1 + s / a) ** -7, (s, 0, sp.oo))
    inner = sp.integrate(s * (1 + x + s / a) ** -7, (s, 0, sp.oo))
    wall = 4 * ell * sp.integrate(sp.simplify(inner), (x, 0, sp.oo))
    o["weights"] = (sp.simplify(plane), sp.simplify(wall), sp.simplify(wall / plane))
    o["lever"] = el / (2 * 1.5 * l5)
    g = [sp.kronecker_product(sp.Matrix([[0, 1], [1, 0]]), sp.eye(2)),            # two walls' reflections
         sp.kronecker_product(sp.Matrix([[0, -sp.I], [sp.I, 0]]), sp.eye(2))]
    both = sp.Matrix.vstack(g[0] - sp.eye(4), (g[0] if MUT.get("parallel_walls") else g[1]) - sp.eye(4))
    o["held"] = len(both.nullspace())
    return o


def checks(o):
    r = [("Q0", "read", "M's words 637 and 638 verbatim", all(x in _item(n) for n, x in WORDS))]
    dev = max(abs(v - 1) for v in o["ratio"].values())
    g = o["grid"]
    r.append(("Q1", "computed", "response over the 5D graviton's, 12 cases: worst difference %.1e; at a = 0.01 l, p = "
              "1/l it falls with the grid: %.1e, %.1e, %.1e" % (dev, *g), dev < 1.5e-3 and g[0] > 3 * g[1] > 6 * g[2]))
    r.append(("Q2", "deduced", "the light content is the graviton's five polarizations", dev < 1.5e-3))
    lo, hi = min(o["c4"].values()), max(o["c4"].values())
    r.append(("Q3", "computed", "c4 from %.1f to %.1f; positive only for k l/a below %.3f" % (lo, hi, o["turn"]),
              -52 < lo < -50 and -39 < hi < -36 and abs(o["turn"] - 0.877) < 1e-3))
    r.append(("Q4", "deduced", "every witness: item 632's negative offsets, or Q3's freeze", hi < 0))
    p, w, q = o["weights"]
    a, ell = sp.symbols("a ell", positive=True)
    r.append(("Q5", "computed", "weights: plane %s, wall %s, ratio %s = %.0e at a = 1.5 l5" % (p, w, q, o["lever"]),
              p == a ** 3 / 15 and w == a ** 2 * ell / 30 and 1e19 < o["lever"] < 3e19))
    h = o["heavy"]
    r.append(("Q6", "computed", "(l/a)^4 = %.0e to %.0e across the window; coefficient and sign not computed" % tuple(h),
              1e64 < h[0] < h[1] < 1e80))
    r.append(("Q7", "computed", "spin directions two crossing walls reflect alike: %d" % o["held"], o["held"] == 0))
    r.append(("Q8", "deduced", "the shape gives sigma no positive value; no register row changes", hi < 0))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    names, caught = ("wrong_weight", "running_sign", "parallel_walls"), 0
    for m in names:
        MUT.clear()
        MUT[m] = True
        try:
            bad = [x[0] for x in checks(compute()) if not x[3]]
        except Exception as exc:                              # noqa: BLE001
            bad = [type(exc).__name__]
        caught += bool(bad)
        print("  mutant %-15s %s" % (m, "caught by " + ", ".join(bad) if bad else "MISSED"))
    MUT.clear()
    print("%d/%d caught" % (caught, len(names)))
    return caught == len(names)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
