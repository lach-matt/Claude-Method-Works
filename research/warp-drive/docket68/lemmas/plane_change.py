#!/usr/bin/env python3
"""plane_change.py -- item 728: how our plane becomes position n's at the bounce, if it does.

Worked in the conversation (stdlib + numpy + scipy + sympy); not verified by a separate session.  Units: hbar = c = 1,
G5 = l5^3, k = 8 pi G5.  The heavy field is HEAVY-659's: phi = f gd(y/t), u = phi/f, f^2 = 3t/(k l), M = 1/t,
V = 3/(2 k t l) cos^2 u - 6/(k l^2) sin^2 u, strength g = M^3/f^2.  A body's hole: r_h = 1.52e9 l5 (READ, the record).

  A1 (exact) A wall's own conservation law.  With push s, matter S on it and a bulk field: D_a S^a_b - d_b s = minus
     the jump of the bulk's energy flow onto the wall.  For a wall whose push is a function s(phi) of a bulk field the
     jump is ds/dphi times d_b phi, which is d_b s.  So a push changes along a wall only as far as a field it is a
     function of changes, or energy flows off the wall.
  A2 (exact) Which planes the heavy field's law allows.  V = B [3/(4 k f^2) cos^2 u - sin^2 u].  For every B > 0 there
     is a flat plane, with l = sqrt(6/(k B)), t = k f^2 l/3, push 2 f^2/t = 6/(k l).  So with f kept, the whole family
     is V = lam^2 V0: l and t go as 1/lam, the push, M and G = G5/l as lam, g as lam^3.  A plain shift of V (a step of
     the bulk's constant alone) leaves the third equation off by the shift: no flat plane.
  A3 (exact) What a step of the bulk's constant alone does to a thin plane: H^2 = (k s/6)^2 - 1/l_n^2.  With our push
     and l_n = 2 l (691's d(n) read that way) H l = sqrt3/2.  In A2's family H = 0.
  A4 (exact) The inside of a five-dimensional hole, r as time: -dr^2/F + F dz^2 + r^2 dOmega_3^2, F = r_h^2/r^2 - 1.
     Proper time left is r_h - sqrt(r_h^2 - r^2), near r^2/(2 r_h).  The wave operator; near the end a field obeys
     phi_tt + phi_t/tau = Lap_S3 phi/(2 r_h tau) - V'.  A wave of the sphere, with the mass off, is J0(2 sqrt(K tau)):
     it stops turning when K tau < 1 and then runs as a + b ln tau.  With tau = t s and angle = sqrt(t/(2 r_h)) xi the
     heavy field obeys one equation with no number in it: u_ss + u_s/s = u_xixi/s + sin(2u)/2.  The still kink
     gd(sqrt(s) xi) solves its right side exactly; its drift at a fixed angle is x sech(x)/2 per e-fold, x = sqrt(s) xi.
  B1 (computed) The figures, for the window's ends and the record's example, at the floor, strength one, the ceiling.
  B2 (computed) The equation solved inward from s = 30 (the kink as it stands) to the bounce.  The kink freezes near
     s = 1 and runs as the logarithm.  The slope at the middle turns over at s = 0.05.  Checked against the start
     (20, 40) and the grid.  In the frozen stretch the equation is linear, so it is also the quantum mean's.
  B3 (computed) The two joints.  Turned (the time-symmetric state): the same kink comes back, to 1e-9.  Kept (the
     field's momentum goes straight through): the run goes on, is pulled back by its own slope, and what thaws is an
     odd number of planes, one more of our sign than of the other.
  B4 (computed) The plane's bend on the hole: k times the energy across the plane times the time left.  6 tau/l while
     the kink stands, (3t/l) I/sqrt(s) once frozen (I = the integral of v^2/2 + s u'^2/2 + s^2 cos^2(u)/2).
  B5 (computed; estimate) The field's quantum swing over a region as wide as the time left: du^2 = g (t/tau)^3/(8 pi^2),
     from the five-dimensional two-point function 1/(8 pi^2 x^3).  It passes 1 at tau_q = t (g/(8 pi^2))^(1/3).
  C1 (exact; READ BOUNCE-CLOCK-725 Theorem D) In QB the constant that carries the clock commutes with the constraint:
     it is kept through the bounce, for every component of the state.
  C2 (estimate) What the ways cost against the hole's energy (3 pi/8)(r_h/l5)^2: the plane inside the hole,
     8 r_h/(3 pi l); a membrane across the least sphere at one Planck push, 2 pi^2 r_b^3.

python3 plane_change.py [--selftest | --mutants]
"""
import math
import sys

import numpy as np
import sympy as sp
from scipy.integrate import solve_ivp

MUT = {}
LP, HC = 1.616255e-35, 1.973269804e-19           # m; TeV m
ELLS = (0.667089e-9, 8.24e-6, 10.607e-6)
RH = 1.52e9                                      # a body's hole, in l5 (READ)
FLOOR, LOOP = 1.86, 24 * math.pi ** 3            # TeV (READ, 659); the ceiling's strength (READ, 659)
TAUB = 72 ** .25 / 2                             # proper time left at the record's bounce, in l5
RB = 72 ** .125 * math.sqrt(RH)


def l5(e):
    return (LP ** 2 * e) ** (1 / 3)


# ------------------------------------------------------------------ A1
def conservation():
    x, y = sp.symbols("x y", real=True)
    p, nplus, nminus, s = sp.Function("p"), sp.Function("nplus"), sp.Function("nminus"), sp.Function("s")
    up, dn = p(x) + y * nplus(x), p(x) + y * nminus(x)          # the bulk field on the two sides of the wall y = 0
    flow = [(sp.diff(f, y) * sp.diff(f, x)).subs(y, 0) for f in (up, dn)]      # T_yb = phi_y phi_b
    jump = sp.expand(flow[0] - flow[1])
    rule = sp.diff(s(p(x)), p(x)) if not MUT.get("junction") else s(p(x))      # phi_y jumps by ds/dphi
    jump = jump.subs(nplus(x), nminus(x) + rule).doit()
    along = sp.diff(s(p(x)), x).doit()
    return sp.simplify(jump - along) == 0, sp.simplify(jump.subs(p(x), 1)) == 0  # a field that is still: no change


# ------------------------------------------------------------------ A2, A3
def family():
    k, f, B, y, u, d = sp.symbols("k f B y u delta", positive=True)
    ell = sp.sqrt(6 / (k * B))
    t = k * f ** 2 * ell / 3 if not MUT.get("size") else k * f ** 2 * ell / 2
    v = B * (3 / (4 * k * f ** 2) * sp.cos(u) ** 2 - sp.sin(u) ** 2) + (d if MUT.get("shift") else 0)
    x = y / t
    tanh, sech = sp.tanh(x), 1 / sp.cosh(x)
    at = {sp.cos(u): sech, sp.sin(u): tanh}
    p1, p2 = f * sech / t, -f * sech * tanh / t ** 2
    a1, a2 = -tanh / ell, -sech ** 2 / (t * ell)
    dv = sp.expand_trig(sp.diff(v, u)).subs(at) / f
    left = [p2 + 4 * a1 * p1 - dv, a2 + k / 3 * p1 ** 2, 6 * a1 ** 2 - k * (p1 ** 2 / 2 - v.subs(at))]
    zero = [sp.simplify(z.rewrite(sp.exp)) for z in left]
    push = sp.simplify(sp.integrate(p1 ** 2, (y, -sp.oo, sp.oo)).rewrite(sp.exp))
    same = sp.simplify(push - 6 / (k * ell)) == 0 and sp.simplify(push - 2 * f ** 2 / t) == 0
    lam = sp.symbols("lam", positive=True)
    scale = [sp.simplify(q.subs(B, lam ** 2 * B) / q) for q in (ell, t, push, 1 / t ** 3 / f ** 2)]
    off = sp.simplify((6 * a1 ** 2 - k * (p1 ** 2 / 2 - v.subs(at) - d)).rewrite(sp.exp))    # V shifted by delta
    s, ln = sp.symbols("s ln", positive=True)
    rate = sp.sqrt((k * s / 6) ** 2 - 1 / ln ** 2)
    alone = sp.simplify(rate.subs({s: 6 / (k * ell), ln: 2 * ell}) * ell)
    fam = sp.simplify(rate.subs({s: 6 / (k * ell) * lam, ln: ell / lam}))
    return zero, same, scale, off, alone, fam, (k, d, lam)


# ------------------------------------------------------------------ A4
def inside():
    r, rh, z, th = sp.symbols("r r_h z theta", positive=True)
    F = rh ** 2 / r ** 2 - 1
    left = sp.integrate(r / sp.sqrt(rh ** 2 - r ** 2), (r, 0, r))                 # dtau = dr/sqrt(F)
    time = sp.simplify(left - (rh - sp.sqrt(rh ** 2 - r ** 2))) == 0
    near = sp.series(rh - sp.sqrt(rh ** 2 - r ** 2), r, 0, 4).removeO()
    g = sp.diag(-1 / F, F, r ** 2, r ** 2 * sp.sin(th) ** 2)                      # one angle shown; the rest ride along
    phi = sp.Function("phi")(r, th)
    root = r ** 3 * sp.sin(th) ** 2                                               # sqrt(-g) with the S3's own weight
    box = (sp.diff(root * (-F) * sp.diff(phi, r), r) + sp.diff(root / r ** 2 * sp.diff(phi, th), th)) / root
    sphere = sp.diff(phi, th, 2) + 2 * sp.cot(th) * sp.diff(phi, th)
    want = -sp.diff(r ** 3 * F * sp.diff(phi, r), r) / r ** 3 + sphere / r ** 2
    wave = sp.simplify(box - want) == 0 and g.det() != 0
    tau, K = sp.symbols("tau K", positive=True)
    m = sp.besselj(0, 2 * sp.sqrt(K * tau))
    bessel = sp.simplify(tau * sp.diff(m, tau, 2) + sp.diff(m, tau) + K * m) == 0
    s, xi = sp.symbols("s xi", positive=True)
    power = 1 if not MUT.get("kasner") else 2
    u = 2 * sp.atan(sp.tanh(sp.sqrt(s) * xi / 2))
    w = sp.tanh(sp.sqrt(s) * xi / 2)                                              # sin u = 2w/(1 + w^2), exactly
    twice = 2 * (2 * w / (1 + w ** 2)) * ((1 - w ** 2) / (1 + w ** 2))
    same = abs(sp.N((sp.sin(2 * u) - twice).subs({s: sp.Rational(7, 10), xi: sp.Rational(13, 10)}))) < 1e-14
    still = same and sp.simplify((sp.diff(u, xi, 2) / s ** power + twice / 2).rewrite(sp.exp)) == 0
    X = sp.sqrt(s) * xi
    drift = sp.simplify((s * sp.diff(u, s) - X / sp.cosh(X) / 2).rewrite(sp.exp)) == 0
    return time, near, wave, bessel, still, drift


# ------------------------------------------------------------------ B1
def cases():
    out = []
    for e in ELLS:
        L = l5(e)
        one = (8 * math.pi * e / (3 * L)) ** .25                                # t/l5 at strength one: M^4 = g s/2
        for name, t in (("floor", HC / FLOOR / L), ("one", one), ("ceiling", one / LOOP ** .25)):
            g = (one / t) ** 4
            out.append(dict(ell=e, name=name, l5=L, t=t, g=g, mass=HC / (t * L), sb=TAUB / t, rf=math.sqrt(2 * RH * t),
                            angle=math.sqrt(t / (2 * RH)), efolds=math.log(t / TAUB), bend=3 * t * L / e,
                            share=8 * RH * L / (3 * math.pi * e)))
    return out


# ------------------------------------------------------------------ B2, B3, B4
def gd(x):
    return 2 * np.arctan(np.tanh(x / 2))


def grid(n=3000, width=30.0):
    x = np.linspace(0, width, n + 1)[1:]                                         # u is odd, and zero at xi = 0
    return x, x[0]


def run(y, a, b, n, dx, rtol=1e-8):
    """u_ll = s u_xixi + s^2 sin(2u)/2 in l = ln s: the same equation, with v = du/dl"""
    def rhs(lam, w):
        s = math.exp(lam)
        u = w[:n]
        lap = np.empty(n)
        lap[1:-1] = u[2:] - 2 * u[1:-1] + u[:-2]
        lap[0] = u[1] - 2 * u[0]
        lap[-1] = math.pi / 2 - 2 * u[-1] + u[-2]
        return np.concatenate([w[n:], s * lap / dx ** 2 + s * s / 2 * np.sin(2 * u)])
    return solve_ivp(rhs, [math.log(a), math.log(b)], y, method="DOP853", rtol=rtol, atol=1e-10).y[:, -1]


def start(x, s0):
    X = math.sqrt(s0) * x
    return np.concatenate([gd(X), X / np.cosh(X) / 2])


def planes(u):
    """planes on the whole line: where u passes a hilltop m pi; up is our sign.  u is odd, so mirror the half line."""
    whole = np.concatenate([-u[::-1], u])
    step = np.diff(np.floor(whole / math.pi))
    return int((step > 0).sum()), int((step < 0).sum())


def energy(w, s, n, dx):
    u, v = w[:n], w[n:]
    slope = np.gradient(np.concatenate([[0.0], u]), dx)[1:]
    middle = dx * (s * (u[0] / dx) ** 2 / 2 + s * s / 2)                         # the point xi = 0, where u = v = 0
    return middle + 2 * dx * float(np.sum(v ** 2 / 2 + s * slope ** 2 / 2 + s * s * np.cos(u) ** 2 / 2))


def kink(bounces, quick=False):
    x, dx = grid()
    n = len(x)
    i2 = int(np.argmin(abs(x - 2)))
    out = {"x": x}
    ref = run(start(x, 30.0), 30.0, 2e-6, n, dx)
    low = run(start(x, 20.0), 20.0, 2e-6, n, dx)
    x6, d6 = grid(6000)
    fine = ref if quick else run(start(x6, 40.0), 40.0, 2e-6, 6000, d6)
    out["conv"] = max(abs(ref[i2] - low[i2]), abs(ref[i2] - fine[int(np.argmin(abs((x if quick else x6) - 2)))]))
    one = run(start(x, 30.0), 30.0, 1.0, n, dx)
    out["at one"] = (float(one[i2]), float(gd(2.0)))
    far = run(ref, 2e-6, 2e-7, n, dx)
    out["log"] = float(np.max(abs(far[:n] - ref[:n] - ref[n:] * math.log(0.1))))
    out["turn"] = math.exp(-(ref[0] - ref[n] * math.log(2e-6)) / ref[n])           # where the middle's slope turns
    out["b max"] = (float(ref[n:].max()), float(x[int(np.argmax(ref[n:]))]))
    out["stand"] = energy(start(x, 30.0), 30.0, n, dx) / (2 * 30.0 ** 1.5)       # 1 if the still kink's sum is right
    rows = []
    for sb in bounces:
        w = run(start(x, 30.0), 30.0, sb, n, dx)
        back = run(w, sb, 30.0, n, dx)
        turned = float(np.max(abs(back[:n] - gd(math.sqrt(30.0) * x))))
        kept = w.copy()
        if not MUT.get("joint"):
            kept[n:] *= -1                                                       # du/d(proper time) goes straight on
        peak = run(kept, sb, 0.1, n, dx, 1e-7)
        end = run(peak, 0.1, 30.0, n, dx, 1e-7)
        rows.append(dict(sb=sb, low=float(w[:n].min()), there=planes(w[:n]), turned=turned, I=energy(w, sb, n, dx),
                         peak=float(peak[:n].min()), kept=planes(end[:n]), same=float(np.max(abs(end[:n] - back[:n])))))
    out["rows"] = rows
    return out


# ------------------------------------------------------------------ B5
def swing(g, ratio):
    """du^2 over a region as wide as the time left; ratio = t/tau"""
    return g * ratio ** 3 / (8 * math.pi ** 2) if not MUT.get("four") else g * ratio ** 2 / (4 * math.pi ** 2)


def quantum(c):
    tq = c["t"] * (c["g"] / (8 * math.pi ** 2)) ** (1 / 3)
    return tq, math.sqrt(swing(c["g"], c["t"] / TAUB)), math.sqrt(2 * RH * tq)


# ------------------------------------------------------------------ C1, C2
def clock():
    q, p, T, Lam, N = sp.symbols("q p T Lambda N", real=True)
    h0, rho = sp.Function("h0")(q, p), sp.Function("rho")(q)
    H = N * (h0 + Lam * rho)                                                     # T does not appear: Lambda is kept
    return sp.diff(H, T) == 0, sp.simplify(sp.diff(H, Lam) - N * rho) == 0


def costs():
    hole = 3 * math.pi / 8 * RH ** 2
    return hole, 2 * math.pi ** 2 * RB ** 3 / hole


# ------------------------------------------------------------------ the checks
def checks(heavy=True, quick=False):
    res = []
    a, b = conservation()
    res.append(("A1", "the jump of the bulk field's flow onto a wall of push s(phi) is exactly d_b s; with the field "
                "still, zero", a and b))
    zero, same, scale, off, alone, fam, (k, d, lam) = family()
    res.append(("A2", "every B > 0 gives a flat plane (residuals %s); push = 6/(k l) = 2 f^2/t; under V -> lam^2 V: "
                "l, t, push, g go as %s; V + delta leaves %s" % (zero, scale, off),
                zero == [0, 0, 0] and same and scale == [1 / lam, 1 / lam, lam, lam ** 3]
                and sp.simplify(off - k * d) == 0))
    res.append(("A3", "a step of the bulk's constant alone, l_n = 2 l with our push: H l = %s; in the family H = %s"
                % (alone, fam), sp.simplify(alone - sp.sqrt(3) / 2) == 0 and fam == 0))
    time, near, wave, bessel, still, drift = inside()
    res.append(("A4", "time left r_h - sqrt(r_h^2 - r^2), near %s; the wave operator; J0(2 sqrt(K tau)); the still "
                "kink and its drift" % near, time and wave and bessel and still and drift))
    cs = cases()
    ts = [c["t"] for c in cs]
    line = "; ".join("%.3g nm %s: M %.3g TeV, t %.2g l5, g %.2g, s_b %.1e, r_f %.1e l5 = %.0f r_b, %.1f e-folds"
                     % (c["ell"] * 1e9, c["name"], c["mass"], c["t"], c["g"], c["sb"], c["rf"], c["rf"] / RB,
                        c["efolds"]) for c in cs)
    res.append(("B1", "r_b = %.3g l5, time left %.4f l5.  %s" % (RB, TAUB, line),
                abs(cs[4]["mass"] - 10.05) < .1 and 5e3 < min(ts) and max(ts) < 3e7 and abs(RB - 6.65e4) < 1e3
                and all(c["rf"] > 50 * RB and c["t"] < RH / 50 for c in cs)))
    qs = [quantum(c) for c in cs]
    res.append(("B5", "tau_q %s l5; r_q %s r_b; swing at the bounce, in units of f, %s; at l8 = 0.884, 1.751 l5 "
                "(strength one, 8.24 um) %.1e, %.1e"
                % (", ".join("%.2g" % q[0] for q in qs), ", ".join("%.0f" % (q[2] / RB) for q in qs),
                   ", ".join("%.1e" % q[1] for q in qs), math.sqrt(swing(1, cs[4]["t"] / .884)),
                   math.sqrt(swing(1, cs[4]["t"] / 1.751))),
                all(q[0] > 100 * TAUB and q[1] > 1e3 for q in qs) and abs(qs[4][0] / cs[4]["t"] - .233) < .01))
    a, b = clock()
    res.append(("C1", "the clock's constant does not appear with its clock in the constraint: it is kept", a and b))
    hole, membrane = costs()
    res.append(("C2", "the hole %.2e hbar c/l5; the plane inside it %s of that; a Planck membrane across the least "
                "sphere %.1e" % (hole, ", ".join("%.1e" % c["share"] for c in cs[::3]), membrane),
                abs(cs[0]["share"] / 1.08e-8 - 1) < .1 and abs(cs[6]["share"] / 1.7e-11 - 1) < .1 and membrane < 1e-2))
    if not heavy:
        return res
    bounces = [cs[4]["sb"]] if quick else [cs[1]["sb"], cs[4]["sb"], cs[0]["sb"]]
    kk = kink(bounces, quick)
    rows = kk["rows"]
    res.append(("B2", "at s = 1 the field at xi = 2 is %.3f against the still kink's %.3f; below, u = A + B ln s to "
                "%.1e; B's top %.3f at xi = %.2f; start and grid move u by %.1e; the still kink's sum %.4f; the "
                "middle's slope turns at s = %.3f; lowest u at the bounce %s"
                % (kk["at one"] + (kk["log"],) + kk["b max"] + (kk["conv"], kk["stand"], kk["turn"])
                                      + (", ".join("%.2f (s_b %.1e)" % (r["low"], r["sb"]) for r in rows),)),
                kk["log"] < 2e-3 and kk["conv"] < 1e-2 and abs(kk["stand"] - 1) < 1e-2 and .2 < kk["b max"][0] < .35
                and all(r["low"] < -1 for r in rows) and .02 < kk["turn"] < .1))
    res.append(("B3", "turned: the kink back to %.0e.  kept: lowest u %s; planes up, down after the thaw %s (at the "
                "bounce %s)" % (max(r["turned"] for r in rows), ", ".join("%.2f" % r["peak"] for r in rows),
                                ", ".join(str(r["kept"]) for r in rows), ", ".join(str(r["there"]) for r in rows)),
                all(r["turned"] < 1e-8 and r["kept"][0] - r["kept"][1] == 1 and r["there"][0] - r["there"][1] == 1
                    and r["same"] > .5 for r in rows)))
    pair = {r["sb"]: r for r in rows}
    bends = [(c["ell"], c["name"], c["bend"] * pair[c["sb"]]["I"] / math.sqrt(c["sb"]), 6 * RH * c["l5"] / c["ell"])
             for c in cs if c["sb"] in pair]
    res.append(("B4", "the plane's bend on the hole (1 would be its equal): at the bounce %s; at the horizon %s"
                % (", ".join("%.1e" % b[2] for b in bends), ", ".join("%.1e" % b[3] for b in bends)),
                all(b[2] < 1e-6 and b[3] < 1e-6 for b in bends)))
    return res


MUTANTS = {"junction": "the field's slope jumps by the push and not by its change with the field (A1 must fail)",
           "shift": "a plain step of the bulk's constant still gives a flat plane (A2 must fail)",
           "size": "f^2 = 2t/(k l) (A2 must fail)",
           "kasner": "the sphere shrinks as tau and not as its root (A4 must fail)",
           "joint": "the kept joint is the turned one (B3 must fail)",
           "four": "the swing counted in four dimensions (B5 must fail)"}


def main():
    if "--mutants" in sys.argv:
        bad = 0
        for m, why in MUTANTS.items():
            MUT.clear()
            MUT[m] = True
            fails = [name for name, _, ok in checks(m == "joint", True) if not ok]
            print("mutant %-9s %s: fails %s" % (m, why, fails or "NOTHING"))
            bad += not fails
        print("mutants caught: %d of %d" % (len(MUTANTS) - bad, len(MUTANTS)))
        return 1 if bad else 0
    res = checks()
    for name, text, ok in res:
        print("%s %s  %s" % ("ok  " if ok else "FAIL", name, text))
    print("selftest: %d of %d" % (sum(ok for _, _, ok in res), len(res)))
    return 0 if all(ok for _, _, ok in res) else 1


if __name__ == "__main__":
    sys.exit(main())
