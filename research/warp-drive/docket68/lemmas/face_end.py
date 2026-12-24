#!/usr/bin/env python3
"""face_end.py -- item 726: what position n's white face does around and after its 66 clocks, in today's model.

Model (assumed, as the record has it): a five-dimensional hole, f = 1 - mu/r^2, surface gravity c^2/r_h; empty space
outside; the README leaves as light, spread over the write at the rate p (the hole's energy per clock); the vacuum's
negative energy comes in at the rate lam per clock (-kappa^2/(48 pi) for each kind of quantum, times the kinds) from the
face's birth.  Units: r_h = c = 1, the hole's energy = mu0 = 1, one clock = r_h/c.

  A (exact, sympy)   The crossing of two thin shells (Dray-'t Hooft-Redmount, f_P f_F = f_I f_O at the crossing radius):
                     out' = out x f_O/f_P, in' = in x f_I/f_P, out' + in' = out + in.  With in < 0 the light gains and
                     nothing is trapped (f_F > 0); with in > 0 the light loses and is trapped when in >= R^2 f_P.
  B (computed)       The exact lattice: many thin shells of light through many thin ingoing shells.  Every cell is a
                     static piece with its own mass; every vertex obeys A; the radii follow from the null rays of each
                     cell (r* is additive round a cell).  This is an exact solution, at small numbers of shells.
  C (computed)       The reduced law the lattice obeys: gain(u) - 1 = I(u)/y0(u);  d ln I/du = p/y0;  y0 = r^2 - m on
                     the first ingoing ray, y0' = -y0/r + p, y0 -> c0 e^(-u) + p, c0 = 4/e^2;  I(0) = W = the ingoing
                     energy weighted by e^(-kappa s).
                     So gain - 1 = (W/c0) e^u whatever p is, and the light's total gain is G = (p W/c0)(e^u - 1).
  D (computed)       A body's numbers: when the gain is 2 (u1), when one quantum has the hole's energy (uq), when the
                     light has gained the hole's energy (u2), bits out by then.
  E (computed)       Eardley: positive energy coming in as well.  A shell at age u is trapped iff c0 e^(-u) < max W(s),
                     W(s) = integral_0^s (in - lam) e^(-s') ds'.  Checked on the exact ray equation.
  F (computed)       No surface gravity (f = (1 - 1/r^2)^2 as the stand-in): the vacuum's ingoing stress is zero at the
                     face, and a lump eps that came in a time t ago gives gain - 1 = eps t^2 (power law, no discount).

What this does not claim: anything past the point where the fixed-background stress stops being right (the gain 2), nor
what the quantum state is.  The closed question (shares of an entangled state) is not touched.

The page is FACE-END-726.md.
python3 face_end.py [--selftest | --mutants | --report]
"""
import sys, math, time
import mpmath as mp
import sympy as sp

MUT = set()
C0 = 4 / math.e ** 2                     # y = r^2 - 1 = C0 e^(2 r*) near the face, r* = r + (1/2) ln((r-1)/(r+1))
N_BITS = 2.5e28
BITS_PER_QUANTUM = 3.90                  # face2_hold K4 (READ from the record)
DOF, GAM, BULK = 106.75, 0.9290, 0.0062  # hold_small GREY_SPIN, GRAV_BULK_DOF (READ from the record)
RH_OVER_L5 = 1.5e9                       # ONE-OBJECT-726


# ------------------------------------------------------------------ A: the crossing, exact
def crossing_sym():
    mu, D, e, R = sp.symbols("mu Delta e R", real=True)
    f = lambda m: 1 - m / R ** 2
    fP, fI, fO = f(mu), f(mu - D), f(mu + e)          # between before; inside both; outside both
    fF = fI * fO / fP
    muF = sp.simplify(R ** 2 * (1 - fF))
    out2 = sp.simplify((mu + e) - muF)                # the light after
    in2 = sp.simplify(muF - (mu - D))                 # the ingoing shell after
    return dict(out_ok=sp.simplify(out2 - D * fO / fP) == 0, in_ok=sp.simplify(in2 - e * fI / fP) == 0,
                cons=sp.simplify(out2 + in2 - D - e) == 0,
                gain=sp.simplify(out2 / D - (1 - e / (R ** 2 - mu))) == 0,
                muF_lead=sp.simplify(muF - (mu - D + e + D * e / (R ** 2 - mu))) == 0)


def stress_sym():
    """the two-dimensional ingoing vacuum stress -(f'^2/16 - f f''/8)/(12 pi) at the face, with and without kappa"""
    r, x, k = sp.symbols("r x k", positive=True)
    T = lambda f, s: -(sp.diff(f, s) ** 2 / 16 - f * sp.diff(f, s, 2) / 8) / (12 * sp.pi)
    f5 = 1 - 1 / r ** 2
    kap = sp.diff(f5, r).subs(r, 1) / 2
    at_face = sp.simplify(T(f5, r).subs(r, 1) + kap ** 2 / (48 * sp.pi))
    quad = sp.simplify(T(k * x ** 2, x))              # exactly zero for a double zero
    fe = (1 - 1 / r ** 2) ** 2
    ext_face = sp.simplify(T(fe, r).subs(r, 1))
    ext_rate = sp.limit(T(fe, r) / fe ** sp.Rational(3, 2), r, 1, "+")
    return dict(kappa=kap, face_is_kappa2=at_face == 0, quad_zero=quad == 0, ext_face_zero=ext_face == 0,
                ext_rate=ext_rate)


# ------------------------------------------------------------------ B: the exact lattice
def rstar(r, m):
    if m > 0:
        a = mp.sqrt(m)
        return r + a / 2 * mp.log((r - a) / (r + a))
    if m == 0:
        return r
    a = mp.sqrt(-m)
    return r - a * mp.atan(r / a)


def rinv(t, m):
    """the radius with tortoise coordinate t in a cell of mass m (outside its horizon)"""
    tol = mp.mpf(10) ** (-(mp.mp.dps - 6))
    if m > 0:
        a = mp.sqrt(m)
        x = mp.log(2 * a) + 2 * (t - a) / a if t < a else mp.log(t + a)
        for _ in range(200):
            ex = mp.exp(x); r = a + ex
            g = r + a / 2 * (x - mp.log(r + a)) - t
            dx = g * (r + a) / r ** 2
            x -= dx
            if abs(dx) < tol:
                return a + mp.exp(x)
        raise RuntimeError("rinv did not converge")
    if m == 0:
        return t
    a = mp.sqrt(-m)
    if t <= 0:
        raise RuntimeError("a ray reached r = 0 in a negative-mass cell")
    r = t + a * mp.pi / 2
    for _ in range(200):
        g = r - a * mp.atan(r / a) - t
        dr = g * (r * r + a * a) / (r * r)
        r -= dr
        if abs(dr) < tol:
            return r
    raise RuntimeError("rinv did not converge")


def lattice(lam, p, du, dv, U, V, dps=34, extra_in=None):
    """nu = U/du shells of light (p du each, at u = 0, du, ...) through nv = V/dv ingoing shells (-lam dv each, at
    v = dv/2, 3dv/2, ...).  extra_in: {index j: energy} added to ingoing shell j.  Returns the masses and radii."""
    mp.mp.dps = dps
    lam, p, du, dv = mp.mpf(lam), mp.mpf(p), mp.mpf(du), mp.mpf(dv)
    nu, nv = int(round(U / du)), int(round(V / dv))
    sgn = 1 if "positive_vac" in MUT else -1
    e = [None] + [sgn * lam * dv + (extra_in or {}).get(j, 0) for j in range(1, nv + 1)]
    D = [None] + [p * du] * nu
    M = [[None] * (nv + 1) for _ in range(nu + 1)]    # M[i][j]: inside i shells of light, outside j ingoing shells
    R = [[None] * (nv + 2) for _ in range(nu + 2)]    # R[i][j]: where light shell i meets ingoing shell j
    M[0][0] = mp.mpf(1)
    for j in range(1, nv + 1):
        M[0][j] = M[0][j - 1] + e[j]
    for i in range(1, nu + 1):
        M[i][0] = M[i - 1][0] - D[i]
    R[1][1] = rinv(dv / 4, M[0][0])
    for j in range(1, nv):                            # along the first shell of light, outside it
        R[1][j + 1] = rinv(rstar(R[1][j], M[0][j]) + dv / 2, M[0][j])
    for i in range(1, nu):                            # along the first ingoing shell, inside it
        R[i + 1][1] = rinv(rstar(R[i][1], M[i][0]) - du / 2, M[i][0])
    fmin = mp.mpf(1); trapped = None; full = 0
    for i in range(1, nu + 1):
        for j in range(1, nv + 1):
            r2 = R[i][j] ** 2
            fP, fI, fO = 1 - M[i - 1][j - 1] / r2, 1 - M[i][j - 1] / r2, 1 - M[i - 1][j] / r2
            fF = fI * fO / fP
            if min(fP, fI, fO, fF) <= 0:
                trapped = (i, j)
                break
            fmin = min(fmin, fF)
            M[i][j] = r2 * (1 - fF)
            if i < nu and j < nv:
                m = M[i][j]
                if min(R[i + 1][j], R[i][j + 1], R[i][j]) ** 2 <= m:      # a vertex inside this cell's horizon
                    trapped = (i + 1, j)
                    break
                t = rstar(R[i + 1][j], m) + rstar(R[i][j + 1], m) - rstar(R[i][j], m)
                R[i + 1][j + 1] = rinv(t, m)
        if trapped:
            break
        full = i
    done = full
    gains = [float((M[i - 1][nv] - M[i][nv]) / D[i]) for i in range(1, done + 1)]
    y0 = [float(R[i][1] ** 2 - M[i - 1][0]) for i in range(1, done + 1)]
    us = [float((i - 1) * du) for i in range(1, done + 1)]
    Mout = [float(M[i][nv]) for i in range(0, done + 1)]
    W = float(sum(-e[j] * mp.exp(-(j - mp.mpf(1) / 2) * dv) for j in range(1, nv + 1)))   # weighted from v = 0
    W1 = float(sum(-e[j] * mp.exp(-(j - 1) * dv) for j in range(1, nv + 1)))               # from the first shell
    # the sum of all shells' final energies and the innermost mass against the outermost mass (bookkeeping check)
    tot = sum(M[i - 1][nv] - M[i][nv] for i in range(1, done + 1)) + sum(M[done][j] - M[done][j - 1]
                                                                         for j in range(1, nv + 1)) + M[done][0]
    return dict(us=us, gains=gains, y0=y0, Mout=Mout, W=W, W1=W1, fmin=float(fmin), trapped=trapped, nu=nu, nv=nv,
                Dk=float(p * du), cons=float(abs(tot - M[0][nv])))


def reduced_discrete(lat):
    """the reduced law on the lattice's own shells: gain_k - 1 = I_k / y0_k, I_(k+1) = I_k (1 + Delta/y0_k)"""
    I = lat["W1"]; out = []
    for y in lat["y0"]:
        out.append(1 + I / y)
        I *= 1 + lat["Dk"] / y
    return out


def u_total(lat):
    """the age at which the light has gained the hole's energy: the mass outside the layer, inside the light, is 0"""
    for k in range(1, len(lat["Mout"])):
        a, b = lat["Mout"][k - 1], lat["Mout"][k]
        if b <= 0 < a:
            du = lat["us"][1] - lat["us"][0]
            return lat["us"][k - 1] + du * (0.5 + a / (a - b) - 0.5)   # shell k leaves at us[k-1]
    return None


# ------------------------------------------------------------------ C: the reduced law, continuum
def reduced(lam_W, p, U, n, c0=None):
    """RK4 on y0' = -y0/r + p (r = sqrt(m + y0), m = 1 - p u), ln I' = p/y0; returns u, y0, I, G = total gain"""
    c0 = (1.0 if "no_c0" in MUT else C0) if c0 is None else c0
    h = U / n
    def rhs(u, y, lnI):
        r = math.sqrt(max(1 - p * u, 0.0) + y)
        return -y / r + p, p / y
    r0 = 1.5
    for _ in range(60):                               # the ray starts at r* = 0: r + (1/2) ln((r-1)/(r+1)) = 0
        r0 -= (r0 + 0.5 * math.log((r0 - 1) / (r0 + 1))) * (1 - 1 / r0 ** 2)
    u, y, lnI = 0.0, (r0 * r0 - 1) * c0 / C0, math.log(lam_W)
    us, ys, Is = [0.0], [y], [lam_W]
    c0 = None
    for _ in range(n):
        k1 = rhs(u, y, lnI); k2 = rhs(u + h / 2, y + h / 2 * k1[0], lnI + h / 2 * k1[1])
        k3 = rhs(u + h / 2, y + h / 2 * k2[0], lnI + h / 2 * k2[1]); k4 = rhs(u + h, y + h * k3[0], lnI + h * k3[1])
        y += h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); lnI += h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        u += h
        us.append(u); ys.append(y); Is.append(math.exp(lnI))
    return us, ys, Is


def _cross(us, vals, target):
    for k in range(1, len(us)):
        if vals[k] >= target > vals[k - 1]:
            a, b = math.log(vals[k - 1]), math.log(vals[k])
            return us[k - 1] + (us[k] - us[k - 1]) * (math.log(target) - a) / (b - a)
    return None


def body_case(lam, p, bits_per_clock, e_light, n=140000, U=140.0):
    """u1: gain 2; uq: one quantum = the hole's energy; u2: the light's total gain = the hole's energy"""
    if "lump_all" in MUT:
        p = 0.5                                       # the whole README in one clock (the old lump)
    us, ys, Is = reduced(lam, p, U, n)
    gm1 = [Is[k] / ys[k] for k in range(len(us))]     # gain - 1
    G = [Is[k] - lam for k in range(len(us))]         # exact in the reduced law: dG/du = p I/y0 = dI/du
    q0 = e_light * BITS_PER_QUANTUM / N_BITS          # one quantum of the light, in the hole's energy
    u1, uq, u2 = _cross(us, gm1, 1.0), _cross(us, gm1, 1.0 / q0), _cross(us, G[1:] and [max(g, 1e-300) for g in G], 1.0)
    return dict(u1=u1, uq=uq, u2=u2, q0=q0, bits=bits_per_clock * u2, bits1=bits_per_clock * u1,
                quanta_last_clock=bits_per_clock / BITS_PER_QUANTUM,
                closed=(math.log(C0 / lam), math.log(C0 / lam / q0), math.log(C0 / (lam * p))))


def lam_record():
    life = 45 * N_BITS * math.log(2) / (DOF * GAM * (1 + BULK))     # hold_small L5, clocks
    return 1 / (2 * life)                                           # one clock's power over the hole's energy


def lam_2d(kinds=DOF):
    return kinds / (36 * N_BITS * math.log(2))                      # kinds x (kT/24) / ((3/2) N ln2 kT)


CASES = (("0.667 nm", (0.8, 1.5), (2e28, 3e28)), ("10.607 um, 15,500 charges", (6.0, 15.0), (4e25, 3e26)),
         ("10.607 um, no charges", (0.8, 1.5), (7e28, 9e28)))


def bodies(lam):
    out = {}
    for name, (e1, e2), (t1, t2) in CASES:
        lo = body_case(lam, e2 / t1, N_BITS / t1, e2)               # fast write, much light: earliest
        hi = body_case(lam, e1 / t2, N_BITS / t2, e1)
        out[name] = (lo, hi)
    return out


# ------------------------------------------------------------------ E: Eardley, on the exact ray equation
def ray(y0, flux, T=40.0, n=40000):
    """one shell of light in ingoing Vaidya: y = r^2 - m, dy/dv = y/r - net(v), net = ingoing power (signed);
    returns ('out', gain) or ('trapped', v).  flux(v) -> (power, [(v_a, lump)])"""
    power, lumps = flux
    lumps = sorted(lumps)
    h = T / n; y = y0; m = 1.0; v = 0.0; lng = 0.0; li = 0
    for _ in range(n):
        while li < len(lumps) and lumps[li][0] <= v:
            eps = lumps[li][1]
            if eps >= y:
                return ("trapped", v)
            lng += math.log(1 - eps / y); y -= eps; m += eps; li += 1
        def rhs(y_, m_):
            r = math.sqrt(m_ + y_)
            return y_ / r - power, power
        k1 = rhs(y, m); k2 = rhs(y + h / 2 * k1[0], m + h / 2 * k1[1])
        k3 = rhs(y + h / 2 * k2[0], m + h / 2 * k2[1]); k4 = rhs(y + h * k3[0], m + h * k3[1])
        dy = h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0])
        ymid = y + dy / 2
        if y + dy <= 0:
            return ("trapped", v)
        lng += -power * h / ymid
        y += dy; m += power * h; v += h
        if y > 3.0:
            break
    return ("out", math.exp(lng))


def eardley_threshold(lam, va, u):
    """the least lump of positive energy, arriving at age va, that traps the shell of age u (bisection, exact ray)"""
    y0 = C0 * math.exp(-u)
    lo, hi = 0.0, 1e3 * lam * math.exp(va) + 10 * y0 * math.exp(va)
    for _ in range(60):
        mid = (lo + hi) / 2
        if ray(y0, (-lam, [(va, mid)]))[0] == "trapped":
            hi = mid
        else:
            lo = mid
    return hi


# ------------------------------------------------------------------ F: no surface gravity
def extremal(eps, n=200000):
    """f = (1 - 1/r^2)^2: an ingoing ray from r = 1.5 (dr/du = -f/2); f on it after t clocks; gain - 1 = eps/(r^2 f)"""
    out = {}
    r, u = 1.5, 0.0
    marks = [1e2, 1e3, 1e4, 1e5]
    for T in marks:
        h = (T - u) / n
        for _ in range(n):
            g = lambda r_: -0.5 * (1 - 1 / r_ ** 2) ** 2
            k1 = g(r); k2 = g(r + h / 2 * k1); k3 = g(r + h / 2 * k2); k4 = g(r + h * k3)
            r += h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)
        u = T
        x = r - 1
        f = (1 - 1 / r ** 2) ** 2
        out[T] = dict(f=f, ft2=f * T * T, gain_m1=eps / (r * r * f))
    return out


# ------------------------------------------------------------------ the checks
def compute(quick=False):
    o = {}
    o["A"] = crossing_sym(); o["S"] = stress_sym()
    lam = p = 1e-4
    t0 = time.time()
    o["L1"] = lattice(lam, p, 0.5, 0.5, 20, 4)
    o["L2"] = lattice(lam, p, 0.25, 0.25, 20, 4)
    o["L3"] = None if quick else lattice(lam, p, 0.125, 0.125, 20, 4)
    o["Llump"] = lattice(o["L2"]["W"] * math.exp(0.125) / 0.25, p, 0.25, 0.25, 12, 0.25)     # one lump, the same W
    o["Lp0"] = lattice(lam, 1e-12, 0.25, 0.25, 12, 4)
    o["t_lat"] = time.time() - t0
    lr = lam_record()
    o["lam_rec"], o["lam_2d"] = lr, lam_2d()
    o["bodies"] = bodies(lr); o["bodies2d"] = bodies(lam_2d())
    o["conv"] = [body_case(lr, 5e-29, 1.0, 1.0, n=n)["u2"] for n in (17500, 35000, 70000, 140000)]
    o["E"] = dict(th={va: eardley_threshold(1e-6, va, 30.0) for va in (0.5, 1.0, 3.0, 6.0)},
                  neg=ray(C0 * math.exp(-12.0), (-1e-6, [])), pos=ray(C0 * math.exp(-16.0), (+1e-6, [])),
                  pos_early=ray(C0 * math.exp(-12.0), (+1e-6, [])))
    o["F"] = extremal(1e-8)
    return o


def checks(o):
    c = []
    def chk(name, ok):
        c.append((name, bool(ok)))
    A, S = o["A"], o["S"]
    chk("A: crossing exact -- out' = out f_O/f_P, in' = in f_I/f_P, the sum kept, gain = 1 - in/(R^2 - mu)",
        all(A.values()))
    chk("A: the ingoing vacuum stress at the face is -kappa^2/(48 pi), kappa = 1/r_h in 5D", S["face_is_kappa2"]
        and S["kappa"] == 1)
    L1, L2, L3 = o["L1"], o["L2"], o["L3"]
    def ratio(lat, lo=9.0):
        rd = reduced_discrete(lat)
        return max(abs((lat["gains"][k] - 1) / (rd[k] - 1) - 1) for k in range(len(rd)) if lat["us"][k] >= lo)
    chk("B: lattice against the reduced law on its own shells, ages 9 to 20, through and past"
        " the point where the light has the hole's energy: within 0.5%% (%.2g, %.2g)" % (ratio(L1), ratio(L2)),
        ratio(L1) < 0.005 and ratio(L2) < 0.005)
    chk("B: energy kept on the lattice to 1e-28; nothing trapped; f > 0 at every vertex",
        all(l["cons"] < 1e-28 and l["trapped"] is None and l["fmin"] > 0 for l in (L1, L2) + ((L3,) if L3 else ())))
    # the light's gain is (W/c0) e^u, independent of p: p = 1e-12 against p = 1e-4 at age 8, and the closed form
    k8 = o["Lp0"]["us"].index(8.0)
    g0, g1 = o["Lp0"]["gains"][k8] - 1, L2["gains"][k8] - 1
    pred = L2["W"] / (1.0 if "no_c0" in MUT else C0) * math.exp(8.0)
    chk("B/C: gain - 1 at age 8 = (W/c0) e^8 to 1%% and the same for p = 1e-12 and 1e-4 (%.4f, %.4f, %.4f)"
        % (g0, g1, pred), abs(g0 / pred - 1) < 0.01 and abs(g1 / g0 - 1) < 0.01)
    gl = o["Llump"]["gains"][k8] - 1
    chk("B: a thin stream of 4 clocks does what one lump of lam (1 - e^-4) at the start does, to 2%% (%.4f, %.4f)"
        % (g1, gl), abs(gl / g1 - 1) < 0.02)
    u2s = [u_total(l) for l in (L1, L2) + ((L3,) if L3 else ())]
    cl = math.log(C0 / (1e-4 * L2["W"]))
    chk("B: the light has gained the hole's energy at age %s (du = 0.5, 0.25, 0.125); continuum law %.2f; the steps "
        "shrink" % (", ".join("%.2f" % u for u in u2s), cl),
        all(u is not None for u in u2s) and abs(u2s[-1] - cl) < abs(u2s[0] - cl) and abs(u2s[-1] - cl) < 0.6
        and (len(u2s) < 3 or abs(u2s[2] - u2s[1]) < abs(u2s[1] - u2s[0])))
    chk("B: after that the mass outside the layer is negative and the light still gains (last mass %.3g, last gain "
        "%.3g)" % (L2["Mout"][-1], L2["gains"][-1]), L2["Mout"][-1] < -1 and L2["gains"][-1] > 1e4)
    b = o["bodies"]
    a_lo, a_hi = b["0.667 nm"]
    chk("C/D: closed forms u1 = ln(c0/lam), uq = u1 + ln(E/q), u2 = ln(c0/(lam p)) against the integration (0.02 clock)",
        all(abs(x[k] - x["closed"][i]) < 0.02 for x in (a_lo, a_hi) for i, k in enumerate(("u1", "uq", "u2"))))
    chk("D: a body, 0.667 nm: gain 2 at %.1f clocks; the light has the hole's energy at %.1f to %.1f; one quantum at "
        "%.1f to %.1f" % (a_lo["u1"], a_lo["u2"], a_hi["u2"], a_lo["uq"], a_hi["uq"]),
        63 < a_lo["u1"] < 66 and 126 < a_lo["u2"] < a_hi["u2"] < 132 and 125 < a_lo["uq"] < 130)
    cv = o["conv"]
    chk("D: convergence, u2 at 17500, 35000, 70000, 140000 steps: last change %.2g clocks" % abs(cv[3] - cv[2]),
        abs(cv[3] - cv[2]) < 1e-6 and abs(cv[3] - cv[2]) <= abs(cv[1] - cv[0]) + 1e-12)
    E = o["E"]
    thr = {va: E["th"][va] / (1e-6 * (math.exp(va) - 1)) for va in E["th"]}
    chk("E: a lump arriving at age va traps the light iff it exceeds lam (e^va - 1) + c0 e^(va - u): exact ray, ratio "
        + ", ".join("%.3f" % thr[va] for va in sorted(thr)), all(abs(t - 1) < 0.03 for t in thr.values()))
    chk("E: steady negative inflow: out with gain %.3f = 1 + lam e^u/c0 = %.3f; steady positive: trapped at age 16, "
        "out at age 12 with gain %.3f" % (E["neg"][1], 1 + 1e-6 * math.exp(12) / C0, E["pos_early"][1]),
        E["neg"][0] == "out" and abs(E["neg"][1] / (1 + 1e-6 * math.exp(12) / C0) - 1) < 0.01
        and E["pos"][0] == "trapped" and E["pos_early"][0] == "out" and E["pos_early"][1] < 1)
    F = o["F"]
    chk("F: no surface gravity: the vacuum's ingoing stress is zero at the face (exactly zero for f = k x^2); f on an "
        "ingoing ray falls as 1/t^2 (f t^2 = %.3f, %.3f at 1e4, 1e5 clocks)" % (F[1e4]["ft2"], F[1e5]["ft2"]),
        S["quad_zero"] and S["ext_face_zero"] and abs(F[1e5]["ft2"] - 1) < 0.01 and abs(F[1e4]["ft2"] - 1) < 0.02)
    chk("F: so a lump eps gives gain - 1 = eps t^2: 1.0 at t = eps^(-1/2) (eps = 1e-8, t = 1e4: %.3f)"
        % F[1e4]["gain_m1"], abs(F[1e4]["gain_m1"] - 1) < 0.02)
    return c


def report(o):
    print("lambda (one clock of the vacuum's inflow over the hole's energy): record's power %.3g; 2D x %.5g kinds %.3g"
          % (o["lam_rec"], DOF, o["lam_2d"]))
    for tag, b in (("record's power", o["bodies"]), ("2D value x kinds", o["bodies2d"])):
        print(tag)
        for name, (lo, hi) in b.items():
            print("  %-27s gain 2 at %.1f | one quantum = E at %.1f-%.1f | light's gain = E at %.1f-%.1f clocks | bits "
                  "out %.3g-%.3g (at gain 2: %.3g-%.3g) | quanta in the last clock %.3g-%.3g"
                  % (name, lo["u1"], lo["uq"], hi["uq"], lo["u2"], hi["u2"], min(lo["bits"], hi["bits"]),
                     max(lo["bits"], hi["bits"]), min(lo["bits1"], hi["bits1"]), max(lo["bits1"], hi["bits1"]),
                     hi["quanta_last_clock"], lo["quanta_last_clock"]))
    print("the crossing is within one 5D Planck length of the face from age %.1f clocks (y = (l5/r_h)^2)"
          % math.log(C0 * RH_OVER_L5 ** 2))
    print("share of the light's total gain made in the last clock: %.3f; in the last 4 clocks: %.3f"
          % (1 - math.exp(-1), 1 - math.exp(-4)))
    print("Eardley, least lump (in units of one clock's vacuum inflow) arriving at age 1, 3, 10, 40 clocks: "
          + ", ".join("%.3g" % (math.exp(v) - 1) for v in (1, 3, 10, 40)))
    lr = o["lam_rec"]
    print("no surface gravity: a stray lump eps ends it after eps^(-1/2) clocks: one quantum of the README (%.2g E) "
          "after %.2g clocks" % (BITS_PER_QUANTUM / N_BITS, (N_BITS / BITS_PER_QUANTUM) ** 0.5))
    one = math.log(C0 / (lr * 0.5))
    print("the old single lump (half the hole's energy out in one clock) on the same law: %.1f clocks (record: 65.6 "
          "without the constant 4/e^2)" % one)
    print("one clock of the vacuum's inflow: %.3g J (0.667 nm), %.3g J (10.607 um)" % (lr * 1.5e19, lr * 6e17))
    MUT.add("positive_vac"); tr = lattice(1e-4, 1e-4, 0.25, 0.25, 20, 4); MUT.discard("positive_vac")
    print("lattice with the inflow's sign turned: the light is trapped at age %.2f (law: ln(c0/W) = %.2f)"
          % ((tr["trapped"][0] - 1) * 0.25, math.log(C0 / abs(tr["W"]))))
    print("lattice time %.1f s" % o["t_lat"])


def run(quiet=False, quick=False):
    o = compute(quick)
    c = checks(o)
    ok = all(v for _, v in c)
    if not quiet:
        for name, v in c:
            print(("PASS " if v else "FAIL ") + name)
        print("%d of %d checks pass" % (sum(v for _, v in c), len(c)))
    return ok, o


def selftest():
    return bool(run(quiet=True)[0])


MUTANTS = {"positive_vac": "the vacuum's inflow read as positive (the light must then lose and be trapped)",
           "no_c0": "the near-face constant 4/e^2 dropped (y = e^(-u))",
           "lump_all": "the whole README out in one clock (the old single lump)"}


def mutants():
    bad = 0
    for m, what in MUTANTS.items():
        MUT.clear(); MUT.add(m)
        try:
            ok, _ = run(quiet=True, quick=True)
        except Exception as ex:                       # a mutant that breaks the run is caught too
            ok = False
        print("%s mutant %-13s (%s)" % ("CAUGHT" if not ok else "MISSED", m, what))
        bad += ok
    MUT.clear()
    return bad == 0


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    ok, o = run()
    if "--report" in sys.argv or "--selftest" not in sys.argv:
        report(o)
    sys.exit(0 if ok else 1)
