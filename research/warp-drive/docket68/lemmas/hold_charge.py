#!/usr/bin/env python3
"""hold_charge.py -- item 674.  M: "Yes, work out whether a charge could hold it. And look to the offset work and the EM
spectrum".  Whether a charge kept to our plane can hold the small hole that 671 lets slide off, which charges a hole
keeps, and what the offset and the electromagnetic spectrum have to say.
Worked in the conversation (computed, numpy + scipy + sympy; READ where marked; deduced where marked); 2026-12-23.
Built on hold_reflect.py (672, K11) and pair_hole.py (671).  AGENT: found again by an agent in this session that had
not seen these results; a second one looked up the sources.  Units c = 1 in the formulas.

  C0 (read) M's words 674.
  C1 (computed, exact; AGENT) The rule for any holder.  Stress on our plane beside the hole pulls it back as 4 pi r_h^2
     Int (rho - p_out + 2 p_side) dr/r^2, to first order.  The offset gives rho + p = 0, exactly nothing, whatever its
     size.  Light on its way in or out gives nothing.  A cloud of any scalar field (the heavy, the separate and the
     light fields, if they gathered there) pushes the hole off.  Field lines that stand still, electric or magnetic, give
     4 u, the most any of these gives.
  C2 (computed; AGENT) So a charge can hold it.  Between 0.92 and 2.16 times the charge whose repulsion would match the
     hole's own gravity, the hole has a place to rest and the plane is under tension everywhere.  At rest the field's
     energy at the hole is half to all of the plane's own push: 2.1 to 2.9e32 V/m or 7 to 10e23 T, the same for every
     README.  For a body it holds 3e7 to 2e8 J in all.  (The lower end is firm.  The upper one assumes that the field
     keeps Maxwell's law where it is as dense as the plane, and that is not known.)
  C3 (computed, numerical) The whole solution, the field's own gravity in it: between bulks of 2 : 1 a hole 0.48 l wide
     is held for e = 0.15 to 0.25 (N = 14; at N = 18 our side's part agrees to 1e-4).  At 671 none under about 1.1 l
     was.
  C4 (estimate; AGENT) Electric charge fails.  The example README's hole loses it in about 100 clocks as heat, a body's
     in less than one, by tearing pairs out of the vacuum.
  C5 (computed; READ; AGENT) A new force carried by ordinary matter fails for a body.  If it has no end of reach, the
     tests in orbit leave it 8e-12 of gravity's strength (Fayet, 2507.02723), and it needs 0.84 to 4.7.  If it has one,
     L, the hole forgets it in (L/r_h)^2 clocks: Mirbabayi and Gruzinov, 1303.2665, "gamma = m^2 r_g", solved here for
     our plane's hole and the same.  A body's write needs L above 4.7 cm, and the table-top tests leave at most 27 to 41
     um (Lee 2020).  It could hold a README of up to 1e25 bits.  A charge with no end of reach that no ordinary matter
     carries is not ruled out, and nothing points to one.
  C6 (computed) The spectrum.  A force's reach is a place on it, the energy of its carrier.  The offset's own length, 88
     um, is 2.2 meV, in the far infrared, and the table-top tests rule out a force of this strength there.  They ask for
     5 meV at least.  A body's write asks for 4 micro-eV at most, a radio wave.
  C7 (computed; READ; AGENT) Magnetic charge passes.  A hole can't shed it: Maldacena, 2004.06084, "a magnetically
     charged one cannot be neutralized with ordinary matter".  It comes in whole steps, and a body's hole needs 1.4 to
     3.2e8 of them (14 % more if the weak force's symmetry comes back so near it, as he finds).  Pairs stay away if
     monopoles weigh more than about 500 TeV (rough).  The field's lines also carry the hole's heat off, one to ten
     channels to a step ("greatly enhance Hawking radiation effects"), so a body's write takes milliseconds in place of
     hours, for the same energy.  No monopole has ever been seen.
  C8 (computed; READ; AGENT) The same can be done with no monopole, by flux that runs in at one mouth and out at
     another: "charge without charge" (Misner and Wheeler, 1957).  A body's mouth needs 0.6 to 1.3 micro-webers, what a
     weak fridge magnet gives through one to three square centimetres.  But the flux through a mouth never changes. A
     mouth has to be born with it.  A hole made by ordinary infall has none, for good.
  C9 (computed) Light as the holder, of any colour, fails: the hole would swallow 1e18 times what it gives out.
  C10 (estimate; AGENT) The small end is apart.  Under about 1e17 bits the hole's own heat shakes it out of the well,
     one whole step is too much for the example README, and its hole is narrower than our plane is thick.
  So a charge can hold it, a charge is what holds best, and the one kind known that a hole keeps is magnetic.

What this does not show: how a mouth is born with flux through it; what the field does to our plane where it is as
dense as the plane; that light's lines are kept to our plane (taken from the record: light is); what a body's hole gives
out with the right count of kinds (107 are counted at every size, as in the record).
python3 hold_charge.py [--selftest | --mutants]     (about 45 s each)
"""
import json
import math
import os
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import ell_leak as el  # noqa: E402
import hold_reflect as hr  # noqa: E402
import pair_hole as ph  # noqa: E402
import t3_powerlaw_top as t3  # noqa: E402

cp, DT = ph.cp, ph.DT
MUT, CACHE = {}, {}
HB, C, G, EV, TOP = hr.HB, hr.C, hr.G, hr.EV, hr.TOP
EPS, ALPHA = 8.8541878128e-12, 1 / 137.035999
README, BODY = hr.README, hr.BODY
WORDS = ("Yes, work out whether a charge could hold it.", "And look to the offset work and the EM spectrum")
HOLDS = (0.1725, 0.9599)                                      # 672 K11: e, the field's energy at the hole over sigma
WRITE = 8.63e14 / README                                      # clocks for each bit (face2_open W2)
SIGMA = 3 * C ** 4 / (8 * math.pi * G * TOP ** 2)             # J/m^3, 671
OFFSET = 88.1e-6                                              # m, the dark energy's own length (640)
G_B, G_BL = 7.7e-25, 1.1e-25                                  # READ: Fayet 2507.02723, spin 1, 95 %
M_W = 80.4e9                                                  # eV


def rule():
    """C1: what stress near the hole pulls it back.  To first order in it the plane's height is 1 + h, sigma box h =
    tau^ab R_anbn, and at the hole's middle slice N dV = 4 pi r^2 dr"""
    r, m, e = sp.symbols("r mu e", positive=True)
    rho, po, ps = sp.symbols("rho p_out p_side")
    f = 1 - m / r ** 2
    tidal = (-f.diff(r) / (2 * r), -f.diff(r) / (2 * r), (1 - f) / r ** 2, (1 - f) / r ** 2)     # t, r and the ring
    stress = (-rho, po, ps, ps)
    pull = sp.simplify(sum(a * b for a, b in zip(stress, tidal)) * r ** 4 / m)
    u, g = sp.symbols("u g", positive=True)
    kinds = {"offset": (u, -u, -u), "radial light": (u, u, 0), "gas of light": (u, u / 3, u / 3),
             "still dust": (u, 0, 0), "field lines": (u, -u, u), "scalar cloud": (g ** 2 / 2, g ** 2 / 2, -g ** 2 / 2)}
    if MUT.get("side"):
        pull = rho - po
    got = {k: sp.simplify(pull.subs({rho: v[0], po: v[1], ps: v[2]}, simultaneous=True)) for k, v in kinds.items()}
    far = sp.integrate(4 * e / r ** 6, (r, 1, sp.oo))        # a charge's field, r_h = 1: the slope over the height
    return sp.expand(pull), got, far


def ring():
    """C3: 1/R^4 at the plane, R the ring's own radius there"""
    if "ring" not in CACHE:
        j = DT.jetsyms(cp.FUNCS)
        none = {sp.Symbol("P" + k): 0 for k in DT.JETS}
        e = (1 / cp.fw_metric(j)[3, 3] ** 2).subs(cp.th, sp.pi / 3).subs({cp.mu: 0, cp.lam: 0}).subs(none)
        args = [cp.X, cp.u, cp.bt] + [sp.Symbol(a + k) for a in cp.FUNCS[:5] for k in DT.JETS]
        CACHE["ring"] = sp.lambdify(args, e, "numpy", cse=True)
    return CACHE["ring"]


class Charged(ph.Pair):
    """671's two bulks (l1 = 1) with a radial field kept to the plane: kappa^2 (rho, p_out, p_side) = (q, -q, q)/R^4"""
    def __init__(self, n, ratio, q):
        super().__init__(n, ratio)
        self.q = q

    def residual(self, u, bt, jacobian=True):
        r, jac = super().residual(u, bt, jacobian)
        n, b, m, fk = self.n, self.b, 5 * self.n, ring()
        jets = [self.s.D[j] @ u[q * n:(q + 1) * n] for q in range(5) for j in DT.JETS]
        a = [self.s.rg[b], self.s.xg[b], bt] + [x[b] for x in jets]
        v = np.real(np.broadcast_to(fk(*a), b.shape))
        signs = ((0, 1), (1, 1), (4, 1 if MUT.get("ring") else -1))
        for k, s in signs:
            r[m + k * n + b] += s * self.q * v
        if jacobian:
            for i in range(30):
                c = list(a)
                c[3 + i] = a[3 + i] + 1e-30j
                c = np.broadcast_to(np.imag(fk(*c)) / 1e-30, b.shape)
                if c.any():
                    p, j = divmod(i, 6)
                    for k, s in signs:
                        jac[m + k * n + b, p * n:(p + 1) * n] += s * self.q * c[:, None] * self.s.D[DT.JETS[j]][b]
        return r, jac

    def part(self, u, bt):
        """the hole's width, its area, our side's part, and e"""
        w = self.read(u, bt)
        return (*w, self.q / (3 * (1 + 1 / self.ratio)) / w[0] ** 4)


def fades(m, plane=True):
    """C5: the rate at which a hole of radius 1 loses a field of reach 1/m, per clock.  psi = R^2 E obeys psi_tt = r^2
    d_x(psi_x/r^2) - f m^2 psi, x the hole's own length; psi = exp(-g (t + x)) h(r), h smooth at the hole and nothing
    far away"""
    p = 2 if plane else 1

    def shoot(g):
        d = 1e-6
        a = (m * m - 2 * g) / (p - 2 * g)

        def go(r, y):
            f, fp = 1 - r ** -p, p * r ** (-p - 1)
            return [y[1], ((2 / r) * (f * y[1] - g * y[0]) + m * m * y[0] + 2 * g * y[1] - fp * y[1]) / f]
        s = solve_ivp(go, (1 + d, max(12 / m, 40)), [1 + a * d, a], rtol=1e-10, atol=1e-14, method="LSODA")
        return np.sign(s.y[0, -1]) * math.log1p(abs(s.y[0, -1]))
    return brentq(shoot, 0.3 * m * m, 1.7 * m * m, xtol=1e-12)


def hole(n):
    """a README of n bits: radius, mass, clock, the charge whose repulsion matches gravity (in e), heat (J)"""
    rh = hr.length(n, TOP)[1]
    m = 3 * math.pi * C ** 2 * rh ** 2 / (8 * 1.5 * G * TOP)
    return {"rh": rh, "m": m, "clock": rh / C, "match": math.sqrt(4 * math.pi * EPS * G) * m / EV,
            "heat": HB * C / (2 * math.pi * rh), "write": WRITE * n * rh / C}


def width():
    """672 K11: the two charges that hold, over the matching one"""
    return [math.sqrt(48 * e) / math.pi for e in HOLDS]


def rests(e=0.35):
    """C2, C10: where a hole with this charge rests, how dense the field is there, and how deep the well, in sigma r_h^3.
    The plane keeps its tension while sin^4 of the angle is above e"""
    def over(d):
        c, y = hr.pull_back(d, e, 1, 60.0)
        return c - hr.PULL, y
    d = brentq(lambda x: over(x)[0], 62, 70, xtol=0.05)
    pts = [(0.0, over(d)[1])] + [over(x) for x in (62, 58, 54, 51)]
    return d, pts[0][1], e / math.sin(math.radians(d)) ** 4, 4 * math.pi * np.trapezoid(*zip(*pts))


def kept(q, stay):
    """C5: the most e-folds a fading charge may lose over the write: it starts at q, the README brings half as much
    again over the write, and it may not fall under stay"""
    if q <= stay:
        return 0.0
    return brentq(lambda g: q * (math.exp(-g) + (1 - math.exp(-g)) / (2 * g)) - stay, 1e-3, 60) \
        if q * (1.5 - 1e-3) > stay else 0.0


def reaches():
    """C5, C6: the longest reach the table-top tests leave at each strength, and the largest README such a force holds"""
    rows = [(float(c.split()[0]) * 1e-3, float(c.split()[3])) for c in "|".join(t3.TABLE_11_4.splitlines()).split("|")]
    x, y = [math.log(r[0]) for r in rows], [math.log(r[1]) for r in rows]
    lo, hi = width()

    def longest(alpha):
        i = max(k for k in range(len(y)) if y[k] > math.log(alpha))
        t = (y[i] - math.log(alpha)) / (y[i] - y[i + 1])
        return math.exp(x[i] + t * (x[i + 1] - x[i]))
    best = (0,)
    for q in np.linspace(lo * 1.001, hi, 60):
        g, lam = kept(q, lo), longest(q * q)
        if g:                                                 # (lam/r_h)^2 g = WRITE N, and r_h goes as N^(1/3)
            unit = hole(1.0)["rh"]
            n = ((lam / unit) ** 2 * g / WRITE) ** 0.6
            best = max(best, (n, q, lam))
    b = hole(BODY)
    need = b["rh"] * math.sqrt(WRITE * BODY / kept(hi, lo))
    ex = hole(README)
    return {"best": best, "need": need, "ends": (longest(lo ** 2), longest(hi ** 2)), "most": kept(hi, lo),
            "readme": ex["rh"] * math.sqrt(WRITE * README / kept(hi, lo))}


def electric():
    """C4: how fast an electric charge goes.  The smallest holes lose it as heat (estimate), the others by tearing pairs
    out of the vacuum (Schwinger, 672 K11)"""
    a, b = hole(README), hole(BODY)
    zeta3, weight = 1.2020569, 12 + 20 + 6                    # sum of (states x charge^2): leptons, quarks, W
    each = 4 * math.pi * 0.75 * zeta3 / math.pi ** 2 / (2 * math.pi) ** 3      # one state's count in a clock
    lean = math.pi ** 2 / (9 * zeta3) * 2 * math.pi * ALPHA    # d ln(count)/d(mu/T), and mu/T for one charge
    slow = 1 / (2 * each * weight / 2 * lean)
    field = [math.sqrt(2 * e * SIGMA / EPS) for e in (0.51, 1)]    # C2: the least and the most at a place of rest
    return {"clocks": slow, "field": field, "tesla": [x / C for x in field], "a": a, "b": b,
            "pair": [math.sqrt(HB * C * EV * x) / EV for x in field]}


def magnetic():
    """C7, C8: monopoles, flux, the write"""
    lo, hi = width()
    unit = 1 / (2 * ALPHA)                                    # one whole step of magnetic charge, in e
    a, b = hole(README), hole(BODY)
    n = [x * b["match"] / unit for x in (lo, hi)]
    one = [README * (unit / (x * a["match"])) ** 1.5 for x in (hi, lo)]
    flux = [x * 2 * math.pi * HB / EV for x in n]
    lines = math.pi / 12 * b["heat"] ** 2 / HB                # W, one line's worth of heat (Maldacena's (16))
    old = 0.5 * b["m"] * C ** 2 / b["write"]
    new = [0.5 * b["m"] * C ** 2 / (old + k * lines) for k in (n[0], 9 * n[1])]
    gb = [x / (4 * ALPHA) / b["rh"] ** 2 for x in n]          # g B at the hole, m^-2: g^2/(4 pi) = 1/(4 alpha)
    g2 = math.pi / ALPHA                                      # g^2
    tries = [math.log((x * b["rh"] ** 2) ** 2 / (2 * math.pi) ** 3 * WRITE * BODY) + g2 / 4 for x in gb]
    heavy = [math.sqrt(x * t / math.pi) * HB * C / EV for x, t in zip(gb, tries)]
    corona = [math.sqrt(x * 2 * ALPHA) / (M_W * EV / (HB * C)) for x in gb]     # in r_h: where e B = m_W^2
    energy = [x * x * G * b["m"] ** 2 / (2 * b["rh"]) for x in (lo, hi)]
    return {"n": n, "one": one, "flux": flux, "old": b["write"], "new": new, "heavy": heavy, "corona": corona,
            "energy": energy, "a": [x * a["match"] / unit for x in (lo, hi)], "watts": (old, n[0] * lines)}


def light():
    """C9: light of any colour as the holder: the gas of light that pulls as the least charge does, and what the hole
    would swallow of it"""
    b = hole(BODY)
    dense = 4 * HOLDS[0] / 5 / (4 / 3) * SIGMA                # (4/3) u int dr/r^2 = 4 e int dr/r^6
    return dense, 4 * math.pi * b["rh"] ** 2 * C * dense, 0.5 * b["m"] * C ** 2 / b["write"]


def ev(length):
    return HB * C / length / EV


def compute(live=True):
    text = " ".join(el._item(674).split())
    one = hr.pull_back(89.0, 0.01, 1)
    o = {"words": all(w in text for w in WORDS), "rule": rule(), "one": one[0] / one[1] / 0.01, "width": width(),
         "electric": electric(), "magnetic": magnetic(), "light": light(), "reach": reaches(), "rests": rests(),
         "fades": {(m, p): fades(m, p) for m in (0.2, 0.1, 0.05, 0.02, 0.01) for p in (True, False)}}
    d = json.load(open(os.path.join(HERE, "data", "hold_charge.json"), encoding="utf-8"))
    o["rows"] = d["rows"]
    if live:
        p = Charged(14, 2.0, 0.04)
        u, s = p.solve(np.array(d["start"]), 0.35, maxit=5)
        o["live"] = s, p.part(u, 0.35)
    return o


def checks(o):
    r = [("C0", "read", "M's words 674", o["words"])]
    form, got, far = o["rule"]
    r.append(("C1", "computed, exact", "what pulls the hole back is (%s); %s" % (
        form, "; ".join("%s %s" % kv for kv in got.items())),
              str(form) in ("-p_out + 2*p_side + rho", "2*p_side - p_out + rho", "2*p_side + rho - p_out")
              and got["offset"] == 0 and got["radial light"] == 0 and got["field lines"] == 4 * sp.Symbol(
                  "u", positive=True) and got["scalar cloud"] == -sp.Symbol("g", positive=True) ** 2))
    r.append(("C1", "computed", "a charge's pull back, %s e y; the plane solved at 1 degree gives %.3f" % (
        far / sp.Symbol("e", positive=True), o["one"]),
              far == sp.Rational(4, 5) * sp.Symbol("e", positive=True) and abs(o["one"] - 0.8) < 0.03))
    q = o["electric"]
    r.append(("C2", "computed", "charges of %.3f to %.3f of the matching one hold; with e = 0.35 the hole rests at %.1f "
              "deg, %.2f r_h off, the field %.2f of sigma there; %.2g to %.2g V/m, or %.1g to %.1g T, at every size; "
              "for a body %.2g to %.2g J" % (
                  *o["width"], *o["rests"][:3], *q["field"], *q["tesla"], *o["magnetic"]["energy"]),
              abs(o["width"][0] - 0.916) < 2e-3 and abs(o["width"][1] - 2.161) < 2e-3 and 0.50 < o["rests"][2] < 0.53
              and 2.1e32 < q["field"][0] < 2.2e32))
    bare = [x for x in o["rows"] if x["q"] == 0.02 and x["N"] == 14]
    two = [x for x in o["rows"] if x["q"] == 0.04 and x["ratio"] == 2]
    by = {x["N"]: x for x in two}
    r.append(("C3", "computed, numerical", "the whole solution, 2 : 1, %.3f l wide, e = %.3f: our side holds %s (xi^2 "
              "%s); with e = 0.08 it gives way near 1 : %.1f" % (
                  two[0]["R4"], two[0]["e"], " and ".join("%.4f (N = %d)" % (x["share"], x["N"]) for x in two),
                  " and ".join("%.0e" % x["xi2"] for x in two), max(x["ratio"] for x in bare if x["xi2"] < 0.05)),
              len(two) > 1 and abs(by[14]["share"] - by[18]["share"]) < 5e-3 and by[18]["xi2"] < by[14]["xi2"] < 0.01))
    if "live" in o:
        s, w = o["live"]
        r.append(("C3", "computed", "solved now at N = 14: %.4f l wide, our side %.4f, e = %.4f (residual %.0e)" % (
            w[0], w[2], w[3], s), s < 1e-7 and abs(w[2] - 0.5604) < 3e-4 and abs(w[3] - 0.1689) < 3e-4))
    r.append(("C4", "estimate", "electric: the example README's hole wants %.1f to %.1f e and loses it in %.0f clocks; "
              "a body's, %.2g to %.2g e, tears out pairs of up to %.1f TeV and loses it in less than one" % (
                  *(x * q["a"]["match"] for x in o["width"]), q["clocks"],
                  *(x * q["b"]["match"] for x in o["width"]), q["pair"][1] / 1e12), 30 < q["clocks"] < 300))
    off = max(abs(v / (m * m / (1 + m)) - 1) for (m, p), v in o["fades"].items() if p)
    ends = [o["fades"][0.01, p] / 1e-4 for p in (True, False)]
    r.append(("C5", "computed", "a force of reach L is forgotten at (r_h/L)^2 per clock, here %.3f and %.3f of it at "
              "r_h/L = 0.01; (r_h/L)^2/(1 + r_h/L) fits to %.1g" % (*ends, off),
              off < 0.01 and all(0.98 < x < 1 for x in ends)))
    w = o["reach"]
    r.append(("C5", "computed", "so to last a body's write it must reach %.1f cm (carriers under %.1f micro-eV); the "
              "table-top tests leave %.0f to %.0f um at these strengths; it can hold a README of up to %.1g bits" % (
                  100 * w["need"], ev(w["need"]) * 1e6, w["ends"][1] * 1e6, w["ends"][0] * 1e6, w["best"][0]),
              0.04 < w["need"] < 0.055 and w["need"] > 1000 * w["ends"][0] and 1e24 < w["best"][0] < 1e26))
    unit = G * (1.66053907e-27) ** 2 / (HB * C)
    b, bl = G_B ** 2 / (4 * math.pi) / unit, G_BL ** 2 / (4 * math.pi) / unit / 4
    r.append(("C5", "READ, converted", "a force with no end of reach has at most %.0e (baryons) or %.0e (B - L) of "
              "gravity's strength; it takes %.2f at least" % (b, bl, o["width"][0] ** 2),
              7e-12 < b < 9e-12 and 3e-14 < bl < 5e-14))
    r.append(("C6", "computed", "on the spectrum: the offset's length is a carrier of %.2f meV, the table-top's %.1f "
              "meV, l %.0f meV, the example README's least reach %.1f MeV, a body's hole %.2f GeV" % (
                  ev(OFFSET) * 1e3, ev(w["ends"][0]) * 1e3, ev(TOP) * 1e3, ev(w["readme"]) / 1e6,
                  ev(q["b"]["rh"]) / 1e9),
              abs(ev(OFFSET) * 1e3 - 2.24) < 0.01 and ev(OFFSET) < ev(w["ends"][0]) < ev(TOP)))
    m = o["magnetic"]
    r.append(("C7", "computed; READ", "magnetic: a body's hole wants %.2g to %.2g whole steps; the example README less "
              "than one (%.2f to %.2f), one step holding %.1g to %.1g bits; pairs stay away if monopoles weigh over "
              "%.0f to %.0f TeV" % (*m["n"], *m["a"], *m["one"], *(x / 1e12 for x in m["heavy"])),
              1.3e8 < m["n"][0] < 1.4e8 and m["a"][1] < 1 and 1.5e16 < m["one"][0] < 2.5e16))
    r.append(("C7", "estimate; READ", "the lines carry heat: %.1g W beside %.1g W, and the write goes from %.1f "
              "hours to %.1f to %.1f ms" % (
                  m["watts"][1], m["watts"][0], m["old"] / 3600, *(1e3 * x for x in m["new"][::-1])),
              m["watts"][1] > 1e5 * m["watts"][0] and m["new"][0] < 0.1))
    r.append(("C8", "computed", "the same as flux through the hole: %.2g to %.2g Wb for a body, a 5 mT magnet's through "
              "%.1f to %.1f cm^2" % (*m["flux"], *(x / 5e-3 * 1e4 for x in m["flux"])),
              5e-7 < m["flux"][0] < 6e-7 and m["flux"][1] < 1.5e-6))
    dense, eats, gives = o["light"]
    r.append(("C9", "computed", "light of any colour: %.1g J/m^3 all round, %.0e W swallowed where the hole gives out "
              "%.0e" % (dense, eats, gives), eats > 1e15 * gives))
    a, b = q["a"], q["b"]
    well = [0.6 * SIGMA * x["rh"] ** 3 / x["heat"] for x in (a, b)]      # 0.6 at best (AGENT)
    least = README * (math.log(WRITE * README) / well[0]) ** 0.75
    r.append(("C10", "estimate", "the well is %.2f sigma r_h^3 at e = 0.35; at 0.6, the best, %.1f of the example "
              "README's heat and %.0e of a body's; above %.0e bits it outlasts the write" % (
                  o["rests"][3], *well, least), 0.2 < o["rests"][3] < 0.4 and well[0] < 1 and well[1] > 1e15
              and 5e16 < least < 2e17))
    return r


def selftest():
    r = checks(compute())
    for tag, status, text, ok in r:
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, status, text))
    n = sum(1 for x in r if x[3])
    print("selftest: %d/%d" % (n, len(r)))
    return n == len(r)


def mutants():
    caught = 0
    for name, tag in (("side", "C1"), ("ring", "C3")):
        MUT[name] = True
        bad = [x[0] for x in checks(compute(live=name == "ring")) if not x[3]]
        MUT.clear()
        caught += tag in bad
        print("  mutant %-8s %s" % (name, "caught by " + ", ".join(bad) if tag in bad else "MISSED " + str(bad)))
    print("%d/2 caught" % caught)
    return caught == 2


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(0 if selftest() else 1)
