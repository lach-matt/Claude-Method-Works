#!/usr/bin/env python3
"""lit_754.py (item 754, literature): checks of the formulas and numbers quoted in LITERATURE-754.md.

COMPUTED here: every number printed by a check.
READ: the formulas under test, with the source in each check's text.
BY US: S2 to S4, K4, W1, W2, W4 (the steps are in no source we found in this form).
ASSUMED: classical gravity; thin walls; the crossing-wall bulk of PERSPECTIVE-637 (four unequal walls, 4 + 4).
RECORD figures used: the pull of our plane, 2.6e53 J/m^3 (LAW-729.md, section 4).

Use:  python3 lit_754.py              run and print
      python3 lit_754.py --selftest   run every check, exit 1 if one fails
      python3 lit_754.py --mutants    switch on each wrong formula in turn; each must be caught by its own check
Needs numpy and scipy.  No file is read or written.
"""
import itertools
import sys
import time
from math import pi, sqrt, sin, cos, radians
import numpy as np
from scipy.integrate import quad, solve_bvp
from scipy.optimize import minimize_scalar

MUT = None
HBAR, C, GN = 1.054571817e-34, 2.99792458e8, 6.67430e-11
QE, ME, ALPHA = 1.602176634e-19, 9.1093837e-31, 7.2973525693e-3
MU0 = 4e-7 * pi
RNG = np.random.default_rng(754)


def mut(name):
    return MUT == name


# ------------------------------------------------------------------ S: half spin from a charge and a pole
def s1():
    """Field spin of a charge and a pole at rest: e g/(4 pi), whatever the distance (hep-th/0601222 D.8)."""
    out = []
    for a in (0.3, 1.0, 7.0):
        def over_c(x):
            f = quad(lambda r: r / (r * r + a * a - 2 * a * r * x) ** 1.5, 0, np.inf, limit=200)[0]
            return (1 - x * x) * f
        val = quad(over_c, -1, 1 - 1e-9, limit=200)[0] * a / (8 * pi)
        out.append(val)
    want = 1 / (4 * pi) if not mut('spin_2pi') else 1 / (2 * pi)
    ok = all(abs(v - want) < 2e-5 for v in out)
    spin = 2 * pi * out[1]                     # e g = 2 pi hbar (one Dirac step), in hbar
    return ok and abs(spin - 0.5) < 1e-4, f"J/(eg) = {out[0]:.6f}, {out[1]:.6f}, {out[2]:.6f}; one step gives {spin:.4f}"


def sign(parts, own):
    """Statistics of a heap: each part's own sign, times -1 for each odd mutual step e1 g2 - e2 g1."""
    s = 1
    for p in parts:
        s *= own(p)
    for p, q in itertools.combinations(parts, 2):
        s *= (-1) ** abs(p[0] * q[1] - p[1] * q[0])
    return s


def s2():
    """If single charges and single poles are bosons, a heap with charges (E, G) has sign (-1)^(E G).  So none with
    G = 0 is a fermion.  (Two-body rule: 1302.6535 p. 2; for G = 0 in words: 1810.00844 PDF p. 19.)"""
    own = (lambda p: (-1) ** abs(p[0] * p[1])) if not mut('fusion') else (lambda p: 1)
    bad = 0
    for _ in range(4000):
        parts = [tuple(int(v) for v in RNG.integers(-3, 4, 2)) for _ in range(RNG.integers(2, 6))]
        e, g = sum(p[0] for p in parts), sum(p[1] for p in parts)
        bad += sign(parts, own) != (-1) ** abs(e * g)
    return bad == 0, f"4000 random heaps of dyons, {bad} off the rule; G = 0 always gives a boson"


def s3():
    """The way round: let the dyons themselves be the spinless parts.  (1,1) + (0,-1) has no net pole and is a
    fermion; then every pole-free thing of odd charge is a fermion and of even charge a boson."""
    basis = [(1, 1), (0, -1)] if not mut('basis') else [(1, 0), (0, -1)]

    def own(p):                                # the only sign rule with both basis parts bosonic
        n1 = p[0]
        n2 = n1 * basis[0][1] - p[1]
        return (-1) ** abs(n1 * n2)
    ferm = {n: own((n, 0)) for n in range(-3, 4)}
    pair = sign(basis, lambda p: 1)
    ok = pair == -1 and sum(b[1] for b in basis) == 0 and all(ferm[n] == (-1) ** abs(n) for n in ferm)
    return ok, f"pair sign {pair}, net pole {sum(b[1] for b in basis)}; charges with half spin: " \
        f"{[n for n in ferm if ferm[n] < 0]}"


FIELDS = {                                      # 6Y, 2T, 3(B-L), 3Q of the parts, fermion?
    'quark pair': (1, 1, 1, (2, -1), 1), 'u right': (4, 0, 1, (2,), 1), 'd right': (-2, 0, 1, (-1,), 1),
    'lepton pair': (-3, 1, -3, (0, -3), 1), 'e right': (-6, 0, -3, (-3,), 1), 'nu right': (0, 0, -3, (0,), 1),
    'Higgs': (3, 1, 0, (3, 0), 0), 'W': (0, 0, 0, (3, 0, -3), 0), 'gluon': (0, 0, 0, (0,), 0)}


def s4():
    """Which magnetism gives half spin to just the right things?  Without net poles the sign must be a yes/no rule
    that adds up over charges.  Try all of them: electric charge; all the known forces together; B - L."""
    em = [a for a in (0, 1) if all((a * q) % 2 == f[4] for f in FIELDS.values() for q in f[3])]
    sm = [(a, b) for a in (0, 1) for b in (0, 1) if all((a * f[0] + b * f[1]) % 2 == f[4] for f in FIELDS.values())]
    third = {k: f[2] if not (mut('bl') and f[2] < 0) else 0 for k, f in FIELDS.items()}     # mutant: B alone
    bl = [a for a in (0, 1) if all((a * third[k]) % 2 == f[4] for k, f in FIELDS.items())]
    wrong = sorted({k for k, f in FIELDS.items() for q in f[3] if q % 2 != f[4]})
    return not em and not sm and bl == [1], \
        f"electric: {em or 'none'} (wrong for {', '.join(wrong)}); " \
        f"all known forces: {sm or 'none'}; B-L: {bl}"


def s5():
    """How small, against how light.  Limits 24 and 37 TeV (PDG 2026 summary, eeqq); two poles of one step at that
    distance hold hbar c/(4 alpha d) of energy."""
    hc = HBAR * C
    k = 1 / (4 * ALPHA) if not mut('coupling') else ALPHA
    d = [hc / (t * 1e12 * QE) for t in (24, 37)]
    e = [k * t for t in (24, 37)]               # TeV
    ratio = e[0] * 1e12 * QE / (ME * C ** 2)
    ok = abs(d[0] - 8.22e-21) < 3e-23 and abs(d[1] - 5.33e-21) < 3e-23 and 820 < e[0] < 825 and 1.5e9 < ratio < 1.7e9
    return ok, f"size below {d[0]:.2e} to {d[1]:.2e} m; pole energy {e[0]:.0f} to {e[1]:.0f} TeV, " \
        f"{ratio:.1e} electron masses at least"


# ------------------------------------------------------------------ K: gravity's own magnetism
def k1():
    """4 G E N/hbar whole (hep-th/0601222 II.27).  The least pole that gives an electron at rest half spin, and the
    round of time 8 pi N it needs (p. 13).  Then the same pole with an electron that moves."""
    n_mass = HBAR * C / (4 * GN * ME)
    length = GN * n_mass / C ** 2
    period = 8 * pi * length / C
    compton = 2 * pi * HBAR / (ME * C ** 2)
    if mut('nut'):
        period *= 2
    steps = [4 * GN * ME * gam * n_mass / (HBAR * C) for gam in (1, 1.25, 2)]
    ok = abs(period / compton - 1) < 1e-12 and 1.2e14 < n_mass < 1.4e14 and abs(steps[1] - 1.25) < 1e-9
    return ok, f"N = {n_mass:.2e} kg ({length:.2e} m); round of time {period:.2e} s = h/(m c^2); " \
        f"steps for an electron at gamma 1, 1.25, 2: {steps[0]:.2f}, {steps[1]:.2f}, {steps[2]:.2f}"


def k2():
    """Charge as motion round a closed direction of radius R: alpha = 4 (l_P/R)^2.  With our alpha: the size, the mass
    of one step hbar/(R c), and the pole's mass R c^2/(4 G) (formulas recalled; order of size: Gross and Perry)."""
    lp, mp = sqrt(HBAR * GN / C ** 3), sqrt(HBAR * C / GN)
    r = 2 * lp / sqrt(ALPHA) if not mut('kk') else 2 * lp / ALPHA
    m1, mpole = HBAR / (r * C), r * C ** 2 / (4 * GN)
    gev = C ** 2 / QE / 1e9
    ok = abs(m1 / mp - sqrt(ALPHA) / 2) < 1e-12 and abs(mpole * m1 / mp ** 2 - 0.25) < 1e-12
    ok = ok and 5.1e17 < m1 * gev < 5.3e17
    return ok, f"R = {r:.2e} m = {r / lp:.1f} l_P; one step weighs {m1 * gev:.2e} GeV, {m1 / ME:.1e} electrons; " \
        f"the pole {mpole / mp:.2f} Planck masses"


def k3():
    """Gravity's pole with a closed direction in D dimensions is empty space of the form Taub-NUT (4) times flat
    space with D - 5 directions (hep-th/0107149, section 7).  In eight dimensions it fills three directions."""
    left = {d: (d - 1) - 4 for d in range(5, 12)}
    if mut('brane'):
        left = {d: d - 4 for d in left}
    return left[5] == 0 and left[8] == 3 and left[11] == 6, f"directions it fills: {left}"


def moves(walls):
    """How many of the 45 moves that keep the light cone in 8D also keep the shape, Omega = 1 + |z|/l + sum |w_i|/a_i.
    Tried at 400 points on every side of the walls, or on one side only (walls=False)."""
    eta = np.diag([-1.] + [1.] * 7)
    slopes = np.array([1.0, 0.7, 1.3, 1.9])
    rows = []
    for _ in range(400):
        x = RNG.normal(size=8) * 2
        if not walls:
            x[4:] = np.abs(x[4:])
        om = 1 + float(np.abs(x[4:]) @ slopes)
        grad = np.concatenate([np.zeros(4), np.sign(x[4:]) * slopes])
        low = eta @ x
        row = list(grad)                                                    # 8 shifts
        for a, b in itertools.combinations(range(8), 2):                    # 28 turns and boosts
            v = np.zeros(8)
            v[a] += eta[a, a] * x[b] * 1.0
            v[b] -= eta[b, b] * x[a] * 1.0
            row.append(grad @ v)
        row.append(grad @ x - om)                                           # 1 stretch
        for c in range(8):                                                  # 8 inversions
            b = np.zeros(8)
            b[c] = 1
            bx = b @ low
            v = 2 * bx * x - b * (x @ low)
            row.append(grad @ v - 2 * bx * om)
        rows.append(row)
    s = np.linalg.svd(np.array(rows), compute_uv=False)
    return int(np.sum(s < 1e-8 * s[0]))


def k4():
    """What symmetry the crossing-wall bulk has.  Between the walls it is the bent space of a constant, 36 moves."""
    free, inside = moves(not mut('nowalls')), moves(False)
    return free == 10 and inside == 36, f"moves left: {free} of 45 (4 shifts and 6 turns of our own four; none " \
        f"outside); between the walls alone {inside}"


# ------------------------------------------------------------------ W: walls
def w1():
    """Every form field with one leg pattern in 8D (256 of them).  Wanted: along a wall across z it pulls with all of
    its energy in each of the wall's six directions, and it looks the same to all who move along the wall."""
    names = ['t', 'x', 'y', 'q', 'z', 'w1', 'w2', 'w3']
    good = []
    for pat in itertools.product((0, 1), repeat=8):
        legs = {n for n, p in zip(names, pat) if p}
        el = 't' in legs
        press = {}
        for n in names[1:]:
            inside = n in legs
            press[n] = (1 if inside else -1) * (-1 if el else 1)
            if mut('pressure'):
                press[n] = -press[n]
        if all(press[n] == -1 for n in names[1:] if n != 'z'):
            good.append((len(legs), 'z' in legs, press['z']))
    want = {(0, False, -1), (1, True, 1), (7, False, 1), (8, True, -1)}
    two = {'along our three': -1, 'along its own two': 1, 'along the other two': -1}
    return set(good) == want, f"rank, leg across, push across: {sorted(good)}; an ordinary field F_w1w2: {two}"


def w2():
    """Mean push over energy of a tangled magnetic field of rank p in n directions, (2p - n)/n; networks of strings
    and walls, -1/3 and -2/3 (astro-ph/9812022 p. 1)."""
    def mean(p, n):
        tot, num = 0, 0
        for legs in itertools.combinations(range(n), p):
            tot += sum(1 if i in legs else -1 for i in range(n)) / n
            num += 1
        return tot / num
    f = {(2, 3): mean(2, 3), (2, 7): mean(2, 7), (1, 7): mean(1, 7), (3, 7): mean(3, 7)}
    if mut('tangle'):
        f[(2, 3)] = mean(1, 3)
    net = [-k / 3 for k in (1, 2)]
    ok = abs(f[(2, 3)] - 1 / 3) < 1e-12 and abs(f[(2, 7)] + 3 / 7) < 1e-12 and min(f.values()) > -1
    text = "; ".join(f"rank {p} in {n}: {v:+.3f}" for (p, n), v in f.items())
    return ok, f"{text}; networks {net[0]:.3f}, {net[1]:.3f}"


def w3():
    """An X crossing keeps still if the wall that would open has T2 > 2 cos(alpha/2) T1 (1107.1325 eq. 2.1).  Set
    against the least energy found by brute force; at right angles the number is sqrt 2."""
    def opens(t2, al):
        c, s = cos(al / 2), sin(al / 2)
        r = minimize_scalar(lambda d: 4 * sqrt((c - d) ** 2 + s * s) + 2 * d * t2, bounds=(0, c), method='bounded',
                            options={'xatol': 1e-9})
        return r.x > 1e-4 and r.fun < 4 - 1e-9
    worst = 0
    for deg in (40, 60, 90, 120, 150):
        al = radians(deg)
        want = 2 * cos(al / 2) if not mut('xrule') else 2 * sin(al / 2) + 0.3
        lo, hi = 0.0, 2.2
        for _ in range(40):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if opens(mid, al) else (lo, mid)
        worst = max(worst, abs(lo - want))
    saved = 1 - (1 + sqrt(3)) / (2 * sqrt(2))
    return worst < 2e-3, f"rule against brute force: off by {worst:.1e}; at 90 degrees sqrt 2 = {sqrt(2):.4f}; " \
        f"if all walls pull alike, opening saves {100 * saved:.1f} per cent"


def w4():
    """Walls of separate fields: the wall that would open is both at once, T1 + T2, against the needed
    sqrt(T1^2 + T2^2) at right angles, for any two pulls."""
    t = 10 ** RNG.uniform(-6, 6, size=(20000, 2))
    both = t.sum(1) if not mut('separate') else np.maximum(t[:, 0], t[:, 1])
    slack = both / np.hypot(t[:, 0], t[:, 1])
    return bool(slack.min() > 1), f"20000 pairs: least ratio {slack.min():.6f}, at equal pulls {2 / sqrt(2):.4f}"


def gl(kappa):
    """Surface energy of a normal / superconducting wall, in Hc^2/(4 pi) times the depth lambda (standard
    Ginzburg-Landau equations)."""
    k2v = kappa ** 2 if not mut('gl') else kappa ** 2 / 2
    h0 = 1 / sqrt(2)

    def rhs(x, y):
        f, fp, a, ap = y
        return np.vstack([fp, k2v * (a * a * f - f + f ** 3), ap, f * f * a])

    def bc(ya, yb):
        return np.array([ya[0] - 0.0, ya[3] - h0, yb[0] - 1, yb[2]])
    ln, rn = -8 / min(1, kappa), 14 / min(1, kappa)
    x = np.linspace(ln, rn, 500)
    f = 0.5 * (1 + np.tanh(x * kappa / sqrt(2)))
    ap = h0 * 0.5 * (1 - np.tanh(x))
    a = -np.array([np.trapezoid(ap[i:], x[i:]) for i in range(len(x))])
    s = solve_bvp(rhs, bc, x, np.vstack([f, np.gradient(f, x), a, ap]), tol=1e-5, max_nodes=60000)
    xs = np.linspace(ln, rn, 40001)
    f, fp, a, ap = s.sol(xs)
    dens = fp ** 2 / kappa ** 2 + a * a * f * f - f * f + f ** 4 / 2 + (ap - h0) ** 2
    return s.success, float(np.trapezoid(dens, xs))


def w5():
    """Sign of the surface pull: type I pulls, type II pushes, nought between them at kappa = 1/sqrt 2."""
    res = {k: gl(k) for k in (0.4, 1 / sqrt(2), 1.5)}
    v = [r[1] for r in res.values()]
    ok = all(r[0] for r in res.values()) and v[0] > 0.1 and abs(v[1]) < 2e-3 and v[2] < -0.05
    return ok, f"kappa 0.4: {v[0]:+.3f}; 0.7071: {v[1]:+.1e}; 1.5: {v[2]:+.3f} (Hc^2 lambda/4 pi)"


def w6():
    """theta = +pi and -pi: a pole carries theta/2 pi of a charge (2606.13428), so the two fillings are +1/2 and -1/2,
    mirror images of equal depth.  And the wall's pull, eq. 59 against eq. 60 of 2607.18800, for N = 3 and 100."""
    q = [t / (2 * pi) for t in (pi, -pi)] if not mut('witten') else [pi / (2 * pi), 0.0]
    exact = {n: n * n / (4 * pi ** 2) * sin(pi / n) for n in (3, 100)}
    near = {n: n / (4 * pi) for n in exact}
    ok = abs(q[0] + q[1]) < 1e-12 and abs(exact[100] / near[100] - 1) < 2e-4 and exact[3] < near[3]
    return ok, f"charges {q[0]:+.1f}, {q[1]:+.1f}; pull over scale^3: N = 3 {exact[3]:.3f} (large-N form " \
        f"{near[3]:.3f})"


def w7():
    """What our plane's pull, 2.6e53 J/m^3 (LAW-729), asks of a filling: the scale sigma^(1/4), and the magnetic field
    with that much energy."""
    sig = 2.6e53
    j_per_gev4 = (1e9 * QE) ** 4 / (HBAR * C) ** 3
    scale = (sig / j_per_gev4) ** 0.25
    b = sqrt(2 * MU0 * sig) if not mut('mu0') else sqrt(sig)
    ok = 1.0e4 < scale < 1.1e4 and 7.9e23 < b < 8.3e23
    return ok, f"scale {scale / 1e3:.1f} TeV; field {b:.1e} T; the strong force's own scale, 0.3 GeV, gives " \
        f"{(0.3 / scale) ** 4:.0e} of it"


def w8():
    """n crossing walls from n fields with a small tie eps < 0 (hep-th/0512331, last section): the valley and its
    depth, -(27/8) n (n-1)^2 eps^2/(2 - 3(n-1) eps), found again by brute force."""
    worst, deep = 0, {}
    for n in (3, 4):
        for eps in (-0.02, -0.1):
            def v(u):
                pairs = n * (n - 1) / 2 * (4.5 - 2 * u * u)
                return n / 2 * (sqrt(1.5) - u / sqrt(1.5)) ** 2 + 0.5 * eps * pairs
            got = minimize_scalar(v, bounds=(0, 3), method='bounded', options={'xatol': 1e-12}).fun
            m = (n - 1) * eps
            want = -27 / 8 * n * m * m / (2 - 3 * m) if not mut('tie') else 27 / 8 * n * m * m / (2 - 3 * m)
            worst = max(worst, abs(got / want - 1))
            deep[(n, eps)] = got
    return worst < 1e-6 and max(deep.values()) < 0, f"depth for 4 fields, tie -0.1: {deep[(4, -0.1)]:.4f}; " \
        f"formula off by {worst:.0e}; never above nought"


CHECKS = [('S1', s1, 'spin_2pi'), ('S2', s2, 'fusion'), ('S3', s3, 'basis'), ('S4', s4, 'bl'), ('S5', s5, 'coupling'),
          ('K1', k1, 'nut'), ('K2', k2, 'kk'), ('K3', k3, 'brane'), ('K4', k4, 'nowalls'), ('W1', w1, 'pressure'),
          ('W2', w2, 'tangle'), ('W3', w3, 'xrule'), ('W4', w4, 'separate'), ('W5', w5, 'gl'), ('W6', w6, 'witten'),
          ('W7', w7, 'mu0'),
          ('W8', w8, 'tie')]


def run():
    bad = 0
    for name, fn, _ in CHECKS:
        ok, text = fn()
        bad += not ok
        print(f"{name} {'ok  ' if ok else 'FAIL'} {text}")
    print(f"{len(CHECKS) - bad}/{len(CHECKS)} pass")
    return bad


def mutants():
    global MUT
    missed = 0
    for name, fn, m in CHECKS:
        MUT = m
        try:
            ok = fn()[0]
        except Exception:                       # a wrong formula that breaks the solver is caught too
            ok = False
        MUT = None
        missed += ok
        print(f"{name} {m}: {'MISSED' if ok else 'caught'}")
    print(f"{len(CHECKS) - missed}/{len(CHECKS)} caught")
    return missed


if __name__ == '__main__':
    t0 = time.time()
    code = mutants() if '--mutants' in sys.argv else run()
    print(f"{time.time() - t0:.1f} s")
    sys.exit(1 if code else 0)
