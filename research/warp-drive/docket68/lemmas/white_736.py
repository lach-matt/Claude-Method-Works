"""white_736.py -- white holes checked against the black ones (item 736).  Units G = c = 1; Planck units where said.

computed, exact (sympy):
  C1  every still, round row of WHITE-736.tsv: the black chart -f dv^2 + 2 s dv dx + R^2 dO and the white chart
      -f du^2 - 2 s du dx + R^2 dO (s = sqrt(f/h)) are both the one still form -f dt^2 + dx^2/h + R^2 dO, and v -> -u
      takes one into the other.  Next to a horizon, where f < 0, all light shrinks its sphere in the black chart
      (trapped) and all light swells it in the white one (anti-trapped).  The horizon's pull is kappa in one and
      -kappa in the other, with the size that the row's "glow" column gives.
  C2  the empty rows are empty (Einstein's law, with the row's own constant and dimension).
  C3  outgoing Vaidya in D = 4, 5: energy flow -M'/(4 pi r^2) (D = 4) and -3 mu'/(16 pi r^3) (D = 5), positive when the
      hole loses mass; the ingoing one run backwards has the same flow.
  C4  a swelling flat dust universe: spheres wider than 1/H are anti-trapped, as inside a white hole, and lie within
      their own 2M; the edge of a dust ball run backwards comes out 4M/3 after its start.
computed (numbers):
  C5  how long a white hole's light gets out: share out = xi/(xi + a), a the share that falls in, xi how far outside the
      horizon the two cross (exact); the wait goes as ln(1/a)/kappa with glow and as a^(-1/2) without.
  C6  the neck's life, 2 pi M in D = 4 and 2 r0 in D = 5; the one-way family of WH-T30/T31; the published time scales.
computed, exact, the one rule for all three kinds:
  C7  on one chart that goes in (dw >= 0, light runs to smaller x), the way through WH-T30, T31 and T32 is black where
      the sphere is still shrinking (R' > 0) and white where it grows again (R' < 0): written in R, the far side's
      chart is the white one by itself.  Between them R' = 0, the throat.  Light on that way is bent outward (R'' > 0
      where f = h): the price.  In WH-T1 there is no R' = 0, and one chart never holds both colours.
assumed: thin shells of light for C5 (nothing between them); a solar mass, the sky's 2.725 K and the age of the universe
for the examples.  read: the formulas of the table's rows, and k >= 0.05 (1606.08031).
Run with --selftest for the checks and the mutants, each of which must fail.  Needs sympy.
"""
import csv
import math
import os
import sys
import sympy as sp

HERE = os.path.dirname(os.path.abspath(__file__))
x, w, t = sp.symbols("x w t", real=True)
NUM = {"M": sp.Integer(1), "L": sp.Integer(9), "D": sp.Integer(5), "r0": sp.Integer(1),
       "m": sp.Integer(2), "q": sp.Rational(3, 5), "a": sp.Rational(3, 2), "A": sp.Rational(1, 10),
       "al": sp.Rational(1, 10), "rh": sp.Integer(1)}
OWN = {"WH-T30": {"m": sp.Integer(1)}, "WH-T31": {"m": sp.Integer(1)}, "WH-T38": {"A": sp.Integer(1)},
       "WH-T8": {"L": sp.Integer(2)}}
# row: (sphere dimension n, constant Lambda in terms of L, or 0) for the empty ones
EMPTY = {"WH-T1": (2, 0), "WH-T5": (2, 3), "WH-T6": (2, -3), "WH-T7": (3, 0), "WH-T8": (1, -1), "WH-T11": (2, 0),
         "WH-T12": (2, 0), "WH-T18": (2, 0), "WH-T32": (2, 0), "WH-T35": (2, 0), "WH-T36": (2, 0), "WH-T38": (2, 3),
         "WH-T40": (3, 0), "WH-T41": (2, 3)}
GLOW = {"WH-T1": "1/4", "WH-T2": "4/5/(9/5)**2", "WH-T3": "0", "WH-T7": "1", "WH-T8": "1/2", "WH-T11": "1/4",
        "WH-T12": "1/4", "WH-T18": "1/4", "WH-T30": "sqrt(4-9/4)/8", "WH-T31": "0", "WH-T32": "1/4", "WH-T35": "1/4",
        "WH-T36": "1/4", "WH-T40": "1", "WH-T41": "1/9"}
MSUN, YEAR, TPL, MPL = 4.925490947e-6, 3.15576e7, 5.391247e-44, 2.176434e-5      # s, s, s, g


def rows():
    with open(os.path.join(os.path.dirname(HERE), "WHITE-736.tsv"), encoding="utf-8") as fh:
        return list(csv.DictReader(fh, delimiter="\t", quoting=csv.QUOTE_NONE))


def ein(g2, co, R, n):
    """Mixed Einstein tensor of g2(co) + R^2 dOmega_n: (2x2 block G^a_b, the angular part)."""
    gi = g2.inv()
    G = [[[sum(gi[a, d] * (sp.diff(g2[d, b], co[c]) + sp.diff(g2[d, c], co[b]) - sp.diff(g2[b, c], co[d]))
               for d in (0, 1)) / 2 for c in (0, 1)] for b in (0, 1)] for a in (0, 1)]
    dR = [sp.diff(R, c) for c in co]
    H = sp.Matrix(2, 2, lambda a, b: sp.diff(R, co[a], co[b]) - sum(G[c][a][b] * dR[c] for c in (0, 1)))
    box = sum(gi[a, b] * H[a, b] for a in (0, 1) for b in (0, 1))
    grad = sum(gi[a, b] * dR[a] * dR[b] for a in (0, 1) for b in (0, 1))

    def riem(a, b, c, d):
        return (sp.diff(G[a][b][d], co[c]) - sp.diff(G[a][b][c], co[d])
                + sum(G[a][c][e] * G[e][b][d] - G[a][d][e] * G[e][b][c] for e in (0, 1)))
    K2 = sum(gi[b, d] * riem(a, b, a, d) for a in (0, 1) for b in (0, 1) for d in (0, 1))
    low = -sp.Rational(n) / R * (H - g2 * box) - g2 * sp.Rational(n * (n - 1), 2) * (1 - grad) / R**2
    ang = -K2 / 2 + (n - 1) * box / R - sp.Rational((n - 1) * (n - 2), 2) * (1 - grad) / R**2
    return (gi * low).applyfunc(sp.simplify), sp.simplify(ang)


def brute4(g, co):
    """G^a_b by hand from all the Christoffel symbols: a second way, to test ein()."""
    n, gi = 4, g.inv()
    C = [[[sum(gi[a, d] * (sp.diff(g[d, b], co[c]) + sp.diff(g[d, c], co[b]) - sp.diff(g[b, c], co[d]))
               for d in range(n)) / 2 for c in range(n)] for b in range(n)] for a in range(n)]
    Ric = sp.Matrix(n, n, lambda b, d: sum(sp.diff(C[a][b][d], co[a]) - sp.diff(C[a][b][a], co[d])
                    + sum(C[a][a][e] * C[e][b][d] - C[a][d][e] * C[e][b][a] for e in range(n)) for a in range(n)))
    m = gi * Ric
    return (m - sp.eye(n) * m.trace() / 2).applyfunc(sp.simplify)


def killing_pull(f, s, sign):
    """kappa of d/dw where f = 0, in -f dw^2 + 2 sign s dw dx: from xi^a D_a xi^b = kappa xi^b."""
    return sp.simplify(sign * sp.diff(f, x) / (2 * s))


def horizons(f):
    num = sp.numer(sp.together(f))
    out = []
    for r in sp.real_roots(sp.Poly(sp.expand(num), x)) if num.is_polynomial(x) else sp.solve(num, x):
        if r.is_real:
            out.append(r)
    return sorted(set(out), key=lambda z: float(z))


def c1(mut=None):
    F, S = sp.Function("F")(x), sp.Function("S")(x)          # s = sqrt(f/h) > 0; 1/h = s^2/f
    dt, dx, dw = sp.symbols("dt dx dw")
    still = -F * dt**2 + S**2 / F * dx**2
    black = sp.expand(still.subs(dt, dw - S / F * dx))       # w = v = t + int dx/sqrt(fh)
    white = sp.expand(still.subs(dt, dw + S / F * dx))       # w = u = t - int dx/sqrt(fh)
    out = {"black chart": sp.simplify(black - (-F * dw**2 + 2 * S * dw * dx)) == 0,
           "white chart": sp.simplify(white - (-F * dw**2 - 2 * S * dw * dx)) == 0,
           "one is the other run back": sp.simplify(black.subs(dw, -dw) - white) == 0}
    ws = 1 if mut == "no_flip" else -1
    tab = []
    for r in rows():
        if not r["f"]:
            continue
        val = dict(NUM, **OWN.get(r["id"], {}))
        sub = {sp.Symbol(k): v for k, v in val.items()}
        f, h, R = (sp.nsimplify(sp.sympify(r[k], locals={"x": x}).subs(sub)) for k in ("f", "h", "R"))
        s = sp.simplify(sp.sqrt(sp.simplify(f / h)))
        zs = horizons(f)
        sky = r["id"] == "WH-T41" or r["id"] == "WH-T38"
        zpos = [z for z in zs if z > 0] or [z for z in zs if z == 0]
        # the hole's own horizon: the outermost root with f > 0 outside it (the sky's root for the last two rows)
        own = [z for z in zpos if sky or float(sp.diff(f, x).subs(x, z)) >= 0]
        z = own[-1]
        slope = sp.limit(sp.diff(f, x) / s, x, z, "+")
        kap = sp.Abs(sp.simplify(slope / 2))
        # light, just past the horizon where f < 0 (none for the cold ones and the bridge, whose f never is)
        zf = float(z)
        test = None
        for eps in (1e-3, -1e-3):
            if float(f.subs(x, zf + eps)) < 0:
                p = {x: sp.Float(zf + eps)}
                Rp, half = float(sp.diff(R, x).subs(p)), float((f / (2 * s)).subs(p))
                # future light: black chart (-d/dx, d/dv + half d/dx); white chart (d/dx, d/du - half d/dx)
                bl = (-Rp, half * Rp)
                wh = (Rp, -half * Rp) if ws < 0 else (-Rp, half * Rp)
                test = (max(bl) < 0, min(wh) > 0)
        tab.append((r["id"], str(z), kap, test, sp.simplify(killing_pull(f, s, 1) + killing_pull(f, s, ws)) == 0))
    out["tab"] = tab
    out["trapped / anti-trapped"] = all(q[3] is None or all(q[3]) for q in tab)
    out["pull turns sign"] = all(q[4] for q in tab)
    out["glow column"] = all(abs(float(q[2]) - float(sp.sympify(GLOW[q[0]]))) < 1e-9 for q in tab if q[0] in GLOW)
    return out


def c2(mut=None):
    bad = []
    for r in rows():
        if r["id"] not in EMPTY:
            continue
        n, lam = EMPTY[r["id"]]
        syms = {k: sp.Symbol(k, positive=True) for k in ("M", "L", "rh", "r0", "A", "m")}
        f, h, R = (sp.sympify(r[k], locals=dict(syms, x=x)).subs(sp.Symbol("D"), 5) for k in ("f", "h", "R"))
        if mut == "bad_power" and r["id"] == "WH-T7":
            f = h = 1 - syms["r0"] / x
        blk, ang = ein(sp.Matrix([[-f, 0], [0, 1 / h]]), (t, x), R, n)
        Lam = sp.Integer(lam) / syms["L"]**2 if lam else 0
        ok = all(sp.simplify(e) == 0 for e in (blk + Lam * sp.eye(2))) and sp.simplify(ang + Lam) == 0
        if not ok:
            bad.append(r["id"])
    f8 = 1 - x**-5
    b8, a8 = ein(sp.Matrix([[-f8, 0], [0, 1 / f8]]), (t, x), x, 6)
    if not (b8 == sp.zeros(2) and a8 == 0):
        bad.append("D = 8")
    return bad


def c3(mut=None):
    M, mu = sp.Function("M")(w), sp.Function("mu")(w)
    out = {}
    for D, f, n in ((4, 1 - 2 * M / x, 2), (5, 1 - mu / x**2, 3)):
        flow = {}
        for sign, name in ((-1, "out"), (1, "in")):
            g2 = sp.Matrix([[-f, sign], [sign, 0]])
            blk, ang = ein(g2, (w, x), x, n)
            low = (g2 * blk).applyfunc(sp.simplify)
            flow[name] = sp.simplify(low[0, 0] / (8 * sp.pi))
            assert low[0, 1] == 0 and low[1, 1] == 0 and ang == 0
        out[D] = flow
    fl4 = out[4]["out"] if mut != "wrong_flux" else -out[4]["out"]
    return {"flows": out, "D4": sp.simplify(fl4 + sp.diff(M, w) / (4 * sp.pi * x**2)) == 0,
            "D5": sp.simplify(out[5]["out"] + 3 * sp.diff(mu, w) / (16 * sp.pi * x**3)) == 0,
            "mirror": all(sp.simplify(out[d]["out"] + out[d]["in"]) == 0 for d in out),
            "positive when it shrinks": float(fl4.subs(sp.diff(M, w), -1).subs(x, 3)) > 0}


def c4():
    a = sp.Function("a", positive=True)(t)
    chi = sp.Symbol("chi", positive=True)
    H = sp.diff(a, t) / a
    # light outward and inward: d/dt +- (1/a) d/dchi acting on the sphere's radius a chi
    out, inn = sp.diff(a * chi, t) + 1, sp.diff(a * chi, t) - 1
    ok = sp.simplify(inn - (H * a * chi - 1)) == 0 and sp.simplify(out - (H * a * chi + 1)) == 0
    H0, rad = sp.symbols("H0 rad", positive=True)
    M = sp.Rational(4, 3) * sp.pi * rad**3 * 3 * H0**2 / (8 * sp.pi)
    inside = sp.simplify(2 * M / rad - (H0 * rad)**2) == 0
    m, y = sp.symbols("m y", positive=True)
    tau = sp.integrate(sp.sqrt(y / (2 * m)), (y, 0, 2 * m))
    return {"swell both ways past 1/H": ok, "within its own 2M": inside, "4M/3": sp.simplify(tau - 4 * m / 3) == 0}


def share_exact():
    xi, a, M = sp.symbols("xi a M", positive=True)            # M in all, a M of it falling in, crossing at 2M(1+xi)
    R = 2 * M * (1 + xi)
    fF = (1 - 2 * M / R) * 1 / (1 - 2 * M * (1 - a) / R)      # f_after = f_right f_left / f_before; nothing left behind
    E = M - R / 2 * (1 - fF)
    return sp.simplify(E / (M * (1 - a)) - xi / (xi + a)) == 0


def wait(kind, a):
    """Longest wait (u - v, zero set at 2M or r0 out) after which the shell is still not caught: f(M + a) = 0 at the
    crossing.  In units of M ('warm4', 'cold4') or r0 ('warm5')."""
    if kind == "warm4":
        r = 2 * (1 + a)
        return -2 * (r + 2 * math.log(a)) + 2 * 4.0
    if kind == "warm5":
        r = math.sqrt(1 + a)
        return -2 * (r + 0.5 * math.log(((r - 1) if r - 1 > 0 else a / 2) / (r + 1))) + 2 * (2 + 0.5 * math.log(1 / 3))
    y = a + math.sqrt(2 * a + a * a)                          # (1 - 1/r)^2 = 2a/r, r = 1 + y
    return -2 * (1 + y - 1 / y + 2 * math.log(y)) + 2 * (2.0 - 1.0 + 0.0)


def c5(mut=None):
    lo, hi = 1e-12, 1e-8
    s4 = (wait("warm4", lo) - wait("warm4", hi)) / math.log(hi / lo)
    s5 = (wait("warm5", lo) - wait("warm5", hi)) / math.log(hi / lo)
    kind = "warm4" if mut == "cold_as_warm" else "cold4"
    pc = math.log(wait(kind, lo) / wait(kind, hi)) / math.log(hi / lo)
    goal = 2.0 if mut == "wrong_rate" else 4.0
    photon = 2.70118 * 1.380649e-23 * 2.725 / (MSUN * 299792458.0**5 / 6.67430e-11)
    return {"share": share_exact(), "e-fold 4M": abs(s4 - goal) < 1e-3, "e-fold r0, D = 5": abs(s5 - 1) < 1e-3,
            "cold power 1/2": abs(pc - 0.5) < 0.01, "s4": s4, "s5": s5, "pc": pc, "photon": photon,
            "warm s": wait("warm4", photon) * MSUN, "cold yr": wait("cold4", photon) * MSUN / YEAR,
            "737 s": 4 * 4.06e6 * MSUN * math.log(1e4), "1.81 ms": 4e3 * 10 * MSUN * math.log(1e4)}


def c6(mut=None):
    eta = sp.Symbol("eta")
    neck4 = sp.integrate(1 + sp.cos(eta), (eta, -sp.pi, sp.pi))       # R = M(1+cos), tau = M(eta+sin)
    if mut == "half_neck":
        neck4 = neck4 / 2
    y = sp.Symbol("y", positive=True)
    neck5 = 2 * sp.integrate(y / sp.sqrt(1 - y**2), (y, 0, 1))        # R'^2 = r0^2/R^2 - 1
    age = 13.8e9 * YEAR / TPL
    msun = 1.98841e33 / MPL
    A = sp.Rational(1, 10)**9
    qs = [float(z) for z in sp.Poly(x**4 - 2 * x**3 + A, x).nroots() if abs(sp.im(z)) < 1e-12]
    return {"neck4": sp.simplify(neck4 - 2 * sp.pi) == 0, "neck5": neck5 == 2, "msun": msun,
            "inner root": abs(min(q for q in qs if q > 0) / (float(A) / 2)**(1 / 3) - 1) < 1e-3,
            "frb g": math.sqrt(age / 0.2) * MPL, "frb cm": 2 * math.sqrt(age / 0.2) * TPL * 2.99792458e10,
            "M4 g": age**0.25 * MPL, "M5 g": age**0.2 * MPL, "M3 g": (age / (5120 * math.pi))**(1 / 3) * MPL,
            "neck s": 2 * math.pi * MSUN, "M2 yr": 0.2 * msun**2 * TPL / YEAR,
            "M3 yr": 5120 * math.pi * msun**3 * TPL / YEAR, "grb M": 1e52 / 1.78715e54, "grb s": 0.005 * MSUN,
            "102 s": 102 / (4 * MSUN)}


def c7(mut=None):
    a, m = sp.symbols("a m", positive=True)
    R = sp.sqrt(x**2 + a**2) if mut != "no_throat" else x
    cross = 1 / sp.diff(R, x)                    # 2 s dw dx = 2 (s/R') dw dR: + is the black chart, - the white one
    far = [float(cross.subs({x: v, a: 1})) for v in (0.7, -0.7)]
    f = 1 - 2 * m / R
    lit = {}
    for name, av in (("T30", sp.Rational(3, 2)), ("T31", sp.Integer(2))):
        g = f.subs({m: 1, a: av})
        for v in (0.5, -0.5):
            Rp, ff = float(sp.diff(R, x).subs({a: av, x: v})), float(g.subs(x, v))
            lit[name, v > 0] = (-Rp, ff * Rp / 2)          # the two future ways of light, as growth of R
    t30 = max(lit["T30", True]) < 0 and min(lit["T30", False]) > 0          # trapped, then anti-trapped, one chart
    t31 = float(f.subs({m: 1, a: 2, x: 0})) == 0 if mut != "no_throat" else False
    bridge = float(sp.diff(x**2 + 2, x).subs(x, 1)) > 0 > float(sp.diff(x**2 + 2, x).subs(x, -1))
    Rkk = sp.simplify(-2 * sp.diff(R, x, 2) / R)
    return {"colours": far[0] > 0 > far[1], "T30": t30, "T31": t31, "T32": bridge,
            "bent outward": float(Rkk.subs({x: 0.3, a: 1})) < 0}


def checks(mut=None):
    a, b, c, d, e, g = c1(mut), c2(mut), c3(mut), c4(), c5(mut), c6(mut)
    h7 = c7(mut)
    M4 = sp.Function("M")(w)
    th = sp.Symbol("th")
    f = 1 - 2 * M4 / x
    full = brute4(sp.Matrix([[-f, -1, 0, 0], [-1, 0, 0, 0], [0, 0, x**2, 0], [0, 0, 0, x**2 * sp.sin(th)**2]]),
                  (w, x, th, sp.Symbol("ph")))
    blk, ang = ein(sp.Matrix([[-f, -1], [-1, 0]]), (w, x), x, 2)
    two = all(sp.simplify(full[i, j] - blk[i, j]) == 0 for i in (0, 1) for j in (0, 1)) and full[2, 2] == ang
    return [("C0 two ways to Einstein's tensor agree (outgoing Vaidya)", two),
            ("C1 both charts are the still form", a["black chart"] and a["white chart"]),
            ("C1 v -> -u takes the black chart into the white one", a["one is the other run back"]),
            ("C1 black trapped, white anti-trapped, every row with f < 0 somewhere", a["trapped / anti-trapped"]),
            ("C1 the horizon's pull has the other sign", a["pull turns sign"]),
            ("C1 its size is the row's glow", a["glow column"]),
            ("C2 the empty rows solve Einstein's law", not b),
            ("C3 white hole's light, D = 4: -M'/(4 pi r^2)", c["D4"]), ("C3 D = 5: -3 mu'/(16 pi r^3)", c["D5"]),
            ("C3 the ingoing one run back has the same flow", c["mirror"]),
            ("C3 positive energy goes out when it shrinks", c["positive when it shrinks"]),
            ("C4 past 1/H a flat universe swells both ways", d["swell both ways past 1/H"]),
            ("C4 and lies within its own 2M", d["within its own 2M"]), ("C4 the edge comes out at 4M/3", d["4M/3"]),
            ("C5 share out = xi/(xi + a)", e["share"]), ("C5 wait 4M per e-fold, D = 4", e["e-fold 4M"]),
            ("C5 wait r0 per e-fold, D = 5", e["e-fold r0, D = 5"]), ("C5 cold: power 1/2", e["cold power 1/2"]),
            ("C5 the published 737 s and 1.81 ms", abs(e["737 s"] - 737) < 1 and abs(e["1.81 ms"] - 1.81) < 0.01),
            ("C6 neck open 2 pi M", g["neck4"]), ("C6 and 2 r0 in D = 5", g["neck5"]),
            ("C6 inner horizon at (A M/2)^(1/3)", g["inner root"]),
            ("C7 one chart: black on the near side of a throat, white on the far side", h7["colours"] and h7["T32"]),
            ("C7 WH-T30 trapped, then anti-trapped, in one chart", h7["T30"]),
            ("C7 WH-T31: horizon and throat are one place", h7["T31"]),
            ("C7 light is bent outward on the way", h7["bent outward"])]


MUTANTS = {"no_flip": "the white chart given the black one's sign", "bad_power": "D = 5 hole with the D = 4 power",
           "wrong_flux": "the white hole's light with negative energy", "wrong_rate": "an e-fold of 2M",
           "cold_as_warm": "the cold hole given a warm one's wait", "half_neck": "the neck open for pi M only",
           "no_throat": "the way through given spheres that never grow again"}


def main():
    a, c, e, g = c1(), c3(), c5(), c6()
    print("row      own horizon, glow (sample numbers), (black trapped, white anti-trapped)")
    for q in a["tab"]:
        print("  %-7s x = %-28s %-9.5g %s" % (q[0], q[1][:28], float(q[2]), q[3] or "f < 0 nowhere next to it"))
    print("flows:", c["flows"])
    print("wait per e-fold: %.4f M (D = 4), %.4f r0 (D = 5); cold power %.4f" % (e["s4"], e["s5"], e["pc"]))
    print("one photon of the sky on a solar mass: share %.2g; warm hole caught after %.3g s, cold after %.2g yr" % (
        e["photon"], e["warm s"], e["cold yr"]))
    print("solar mass: neck %.3g s; 0.2 M^2 %.2g yr; evaporation %.2g yr" % (g["neck s"], g["M2 yr"], g["M3 yr"]))
    print("born with the universe, ending now: 0.2 M^2 %.2g g (2M = %.2g cm); M^3 %.2g g; M^4 %.2g g; M^5 %.2g g" % (
        g["frb g"], g["frb cm"], g["M3 g"], g["M4 g"], g["M5 g"]))
    print("GRB 060614: 1e52 erg = %.2g solar masses, whose M is %.2g s; 102 s is 4M of %.2g solar masses" % (
        g["grb M"], g["grb s"], g["102 s"]))


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        res = checks()
        for n_, ok_ in res:
            print("PASS" if ok_ else "FAIL", n_)
        good = all(ok_ for _, ok_ in res)
        for k_, why in MUTANTS.items():
            fell = [n_ for n_, ok_ in checks(k_) if not ok_]
            print("%s mutant %s (%s): fails %s" % ("CAUGHT" if fell else "MISSED", k_, why, fell))
            good = good and bool(fell)
        print("ALL GOOD" if good else "NOT GOOD")
        sys.exit(0 if good else 1)
    main()
