#!/usr/bin/env python3
"""readme_level.py -- item 714: does the README in superposition behave as Schroedinger's equation has it for an object
that is not relativistic to its bulk?  A helper's own calculation, made without seeing readme_wave.py, which it agrees
with (SCHRODINGER-714.md).

COMPUTED here (numpy; units hbar = c = 1 in the algebra checks, SI elsewhere):
  A1 how slow a warm body's nuclei are, and the size of Schroedinger's error for them
  A2 Dirac's exact ground energy of a one-electron atom against Schroedinger's, for six elements
  B1 a massless wave with fixed momentum along a LIGHT-LIKE direction obeys Schroedinger's equation exactly, at any
     sideways speed (a packet built from the wave equation, compared with a Schroedinger packet)
  B2 the same with a SPACE-LIKE extra direction (Kaluza-Klein): only for slow motion, error (v/c)^2 / 4
  B3 the record's own equation for light on our plane (FIELD-PROOF P5, step 3) as a standing Schroedinger equation:
     lowest state sech at exactly 0, nothing else below M^2
  C1 a ring of 64 sites: name the level, and all 6 bits of the place are lost; Maassen and Uffink's bound on both
  C2 a double well: the state with a place moves, the states with one energy have no place and do not move
  C3 bits to name one level of a 70 kg body (entropy / k ln 2), the spacing of levels, the time to tell two apart
  C4 the bits of a clock that would make README-and-clock one standing state (STILL-685's construction)
  D1 the fluid form: in a standing state the fluid is at rest and quantum pressure + V = E everywhere
  D2 two energies together: the density moves and the fluid law of continuity holds
  D3 circulation is a whole number, and half a turn is not a wave at all
  E1 how long a superposition of places lasts in warm water (collisions), for one molecule and for a body
  E2 the same if gravity ended it (Diosi and Penrose's rule, an untested hypothesis)
  F1 light at the hole's own heat against the hole's size: k r_h, and the energy a beam would need
  F2 one mode after another: N r_h / c against the record's time for the write
  F3 how fast a free proton's and a free body's own wave spreads
READ from the record (STATE-706.md, FIELD-PROOF.md P5): N = 2.5e28; one change in a body at the kindest 7e-29 s;
  r_h = 8.5e-18 and 2.1e-16 m; heat 3.7 GeV
  and 147 MeV; write 10 to 14 min and 13 to 18 h; 6.7e27 atoms; -chi'' + M^2 (1 - 2 sech^2 My) chi = m^2 chi.
ASSUMED (standard figures, NOT read at source here): water's entropy 69.95 J/mol/K at 298.15 K and heat 75.3 J/mol/K;
  a proton's mean kinetic energy in water 0.15 eV; water's diffusion 3.0e-9 m^2/s at 310 K; the rest of a body
  1.5 kJ/kg/K (a guess).  CODATA constants typed in.
python3 readme_level.py [--selftest]      (selftest runs every check, then four mutants that must each fail)
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.dont_write_bytecode = True
HBAR, C, KB, G = 1.054571817e-34, 2.99792458e8, 1.380649e-23, 6.67430e-11
EV, U, ME = 1.602176634e-19, 1.66053906660e-27, 9.1093837015e-31
ALPHA = 7.2973525693e-3
MP = 1.67262192369e-27
T_BODY = 310.15
N_BITS = 2.5e28
HOLES = {"smallest l": (8.5e-18, 3.7e9, (600.0, 840.0)), "largest l": (2.1e-16, 147e6, (13 * 3600.0, 18 * 3600.0))}
OUT = []


def say(tag, ok, text):
    OUT.append((tag, bool(ok), text))
    return bool(ok)


# ---------------------------------------------------------------- A
def a1():
    kt = KB * T_BODY
    v_th = math.sqrt(3 * kt / MP) / C
    ke = 0.15 * EV
    v_zp = math.sqrt(2 * ke / MP) / C
    drift = ke ** 2 / (2 * MP * C ** 2)          # the p^4 / 8 m^3 c^2 term
    t_rad = HBAR / drift
    ok = 5e-6 < v_th < 2e-5 and 1e-5 < v_zp < 3e-5 and 1e-5 < t_rad < 1e-3
    return say("A1", ok, "proton in a warm body: v/c = %.1e (heat alone), %.1e (with its bond's own motion); "
               "Schroedinger's error (v/c)^2/4 = %.0e; its phase is a radian off after %.0e s"
               % (v_th, v_zp, v_zp ** 2 / 4, t_rad)), (v_th, v_zp, t_rad)


def a2():
    rows = []
    for name, z in (("H", 1), ("C", 6), ("O", 8), ("Ca", 20), ("Fe", 26), ("I", 53)):
        za = z * ALPHA
        dirac = -za ** 2 / (1 + math.sqrt(1 - za ** 2))      # (sqrt(1 - za^2) - 1), written without cancellation
        schr = -za ** 2 / 2
        rows.append((name, za, dirac / schr - 1))
    ok = abs(rows[0][2] - ALPHA ** 2 / 4) < 1e-8 and rows[-1][2] > 0.03
    return say("A2", ok, "innermost electron, v/c and Schroedinger's error in its energy: "
               + ", ".join("%s %.3f %.1e" % r for r in rows)), rows


# ---------------------------------------------------------------- B
def packet(k0, width=0.3, n=41):
    k = np.linspace(k0 - 4 * width, k0 + 4 * width, n)
    a = np.exp(-((k - k0) / width) ** 2 / 2)
    return k, a / np.sqrt(np.sum(a ** 2))


def b1(mass_in_schroedinger=1.0, k0=2.0):
    """Light-like direction.  m = 1 is the momentum along x-minus.  k0 = 2: sideways momentum twice the 'mass'."""
    m = 1.0
    kx, a = packet(k0)
    kz = (2 * m * m - kx ** 2) / (2 * math.sqrt(2) * m)
    om = np.hypot(kx, kz)                                   # the wave equation's own rule, om^2 = kx^2 + kz^2
    assert np.max(np.abs(om + kz - math.sqrt(2) * m)) < 1e-12

    def phi(t, z, x):
        return np.sum(a * np.exp(1j * (kx * x + kz * z - om * t)))

    h, worst_box = 1e-3, 0.0
    for (t, z, x) in ((0.3, -0.2, 0.5), (1.7, 0.9, -1.1), (4.0, 2.0, 3.0)):
        d2 = lambda f: (f(h) - 2 * f(0.0) + f(-h)) / h ** 2
        box = -d2(lambda e: phi(t + e, z, x)) + d2(lambda e: phi(t, z + e, x)) + d2(lambda e: phi(t, z, x + e))
        worst_box = max(worst_box, abs(box) / (abs(phi(t, z, x)) * k0 ** 2 + 1e-30))
    worst, xm = 0.0, 0.37
    for tau in (0.0, 1.0, 7.0, 40.0):
        for x in np.linspace(-6, 6, 25):
            t, z = (tau + xm) / math.sqrt(2), (tau - xm) / math.sqrt(2)
            psi_wave = np.exp(1j * m * xm) * phi(t, z, x)
            psi_s = np.sum(a * np.exp(1j * kx * x - 1j * kx ** 2 * tau / (2 * mass_in_schroedinger)))
            worst = max(worst, abs(psi_wave - psi_s))
    ok = worst < 1e-10 and worst_box < 1e-4
    return say("B1", ok, "light-like direction: massless wave against Schroedinger packet, sideways momentum %.0f x "
               "the mass: worst difference %.1e (wave equation residual %.0e)" % (k0, worst, worst_box)), worst


def b2(tol=None):
    """Space-like extra direction: phi = exp(i m y) sum a exp(i kx x - i sqrt(m^2 + kx^2) t)."""
    m, t_end, rows = 1.0, 10.0, []
    for u in (2.0, 0.1, 0.01, 0.001):
        kx, a = packet(u * m, width=0.3 * u)
        root = kx ** 2 / (np.sqrt(m * m + kx ** 2) + m)      # sqrt(m^2 + k^2) - m, without cancellation
        phase = float(np.max(np.abs(root - kx ** 2 / (2 * m)))) * t_end
        apart = 1 - abs(np.sum(a ** 2 * np.exp(1j * (root - kx ** 2 / (2 * m)) * t_end)))
        e_err = (u * u / (math.sqrt(1 + u * u) + 1)) / (u * u / 2) - 1
        rows.append((u, phase, float(apart), e_err))
    if tol is not None:                                      # the mutant's claim: exact, as the light-like case is
        ok = all(r[1] < tol for r in rows)
    else:
        ok = rows[0][2] > 0.5 and rows[1][1] < 1e-2 and abs(rows[3][3] + rows[3][0] ** 2 / 4) < 1e-9
    return say("B2", ok, "space-like direction (Kaluza-Klein), p/mc, phase off after 10/m, share of the "
               "packet lost, energy error: " + "; ".join("%g %.1e %.1e %.1e" % r for r in rows)), rows


def b3():
    big_m, half, n = 1.0, 30.0, 3001
    y = np.linspace(-half, half, n)
    dy = y[1] - y[0]
    pot = big_m ** 2 * (1 - 2 / np.cosh(big_m * y) ** 2)
    ham = (np.diag(2 / dy ** 2 + pot) - np.diag(np.ones(n - 1) / dy ** 2, 1) - np.diag(np.ones(n - 1) / dy ** 2, -1))
    w, v = np.linalg.eigh(ham)
    sech = 1 / np.cosh(big_m * y)
    sech /= np.linalg.norm(sech)
    overlap = abs(float(np.dot(sech, v[:, 0])))
    ok = abs(w[0]) < 1e-3 and overlap > 0.99999 and w[1] > big_m ** 2 and w[1] < 1.05 * big_m ** 2
    return say("B3", ok, "light held on our plane (P5) as a standing state: lowest m^2 = %.1e M^2, overlap with sech "
               "%.6f, next state at %.4f M^2 (the box's first unheld wave)" % (w[0], overlap, w[1])), w[:2]


# ---------------------------------------------------------------- C
def entropy_bits(p):
    p = p[p > 1e-300]
    return float(-np.sum(p * np.log2(p)))


def c1():
    n = 64
    idx = np.arange(n)
    hop = np.zeros((n, n), dtype=complex)
    flux = 0.3                                                # a thread of flux: no two levels alike
    hop[idx, (idx + 1) % n] = -np.exp(1j * flux)
    hop += hop.conj().T
    w, v = np.linalg.eigh(hop)
    gaps = float(np.min(np.diff(w)))
    place_bits = [entropy_bits(np.abs(v[:, j]) ** 2) for j in range(n)]
    level_bits = [entropy_bits(np.abs(v[j, :]) ** 2) for j in range(n)]
    cmax = float(np.max(np.abs(v)))
    bound = -2 * math.log2(cmax)
    rng = np.random.default_rng(714)
    least = 1e9
    for _ in range(300):
        s = rng.normal(size=n) * rng.random(n) ** 6 + 1j * rng.normal(size=n) * rng.random(n) ** 6
        s /= np.linalg.norm(s)
        least = min(least, entropy_bits(np.abs(s) ** 2) + entropy_bits(np.abs(v.conj().T @ s) ** 2))
    ok = (gaps > 1e-6 and min(place_bits) > 6 - 1e-9 and min(level_bits) > 6 - 1e-9 and abs(bound - 6) < 1e-9
          and least >= bound - 1e-9)
    return say("C1", ok, "ring of 64: each level leaves %.3f bits of place unknown, each place %.3f bits of level; "
               "bound on both together %.3f bits; least found in 300 random states %.3f"
               % (min(place_bits), min(level_bits), bound, least)), least


def c2():
    n = 400
    x = np.linspace(-4, 4, n)
    dx = x[1] - x[0]
    pot = 2.0 * (x ** 2 - 1.5 ** 2) ** 2
    ham = (np.diag(1 / dx ** 2 + pot) - np.diag(np.ones(n - 1) / (2 * dx ** 2), 1)
           - np.diag(np.ones(n - 1) / (2 * dx ** 2), -1))
    w, v = np.linalg.eigh(ham)
    split = float(w[1] - w[0])
    left = x < 0
    g, e = v[:, 0], v[:, 1]
    loc = (g + e) / math.sqrt(2)
    if np.sum(loc[left] ** 2) < 0.5:
        loc = (g - e) / math.sqrt(2)
        e = -e

    def p_left(t):
        s = (g * np.exp(-1j * w[0] * t) + e * np.exp(-1j * w[1] * t)) / math.sqrt(2)
        return float(np.sum(np.abs(s[left]) ** 2))
    p0, phalf = p_left(0.0), p_left(math.pi / split)
    pg = float(np.sum(g[left] ** 2))
    spread_loc = split / 2                                    # energy spread of the placed state
    ok = p0 > 0.99 and phalf < 0.01 and abs(pg - 0.5) < 1e-6 and split < 0.05 * (w[2] - w[0])
    return say("C2", ok, "double well: placed on the left it is there with odds %.4f, and %.4f half a beat later "
               "(energy unsharp by %.1e); in a state of one energy the odds are %.6f and never change"
               % (p0, phalf, spread_loc, pg)), split


def c3():
    kt = KB * T_BODY
    s_mol = 69.95 + 75.3 * math.log(T_BODY / 298.15)
    s_hi = 70.0 / 0.018015 * s_mol
    s_lo = 42.0 / 0.018015 * s_mol + 28.0 * 1500.0
    bits_lo, bits_hi = s_lo / (KB * math.log(2)), s_hi / (KB * math.log(2))
    log10_gap = -(bits_lo * math.log10(2))                    # levels are kT exp(-S/k) apart, at the least S
    log10_time = -log10_gap + math.log10(HBAR / kt)
    heat = 70.0 * 3500.0
    de = kt * math.sqrt(heat / KB)
    ok = 1.5e28 < bits_lo < bits_hi < 3.5e28 and 0.5 < bits_lo / N_BITS < 1.5 and 1e-7 < de < 1e-5
    return say("C3", ok, "to name one level of a 70 kg body: %.1e to %.1e bits (README: %.1e); levels are 10 to "
               "the power -%.1e joules apart; telling two apart takes 10 to the power %.1e s; a warm body's energy "
               "is unsharp by %.0e J" % (bits_lo, bits_hi, N_BITS, -log10_gap - math.log10(kt), log10_time, de)), \
        (bits_lo, bits_hi)


def c4():
    step = 7e-29                                              # READ, STATE-706: one change in the body, at the kindest
    rows = [(w, math.log2(w / step)) for w in (1.6e-12, 1.0, 840.0)]
    ok = 50 < rows[0][1] < 60 and 90 < rows[1][1] < 100
    return say("C4", ok, "a clock to go with the README, so that the pair stands still (685): bits to tell the "
               "body's moments apart over " + ", ".join("%.1e s: %.0f" % r for r in rows)), rows


# ---------------------------------------------------------------- D
def hermite_state(nq, x):
    h = [np.ones_like(x), 2 * x]
    for k in range(2, nq + 1):
        h.append(2 * x * h[-1] - 2 * (k - 1) * h[-2])
    return h[nq] * np.exp(-x ** 2 / 2) / math.sqrt(2.0 ** nq * math.factorial(nq) * math.sqrt(math.pi))


def d1(with_pressure=True):
    x = np.linspace(-5, 5, 4001)
    dx = x[1] - x[0]
    worst = 0.0
    for nq in range(4):
        r = np.abs(hermite_state(nq, x))
        q = np.zeros_like(x)
        q[1:-1] = -0.5 * (r[2:] - 2 * r[1:-1] + r[:-2]) / dx ** 2 / np.maximum(r[1:-1], 1e-300)
        keep = (r > 0.02) & (np.abs(x) < 4)
        total = (q if with_pressure else 0.0) + 0.5 * x ** 2
        worst = max(worst, float(np.max(np.abs(total[keep] - (nq + 0.5)))))
    ok = worst < 1e-3
    return say("D1", ok, "standing states 0 to 3 of an oscillator as a fluid at rest: quantum pressure + V differs "
               "from E by at most %.1e anywhere" % worst), worst


def d2():
    x = np.linspace(-6, 6, 2401)
    dx = x[1] - x[0]
    f0, f1 = hermite_state(0, x), hermite_state(1, x)

    def psi(t):
        return (f0 * np.exp(-0.5j * t) + f1 * np.exp(-1.5j * t)) / math.sqrt(2)

    def rho(t):
        return np.abs(psi(t)) ** 2
    t, h = 0.7, 1e-4
    p = psi(t)
    cur = np.imag(np.conj(p) * np.gradient(p, dx))
    resid = (rho(t + h) - rho(t - h)) / (2 * h) + np.gradient(cur, dx)
    mean0 = float(np.sum(x * rho(0.0)) * dx)
    mean_pi = float(np.sum(x * rho(math.pi)) * dx)
    still = float(np.max(np.abs(np.abs(f1 * np.exp(-1.5j * 2.0)) ** 2 - f1 ** 2)))
    ok = float(np.max(np.abs(resid))) < 1e-4 and abs(mean0 - 1 / math.sqrt(2)) < 1e-6 and abs(mean0 + mean_pi) < 1e-6 \
        and still < 1e-12
    return say("D2", ok, "two energies together: the middle swings from %+.4f to %+.4f, continuity holds to %.0e; "
               "one energy alone: the density changes by %.0e"
               % (mean0, mean_pi, float(np.max(np.abs(resid))), still)), 0


def d3(turns=(1, 2, 3)):
    ang = np.linspace(0, 2 * math.pi, 2001)
    rad, out, single = 1.3, [], True
    for el in turns:
        psi = rad ** el * np.exp(1j * el * ang) * math.exp(-rad ** 2 / 2)
        step = np.angle(psi[1:] / psi[:-1])
        out.append(float(np.sum(step)) / (2 * math.pi))
        single = single and abs(psi[-1] - psi[0]) < 1e-9 * abs(psi[0])
    ok = single and all(abs(o - round(o)) < 1e-9 for o in out)
    return say("D3", ok, "circulation round the middle, in units of h/m: " + ", ".join("%.6f" % o for o in out)
               + ("; the wave closes on itself" if single else "; THE WAVE DOES NOT CLOSE ON ITSELF")), out


def d4():
    nucleons = 70.0 / U
    electrons = nucleons * 0.55
    dims = 3 * (6.7e27 + electrons)
    return say("D4", 5e28 < dims < 1.5e29, "that fluid's space for a body: 3 x (%.1e nuclei + %.1e electrons) = "
               "%.0e directions, not 3 and not 8" % (6.7e27, electrons, dims)), dims


# ---------------------------------------------------------------- E
def e1():
    kt = KB * T_BODY
    m_w = 18.015 * U
    lam = HBAR / math.sqrt(2 * m_w * kt)
    tau_r = m_w * 3.0e-9 / kt
    dx = 0.5e-10
    fast = tau_r * (lam / dx) ** 2
    slow = 1e-13                                              # one knock from a neighbour, the most it could take
    n_w = 2.3e27
    ok = 1e-17 < fast < 1e-14 and 1e-14 < tau_r < 1e-13
    return say("E1", ok, "warm water ends a superposition of two places 0.5 A apart: one molecule in %.0e to %.0e s; "
               "all of a body's %.1e waters in %.0e to %.0e s (estimate, to a factor of 100)"
               % (fast, slow, n_w, fast / n_w, slow / n_w)), (fast, slow)


def e2():
    m_w = 18.015 * U
    e_one = G * m_w ** 2 / 1.0e-10
    t_one = HBAR / e_one
    t_body = t_one / 2.3e27
    ok = 1e16 < t_one < 1e19 and 1e-12 < t_body < 1e-8
    return say("E2", ok, "if gravity ended it (hypothesis): one water %.0e s, a body's waters %.0e s -- far slower "
               "than the knocks of E1" % (t_one, t_body)), t_body


# ---------------------------------------------------------------- F
def f1():
    rows, ok = [], True
    for name, (rh, heat, _) in HOLES.items():
        heat_calc = HBAR * C / (2 * math.pi * rh) / EV          # five dimensions: T = hbar c / (2 pi r_h)
        krh = heat * EV / (HBAR * C) * rh
        need = 10 * HBAR * C / rh / EV                          # for a beam: k r_h = 10
        rows.append("%s: heat %.2e eV (record %.2e), k r_h = %.3f, a beam needs %.1e eV"
                    % (name, heat_calc, heat, krh, need))
        ok = ok and abs(heat_calc / heat - 1) < 0.05 and krh < 0.5
    return say("F1", ok, "light at the hole's own heat is wider than the hole. " + "; ".join(rows)), rows


def f2():
    rows, ok = [], True
    for name, (rh, _, (lo, hi)) in HOLES.items():
        t = N_BITS * rh / C
        rows.append("%s: N r_h/c = %.0f s (record's write %.0f to %.0f s)" % (name, t, lo, hi))
        ok = ok and lo / 4 < t < hi * 4
    return say("F2", ok, "one sideways mode, so the bits go one after another. " + "; ".join(rows)), rows


def f3():
    t_p = 2 * math.sqrt(3) * MP * (0.1e-10) ** 2 / HBAR
    t_b = 2 * math.sqrt(3) * 70.0 * (1e-10) ** 2 / HBAR
    ok = 1e-15 < t_p < 1e-13 and t_b > 1e15
    return say("F3", ok, "a free wave doubles its width: proton placed to 0.1 A in %.0e s; a 70 kg body placed to "
               "1 A in %.0e s (%.0e years)" % (t_p, t_b, t_b / 3.156e7)), (t_p, t_b)


CHECKS = [a1, a2, b1, b2, b3, c1, c2, c3, c4, d1, d2, d3, d4, e1, e2, f1, f2, f3]
MUTANTS = [
    ("M1 the space-like direction is exact too", lambda: b2(tol=1e-10)[0]),
    ("M2 the object's mass is twice its momentum along the light-like direction",
     lambda: b1(mass_in_schroedinger=2.0)[0]),
    ("M3 a standing state is a fluid at rest without quantum pressure", lambda: d1(with_pressure=False)[0]),
    ("M4 half a turn of circulation is allowed", lambda: d3(turns=(0.5,))[0]),
]


def main():
    good = 0
    for chk in CHECKS:
        good += chk()[0]
    for tag, ok, text in OUT:
        print("%-3s %s  %s" % (tag, "ok  " if ok else "FAIL", text))
    print("checks: %d/%d" % (good, len(CHECKS)))
    code = 0 if good == len(CHECKS) else 1
    if "--selftest" in sys.argv:
        caught = 0
        for name, run in MUTANTS:
            n0 = len(OUT)
            failed = not run()
            del OUT[n0:]
            caught += failed
            print("mutant %s: %s" % (name, "caught" if failed else "NOT CAUGHT"))
        print("mutants caught: %d/%d" % (caught, len(MUTANTS)))
        code = code or (0 if caught == len(MUTANTS) else 1)
    return code


if __name__ == "__main__":
    sys.exit(main())
