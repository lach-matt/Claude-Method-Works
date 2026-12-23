#!/usr/bin/env python3
"""magnetic_rows.py -- item 676.  M: "Yes, the bulk is filled with this field, recheck the
rows."
The 95 rows of the register, read again with the bulk filled with magnetic charge (675), so that a small README's hole
can carry steps of magnetic charge (674). Labels: computed, READ, deduced, estimate. Nothing in the register is
changed.

  R0 (read) M's words 676.
  R1 (computed, exact) Our plane answers a field. It is made by the heavy field (660), and light's strength follows
     cos^2 of that field's angle (675), as the heavy field's own energy does. So a magnetic field squeezes our plane:
     along the lines it pulls as sqrt(1 + 2x), across them as 1/sqrt(1 + 2x), in sigma, x the field's energy density
     over sigma. That is the law Born and Infeld wrote down in 1934, for a magnetic field alone. 674 took a stiff
     plane, 1 + x and 1 - x.
  R2 (computed) So a hole is held by any charge of e over about 0.2 (1.0 of the matching charge), e the field's energy
     density at r_h over sigma. 674's upper end, 2.16, came from the stiff plane and is gone: more charge holds it
     nearer the middle. Started at rest in the middle it swings and stays. Near l: 14 holes solved in both bulks, field
     up to 0.89.
  R3 (computed) What our plane reads beside a held hole: a ring under r_h, and a small negative reading that the bulk's
     own zero does not share.
  R4 (estimate) The magnetic charge has to be heavy enough not to be torn out in pairs. Our plane's answer helps: the
     pull on a charge levels off at g sqrt(sigma). A body asks for 354 to 380 TeV; over 448 no field tears one out. By
     the same law a charge's own field weighs 384 TeV, whatever its core, so the two are close. AGENT, blind: 363 to
     417.
  R5 (estimate; AGENT) One step on the example README's hole is not too much, as 674 had it, and on a thin plane it
     holds through the write if a charge weighs over about 400 TeV. But the hole is half as wide as our plane is thick,
     so it sits inside our plane, and that could reverse it. Undecided.
  R6 (computed; estimate) Inside the hole the field's bend stays a fixed, tiny part of the hole's own, so the bounce
     (QB) is not disturbed. At the bounce our plane's light is squeezed thinner than l5, so a bound is given for that.
  R7 (computed; READ 2004.06084) The lines carry the heat, and position 2's matter does not feel them.
  R8 (computed) Missed at 671: a large neutral hole ends at 1.1 l and slides off.
  R9 (deduced) The verdict for each row, in data/magnetic_rows.json; ROWS-676.md.

python3 magnetic_rows.py [--selftest | --mutants]
"""
import json
import math
import os
import re
import sys

import numpy as np
import sympy as sp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import hold_charge as hc  # noqa: E402
import hold_reflect as hr  # noqa: E402
import pair_hole as ph  # noqa: E402

MUT, CACHE = {}, {}
HB, C, EV, TOP, ALPHA, BODY = hc.HB, hc.C, hc.EV, hc.TOP, hc.ALPHA, hc.BODY
WORDS = ("Yes, the bulk is filled with this field, recheck the rows.",)
THICK = 2.0e-20                                               # m, our plane's thickness at strength one (659)
FLOOR = 0.445e-9                                              # m, the least l (671)
FIELDS = (0.15, 0.3, 0.5, 1.0, 2.0, 12.4)                     # e, the field's energy density at r_h over sigma
SIZES = (hc.README, 1e17, BODY, 1e35, 1e50, 1e60)
CHANNELS = (1, 12)                                            # for each step of charge (674 C7)


def layer():
    """R1: our plane with light in it. Where light's strength follows cos^2 of the heavy field's angle (675), a magnetic
    field's energy adds to the heavy field's own wave, V = (1 + 2x) f^2 M^2/2 cos^2 u, x the field's energy density
    over sigma on a stiff plane. The wall's energy is then exact, and so is its sideways pull (the flux kept)"""
    u, s, x, size, x0 = sp.symbols("u s x A x0", positive=True)
    f, m = sp.symbols("f M", positive=True)
    tight = sp.integrate(f * f * m * sp.sqrt(1 + 2 * x) * sp.cos(u), (u, -sp.pi / 2, sp.pi / 2)) / (2 * f * f * m)
    # the wall has cos^2 u = sech^2(M y)
    extra = x * f * f * m * 2 * sp.integrate(sp.diff(sp.tanh(s), s), (s, 0, sp.oo)) / (2 * f * f * m)
    side = sp.simplify(sp.diff(size * tight.subs(x, x0 / size ** 2), size).subs(size, 1).subs(x0, x))
    return tight, sp.simplify(extra - x), side, [sp.series(q, x, 0, 2).removeO() for q in (tight, side)]


def plane():
    """R2: the static plane through a hole of r_h = 1 with a radial field, e/R^4 at a ring of radius R (x = sqrt(r^2 -
    1)): T_out (k_t + k_r) + 2 T_side k_s = 0, with R1's two pulls"""
    if "plane" not in CACHE:
        x, a, b, c, e = sp.symbols("x a b c e")
        t = sp.Function("t")(x)
        rad = sp.sqrt(1 + x ** 2)
        lapse, line, ring = x / rad, sp.sqrt(1 + rad ** 2 * t.diff(x) ** 2), rad * sp.sin(t)
        nx, nt, ex, et = -rad * t.diff(x) / line, 1 / (rad * line), 1 / line, t.diff(x) / line
        kt = nx * lapse.diff(x) / lapse
        ks = nx * rad.diff(x) / rad + nt * sp.cos(t) / sp.sin(t)
        kr = -((ex.diff(x) / line - rad * rad.diff(x) * et ** 2) * nx
               + (et.diff(x) / line + 2 * rad.diff(x) / rad * ex * et) * nt * rad ** 2)
        w = e / ring ** 4
        eq = (1 + w) * (kt + kr) + 2 * (1 - w) * ks if MUT.get("rigid") else (1 + 2 * w) * (kt + kr) + 2 * ks
        eq = eq.subs(t.diff(x, 2), c).subs(t.diff(x), b).subs(t, a)
        CACHE["plane"] = sp.lambdify((x, a, b, c, e), eq, "math", cse=True)
    return CACHE["plane"]


def meets(deg, e, far=60.0):
    """the plane that meets the hole deg degrees from its axis: its pull back (in 4 pi sigma r_h^2), its height far away,
    and itself"""
    f, a0, h = plane(), math.radians(deg), 1e-2

    def start(s):
        return f(h, a0 + s * h * h / 2, s * h, s, e)
    xs = np.linspace(-6, 6, 49)
    v = [start(s) for s in xs]
    s = min((brentq(start, p, q) for p, q, y, z in zip(xs, xs[1:], v, v[1:]) if y * z < 0 and abs(y) + abs(z) < 1e3),
            key=abs)

    def acc(x, a, b):
        e0, e1 = f(x, a, b, 0.0, e), f(x, a, b, 1.0, e)
        return -e0 / (e1 - e0)
    sol = solve_ivp(lambda x, y: [y[1], acc(x, *y)], (h, far), [a0 + s * h * h / 2, s * h], rtol=1e-8, atol=1e-11,
                    method="LSODA", dense_output=True).sol
    x = np.geomspace(15, far, 40)
    y, r = sol(x)[0], np.sqrt(1 + x * x)
    if not np.isfinite(y).all():
        raise ValueError("no smooth plane meets the hole here")
    rho, z = r * np.sin(y), r * np.cos(y)
    k = np.linalg.lstsq(np.array([rho ** -i for i in range(4)]).T, z, rcond=None)[0]
    return -k[1], k[0], sol, acc


def holds(e, angles=range(89, 15, -1)):
    """R2: a hole with this much charge: the angle where it rests, how far off, the plane's field there over sigma, and
    the same where it turns if it starts at rest in the middle (None: it does not turn in this range)"""
    rows, work = [(90.0, 0.0, -hr.PULL, 0.0)], 0.0
    for d in angles:
        try:
            c, y = meets(d, e)[:2]
        except ValueError:
            break
        c -= hr.PULL
        work += 4 * math.pi * (y - rows[-1][1]) * (c + rows[-1][2]) / 2
        rows.append((d, y, c, work))
        if c > 0 and work > 0:
            break
    d, y, c, w = map(np.array, zip(*rows))
    if c[-1] < 0:
        return None
    k = int(np.argmax(c > 0))
    s = -c[k - 1] / (c[k] - c[k - 1])
    rest = d[k - 1] + s * (d[k] - d[k - 1])

    def field(deg):
        return e / math.sin(math.radians(deg)) ** 4
    turn = None
    if w[-1] > 0:
        turn = d[-2] + w[-2] / (w[-2] - w[-1]) * (d[-1] - d[-2])
    return float(rest), float(y[k - 1] + s * (y[k] - y[k - 1])), field(rest), turn and field(turn), float(min(w))


def reading(deg, e, far=60.0):
    """R3: what our plane reads beside a held hole (r_h = 1): the ring on the plane, and Int R4_kk dlam along a radial
    light ray, over 1/r_h.  Nought at the equator"""
    sol, acc = meets(deg, e, far)[2:]
    x = np.unique(np.concatenate([np.linspace(1e-2, 3, 1501), np.geomspace(3, far, 1001)]))
    t, b = sol(x)
    c = np.array([acc(*q) for q in zip(x, t, b)])
    rad = np.sqrt(1 + x * x)
    lapse, line, ring = x / rad, np.sqrt(1 + rad ** 2 * b * b), rad * np.sin(t)
    d1 = lapse * np.sin(t) + rad * np.cos(t) * b
    d2 = np.sin(t) / rad ** 3 + 2 * lapse * np.cos(t) * b - ring * b * b + rad * np.cos(t) * c
    bend = (x * b * b + rad ** 2 * b * c) / line
    q1, n1, q2 = d1 / line, 1 / rad ** 3 / line, (d2 / line - d1 * bend / line ** 2) / line
    kk = 2 * (n1 * q1 / lapse - q2) / ring                        # G^r_r - G^t_t of the plane's own metric
    return math.sin(math.radians(deg)), float(np.trapezoid(kk / lapse * line, x))


def charge(e, n_bits):
    """steps of magnetic charge for a field of e sigma at r_h, for an n-bit README"""
    return math.sqrt(48 * e) / math.pi * hc.hole(n_bits)["match"] * 2 * ALPHA


def weight(field, n_bits, tries=None):
    """R4: the lightest magnetic charge (eV) that is not torn out in pairs where the field is this many sigma, through
    the write: g H = pi m^2/L, L = g^2/4 + ln(the tries), H = B/sqrt(1 + 2x) by R1's law.  Tens of percent"""
    x = charge(field, n_bits) / (4 * ALPHA)                      # g B r_h^2
    many = math.pi / ALPHA / 4 + math.log(x * x / (2 * math.pi) ** 3 * (tries or hc.WRITE * n_bits))
    return math.sqrt(x / math.sqrt(1 + 2 * field) * many / math.pi) * HB * C / EV / hc.hole(n_bits)["rh"]


def own():
    """R4: a magnetic charge's own field by R1's law, all the way in (eV), and the radius where it is sigma's equal"""
    sigma, g = hc.SIGMA / (HB * C), math.sqrt(math.pi / ALPHA)     # 1/m^4
    r0 = math.sqrt(g / (4 * math.pi * math.sqrt(sigma)))
    whole = quad(lambda s: 1 / (math.sqrt(s ** 4 + 1) + s * s), 0, np.inf)[0]
    return 4 * math.pi * sigma * r0 ** 3 * whole * HB * C / EV, r0


def cloud(e):
    """a held field's energy outside r_h, in 4 pi sigma r_h^3, with R1's law"""
    return quad(lambda s: 2 * e / s ** 2 / (math.sqrt(1 + 2 * e / s ** 4) + 1), 1, np.inf)[0]


def small(n_bits, steps=1, weigh=400e12):
    """R5: a hole with a few whole steps: e, what a step's leaving would set free (eV), and what stops it over the hole's
    heat, beside the ln of the write's clocks"""
    b = hc.hole(n_bits)
    e = [(k / charge(1.0, n_bits)) ** 2 for k in (steps, steps - 1)]
    free = (cloud(e[0]) - cloud(e[1])) * 4 * math.pi * hc.SIGMA * b["rh"] ** 3 / EV
    return e[0], free, (weigh - free) * EV / b["heat"], math.log(hc.WRITE * n_bits)


def inside(n_bits, e=0.5, ell=TOP):
    """R6: inside the hole the field over sigma goes as 1/R^4, our plane answers as sqrt(2x), 1/R^2, and so does the
    hole's own bend: their ratio, 4.5 sqrt(2e) r_h/l; and at the radius where the bounce sets in, 1.7 sqrt(r_h l5),
    if the plane's light can't be squeezed thinner than l5"""
    l5, rh = hr.length(n_bits, ell)
    even = 4.5 * math.sqrt(2 * e) * rh / ell
    thin = rh * math.sqrt(math.sqrt(2 * e) * l5 / THICK)          # where t/sqrt(2x) comes down to l5
    return even, even * max(1.0, thin / (1.7 * math.sqrt(rh * l5))) ** 2


def emission(n_bits, e=0.5):
    """R7: the lines' heat over the ordinary, for 1 and 12 channels a step (674 C7), with whole steps"""
    b = hc.hole(n_bits)
    ordinary = 0.5 * b["m"] * C ** 2 / b["write"]
    line = math.pi / 12 * b["heat"] ** 2 / HB
    return [k * max(1.0, charge(e, n_bits)) * line / ordinary for k in CHANNELS]


def life(n_bits, end=1e18):
    """R7: over a held hole's life, its charge going as r_h^2: the share of its energy that would go to position 2's
    fields if they are as many as ours, and to the bulk's gravitons (0.003 of an ordinary emission, 671); for 1 and 12
    channels"""
    x = np.geomspace((end / n_bits) ** (1 / 3), 1, 300)
    out = []
    for k in range(2):
        q = np.array([1 / emission(n_bits * y ** 3)[k] for y in x])
        out.append([float(np.trapezoid(2 * x * c * q / (1 + 2 * q), x)) for c in (1, 0.003)])
    return out


def writes(n_bits):
    """R7: the balanced write by the lines alone: they carry 2 of entropy for each E/T, so it needs E/3 and not E/2"""
    b = hc.hole(n_bits)
    return [b["write"] * 2 / 3 / k for k in emission(n_bits)]


def page():
    """R7: heat that goes as n T^2 with n as r_h^2 is steady, so E falls in a straight line, S as (1 - t)^(3/2), and what
    has left holds twice what the hole has lost: the time when the two are equal"""
    t = sp.symbols("t", positive=True)
    s = (1 - t) ** sp.Rational(3, 2)
    return sp.solve(sp.Eq(2 * (1 - s), s), t)[0]


def last(r0):
    """R8: a large neutral hole's energy left when it is down to 1.1 l, where nothing holds it"""
    return 3 * math.pi / 8 / 1.5 * 1.1 ** 2 * TOP / (r0 / 2)


class Answered(hc.Charged):
    """R2 near l: 674's two bulks, with our plane answering the field by R1's law"""
    def residual(self, u, bt, jacobian=True):
        r, jac = ph.Pair.residual(self, u, bt, jacobian)
        n, b, m, fk = self.n, self.b, 5 * self.n, hc.ring()
        jets = [self.s.D[j] @ u[q * n:(q + 1) * n] for q in range(5) for j in hc.DT.JETS]
        a = [self.s.rg[b], self.s.xg[b], bt] + [x[b] for x in jets]
        v = np.real(np.broadcast_to(fk(*a), b.shape))
        push = 3 * (1 + 1 / self.ratio)
        w = np.sqrt(1 + 2 * self.q * v / push)
        d, p, dd, dp = push * (w - 1), push * (1 - 1 / w), self.q / w, self.q / w ** 3
        add = ((0, (d + 2 * p) / 3, (dd + 2 * dp) / 3), (1, (d + 2 * p) / 3, (dd + 2 * dp) / 3),
               (4, -(p + 2 * d) / 3, -(dp + 2 * dd) / 3))
        for k, s, _ in add:
            r[m + k * n + b] += s
        if jacobian:
            for i in range(30):
                c = list(a)
                c[3 + i] = a[3 + i] + 1e-30j
                c = np.broadcast_to(np.imag(fk(*c)) / 1e-30, b.shape)
                if c.any():
                    q, j = divmod(i, 6)
                    for k, _, s in add:
                        jac[m + k * n + b, q * n:(q + 1) * n] += (s * c)[:, None] * self.s.D[hc.DT.JETS[j]][b]
        return r, jac


def table():
    """the verdicts, one for each row"""
    return json.load(open(os.path.join(HERE, "data", "magnetic_rows.json"), encoding="utf-8"))


def before():
    """671's verdicts, read from its own page"""
    s = open(os.path.join(D68, "ROWS-671.md"), encoding="utf-8").read()
    parts = re.split(r"\n## (\d)\. ", s)
    out = {}
    for k, text in zip(parts[1::2], parts[2::2]):
        names = [m for m in re.findall(r"^\| ([A-Za-z0-9']+) \|", text, re.M) if m != "Row"]
        if k == "5":
            names = [x.strip(" .\n") for x in text.split("\n\n")[1].split(",")]
        out.update({n.strip(): int(k) for n in names})
    return out


def register():
    import contextlib
    import io
    sys.path[:0] = [D68]
    with contextlib.redirect_stdout(io.StringIO()):
        import warptheorem as w
    return [n.split()[0] for _, n, _, _ in w.LEMMAS_NOW]


def compute(live=True):
    text = " ".join(el._item(676).split())
    d = table()
    o = {"words": all(w in text for w in WORDS), "layer": layer(), "holds": {e: holds(e) for e in FIELDS}}
    if not live:
        return o
    o.update({"read": [reading(o["holds"][e][0], e) for e in FIELDS[1:]], "level": reading(89.999, 0.0),
              "weight": {n: (weight(0.66, n), weight(1.4, n, 1e6), weight(1e4, n)) for n in SIZES}, "own": own(),
              "small": small(hc.README),
              "inside": {n: inside(n) for n in (BODY, 1e37)}, "floor": inside(BODY, ell=FLOOR),
              "heat": {n: emission(n) for n in (hc.README, 1e22, BODY)}, "life": life(BODY), "write": writes(BODY),
              "page": page(), "last": last(8.87e-3), "rows": d["rows"], "before": before(), "register": register(),
              "full": d["full"]})
    p = Answered(14, 2.0, d["q"])
    o["live"] = float(np.abs(p.residual(np.array(d["state"]), 0.35, False)[0]).max())
    return o


def checks(o):
    r = [("R0", "read", "M's words 676", o["words"])]
    tight, extra, side, low = o["layer"]
    x = sp.Symbol("x", positive=True)
    r.append(("R1", "computed, exact",
              "with a field in it our plane pulls %s along the lines and %s across, in sigma; for a weak "
              "field %s and %s, Maxwell's" % (tight, side, *low), extra == 0 and sp.simplify(tight ** 2 - 1 - 2 * x) == 0
              and sp.simplify(tight * side - 1) == 0 and low == [1 + x, 1 - x]))
    h = o["holds"]
    held = {e: v for e, v in h.items() if v}
    r.append(("R2", "computed", "a charge of e holds from 0.2 up, with no upper limit found: " + "; ".join(
        "e %.4g rests %.0f deg, %.2f off, field %.2f" % (e, *v[:3]) for e, v in held.items()),
              h[FIELDS[0]] is None and len(held) == len(FIELDS) - 1 and all(
                  v[2] > 0.6 for v in held.values()) and held[FIELDS[-1]][0] > 88))
    if "read" not in o:
        return r
    turns = [v[3] for v in held.values() if v[3]]
    r.append(("R2", "computed",
              "one that starts at rest in the middle swings and stays; the field where it turns is %s, at "
              "least %.2f" % (", ".join("%.2f" % q for q in turns), min(turns)), 1.2 < min(turns) < 1.45))
    q = o["full"]
    r.append(("R2", "computed, numerical",
              "near l, both bulks: %d holes, ring %.2f to %.2f l, field %.2f to %.2f; the last one "
              "leaves %.0e" % (len(q), q[-1][1], q[0][1], q[0][4], q[-1][4], o["live"]),
              o["live"] < 1e-6 and q[-1][4] > 0.85))
    rings, sums = zip(*o["read"])
    r.append(("R3", "computed, numerical",
              "a held hole's ring on our plane is %s r_h; a radial ray's reading there %s over "
              "r_h; in the middle %.0e" % (", ".join("%.2f" % v for v in rings), ", ".join("%.3f" % v for v in sums),
                                          o["level"][1]), abs(o["level"][1]) < 1e-6 and all(-0.2 < v < 0 for v in sums)))
    w = o["weight"]
    r.append(("R4", "estimate", "a magnetic charge keeps to a resting hole over " + "; ".join(
        "%.0f TeV (%.1e bits; from the middle %.0f, at any field %.0f)" % (a / 1e12, n, b / 1e12, c / 1e12)
        for n, (a, b, c) in w.items()), 340e12 < w[BODY][0] < 420e12 and w[1e60][2] < 620e12))
    r.append(("R4", "estimate", "its own field weighs %.0f TeV, within %.1e m, about our plane's thickness" % (
        o["own"][0] / 1e12, o["own"][1]), 380e12 < o["own"][0] < 390e12 and 0.8 < o["own"][1] / THICK < 1.3))
    e, free, stop, need = o["small"]
    r.append(("R5", "estimate",
              "one step on the example README's hole is e = %.1f; its leaving frees %.0f TeV; at 400 TeV %.0f of the "
              "hole's heat stops that, and the write needs %.0f; the hole is %.2f of our plane's thickness" % (
                  e, free / 1e12, stop, need, hc.hole(hc.README)["rh"] / THICK), stop > need))
    (a, b), (_, c) = o["inside"][BODY], o["inside"][1e37]
    r.append(("R6", "computed; estimate",
              "inside, the field's bend stays %.0e of a body's own (%.0e at the floor of l); at the "
              "bounce at most %.0e (%.0e), and %.2f at 1e37 bits" % (a, o["floor"][0], b, o["floor"][1], c),
              b < 1e-5 and o["floor"][1] < 1e-2 and c < 1))
    h = o["heat"]
    r.append(("R7", "computed; READ",
              "the lines' heat over the ordinary: %.2f to %.1f for the example, %.0f to %.0f at 1e22 "
              "bits, %.0e to %.0e for a body, whose write takes %.1f to %.1f ms" % (
                  *h[hc.README], *h[1e22], *h[BODY], *(1e3 * v for v in o["write"][::-1])), h[BODY][0] > 1e6))
    r.append(("R7", "estimate",
              "for a body at most %.0e to %.0e of E goes to position 2's fields, %.0e to the bulk; Page's "
              "time %.3f of the life" % (o["life"][1][0], o["life"][0][0], o["life"][0][1], o["page"]),
              o["life"][0][0] < 5e-6 and abs(o["page"] - 0.2369) < 1e-3))
    r.append(("R8", "computed",
              "missed at 671: a large neutral hole slides off at 1.1 l with %.1e of the Earth cap's E left" %
              o["last"], 1e-3 < o["last"] < 2e-3))
    names, old = [x["row"] for x in o["rows"]], o["before"]
    r.append(("R9", "read", "the %d verdicts cover the register's %d rows once each, and 671's %d" % (
        len(names), len(o["register"]), len(old)),
              sorted(names) == sorted(o["register"]) and sorted(old) == sorted(names)
              and all(x["was"] == old[x["row"]] for x in o["rows"])))
    n = {}
    for v in o["rows"]:
        n[v["now"]] = n.get(v["now"], 0) + 1
    r.append(("R9", "deduced", "; ".join("%s: %d" % kv for kv in sorted(n.items())), sum(n.values()) == 95))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    """a stiff plane, 674's: a strong charge must then fail to hold"""
    MUT["rigid"] = True
    CACHE.clear()
    try:
        bad = [x[0] for x in checks(compute(live=False)) if not x[3]]
    except Exception as x:
        bad = [type(x).__name__]
    MUT.clear()
    CACHE.clear()
    print("  [%s] rigid: %s" % ("caught" if bad else "MISSED", ", ".join(bad)))
    print("mutants: %d/1" % bool(bad))
    return bool(bad)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
