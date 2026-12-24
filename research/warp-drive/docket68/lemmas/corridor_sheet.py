#!/usr/bin/env python3
"""corridor_sheet.py -- item 713: does the corridor behave as a fluid within the 8D bulk?  A helper's own calculation,
made without seeing corridor_flow.py, which it agrees with (FLOW-713.md).

M, 713: "Fluid mechanics....i wonder if the corridor behaves as such within the bulk of 8D".

WHAT THE CORRIDOR IS HERE (READ in the record, after 684 to 706).  A small round hole on our plane, r_h far below l,
five-dimensional Schwarzschild with G5 = G l (alike_sides.hole), of N bits = its area's entropy, held at that size
through the write (162, 163).  Light brings the README in, the glow goes out (WRITE-702).  No tube runs to position
n: the join is entanglement and the crossing a bounce (JOIN-701, B7).  The three further directions of 8D are thin,
at most 6 l5 (BULK-635), or only appear so (637).

COMPUTED HERE
  A  the hole from N and l (the record's own law), checked on STATE-706's table.
  B  the horizon as a fluid sheet: viscosity, entropy density, heat, eta/s, kinematic viscosity; the thermal length
     against the mouth's size (Knudsen), the Reynolds number, a shear wave's damping; the price of motion along the
     thin directions.
  C  the mouth's ringing: quasi-normal modes of five-dimensional Schwarzschild, by evolving a wave and fitting it.
  D  Gregory-Laflamme: the threshold mode of Schwarzschild(n+3) x a line, from the linearised Ricci tensor (derived
     with sympy, gauge h_zz = h_rz = 0; the n = 1 case re-derived in the selftest), for n = 1, 2, 4; against the thin
     directions; against a jet of water (Rayleigh-Plateau).
  E  the river (Painleve-Gullstrand) picture in D dimensions: speed, flux, divergence; gravity's lines of force.
  F  bits per clock through the mouth from the record's write times, against three ceilings.
  G  the tide's law (LIGHTLAW-665): which sums over the copies never move.
  H  max flow = min cut: threads through a throat on a small network, and a chain of random tensors.
  I  our plane as a skin: tension, the bulk's pressure, Young-Laplace, and the hole against the skin.

READ FROM THE RECORD, not computed here: the write's times and bits per quantum (WRITE-702, STATE-706), the n = 1
growth rate 0.0923 a clock (o3_readings R2), the thin directions' size, 6 l5 (BULK-635).
FROM MEMORY, not read at source: eta/s = hbar/(4 pi k); the horizon's bulk viscosity -(D-3)/(D-2)/(8 pi G); that
gravity's tensor waves on five-dimensional Schwarzschild obey the scalar wave's equation; Pendry's one-channel limit;
the published thresholds 0.876, 1.269, 1.849 and ringing 1.5106 - 0.3575i, which the run finds again.
ASSUMED: the record's hole and its G5 = G l; one heat for the light; the thin directions flat and periodic.
WHAT THIS IS NOT: nothing is read out of any share, and nobody's partner is looked for.  Counts only.

numpy, scipy, sympy (selftest only).  python3 corridor_sheet.py [--selftest | --mutants]      about 12 s.
The selftest runs the mutants too.
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402
from scipy.integrate import solve_ivp  # noqa: E402
from scipy.optimize import brentq  # noqa: E402
from scipy.special import iv  # noqa: E402

G, C, HB, KB, EV = 6.6743e-11, 299792458.0, 1.054571817e-34, 1.380649e-23, 1.602176634e-19
LN2 = math.log(2)
ELL_S, ELL_L = 6.67e-10, 1.0607e-5                          # the window for l (READ, alike_sides)
BODY, EXAMPLE = 2.5e28, 2742570311524972                     # bits (706; the record's example README)
THIN = 6.0                                                   # thin directions' side in l5, at most (READ, 635)
MUT = {}


# ---------------------------------------------------------------- A  the hole
def hole(n_bits, ell):
    """the record's hole: N ln2 = 2 pi^2 r^3/(4 l5^3), l5^3 = hbar G l/c^3; M = 3 pi c^2 r^2/(8 G l);
    kT = hbar c/(2 pi r)"""
    l5 = (HB * G * ell / C ** 3) ** (1 / 3)
    rh = (2 * n_bits * LN2 / math.pi ** 2) ** (1 / 3) * l5
    return {"rh": rh, "l5": l5, "kg": 3 * math.pi * C ** 2 * rh ** 2 / (8 * G * ell), "kT": HB * C / (2 * math.pi * rh),
            "clock": rh / C, "ell": ell, "bits": n_bits}


# ---------------------------------------------------------------- B  the horizon as a fluid sheet
def sheet(h):
    g5 = G * h["ell"]
    eta = C ** 3 / (16 * math.pi * g5)                      # Pa s: the horizon of a 5D hole is a 3D sheet
    s = KB * C ** 3 / (4 * g5 * HB)                         # J/K per m^3 of horizon
    ts = h["kT"] / KB * s                                   # J/m^3: energy density + pressure of the sheet
    nu = eta * C ** 2 / ts                                  # m^2/s
    d = 5
    out = {"eta": eta, "s": s, "Ts": ts, "nu": nu, "eta_over_s": eta / s / (HB / (4 * math.pi * KB)),
           "zeta_over_eta": -2 * (d - 3) / (d - 2),          # from memory
           "smarr": 1.5 * ts * 2 * math.pi ** 2 * h["rh"] ** 3 / (h["kg"] * C ** 2)}
    lam_t = HB * C / h["kT"]                                # the thermal length, 2 pi r_h
    out["kn"] = {el: lam_t / (h["rh"] / el) for el in (1, 2, 3)}          # thermal length over the bump's size r_h/l
    out["re"] = ts * C * math.pi * h["rh"] / (eta * C ** 2)               # at v = c, over half the way round
    out["shear_clocks"] = {el: 1 / (nu * (el / h["rh"]) ** 2) / h["clock"] for el in (2, 3)}
    a = THIN * h["l5"]
    out["thin_step"] = 2 * math.pi * HB * C / a / h["kT"]    # least motion along a thin direction, over the heat
    return out


def fluid_floor(ell):
    """a hole as wide as l: only from there could a horizon here have a long flat side at all"""
    nats = math.pi ** 2 * ell ** 2 * C ** 3 / (2 * HB * G)
    return nats / LN2, 3 * math.pi * C ** 2 * ell / (8 * G)


# ---------------------------------------------------------------- C  ringing
def ring(el, h=0.05, span=70.0, at=10.0, windows=((28.0, 40.0), (30.0, 42.0))):
    """quasi-normal frequency (in c/r_h) of a wave on 5D Schwarzschild, V = f((l(l+2)+3/4)/r^2 + 9/(4 r^4)), f = 1 -
    1/r^2: a short pulse falls in, the wave is evolved on a grid of light rays and read at r* = at.  The ringing is
    fitted by a four-term linear prediction in each window; the slowest-dying oscillation is the mode.  Returns the
    mean over the windows and the spread between them"""
    y = np.linspace(-80, 6, 400001)
    r = 1 + np.exp(y)
    rs = r + 0.5 * (y - np.log(r + 1))                       # r* = r + ln((r-1)/(r+1))/2
    n = int(span / h)
    k = np.arange(-n, n + 1)                                 # (v - u)/h at the cell's middle
    rr = np.interp(k * h / 2, rs, r)
    f = 1 - 1 / rr ** 2
    cv = h * h / 8 * f * ((el * (el + 2) + 0.75) / rr ** 2 + 2.25 / rr ** 4)
    row = np.exp(-(np.arange(n + 1) * h - 10.0) ** 2 / 0.5)  # data on u = 0: a short pulse falling in
    j_at = int(round(2 * at / h))
    sig = []
    for i in range(1, n + 1 - j_at):                         # row i is u = i h
        cc = cv[n + 1 - i:2 * n + 1 - i]
        coef, add = (1 - cc).tolist(), (row[1:] * (1 - cc) - row[:-1]).tolist()
        new, w = [0.0], 0.0
        for j in range(n):
            w = w * coef[j] + add[j]
            new.append(w)
        row = np.array(new)
        sig.append(new[i + j_at])                            # r* = at, at t = at + i h
    sig = np.array(sig)
    found = []
    for t0, t1 in windows:
        x = sig[int((t0 - at) / h):int((t1 - at) / h)][::4]
        cols = np.column_stack([x[3 - j:len(x) - 1 - j] for j in range(4)])
        a = np.linalg.lstsq(cols, x[4:], rcond=None)[0]
        w = 1j * np.log(np.roots(np.concatenate([[1.0], -a]))) / (4 * h)
        w = [q for q in w if abs(q.real) > 0.05 and q.imag < 0]
        found.append(max(w, key=lambda q: q.imag) if w else complex("nan"))
    mean = sum(found) / len(found)
    return abs(mean.real), mean.imag, max(abs(q - mean) for q in found)


# ---------------------------------------------------------------- D  Gregory-Laflamme and the jet
def gl_pq(n):
    """b'' = P b' + Q b for b = h^r_r of the static mode cos(k z) on Schwarzschild(n+3) x line, r_h = 1, x = r^n"""
    sgn = -1 if MUT.get("gl_sign") else 1

    def pq(r, k):
        x = r ** n
        den = (x - 1) * (2 * x - (n + 2))
        p = -(2 * (n + 3) * x * x - (3 * n * n + 7 * n + 12) * x + (n + 2) * (n + 3)) / (r * den)
        q = k * k * x / (x - 1) + sgn * 2 * n * n * (n + 3) * r ** (n - 2) / den
        return p, q
    return pq


def gl_grow(k, pq, d=1e-3, bump=0.4):
    """the growing part at infinity of the solution regular at the horizon.  The path goes round the point where the
    equation (not the solution) is singular, x = (n+2)/2"""
    big = 30.0 / k
    eps = 1e-6
    p0, q0 = pq(1 + eps, k)
    b1 = -q0 / p0

    def rhs(s, y):
        r = 1 + d + s * (big - 1 - d) + 1j * bump * np.sin(np.pi * s)
        dr = (big - 1 - d) + 1j * bump * np.pi * np.cos(np.pi * s)
        p, q = pq(r, k)
        return [y[1] * dr, (p * y[1] + q * y[0]) * dr]
    sol = solve_ivp(rhs, [0, 1], [1 + b1 * d + 0j, b1 + 0j], rtol=1e-9, atol=1e-11, method="DOP853")
    return ((sol.y[1, -1] + k * sol.y[0, -1]) / np.exp(k * big)).real


def gl_threshold(n):
    lo = 0.75 * math.sqrt(n) * (1 - 0.5 / n + 0.875 / n / n) if n > 1 else 0.6
    try:
        return brentq(lambda k: gl_grow(k, gl_pq(n)), lo, lo + 0.6, xtol=1e-7)
    except ValueError:
        return float("nan")


def gl_derive_n1():
    """the n = 1 equation again from the Ricci tensor of the five-dimensional string (sympy; about 4 s)"""
    import sympy as sp
    t, r, z, e, k, th1, th2 = sp.symbols("t r z epsilon k th1 th2", positive=True)
    a, b, c = [sp.Function(s)(r) for s in "abc"]
    f, co = 1 - 1 / r, sp.cos(k * z)
    xs = [t, r, z, th1, th2]
    ang = r ** 2 * (1 + 2 * e * c * co)
    g = [-f * (1 + 2 * e * a * co), (1 + 2 * e * b * co) / f, sp.Integer(1), ang, ang * sp.sin(th1) ** 2]
    m = len(xs)
    gam = [[[sp.expand(sp.series((sp.diff(g[i], xs[q]) if i == j else 0) / g[i] / 2
                                 + (sp.diff(g[i], xs[j]) if i == q else 0) / g[i] / 2
                                 - (sp.diff(g[j], xs[i]) if j == q else 0) / g[i] / 2, e, 0, 2).removeO())
             for q in range(m)] for j in range(m)] for i in range(m)]

    def ricci(j, q):
        s = 0
        for i in range(m):
            s += sp.diff(gam[i][j][q], xs[i]) - sp.diff(gam[i][j][i], xs[q])
            for w in range(m):
                s += gam[i][i][w] * gam[w][j][q] - gam[i][q][w] * gam[w][j][i]
        return sp.simplify(sp.diff(s, e).subs(e, 0))
    rzz, rrz = sp.simplify(ricci(2, 2) / co), sp.simplify(ricci(1, 2) / sp.sin(k * z))
    rtt, rth = sp.simplify(ricci(0, 0) / co), sp.simplify(ricci(3, 3) / co)
    trace = sp.simplify(rzz / k ** 2 - (a + b + 2 * c)) == 0
    aa = -b - 2 * c
    cs = sp.Symbol("cs")
    csol = sp.solve(sp.simplify(rrz.subs(a, aa).doit()).subs(c, cs), cs)[0]
    bb = sp.symbols("B0:4")

    def red(x):
        x = x.subs(a, aa).doit().subs(c, csol).doit()
        for o in (3, 2, 1):
            x = x.subs(sp.diff(b, r, o), bb[o])
        return sp.together(x.subs(b, bb[0]))
    e1, e2 = red(rtt), red(rth)
    num = sp.numer(sp.together(sp.simplify(e1 * sp.diff(e2, bb[3]) - e2 * sp.diff(e1, bb[3]))))
    p = sp.simplify(-sp.diff(num, bb[1]) / sp.diff(num, bb[2]))
    q = sp.simplify(-sp.diff(num, bb[0]) / sp.diff(num, bb[2]))
    p1 = -(8 * r * r - 22 * r + 12) / (r * (r - 1) * (2 * r - 3))
    q1 = k * k * r / (r - 1) + 8 / (r * (r - 1) * (2 * r - 3))
    return trace and sp.simplify(p - p1) == 0 and sp.simplify(q - q1) == 0


def jet():
    """a jet of water (Rayleigh-Plateau): growth^2 ~ x I1(x)/I0(x) (1 - x^2), x = k R; where it ends, where it peaks"""
    x = np.linspace(1e-3, 1.2, 240001)
    w2 = x * iv(1, x) / iv(0, x) * (1 - x * x)
    return float(x[np.argmax(w2 < 0)]), float(x[np.argmax(w2)]), float(math.sqrt(w2.max()))


# ---------------------------------------------------------------- E  the river
def river(d, r):
    """falling-space speed over c at r (r_h = 1) in D dimensions, its flux through the sphere and its divergence"""
    p = (d - 2) if MUT.get("river") else (d - 3) / 2
    v = r ** (-p)
    flux = r ** (d - 2) * v
    return v, flux, (d - 2 - p) * r ** (-p - 1)


def lines(d, r):
    """gravity's lines of force (weak field), g ~ r^-(D-2): flux through the sphere"""
    return r ** (d - 2) * r ** (-(d - 2))


# ---------------------------------------------------------------- F  bits per clock
def rate(n_bits, ell, seconds):
    h = hole(n_bits, ell)
    return n_bits / (seconds / h["clock"])


def pendry(times_heat):
    """most bits a clock in one channel of a boson at x times the hole's heat: pi kT/(6 hbar) nats a second"""
    return times_heat / 12 / LN2


# ---------------------------------------------------------------- G  the tide
def tide(n, power, thetas, b=1.0, amp=0.37):
    k = np.arange(n)
    step = 2 * np.pi / n
    ang = k * step * (1 + 0.1 * k / n) if MUT.get("tide") else k * step
    tot = [np.sum((b + amp * np.cos(t + ang)) ** power) for t in thetas]
    return (max(tot) - min(tot)) / abs(np.mean(tot))


# ---------------------------------------------------------------- H  max flow and min cut
def max_flow(cap, s, t):
    """Edmonds-Karp on a dict of dicts"""
    res = {u: dict(vs) for u, vs in cap.items()}
    for u, vs in cap.items():
        for v in vs:
            res.setdefault(v, {}).setdefault(u, 0.0)
    flow = 0.0
    while True:
        prev, queue = {s: None}, [s]
        while queue and t not in prev:
            u = queue.pop(0)
            for v, c in res[u].items():
                if c > 1e-12 and v not in prev:
                    prev[v] = u
                    queue.append(v)
        if t not in prev:
            return flow, res
        path, v = [], t
        while prev[v] is not None:
            path.append((prev[v], v))
            v = prev[v]
        add = min(res[u][v] for u, v in path)
        for u, v in path:
            res[u][v] -= add
            res[v][u] += add
        flow += add


def bridge(n_bits, shells=4, patches=6, step=0.35):
    """the hole's two-sided space at one moment as a pipe: spheres of radius r_h cosh(j step), j = -shells..shells,
    each cut into patches.  A link between spheres carries at most its area/(4 G5 ln2) bits: N (r/r_h)^3 in all"""
    cap = {}
    js = list(range(-shells, shells + 1))

    def link(u, v, c):
        cap.setdefault(u, {})[v] = c
        cap.setdefault(v, {})[u] = c
    for j in js:
        rad = math.cosh(j * step)
        for p in range(patches):
            link((j, p), (j, (p + 1) % patches), 0.3 * n_bits * rad ** 3 / patches)      # sideways
            if j < shells:
                thin = min(rad, math.cosh((j + 1) * step)) ** 3
                if MUT.get("cut") and j == 0 and p == 0:
                    continue
                link((j, p), (j + 1, p), n_bits * thin / patches)
    for p in range(patches):
        link("far", (-shells, p), 1e9 * n_bits)
        link((shells, p), "us", 1e9 * n_bits)
    flow, res = max_flow(cap, "far", "us")
    used = [cap[(j, p)][(j + 1, p)] - res[(j, p)][(j + 1, p)] for j in (-1, 0) for p in range(patches)
            if (j + 1, p) in cap[(j, p)]]
    return flow, used, [n_bits * math.cosh(j * step) ** 3 for j in js]


def chain(dims, rng):
    """a state made of random tensors in a row: a big end, two small sites, a big end, with bonds dims[1:-1].  Returns
    the entropy (bits) across each place to cut the row, and beside it the least cut, found by max_flow"""
    left = rng.normal(size=(dims[0], dims[1])) + 1j * rng.normal(size=(dims[0], dims[1]))
    mats = [rng.normal(size=(dims[i], 2, dims[i + 1])) + 1j * rng.normal(size=(dims[i], 2, dims[i + 1]))
            for i in range(1, len(dims) - 2)]
    right = rng.normal(size=(dims[-2], dims[-1])) + 1j * rng.normal(size=(dims[-2], dims[-1]))
    psi = left
    shapes = [dims[0]]
    for m in mats:
        psi = np.tensordot(psi, m, axes=(-1, 0))
        shapes.append(2)
    psi = np.tensordot(psi, right, axes=(-1, 0))
    shapes.append(dims[-1])
    psi = psi.reshape(shapes)
    psi /= np.linalg.norm(psi)
    out = []
    for cut in range(1, len(shapes)):
        sv = np.linalg.svd(psi.reshape(int(np.prod(shapes[:cut])), -1), compute_uv=False) ** 2
        sv = sv[sv > 1e-15]
        cap = {}
        for i, d in enumerate(shapes):                       # each site's own leg, to our side or to the far one
            cap.setdefault("far" if i < cut else ("site", i), {})[("site", i) if i < cut else "us"] = math.log2(d)
        for i in range(len(shapes) - 1):
            cap.setdefault(("site", i), {})[("site", i + 1)] = math.log2(dims[i + 1])
            cap.setdefault(("site", i + 1), {})[("site", i)] = math.log2(dims[i + 1])
        out.append((float(-np.sum(sv * np.log2(sv))), max_flow(cap, "far", "us")[0]))
    return out


# ---------------------------------------------------------------- I  our plane as a skin
def skin(h):
    ell = h["ell"]
    lam = 3 * C ** 4 / (4 * math.pi * G * ell ** 2)          # J/m^3, the record's sigma
    pres = 6 * C ** 4 / (8 * math.pi * G * ell ** 3)         # J/m^4: the bulk's pressure, from Lambda5 = -6/l^2
    return {"lam": lam, "laplace": pres * ell / lam, "hole_over_skin": 8 * h["rh"] / (3 * math.pi * ell),
            "direct": lam * 4 / 3 * math.pi * h["rh"] ** 3 / (h["kg"] * C ** 2)}


# ---------------------------------------------------------------- the run
def compute(derive=False):
    o = {"holes": {(nm, ell): hole(n, ell) for nm, n in (("body", BODY), ("example", EXAMPLE))
                   for ell in (ELL_S, ELL_L)}}
    o["sheet"] = {key: sheet(h) for key, h in o["holes"].items()}
    o["floor"] = {ell: fluid_floor(ell) for ell in (ELL_S, ELL_L)}
    o["ring"] = {el: ring(el) for el in (0, 2)}
    o["ring_coarse"] = ring(2, h=0.1)
    o["gl"] = {n: gl_threshold(n) for n in (1, 2, 4)}
    o["jet"] = jet()
    o["derived"] = gl_derive_n1() if derive else None
    o["river"] = {d: [river(d, r) for r in (1.0, 2.0, 4.0)] for d in (4, 5, 8)}
    o["lines"] = {d: [lines(d, r) for r in (1.0, 2.0, 4.0)] for d in (5, 8)}
    o["rate"] = {"body, light, 0.667 nm": (rate(BODY, ELL_S, 14 * 60), rate(BODY, ELL_S, 10 * 60)),
                 "body, charges, 10.6 um": (rate(BODY, ELL_L, 210.0), rate(BODY, ELL_L, 26.0)),
                 "body, no charges, 10.6 um": (rate(BODY, ELL_L, 18 * 3600), rate(BODY, ELL_L, 13 * 3600)),
                 "example, light": (EXAMPLE / 2.7e15, EXAMPLE / 2.1e15),
                 "example, least for any carrier": (EXAMPLE / 8.63e14, EXAMPLE / 6.9e14)}
    th = np.linspace(0, 2 * np.pi, 97)
    o["tide"] = {(n, p): tide(n, p, th) for n in (2, 5, 6) for p in (1, 2, 4, 5, 6)}
    o["bridge"] = bridge(BODY)
    rng = np.random.default_rng(713)
    o["chain"] = chain([256, 64, 8, 64, 256], rng)
    o["chain_wide"] = chain([256, 64, 64, 64, 256], rng)
    o["skin"] = {key: skin(h) for key, h in o["holes"].items()}
    return o


def checks(o):
    r = []
    hs, hl = o["holes"][("body", ELL_S)], o["holes"][("body", ELL_L)]
    r.append(("A1", "computed; the record's law", "a body's hole: %.2g m, %.0f kg, %.2f GeV at 0.667 nm; %.2g m, %.1f "
              "kg, %.0f MeV at 10.6 um (706: 8.5e-18, 171, 3.7; 2.1e-16, 6.8, 147)"
              % (hs["rh"], hs["kg"], hs["kT"] / EV / 1e9, hl["rh"], hl["kg"], hl["kT"] / EV / 1e6),
              abs(hs["rh"] / 8.5e-18 - 1) < 0.02 and abs(hs["kg"] / 171 - 1) < 0.02 and abs(hl["kg"] / 6.8 - 1) < 0.02
              and abs(hl["kT"] / EV / 147e6 - 1) < 0.02))
    ss, sl = o["sheet"][("body", ELL_S)], o["sheet"][("body", ELL_L)]
    r.append(("B1", "computed (eta/s from memory)", "the mouth's sheet: viscosity %.2g to %.2g Pa s, eta/s = %.3f of "
              "hbar/(4 pi k), kinematic viscosity c r_h/2 = %.2g to %.2g m^2/s (water: 1e-6); Smarr check %.4f"
              % (sl["eta"], ss["eta"], ss["eta_over_s"], ss["nu"], sl["nu"], ss["smarr"]),
              abs(ss["eta_over_s"] - 1) < 1e-9 and abs(ss["smarr"] - 1) < 1e-9
              and abs(ss["nu"] / (C * hs["rh"] / 2) - 1) < 1e-9))
    r.append(("B2", "computed", "thermal length over a bump's size: %.1f, %.1f, %.1f for l = 1, 2, 3 (a fluid needs far "
              "below 1); Reynolds number at most %.1f (turbulence needs thousands); same for every N and l"
              % (ss["kn"][1], ss["kn"][2], ss["kn"][3], ss["re"]),
              ss["kn"][2] > 10 and ss["re"] < 10 and abs(ss["re"] / sl["re"] - 1) < 1e-9))
    r.append(("B3", "computed", "least motion along a thin direction (6 l5) costs %.1g to %.1g times the hole's heat: "
              "frozen" % (min(s["thin_step"] for s in o["sheet"].values()),
                          max(s["thin_step"] for s in o["sheet"].values())),
              min(s["thin_step"] for s in o["sheet"].values()) > 1e4))
    fl = o["floor"]
    r.append(("B4", "computed", "a hole as wide as l: %.1g bits, %.1g kg at 0.667 nm; %.1g bits, %.1g kg at 10.6 um"
              % (fl[ELL_S][0], fl[ELL_S][1], fl[ELL_L][0], fl[ELL_L][1]), fl[ELL_S][0] > 1e20 * BODY))
    w2, w0, wc = o["ring"][2], o["ring"][0], o["ring_coarse"]
    fall = math.exp(2 * math.pi * w2[1] / w2[0])
    r.append(("C1", "computed (evolved and fitted)", "ringing, l = 2: %.3f %+.3f i in c/r_h, windows apart by %.3f "
              "(published, from memory: 1.5106 - 0.3575 i); l = 0: %.3f %+.3f i (0.5338 - 0.3834 i); a grid twice as "
              "coarse: %.3f %+.3f i" % (w2 + w0[:2] + wc[:2]), abs(w2[0] / 1.5106 - 1) < 0.01
              and abs(w2[1] / -0.3575 - 1) < 0.03 and abs(wc[0] / w2[0] - 1) < 0.01 and abs(w0[0] / 0.5338 - 1) < 0.03))
    r.append(("C2", "computed", "each turn the ringing falls to %.2f of itself (l = 2) and %.3f (l = 0); the fluid "
              "sheet's shear wave would be gone in %.2f clocks, the true ringing in %.1f: a likeness within about 6"
              % (fall, math.exp(2 * math.pi * w0[1] / w0[0]), ss["shear_clocks"][2], -1 / w2[1]),
              0.15 < fall < 0.3 and 3 < (-1 / w2[1]) / ss["shear_clocks"][2] < 8))
    gl = o["gl"]
    r.append(("D1", "computed", "Gregory-Laflamme thresholds k r_h: %.4f (n = 1), %.4f (n = 2), %.4f (n = 4); the "
              "record has 0.876 for n = 1, published 1.269 and 1.849 (from memory)" % (gl[1], gl[2], gl[4]),
              abs(gl[1] - 0.876) < 2e-3 and abs(gl[2] - 1.269) < 2e-3 and abs(gl[4] - 1.849) < 2e-3))
    if o["derived"] is not None:
        r.append(("D1b", "computed, exact (sympy)", "the n = 1 equation follows from the linearised Ricci tensor, and "
                  "the mode is traceless", bool(o["derived"])))
    crit = {n: 2 * math.pi / gl[n] for n in gl}
    marg = {key: crit[2] * h["rh"] / (THIN * h["l5"]) for key, h in o["holes"].items()}
    r.append(("D2", "computed", "a tube breaks when longer than %.2f widths (5D), %.2f (the smear over a thin "
              "direction), %.2f (a tube in 8D); the thin directions are too short by %.1g to %.1g"
              % (crit[1] / 2, crit[2] / 2, crit[4] / 2, min(marg.values()), max(marg.values())),
              min(marg.values()) > 1e4 and not math.isnan(crit[2])))
    end = (2 * 176 * LN2 / math.pi ** 2) ** (1 / 3)
    r.append(("D3", "computed", "the smear would break only below r_h = %.2f l5, about %.0f bits; the record's last "
              "176 bits are %.2f l5 wide" % (THIN / crit[2], math.pi ** 2 * (THIN / crit[2]) ** 3 / 2 / LN2, end),
              end > THIN / crit[2]))
    jt = o["jet"]
    r.append(("D4", "computed", "a jet of water breaks for k R below %.3f, fastest at %.3f; the hole's string for k "
              "r_h below %.3f, fastest near 0.35 (record)" % (jt[0], jt[1], gl[1]), abs(jt[0] - 1) < 1e-3
              and abs(jt[1] - 0.697) < 2e-3))
    clocks = 10 * 60 / hs["clock"]
    r.append(("D5", "estimate (rate READ, o3_readings)", "a horizon tube beside a body's write would grow by %.1g "
              "e-folds (0.0923 a clock over %.1g clocks)" % (0.0923 * clocks, clocks), 0.0923 * clocks > 1e20))
    rv = o["river"]
    r.append(("E1", "computed, exact", "the river: speed c at the mouth in every D; its flux grows as r^((D-1)/2): "
              "x%.2f (4D), x%.2f (5D), x%.2f (8D) from r_h to 2 r_h; never conserved"
              % (rv[4][1][1] / rv[4][0][1], rv[5][1][1] / rv[5][0][1], rv[8][1][1] / rv[8][0][1]),
              all(abs(rv[d][0][0] - 1) < 1e-12 and rv[d][1][1] / rv[d][0][1] > 1.5 and rv[d][0][2] > 0.5
                  for d in rv) and abs(rv[5][1][1] / rv[5][0][1] - 4) < 1e-9))
    r.append(("E2", "computed, exact (weak field)", "gravity's lines of force: flux the same through every sphere, "
              "in 5D and in 8D", all(abs(x - 1) < 1e-12 for d in o["lines"] for x in o["lines"][d])))
    rt = o["rate"]
    r.append(("F1", "computed from the record's times", "bits a clock through the mouth: " + "; ".join(
        "%s %.2g to %.2g" % (k, v[0], v[1]) for k, v in rt.items()),
        0.5 < rt["body, light, 0.667 nm"][0] < 2 and 0.5 < rt["example, light"][0] < 2))
    r.append(("F2", "computed (the limit from memory)", "one channel of light at 2.6 times the hole's heat carries at "
              "most %.2f bits a clock, so the README's light fills about %.0f channels; the ceiling by light's speed "
              "alone is N a clock, %.1g times more" % (pendry(2.6), rt["body, light, 0.667 nm"][1] / pendry(2.6),
                                                        BODY / rt["body, light, 0.667 nm"][1]),
              2 < rt["body, light, 0.667 nm"][1] / pendry(2.6) < 8))
    quanta = rt["example, light"][1] / 6.4
    period = 2 * math.pi / (2.70 * 2.68 / (2 * math.pi))
    r.append(("F3", "computed from READ figures", "quanta of light a clock: %.2f, each %.1f clocks from crest to "
              "crest: about %.1f in the mouth at a time" % (quanta, period, quanta * period),
              0.3 < quanta * period < 3))
    td = o["tide"]
    r.append(("G1", "computed, exact", "the tide: the copies' leaks add to the same for any angle, and so do their "
              "powers below the number of copies (six copies: spread %.0e, %.0e, %.0e for powers 1, 4, 5; %.2g for 6)"
              % (td[(6, 1)], td[(6, 4)], td[(6, 5)], td[(6, 6)]),
              td[(6, 1)] < 1e-12 and td[(6, 5)] < 1e-12 and td[(6, 6)] > 1e-6 and td[(2, 1)] < 1e-12
              and td[(2, 2)] > 1e-3 and td[(5, 4)] < 1e-12 and td[(5, 5)] > 1e-6))
    fl_, used, caps = o["bridge"]
    r.append(("H1", "computed", "threads through the pipe: most that pass %.4g bits = N (%.4g); every link at the "
              "throat full (%s); the far spheres could carry %.2f N" % (fl_, BODY, all(
                  abs(u / (BODY / 6) - 1) < 1e-9 for u in used), caps[0] / BODY),
              abs(fl_ / BODY - 1) < 1e-9 and all(abs(u / (BODY / 6) - 1) < 1e-9 for u in used)))
    ch, cw = o["chain"], o["chain_wide"]
    both = ch + cw
    r.append(("H2", "computed, random tensors", "a row of random tensors: entropy across each cut, and the least cut "
              "by max flow: %s with a narrow place of 8; %s without.  Never above the cut, and within %.2f bits of it"
              % (", ".join("%.2f/%.0f" % x for x in ch), ", ".join("%.2f/%.0f" % x for x in cw),
                 max(c - e for e, c in both)),
              all(e <= c + 1e-9 for e, c in both) and max(c - e for e, c in both) < 1.0 and ch[1][1] == 3.0))
    sk = o["skin"]
    r.append(("I1", "computed, exact", "our plane as a skin: tension %.2g to %.2g J/m^3; bulk pressure x l / tension = "
              "%.6f (Young-Laplace with radius l); the skin's energy over a body's hole's: %.1g to %.1g = 8 r_h/(3 pi l)"
              % (sk[("body", ELL_L)]["lam"], sk[("body", ELL_S)]["lam"], sk[("body", ELL_S)]["laplace"],
                 sk[("body", ELL_L)]["hole_over_skin"], sk[("body", ELL_S)]["hole_over_skin"]),
              abs(sk[("body", ELL_S)]["laplace"] - 1) < 1e-12
              and abs(sk[("body", ELL_S)]["direct"] / sk[("body", ELL_S)]["hole_over_skin"] - 1) < 1e-9
              and sk[("body", ELL_S)]["hole_over_skin"] < 1e-6))
    return r


def report(r):
    for name, kind, text, ok in r:
        print("%-4s %-4s [%s] %s" % (name, "ok" if ok else "FAIL", kind, text))
    bad = [x[0] for x in r if not x[3]]
    print("%d of %d pass%s" % (len(r) - len(bad), len(r), "" if not bad else "; failing: " + ", ".join(bad)))
    return not bad


def selftest():
    return report(checks(compute(derive=True)))


def quick(names):
    """only the parts a mutant touches"""
    global ring
    keep = ring
    ring = lambda el, h=0.05: (1.5106, -0.3575, 0.0) if el == 2 else (0.5338, -0.3834, 0.0)   # noqa: E731
    try:
        r = checks(compute())
    finally:
        ring = keep
    return [x for x in r if x[0] in names]


def mutants():
    plan = (("gl_sign", "D1", "the source term of the threshold equation with its sign turned"),
            ("river", "E1", "a river as fast as gravity's lines of force are dense: its flux would be conserved"),
            ("tide", "G1", "copies not evenly spaced round the turn"),
            ("cut", "H1", "one link of the throat taken out: less than N passes"))
    caught = 0
    for key, name, what in plan:
        MUT.clear()
        base = all(x[3] for x in quick([name]))
        MUT[key] = True
        hit = not all(x[3] for x in quick([name]))
        MUT.clear()
        caught += base and hit
        print("mutant %-8s %s: %s" % (key, "caught" if base and hit else "NOT CAUGHT", what))
    print("%d of %d mutants caught" % (caught, len(plan)))
    return caught == len(plan)


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    if "--selftest" in sys.argv:
        good = selftest()
        sys.exit(0 if (good and mutants()) else 1)
    report(checks(compute()))
