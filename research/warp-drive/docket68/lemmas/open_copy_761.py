#!/usr/bin/env python3
"""open_copy_761.py -- item 761, lot "copy": O019, O046 to O050, O105, O106, O108, and M's 764 (what lands at position n).

Units: r_h (a hole of the README's energy E), E, light's clock r_h/c; a "unit" of colour is hbar c/r_h.  Large mouth:
r_h = 2.1e-16 m, E = 4.14e27 units.  A throat of radius a: side i has f_i = 1 - M_i/r^2 + c_i/r^4, gate q_i = sqrt(f_i).

exact    : C2 the count of charge on a line of places changes only where a charge goes by.  C4 what probes can learn of
              a random walk of weight is ln cosh(x)/2 nats.  C5 the books of the coin (0; E), thin throat.  C6 speeds in
              a warm classical body are independent of the places and of one another.  C9 the law of 659: thickness
              t ~ f^2/sqrt(B), l ~ 1/sqrt(B) (READ, push_steps.py S1).  C12 what comes in to a thing at rest goes out
              again unless something else leaves.
computed : C1 which thin holders stand when the lines run through, and when they stand on our side only.
           C3 what is left of a charge's line in a throat full of lanes (free charge, no rest mass, round waves).
           C7 a small box of model water: how many hydrogens change partner under a smear.  C8 the drop formula.
estimate : C4's strength k (1 to 3).  C7's heat of a read.  C9's strong force, one loop.  C10.  C11.
assumed  : a thin holder that light passes without touching.  C9: the strong force is held on our plane as light is.
READ     : lanes' mass alpha q/pi: arXiv 2610.09847 p. 10.  Flux balance: 2610.35969 p. 2.  pep: 1703.07161 p. 2.
Nothing here reads anything at position n or sorts anyone's share.

python3 open_copy_761.py [--selftest | --mutants]      (with the mutants some 40 s)
"""
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))                       # this file's name hides Python's own "copy"
sys.path[:] = [p for p in sys.path if os.path.abspath(p or ".") != HERE]
for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_v, "1")

import numpy as np                                                      # noqa: E402

AL = 1 / 137.036
E_UNITS, RH, E_J = 4.14e27, 2.1e-16, 6.1e17                 # large mouth: E in units, r_h in m, E in J
QUANTA = 4e27
MUT = set()


# ---- C1: the holder, with lines on both sides or on ours only (throat = 1, m = M/a^2, Q = c/a^4) -------------------
def gate(m, q):
    f, f1, f2 = 1 - m + q, 2 * m - 4 * q, -6 * m + 20 * q
    g = np.sqrt(f)
    return g, f1 / (2 * g), f2 / (2 * g) - f1 ** 2 / (4 * g ** 3)


def runs(m1, q1, m2, q2, eta):
    """> 0: a small push grows; < 0: it stands. eta = dp/dsigma of the holder."""
    a, b = gate(m1, q1), gate(m2, q2)
    s, s1, s2 = (a[i] + b[i] for i in range(3))
    if "C1" in MUT:
        s2 = 0 * s2
    return (-(2 + 3 * eta) * (s1 - s) - s2) / (0.5 * (1 / a[0] + 1 / b[0]))


def direct(m1, q1, m2, q2, eta, h=2e-3):
    """the same by the holder's own law of motion, a'^2 = -V(a): V'' at the place of rest"""
    def f(r, m, q):
        return 1 - m / r ** 2 + q / r ** 4
    g1, g2 = math.sqrt(f(1, m1, q1)), math.sqrt(f(1, m2, q2))
    s0 = -(g1 + g2)
    p0 = ((2 * m1 - 4 * q1) / (2 * g1) + (2 * m2 - 4 * q2) / (2 * g2) - 2 * s0) / 3

    def v(r):
        s = -r * (s0 + (s0 + p0) / (1 + eta) * (r ** (-3 * (1 + eta)) - 1))
        return f(r, m1, q1) - ((s + (f(r, m1, q1) - f(r, m2, q2)) / s) / 2) ** 2
    return (v(1 + h) - 2 * v(1) + v(1 - h)) / h ** 2


def stands(q1, q2, eta, n=240):
    m1 = np.linspace(0, 1 + q1 - 1e-3, n)[:, None]
    m2 = np.linspace(0, 1 + q2 - 1e-3, n)[None, :]
    return runs(m1, q1, m2, q2, eta) < 0, m1[:, 0]


def c1():
    rng, bad = np.random.default_rng(3), 0
    for _ in range(1500):
        q1, q2, e = rng.uniform(0, 3), rng.choice([0, rng.uniform(0, 3)]), rng.uniform(0, 1)
        m1, m2 = rng.uniform(0, .97 * (1 + q1)), rng.uniform(0, .97 * (1 + q2))
        k, v = runs(m1, q1, m2, q2, e), direct(m1, q1, m2, q2, e)
        bad += (k < 0) != (v > 0) and abs(v) > 1e-2
    none = max(stands(0, 0, e)[0].mean() for e in (0, 1 / 3, 1))
    through = [bool(stands(1, 1, e)[0][0].any()) for e in (0, 1 / 3, 1)]     # row 0: ours weighs nothing
    least = []
    for e in (0, 1 / 3, 1):
        got = [(m[ok.any(1)][0]) for q in np.linspace(.05, 5, 100) for ok, m in [stands(q, 0., e, 300)] if ok.any()]
        least.append(min(got) if got else 0)
    ok = bad == 0 and none == 0 and all(through) and min(least) > .99
    return ok, (f"no lines: stands nowhere; lines through both: stands with ours empty at every stiffness {through}; "
                f"lines on ours only: ours must weigh {least[0]:.2f}, {least[1]:.2f}, {least[2]:.2f} a^2 E at least "
                f"(stiffness 0, 1/3, 1); {bad} of 1500 against the direct sum")


# ---- C2: who keeps the count of charge ------------------------------------------------------------------------------
def c2():
    """places 0..39, throat at 20. flux[i] on the link i-1|i, lines counted toward higher places, charge q at x."""
    rng = np.random.default_rng(5)
    q = rng.choice([-1, 1], 60)
    x = np.zeros(60, int)
    far0 = int(q.sum())
    flux = np.full(41, 0)
    flux[0] = -far0                                                       # all lines of ours end in our far sky
    for _ in range(12000):
        i, d = rng.integers(60), rng.choice([-1, 1], p=[.45, .55])
        if 0 <= x[i] + d <= 39:
            link = x[i] + 1 if d > 0 else x[i]
            flux[link] += -d * q[i] if "C2" not in MUT else 0
            x[i] += d
    gauss = all(flux[k + 1] - flux[k] == q[x == k].sum() for k in range(40))
    over = x >= 20
    crossed = int(q[over].sum())
    ok = gauss and flux[0] == -far0 and flux[40] == 0 and flux[20] == -crossed and over.sum() > 10
    return ok, (f"{over.sum()} of 60 charges are over; our far sky still counts {far0}, theirs still 0, and the "
                f"throat holds {flux[20]} lines, minus the net charge {crossed} that went by")


# ---- C3: what lanes do with a line left in the throat ---------------------------------------------------------------
def lanes(g2, a=math.sqrt(2), m1=.5, m2=.5, span=60., dx=.05, t_end=50., x0=-10.):
    n = int(span / dx)
    k = math.sqrt((1 - m1 / a ** 2) / (1 - m2 / a ** 2))

    def side(m, scale):
        r = np.empty(n)
        r[0] = a
        for i in range(1, n):
            mid = r[i - 1] + .5 * dx * scale * (1 - m / r[i - 1] ** 2)
            r[i] = r[i - 1] + dx * scale * (1 - m / mid ** 2)
        return (1 - m / r ** 2) * scale ** 2 / r ** 2
    v = np.concatenate([side(m1, 1.)[::-1], side(m2, k)[1:]]) * (g2 if "C3" not in MUT else 0)
    x, dt = (np.arange(2 * n - 1) - (n - 1)) * dx, .9 * dx
    f0, f1 = (.5 * (1 - np.tanh(x - x0 - s)) for s in (0, dt))            # flux 1 behind the charge, 0 ahead of it
    t, seen = dt, []
    while t < t_end:
        f2 = np.empty_like(f1)
        f2[1:-1] = 2 * f1[1:-1] - f0[1:-1] + .81 * (f1[2:] - 2 * f1[1:-1] + f1[:-2]) - dt * dt * v[1:-1] * f1[1:-1]
        f2[0], f2[-1] = 1, 0
        f0, f1, t = f1, f2, t + dt
        seen.append(f1[n - 1])
    return seen[int(20 / dt)], seen[int(30 / dt)], seen[-1], f1[0]


def c3():
    g_our = AL * 15800 / math.pi
    none, ours, one = lanes(0), lanes(g_our), lanes(1.)
    need, rand = math.sqrt(2 * E_UNITS / AL), AL / 2 * QUANTA / E_UNITS
    ok = none[2] > .99 and abs(ours[0]) < 1e-2 and abs(ours[2]) < 1e-3 and abs(one[2]) < 1e-2 and ours[3] == 1
    return ok, (f"left in the throat after 20, 30, 50 clocks: no lanes {none[0]:.2f} {none[1]:.2f} {none[2]:.2f}; "
                f"15,800 magnetic lines (g2 = {g_our:.0f}) {ours[0]:.4f} {ours[1]:.4f} {ours[2]:.4f}; g2 = 1 "
                f"{one[0]:.3f} {one[1]:.3f} {one[2]:.3f}; our far sky counts 1 all the time. Lines of electric kind "
                f"that would weigh E: {need:.1e}; a README of e- and e+ drawn blind weighs {rand:.2%} of E by them")


# ---- C4: what the gates tell of the README --------------------------------------------------------------------------
def told(k, probes):
    """bits that `probes` quanta (in README quanta) learn of the weight that has gone by, if the code isn't evened"""
    return math.log(math.cosh(k * math.sqrt(probes))) / 2 / math.log(2)


def c4():
    n, x = 500, 6.
    s = np.arange(1, n + 1) / n
    ker = np.minimum.outer(s, s) if "C4" not in MUT else np.eye(n)
    det = np.linalg.slogdet(np.eye(n) + x * x / n * ker)[1] / 2 / math.log(2)
    ok = abs(det - told(6, 1)) < .03 * told(6, 1)
    slope = 2 / (2 * 2 * .75)                                              # d ln(q1/q2)/ds at a^2 = 2, half way
    many = QUANTA / math.sqrt(37 * QUANTA)
    return ok, (f"closed form against the sum over {n} steps: {told(6, 1):.3f}, {det:.3f} bits; colour's slope half "
                f"way {slope:.2f}; strays, 36 a quantum: {told(1, 36):.1f} to {told(3, 36):.1f} bits; the README's own "
                f"later light: {told(1, 1):.1f} to {told(3, 1):.1f} bits; of 2.5e28. 'How much is over' is told to "
                f"{many:.0e} quanta of 4e27")


# ---- C5: the coin's books -------------------------------------------------------------------------------------------
def c5():
    out = {}
    for a2 in (1.1, 2., 4.):
        m1, m2, n, low, sums = 0., 1., 20000, 9., []

        def rate(u, w):
            r = math.sqrt((1 - w / a2) / (1 - u / a2))
            return r if "C5" not in MUT else 1 / r
        for _ in range(n):
            half = m2 - .5 / n * rate(m1, m2)
            m2 -= rate(m1 + .5 / n, half) / n
            m1 += 1 / n
            low = min(low, 1 - m1 / a2, 1 - m2 / a2)
            sums.append(math.sqrt(1 - m1 / a2) + math.sqrt(1 - m2 / a2))
        out[a2] = (m2, low, max(sums) - min(sums))
    ok = all(abs(v[0]) < 2e-3 and v[1] > 0 and v[2] < 1e-3 for v in out.values())
    return ok, ("position n's mouth after the README: " + ", ".join(f"{v[0]:+.4f} E at a = {k ** .5:.2f}"
                for k, v in out.items()) + f"; the two gates' sum stays to {out[2.][2]:.0e}; least gate^2 on the way at "
                f"1.41: {out[2.][1]:.2f}, so no face, no glow, and nothing left there for a closing to let go")


# ---- C6: must anything be settled once for the whole body? ----------------------------------------------------------
def c6():
    """three parts on a ring of 5 places with pulls between them, 5 speeds each: do speeds know of places or partners?"""
    x, p = np.arange(5.), np.linspace(-2, 2, 5)
    v = np.cos(2 * np.pi * (x[:, None] - x[None]) / 5)
    pos = np.exp(-(v[:, :, None] + v[None, :, :] + v[:, None, :]))
    kin = np.exp(-p ** 2 / 2)
    joint = np.einsum("abc,i,j,k->abcijk", pos, kin, kin, kin)
    if "C6" in MUT:
        joint = joint * np.exp(.3 * np.einsum("i,j,k->ijk", p, p, np.ones(5)))[None, None, None]
    joint /= joint.sum()
    px = joint.sum((3, 4, 5))
    one = [joint.sum(tuple(k for k in range(6) if k != 3 + i)) for i in range(3)]
    split = np.einsum("abc,i,j,k->abcijk", px, *one)
    mutual = float((joint * np.log(joint / split)).sum())
    pair = px.sum(2)
    bond = float((pair * np.log(pair / np.outer(pair.sum(1), pair.sum(0)))).sum())
    beat = 1000 ** -9.
    return mutual < 1e-12 and bond > .01, (f"speeds share {abs(mutual):.0e} nats with places and partners, places share "
                                          f"{bond:.2f} with one another; ten heart cells left loose would beat in step "
                                          f"(to 1 in 1000) with odds {beat:.0e}, in one instant's README surely")


# ---- C7: reading a body ---------------------------------------------------------------------------------------------
def water(sweeps=1000, keep=550):
    """64 rigid waters (SPC/E numbers, damped and cut at half the box), Monte Carlo at 300 K"""
    from scipy.special import erfc
    rng, n = np.random.default_rng(7), 64
    box = (n * 2.9915e-23 / .997) ** (1 / 3) * 1e8
    kt, rc = .0019872 * 300, box / 2
    th = math.radians(109.47) / 2
    geo = np.array([[0, 0, 0], [math.sin(th), 0, math.cos(th)], [-math.sin(th), 0, math.cos(th)]])
    q = np.array([-.8476, .4238, .4238])
    qq, shift = 332.0637 * np.outer(q, q), erfc(.2 * rc) / rc

    def turn(big):
        v, a = rng.normal(size=3), rng.uniform(-big, big)
        v /= math.sqrt(v @ v)
        k = np.array([[0, -v[2], v[1]], [v[2], 0, -v[0]], [-v[1], v[0], 0]])
        return np.eye(3) + math.sin(a) * k + (1 - math.cos(a)) * k @ k

    def energy(i, w):
        d = xs[:, 0] - w[0]
        s = -box * np.round(d / box)
        r2 = ((d + s) ** 2).sum(1)
        m = r2 < rc * rc
        m[i] = False
        dd = (xs[m] + s[m][:, None])[:, :, None] - w[None, None]
        r = np.sqrt((dd ** 2).sum(-1))
        u = (3.166 ** 2 / r2[m]) ** 3
        return 4 * .15535 * (u * u - u).sum() + (qq[None] * (erfc(.2 * r) / r - shift)).sum()
    g = np.arange(4) * box / 4
    xs = np.array([o + geo @ turn(math.pi).T for o in np.array(np.meshgrid(g, g, g)).reshape(3, -1).T + .1])
    shots = []
    for sw in range(sweeps):
        for i in range(n):
            w = xs[i]
            new = w[0] + rng.uniform(-.25, .25, 3) + (w - w[0]) @ turn(.35).T
            de = energy(i, new) - energy(i, w)
            if de <= 0 or rng.random() < math.exp(-de / kt):
                xs[i] = new
        if sw >= keep and sw % 25 == 0:
            shots.append(xs.copy())
    return shots, box


def partner(w, h, box):
    """the rule with no number in it: a hydrogen's partner is the nearest oxygen that isn't its own"""
    own = np.repeat(np.arange(len(w)), 2)
    d = w[:, 0][None] - h[:, None]
    d -= box * np.round(d / box)
    r = np.sqrt((d ** 2).sum(-1))
    r[np.arange(len(h)), own] = 99
    return np.argsort(r, 1)[:, 0 if "C7" not in MUT else 1], own, r


def usual(w, h, box):
    own = np.repeat(np.arange(len(w)), 2)
    d = w[:, 0][None] - w[own, 0][:, None]
    d -= box * np.round(d / box)
    r, v = np.sqrt((d ** 2).sum(-1)), h - w[own, 0]
    c = (d * v[:, None]).sum(-1) / (r + 1e-9) / np.sqrt((v ** 2).sum(-1))[:, None]
    return (r < 3.5) & (r > .1) & (c > math.cos(math.radians(30)))


SHOTS = []


def heat(dx):
    """degrees a 70 kg body warms if every nucleus is placed to dx angstrom in three directions, at the least kick"""
    parts = ((4.2e27, 1.0078), (1.62e27, 15.995), (8e26, 12.), (7.7e25, 14.003))
    return sum(k * 3 * 1.0546e-34 ** 2 / (8 * m * 1.6605e-27 * (dx * 1e-10) ** 2) for k, m in parts) / (70 * 3500)


def c7():
    if not SHOTS:
        SHOTS.append(water())
    shots, box = SHOTS[0]
    rng = np.random.default_rng(1)
    near, old, flip, oflip = [], [], {.17: [], .5: []}, []
    for w in shots:
        h = w[:, 1:].reshape(-1, 3)
        a, _, r = partner(w, h, box)
        near.append(r[np.arange(len(h)), a].mean())
        g = usual(w, h, box)
        old.append(2 * g.sum() / len(w))
        for s in flip:
            for _ in range(6):
                h2 = h + rng.normal(size=h.shape) * s
                flip[s].append((partner(w, h2, box)[0] != a).mean())
                if s == .17:
                    oflip.append((usual(w, h2, box) != g).sum() / g.sum())
    f, big = np.mean(flip[.17]), np.mean(flip[.5])
    ok = 3.2 < np.mean(old) < 3.9 and np.mean(near) < 2.2 and .012 < f < .06 and f < big and np.mean(oflip) > 2 * f
    return ok, (f"usual rule {np.mean(old):.2f} bonds a water (READ 3.50); a smear of 0.17 A changes {f:.1%} of the "
                f"partners by the rule without a number, {np.mean(oflip):.0%} by the usual one; of 0.5 A {big:.0%}. "
                f"Placing every nucleus to 0.17, 0.5, 1 A warms a body by {heat(.17):.0f}, {heat(.5):.0f}, "
                f"{heat(1):.1f} degrees at the least")


# ---- C8: what makes the atoms ---------------------------------------------------------------------------------------
def bound(a, z, q):
    q = q if "C8" not in MUT else 1.
    return 15.75 * a - 17.8 * a ** (2 / 3) - q * .711 * z * (z - 1) / a ** (1 / 3) - 23.7 * (a - 2 * z) ** 2 / a


def best(a, q):
    z = np.arange(1, a)
    return int(z[np.argmax(bound(a, z, q) + (.782 + 1 - q) * z)])


def c8():
    out = {}
    for q in (1., .31, .2):
        z = {a: best(a, q) for a in range(20, 1000)}
        b = {a: bound(a, z[a], q) / a for a in z}
        top = max(b, key=b.get)
        far = {1.: 92, .31: 240, .2: 360}[q]
        z_far = max((b[a] for a in z if z[a] == far), default=float("nan"))
        out[q] = (b[top], top, z[top], far, z_far)
    q_pp = [2.2246 - 1.293 - (1 - .31) * w - .511 for w in (1., .76)]
    q_pep = [v + 1.022 for v in q_pp]
    ok = 24 <= out[1.][2] <= 30 and out[.31][2] > 70 and out[.2][2] > 110 and max(q_pp) < 0 < min(q_pep)
    return ok, ("; ".join(f"light {k}: burning pays up to element {v[2]} ({v[0]:.2f} MeV), element {v[3]} is then "
                          f"{v[0] - v[4]:.2f} MeV a particle dearer" for k, v in out.items())
                + f". Light 0.31: two protons alone {q_pp[0]:.2f} to {q_pp[1]:.2f} MeV, with an electron "
                  f"{q_pep[0]:.2f} to {q_pep[1]:.2f}")


# ---- C9: one knob for d(n), or two? ---------------------------------------------------------------------------------
def plane(b, f2):
    """(l, t) against ours, for B and f^2 against ours: c = sqrt(3B/2K)/f^2, t = 1/c, l = 3/(K f^2 c)"""
    c = math.sqrt(b) / f2
    return 1 / (f2 * c), 1 / c


def strong(light, mu=2000.):
    """the proton's strong scale over ours, if the strong force thins as light does, set at the plane's own scale"""
    inv = 1 / .118 + 23 / 3 / (2 * math.pi) * math.log(173 / 91.19) + 7 / (2 * math.pi) * math.log(mu / 173)
    return (light * math.exp(-2 * math.pi / 7 * inv * (1 / light - 1))) ** (7 / 9)


def c9():
    one, two = plane(.25, 1.), plane(.25, .5 if "C9" not in MUT else 1.)
    ok = np.allclose(one, (2, 2)) and np.allclose(two, (2, 1))
    return ok, (f"d(n), l doubled: by B alone the plane is {one[1]:.0f} times as thick, so light {1 / one[1]:.2f} of "
                f"ours; with f^2 halved as well {two[1]:.0f}. If the strong force thins as light does its scale falls "
                f"to {strong(.5):.0e} for d(n) and {strong(.31):.0e} for light at 0.31")


# ---- C10: telling a part what to become -----------------------------------------------------------------------------
def c10():
    d = 1.5
    kev = 12.398 / (2 * d if "C10" not in MUT else 2 * d * 1e4)
    fade = math.exp(-2 * math.pi * 10 / d)
    ok = kev * 1000 > 100 * 4.8 and fade < 1e-12
    return ok, (f"a wave fine enough to tell two places {d} A apart has {kev:.1f} keV or more a quantum, a bond has "
                f"4.8 eV; a field at rest made 10 A away keeps {fade:.0e} of a pattern that fine; atoms laid by light "
                f"so far (READ): 2,024 in 60 ms, of 6.7e27: {6.7e27 / 2024:.0e} times too few")


# ---- C11: what could lie at position n, in amounts (M, 764) ---------------------------------------------------------
def c11():
    lines, write = 15800, 26.                                              # lines we have; the shortest write, s
    train = write * 2.998e8
    slow = 1 / (2 * math.pi * 3.8616e-13)                                  # electrons a line and metre up to p = m c
    park = lines * slow
    need = QUANTA / slow
    keep = QUANTA * .511e6 * 1.602e-19 / E_J
    if "C11" in MUT:
        keep = 1.
    one_sign = math.sqrt(2 * E_UNITS / AL / RH)                            # one sign inside a metre, for all of E
    poles = lines * 454e12 * 1.602e-19
    catch = math.log(QUANTA) * 9 / 7 * .361
    off = {k: g * 1.602e-10 / t for k, g, t in (("small", 23.2, 4e17), ("large", .92, 3e13))}
    atoms = (1.62e27 * 2043 + 8e26 * 1030 + 7.7e25 * 1486 + 4.2e27 * 13.6) * 1.602e-19 / E_J
    ok = keep < .01 and park / QUANTA < 1e-10 and one_sign / QUANTA < 1e-4 and max(off.values()) < 2e-20 and atoms < 1e-5
    return ok, (f"the README is a train {train:.0e} m long; {lines} lines hold {park:.0e} slow electrons a metre, "
                f"{park / QUANTA:.0e} of it (all of it in a metre takes {need:.0e} lines); electrons at rest keep "
                f"{keep:.0e} of E; of one sign {one_sign:.0e} fit in a metre for E, {one_sign / QUANTA:.0e} of it; the "
                f"far ends of the lines, as single charges, weigh {poles:.1f} J; to let not one quantum by takes "
                f"{catch:.0f} m of water; 676's filling lets a charged quantum {off['small']:.0e} or "
                f"{off['large']:.0e} m off the plane; all a body's charges bind {atoms:.0e} of E")


# ---- C12: nothing sticks unless something leaves ------------------------------------------------------------------
def c12():
    """a wave runs up a row of 320 places to a well at the end; how much of it is near the end long after?"""
    n = 320
    h = np.diag(np.full(n - 1, -1.), 1) + np.diag(np.full(n - 1, -1.), -1)
    h[0, 0] = -2.5
    flat = h.copy()
    flat[0, 0] = 0.
    x = np.arange(n)
    psi = np.exp(-((x - 80) / 10.) ** 2 / 2 - 1j * .5 * math.pi * x)
    psi /= np.linalg.norm(psi)
    w, u = np.linalg.eigh(h)
    bound0 = abs(u[:, 0] @ psi) ** 2

    def run(p, m, t):
        e, v = np.linalg.eigh(m)
        return v @ (np.exp(-1j * e * t) * (v.T @ p))
    if "C12" in MUT:                                                       # the well comes on while the wave is there
        end = run(run(psi, flat, 40.), h, 60.)
    else:
        end = run(psi, h, 100.)
    near = float((abs(end[:12]) ** 2).sum())
    bound1 = abs(u[:, 0] @ end) ** 2
    ok = near < 1e-3 and bound1 < 1e-6
    return ok, (f"of a wave that runs into a well that could hold it, {near:.0e} is near the end later; share in the "
                f"held state before and after: {bound0:.0e}, {bound1:.0e}. So a landing needs something to go "
                f"away: E in all, or as much blank light back through the throat")


CHECKS = [("C1", c1), ("C2", c2), ("C3", c3), ("C4", c4), ("C5", c5), ("C6", c6), ("C7", c7), ("C8", c8), ("C9", c9),
          ("C10", c10), ("C11", c11), ("C12", c12)]


def main(argv):
    good = True
    for name, fn in CHECKS:
        ok, text = fn()
        good &= bool(ok)
        print(f"{'ok  ' if ok else 'FAIL'} {name}: {text}")
    if "--mutants" in argv or "--selftest" in argv:
        caught = 0
        for name, fn in CHECKS:
            MUT.add(name)
            try:
                hit = not fn()[0]
            except (ValueError, IndexError, ZeroDivisionError):
                hit = True
            MUT.clear()
            caught += hit
            print(f"mutant {name}: {'caught' if hit else 'NOT CAUGHT'}")
        good &= caught == len(CHECKS)
        print(f"{caught} of {len(CHECKS)} mutants caught")
    print("ALL OK" if good else "SOMETHING FAILED")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
