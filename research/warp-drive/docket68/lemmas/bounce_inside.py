#!/usr/bin/env python3
"""bounce_inside.py -- item 725: the README inside the hole near r = 0, the patches at the bounce, and Gregory-Laflamme.

Background (READ, BOUNCE-PROOF.md L1): the 5D interior, ds^2 = -dr^2/F + F dz^2 + r^2 dOmega_3^2, F = (r_h/r)^2 - 1,
0 < r < r_h.  Lambda is dropped (its share at the bounce is 1e-14, BOUNCE-PROOF L15-L18).  Units: r_h = 1 in the
exact checks; l5 with G5 = l5^3 (hbar = c = 1; READ: 2 pi^2 r_h^3 = 4 N ln2 l5^3) in the numbers.

  K1 (computed, exact)  Proper time to r = 0: tau = r_h - sqrt(r_h^2 - r^2).  Kasner exponents as r -> 0:
     (z, sphere x3) = (-1/2, 1/2, 1/2, 1/2); sum 1, sum of squares 1.
  K2 (computed, exact)  Light as rays.  Along z: rho = C / ((r_h^2 - r^2) r).  Round the sphere:
     rho = C / (r^3 sqrt(r_h^2 - r^2)).  Each solves the conservation law on this background.
  K3 (computed)  Light and a massless scalar as waves (they are frozen: omega tau -> 0).  Scalar, any l, any k_z:
     phi -> c1 + c2 ln r, rho r^4 -> const.  Maxwell with E along z, l >= 1: A_z -> c1 + c2/r^2, rho r^6 -> const.
  K4 (computed, exact)  Against the vacuum's velocity term 1/tau^2 = 4 r_h^2/r^4 (r -> 0): rays along z fall as r^3,
     rays round the sphere as r, the scalar holds level, E along z grows as r^-2.
  K5 (computed, exact)  Horizons toward r = 0.  Along z: Dz = r_h artanh(r/r_h) - r -> r^3/(3 r_h^2), proper
     (2/3) tau.  Round the sphere: angle arcsin(r/r_h), proper -> 2 tau.
  K6 (computed)  BKL in d space dimensions: the gravitational walls 1 + p_i - p_j - p_k.  The largest value of the
     least wall over all Kasner exponents is 0 for d = 3..9 (reached at (0,..,0,1), which is flat space) and
     positive at d = 10 (0.049) and d = 11.  So empty 5D gravity (d = 4) has no stable Kasner region.
     Tangherlini's end in any d has least wall -2/d: -1/2 at d = 4.  The wall's term against the velocity term
     goes as tau^(-4/d) = r^-2 in every d.
  K7 (computed; the input per clock is an estimate)  Numbers at the record's place x_b = 1 and at 10 l5, both holes.
     Deduced from READ (bounce_qm Q8, bounce_close C6): the cell along z the record's state needs, L_z >> 0.287 l5,
     is at least 6.7e3 patches long at the bounce; a cell of one patch has sigma_Lambda mu = 6.7e3, not << 1.
  K8 (computed, exact bound)  Gregory-Laflamme granted a static rate c1/r: e-folds from radius r1 to 0 are
     c1 arcsin(r1/r_h), under c1 pi/2 in all and 4.4e-5 c1 from the bounce's radius.

Assumed: the README's energy lies evenly along z, one clock of z for each clock of the write.  Nothing is seated.
Run: python3 bounce_inside.py [--selftest].  Under 20 s, one process.
"""
import math
import sys

import numpy as np
from scipy.integrate import quad, solve_ivp
from scipy.optimize import minimize

RH_L5 = 1.5e9                       # READ, the brief: r_h in l5, both holes
HOLES = {"small": dict(rh=8.5e-18, E=1.5e19, write=600.0), "large": dict(rh=2.1e-16, E=6e17, write=18 * 3600.0)}
HBARC, C = 3.1615e-26, 2.99792458e8  # J m; m/s


# ---------------------------------------------------------------- K1
def tau(r, rh=1.0):
    return r * r / (rh + math.sqrt(rh * rh - r * r))            # = r_h - sqrt(r_h^2 - r^2), stable


def kasner(r=1e-4, dz_pow=-1.0, n_sph=3):
    """Exponents d ln(scale)/d ln(tau) at radius r.  dz_pow: g_zz ~ F^(-dz_pow) ... -1 is the true metric."""
    h = r * 1e-4
    lt = math.log(tau(r + h)) - math.log(tau(r - h))
    a = lambda x: math.sqrt((1 / x ** 2 - 1)) ** (-dz_pow)
    pz = (math.log(a(r + h)) - math.log(a(r - h))) / lt
    ps = (math.log(r + h) - math.log(r - h)) / lt
    return pz, ps, pz + n_sph * ps, pz * pz + n_sph * ps * ps


def k1(n_sph=3):
    pz, ps, s1, s2 = kasner(n_sph=n_sph)
    return abs(pz + 0.5) < 1e-6 and abs(ps - 0.5) < 1e-6 and abs(s1 - 1) < 1e-6 and abs(s2 - 1) < 1e-6


# ---------------------------------------------------------------- K2
def rho_z(r):
    return 1.0 / ((1 - r * r) * r)


def rho_s(r):
    return 1.0 / (r ** 3 * math.sqrt(1 - r * r))


def conservation(rho, wz, ws, r):
    """d rho/dr + (a'/a)(1 + wz) rho + 3 (1/r)(1 + ws) rho, with a = sqrt(F); zero for a conserved stress."""
    h = r * 1e-5
    d = (rho(r + h) - rho(r - h)) / (2 * h)
    dlna = -1.0 / (r * (1 - r * r))                    # d ln sqrt(1/r^2 - 1) / dr
    return (d + dlna * (1 + wz) * rho(r) + 3 / r * (1 + ws) * rho(r)) / abs(d)


def k2(fz=rho_z, fs=rho_s):
    return all(abs(conservation(fz, 1.0, 0.0, r)) < 1e-7 and abs(conservation(fs, 0.0, 1 / 3, r)) < 1e-7
               for r in (0.9, 0.5, 0.1, 1e-3))


# ---------------------------------------------------------------- K3
def scalar_mode(l, k, r0=0.5, r1=1e-6):
    """(r (1 - r^2) phi')' + (k^2 r^5/(1 - r^2) + l(l+2) r) phi = 0, in x = ln r.  Returns (r, phi, rho r^4)."""
    def rhs(x, y):
        r = math.exp(x)
        phi, P = y                                       # P = r (1 - r^2) dphi/dr = (1 - r^2) dphi/dx
        return [P / (1 - r * r), -(k * k * r ** 6 / (1 - r * r) + l * (l + 2) * r * r) * phi]
    s = solve_ivp(rhs, [math.log(r0), math.log(r1)], [1.0, 0.7], rtol=1e-10, atol=1e-13, dense_output=True)
    out = []
    for r in (1e-3, 1e-4, 1e-5, 1e-6):
        phi, P = s.sol(math.log(r))
        dphi = P / (r * (1 - r * r))
        F = 1 / r ** 2 - 1
        out.append((r, phi, 0.5 * F * dphi ** 2 * r ** 4, P))
    return out


def maxwell_mode(l, r0=0.5, r1=1e-4):
    """(r^3 A')' + l(l+2) r^3/(1 - r^2) A = 0 for A_z(r) Y_l, E along z.  Returns (r, A r^2, rho r^6)."""
    def rhs(x, y):
        r = math.exp(x)
        A, Q = y                                         # Q = r^3 dA/dr
        return [Q / r ** 2, -l * (l + 2) * r ** 4 / (1 - r * r) * A]
    s = solve_ivp(rhs, [math.log(r0), math.log(r1)], [1.0, 0.7], rtol=1e-11, atol=1e-14, dense_output=True)
    out = []
    for r in (1e-2, 1e-3, 1e-4):
        A, Q = s.sol(math.log(r))
        out.append((r, A * r * r, 0.5 * (Q / r ** 3) ** 2 * r ** 6))
    return out


def k3(pow_scalar=4, pow_max=6):
    ok = True
    for l, k in ((0, 0.0), (1, 0.0), (2, 1.0), (1, 30.0), (4, 30.0)):
        m = scalar_mode(l, k)
        lev = [x[2] * x[0] ** (pow_scalar - 4) for x in m]
        ok &= abs(lev[-1] / lev[-2] - 1) < 1e-6
        slope = (m[-1][1] - m[-2][1]) / math.log(m[-1][0] / m[-2][0])       # d phi / d ln r -> const = P
        ok &= abs(slope / m[-1][3] - 1) < 1e-6
    for l in (1, 2, 5):
        m = maxwell_mode(l)
        lev = [x[2] * x[0] ** (pow_max - 6) for x in m]
        ok &= abs(lev[-1] / lev[-2] - 1) < 1e-4 and abs(m[-1][1] / m[-2][1] - 1) < 1e-3
    return bool(ok)


# ---------------------------------------------------------------- K4
def k4_powers():
    """Power of r, as r -> 0, of rho tau^2 for the four cases (tau^2 ~ r^4/4)."""
    return {"rays along z": -1 + 4, "rays round the sphere": -3 + 4, "frozen scalar": -4 + 4, "frozen E along z": -6 + 4}


def k4():
    r = 1e-4
    num_z = math.log(rho_z(2 * r) * tau(2 * r) ** 2 / (rho_z(r) * tau(r) ** 2)) / math.log(2)
    num_s = math.log(rho_s(2 * r) * tau(2 * r) ** 2 / (rho_s(r) * tau(r) ** 2)) / math.log(2)
    p = k4_powers()
    return abs(num_z - p["rays along z"]) < 1e-6 and abs(num_s - p["rays round the sphere"]) < 1e-6 \
        and p["frozen scalar"] == 0 and p["frozen E along z"] == -2


# ---------------------------------------------------------------- K5
def dz_closed(r):
    return math.atanh(r) - r


def k5(coef=1 / 3):
    ok = True
    for r in (0.7, 0.2, 1e-2):
        num = quad(lambda x: x * x / (1 - x * x), 0, r, epsabs=1e-15, epsrel=1e-12)[0]      # dz = dr / F
        ok &= abs(num / dz_closed(r) - 1) < 1e-9
        ang = quad(lambda x: 1 / math.sqrt(1 - x * x), 0, r, epsrel=1e-12)[0]              # dchi = dr/(r sqrt F)
        ok &= abs(ang / math.asin(r) - 1) < 1e-9
    r = 1e-3
    a = math.sqrt(1 / r ** 2 - 1)
    ok &= abs(dz_closed(r) / (coef * r ** 3) - 1) < 1e-5                # -> r^3 / (3 r_h^2)
    ok &= abs(a * dz_closed(r) / (2 * coef * tau(r)) - 1) < 1e-5        # proper -> (2/3) tau
    ok &= abs(r * math.asin(r) / (2 * tau(r)) - 1) < 1e-5              # proper -> 2 tau
    return bool(ok)


# ---------------------------------------------------------------- K6
def least_wall(p):
    q = np.sort(np.asarray(p, float))
    return 1 + q[0] - q[-1] - q[-2]


def sup_least_wall(d, starts=24, seed=3):
    """Largest t with 1 + p_i - p_j - p_k >= t for all i, j < k distinct, on sum p = 1, sum p^2 = 1 (SLSQP)."""
    tri = [(i, j, k) for i in range(d) for j in range(d) for k in range(j + 1, d) if i != j and i != k]
    M = np.zeros((len(tri), d))
    for n, (i, j, k) in enumerate(tri):
        M[n, i], M[n, j], M[n, k] = 1, -1, -1
    cons = [{"type": "eq", "fun": lambda y: y[:d].sum() - 1}, {"type": "eq", "fun": lambda y: (y[:d] ** 2).sum() - 1},
            {"type": "ineq", "fun": lambda y: 1 + M @ y[:d] - y[d],
             "jac": lambda y: np.hstack([M, -np.ones((len(tri), 1))])}]
    best, starts_p = -9.0, list(kasner_samples(d, starts, seed)) + [np.eye(d)[0]]
    for p0 in starts_p:
        y0 = np.append(p0, least_wall(p0))
        r = minimize(lambda y: -y[d], y0, constraints=cons, method="SLSQP", options={"maxiter": 300, "ftol": 1e-13})
        p = r.x[:d]
        if abs(p.sum() - 1) < 1e-8 and abs((p * p).sum() - 1) < 1e-8:
            best = max(best, least_wall(p))
    return best


def kasner_samples(d, n, seed=7):
    rng = np.random.default_rng(seed)
    u = rng.normal(size=(n, d))
    u -= u.mean(axis=1, keepdims=True)
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    return 1.0 / d + math.sqrt(1 - 1.0 / d) * u


def tangherlini_exponents(d):
    return [-(d - 2) / d] + [2 / d] * (d - 1)


def k6(first_stable=10):
    ok = True
    sup = {d: sup_least_wall(d) for d in range(3, 12)}
    for d in range(3, 12):
        ok &= (sup[d] > 1e-6) == (d >= first_stable)
        p = kasner_samples(d, 20000)
        assert np.allclose(p.sum(1), 1) and np.allclose((p * p).sum(1), 1)
        q = np.sort(p, axis=1)
        ok &= float((1 + q[:, 0] - q[:, -1] - q[:, -2]).max()) <= sup[d] + 1e-9     # the family is the sup
        t = tangherlini_exponents(d)
        ok &= abs(sum(t) - 1) < 1e-12 and abs(sum(x * x for x in t) - 1) < 1e-12
        ok &= abs(least_wall(t) + 2 / d) < 1e-12
    ok &= abs(least_wall([-0.5, 0.5, 0.5, 0.5]) + 0.5) < 1e-12 and abs(sup[4]) < 1e-6          # 0: (0, 0, 0, 1) only
    return bool(ok), sup


# ---------------------------------------------------------------- K7
def numbers(xb=1.0, rb_l5=None, rh_l5=RH_L5):
    """Everything in l5 unless marked.  rb_l5 overrides the record's place (r_b^4 = sqrt(72) r_h^2 l5^2 / x_b)."""
    rb = rb_l5 if rb_l5 else (math.sqrt(72) * rh_l5 ** 2 / xb) ** 0.25
    out = {"r_b/l5": rb, "tau_b/l5": rb * rb / (2 * rh_l5), "z patch/l5": rb * rb / (3 * rh_l5),
           "sphere patch/l5": rb * rb / rh_l5, "z patches per clock": 3 * (rh_l5 / rb) ** 3,
           "sphere patches": 1.5 * math.pi * (rh_l5 / rb) ** 3,
           "z patch, coordinate/l5": rb ** 3 / (3 * rh_l5 ** 2)}
    # READ, bounce_qm Q8 and bounce_close C6: sigma_Lambda L_z = (4/(3 pi)) 0.676 l5/mu; the spread is negligible
    # inside the hole only for a coordinate cell L_z >> 0.287 l5.  In patches at the bounce:
    out["record's least cell, in z patches"] = (4 / (3 * math.pi)) * 0.676 / out["z patch, coordinate/l5"]
    out["sigma_Lambda mu for a cell of one patch"] = out["record's least cell, in z patches"]
    for name, h in HOLES.items():
        clocks = h["write"] * C / h["rh"]
        e_clock = h["E"] / clocks                                   # J per clock of z (assumed even)
        nk = e_clock * h["rh"] / HBARC                              # the same in hbar c / r_h
        d0 = (2 / math.pi) * nk / rh_l5 ** 3                        # 16 pi G5 rho tau^2 at r ~ r_h (estimate)
        out[name] = {"clocks": clocks, "J per clock": e_clock, "quanta-energies per clock": nk,
                     "share of the hole per clock": 1 / clocks, "z patches": clocks * out["z patches per clock"],
                     "J per z patch (Killing)": e_clock / out["z patches per clock"],
                     "local J per clock, along z": e_clock * rb / rh_l5,
                     "local J per clock, round sphere": e_clock * rh_l5 / rb,
                     "rays along z": d0 * (rb / rh_l5) ** 3, "rays round sphere": d0 * rb / rh_l5,
                     "frozen scalar": d0, "frozen E along z": d0 * (rh_l5 / rb) ** 2,
                     "r where E_z matters / l5": rh_l5 * math.sqrt(d0)}
    return out


def k7(xb=1.0):
    n = numbers(xb)
    s, g = n["small"], n["large"]
    return (abs(n["tau_b/l5"] - 72 ** 0.25 / 2) < 1e-9 and 6.5e4 < n["r_b/l5"] < 6.7e4
            and 6e3 < n["record's least cell, in z patches"] < 7e3
            and 0.9 < n["z patch/l5"] < 1.0 and 2.8 < n["sphere patch/l5"] < 3.0
            and 7e41 < s["z patches"] < 8e41 and 3e42 < g["z patches"] < 4e42
            and 1e-20 < s["frozen E along z"] < 1e-19 and 1e-21 < g["frozen E along z"] < 1e-20
            and s["r where E_z matters / l5"] < 1e-4 and g["r where E_z matters / l5"] < 1e-5)


# ---------------------------------------------------------------- K8
def gl_efolds(r1, c1=1.0):
    return c1 * quad(lambda x: 1 / math.sqrt(1 - x * x), 0, r1, epsrel=1e-12)[0]     # int (c1/r) dtau


def k8(bound=math.pi / 2):
    rb = numbers()["r_b/l5"] / RH_L5
    return gl_efolds(0.999999) < bound and abs(gl_efolds(rb) / rb - 1) < 1e-6 and gl_efolds(rb) < 5e-5


MUTANTS = {
    "M1 four-dimensional sphere (2 angles) in K1": lambda: k1(n_sph=2),
    "M2 radiation round the sphere taken as r^-4 in K2": lambda: k2(fs=lambda r: 1 / (r ** 4 * math.sqrt(1 - r * r))),
    "M3 rays along z taken as blueshifting, r^-3, in K2": lambda: k2(fz=lambda r: 1 / ((1 - r * r) * r ** 3)),
    "M4 frozen scalar taken as r^-3 in K3": lambda: k3(pow_scalar=3),
    "M5 frozen E along z taken as r^-4 in K3": lambda: k3(pow_max=4),
    "M6 z horizon coefficient 1/2 in K5": lambda: k5(coef=0.5),
    "M7 stable Kasner region claimed from d = 4 in K6": lambda: k6(first_stable=4)[0],
    "M8 stable Kasner region claimed only from d = 11 in K6": lambda: k6(first_stable=11)[0],
    "M9 the place x_b = 100 in K7": lambda: k7(xb=100.0),
    "M10 Gregory-Laflamme e-folds bounded by 1 in K8": lambda: k8(bound=1.0),
}


def main():
    ok, sup = k6()
    checks = {"K1 Kasner exponents (-1/2, 1/2, 1/2, 1/2)": k1(), "K2 ray scalings conserve": k2(),
              "K3 frozen waves: scalar r^-4, E along z r^-6, any k_z": k3(), "K4 powers against 1/tau^2": k4(),
              "K5 horizons": k5(), "K6 BKL walls, d = 3..11": ok, "K7 numbers": k7(), "K8 GL e-folds": k8()}
    for k, v in checks.items():
        print(("ok   " if v else "FAIL ") + k)
    print("K6 sup of the least wall by d:", ", ".join("%d: %+.4f" % (d, s) for d, s in sup.items()))
    print("K4 powers of r in rho tau^2:", k4_powers())
    for label, n in (("record's place x_b = 1", numbers()), ("10 l5", numbers(rb_l5=10.0))):
        print("--", label)
        for k, v in n.items():
            if isinstance(v, dict):
                print("   %s: " % k + "; ".join("%s %.3g" % kv for kv in v.items()))
            else:
                print("   %s %.4g" % (k, v))
    caught = 0
    if "--selftest" in sys.argv:
        for name, f in MUTANTS.items():
            bad = f()
            caught += (not bad)
            print(("caught " if not bad else "MISSED ") + name)
        print("%d checks, %d of %d mutants caught" % (len(checks), caught, len(MUTANTS)))
        return 0 if all(checks.values()) and caught == len(MUTANTS) else 1
    return 0 if all(checks.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
