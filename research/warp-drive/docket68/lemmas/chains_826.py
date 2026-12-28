#!/usr/bin/env python3
"""chains_826.py: magnetism in every particle, and its chains through matter (item 826).  Beside CHAINS-826.md.

  exact (by hand, tried in numbers)  N2 N4 N5 N7 N8 N12 N17, N9 but for its three examples, N10's lone pair
  computed   N1 N3 N6 N10 N15          estimate   N11 N13 N14 N16 and every size "in a body"
  From print (sources in the page): neutrino 3.2e-19 of the electron's moment for 1 eV; J in iron 17.7, 21.4 meV; in a
  copper oxide chain 226 meV; pair of coppers in blood of crabs over 600/cm (690 by a sum); two irons 182/cm; bonds in
  DNA 6 to 7 Hz; radicals on carbon rings 17.5 MHz to 235 GHz; gadolinium 138, 174 micro-eV, 293 K; a nucleus's
  magnetic weight by 0902.4146, eqs. 19, 20; K_L 0.332 +- 0.006 in 100.
  From the record: a body's atoms (BITS-702, a table assumed there), README 2.5e28 bits (STATE-706).
  Recalled: constants (CODATA 2022); 1420.4058 MHz; the weight of two electrons on one spot in He, Li+, Be2+, H2;
  the mass splitting of proton and Delta; Weisskopf's logarithm; W's kappa = 1 by theory.
  Assumed: Einstein's law; body 310 K.   Closed here: how a share is read at position n.
Usage: --selftest (one line a check), --mutants (one a check, every one must fail).
"""
import itertools
import math
import sys
from fractions import Fraction as F

import numpy as np
from scipy.integrate import quad
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import eigsh

C, G, H, HB = 299792458.0, 6.6743e-11, 6.62607015e-34, 1.054571817e-34
E, KB, NA, MU0 = 1.602176634e-19, 1.380649e-23, 6.02214076e23, 1.25663706127e-6
EPS0 = 1 / (MU0 * C * C)
ME, MP = 9.1093837139e-31, 1.67262192595e-27
MUB, MUN = E * HB / (2 * ME), E * HB / (2 * MP)
ALPHA = E * E / (4 * math.pi * EPS0 * HB * C)
A0 = HB / (ME * C * ALPHA)
HA = 27.211386246                                               # eV
T = 310.0
KT = KB * T / E                                                 # eV
CM = H * C * 100 / E                                            # eV for one wave a centimetre
BODY = {'H': 4.2e27, 'C': 8.0e26, 'N': 7.7e25, 'O': 1.58e27, 'P': 1.2e25, 'Ca': 1.5e25}
ZZ = {'C': 6, 'N': 7, 'O': 8, 'P': 15, 'Ca': 20}


def near(x, y, tol=1e-6):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def h2(p):
    return 0.0 if p <= 0 or p >= 1 else -p * math.log2(p) - (1 - p) * math.log2(1 - p)


def told(c):                                                    # bits one sign tells of another, c = their likeness
    return 1 - h2((1 + abs(c)) / 2)


def n1(m=0):
    """moments of the known kinds, in the electron's unit (Bohr's magneton)"""
    mass = {'e': 0.51099895, 'mu': 105.6583755, 'tau': 1776.93, 'u': 2.16, 'd': 4.70, 's': 93.5, 'c': 1273.0,
            'b': 4183.0, 't': 172560.0}                         # MeV, PDG, recalled for the quarks
    q = {'u': 2 / 3, 'c': 2 / 3, 't': 2 / 3, 'd': -1 / 3, 's': -1 / 3, 'b': -1 / 3}
    mom = {k: abs(q.get(k, -1)) * mass['e'] / v for k, v in mass.items()}
    mom['e'] *= 1.00115965218
    mom['mu'] *= 1.001165920715
    mom['tau'] *= 1.00117721
    mom['W'] = 2 * mass['e'] / 80369.2                          # e (1 + kappa + lambda)/2m with kappa = 1
    nu = [3.2e-19 * x for x in (0.0086, 0.05)]                  # the two least weights that swings of kind allow
    own, small, none = len(mom), 3, len(['photon', 'gluon', 'Z', 'Higgs'])
    if m:
        own, none = own + 1, none                               # wrong: light counted as a magnet as well
    p, n = 2.79284734463 * MUN / MUB, 1.91304276 * MUN / MUB
    ok = own + small + none == 17 and own == 10 and near(p, 1.521e-3, 1e-3) and near(MUB / E, 5.788e-5, 1e-3)
    return ok, \
        "10 with a moment for sure: e 1.001, mu %.2e, tau %.2e, t %.1e, W %.2e; proton %.2e, neutron -%.2e;" \
        " 3 neutrinos %.1e to %.1e, if so; 4 with none; weakest to strongest %.0e" % (
            mom['mu'], mom['tau'], mom['t'], mom['W'], p, n, nu[0], nu[1], nu[1])


def n2(m=0):
    """every still, scalar electron answers against the field, and only through its unrest"""
    w0, me = 1.0, 1.0
    hb = 1.0 if not m else 0.0                                  # wrong: no unrest, so no answer
    shift = [hb * (math.sqrt(w0 ** 2 + wc ** 2 / 4) - w0) for wc in (0.1, 0.5, 1.0)]    # plane well, lowest level
    larm = [hb * wc ** 2 / (8 * w0) for wc in (0.1, 0.5, 1.0)]  # e^2 B^2 <x^2 + y^2>/8m
    # the classical sum over all speeds and places: the field drops out (tried by brute force)
    g = np.linspace(-9, 9, 73)
    X, Y, PX, PY = np.meshgrid(g, g, g, g, indexing='ij', sparse=True)
    zz = []
    for wc in (0.0, 1.0):
        en = ((PX + wc * Y / 2) ** 2 + (PY - wc * X / 2) ** 2) / (2 * me) + w0 ** 2 * (X ** 2 + Y ** 2) / 2
        zz.append(float(np.exp(-en).sum()))
    chi_h = -MU0 * NA * E ** 2 * 3 * A0 ** 2 / (6 * ME) / (4 * math.pi) * 1e6           # hydrogen, cm^3/mol
    ok = all(s > 0 for s in shift) and near(shift[0], larm[0], 2e-3) and near(zz[1], zz[0], 1e-9) \
        and near(chi_h, -2.376e-6, 2e-3)
    return ok, "lowest level up by %.5f %.4f %.4f; the classical sum with field over without: 1 + %.0e; hydrogen " \
        "%.3fe-6 cm3/mol" % (*shift, zz[1] / zz[0] - 1, chi_h * 1e6)


def n3(m=0):
    """light's own answer to a field; and the floor that gravity gives: nothing is deaf"""
    lam = HB / (ME * C)
    ae = 2 / (45 * MU0) * ALPHA ** 2 * lam ** 3 / (ME * C ** 2)
    dn = 3 * ae if not m else 3 * ae / ALPHA
    u = 1 / (2 * MU0)                                           # J/m^3 at 1 T
    floor = 2 * math.pi * G * 2 * u / C ** 4                    # weight plus three pushes = 2u; middle of a 1 m ball
    bp = 2 * math.pi * 3e-49 / MU0 / E                          # eV at 1 T for a polarizability of 3e-4 fm^3
    return near(dn, 3.97e-24, 5e-3) and 1e-39 < floor < 1e-37, \
        "light in 1 T: the two swings part by %.2e; a thing with 3e-4 fm3: %.0e eV; gravity's floor, 1 T over 1 m: " \
        "%.0e of its energy" % (dn, bp, floor)


def cross(kind, d, s=0.05):
    """integral of field 1 times field 2 for two smeared things d apart, per unit charge or moment, in k space.
    charge: 1/k^2;  along, side: a magnet's lines, 1 - (k.m)^2, moments along d or across it"""
    kk = np.linspace(1e-6, 9 / s, 24001)
    c, w = np.polynomial.legendre.leggauss(400)
    ang = {'charge': np.ones_like(c), 'along': 1 - c ** 2, 'side': (1 + c ** 2) / 2}[kind]
    a = (np.cos(np.outer(kk, c) * d) * ang * w).sum(1)
    p = 0 if kind == 'charge' else 2
    f = a * kk ** p * np.exp(-kk ** 2 * s ** 2) / (4 * math.pi ** 2)
    return float(np.trapezoid(f, kk))


def n4(m=0):
    """two charges, or two poles: the cross term is the whole of the interaction and alone has a sign"""
    d = 1.0
    x = cross('charge', d)
    sums = {}
    for q1, q2 in itertools.product((1, -1), repeat=2):
        own = q1 * q1 + q2 * q2
        sums[q1, q2] = (own, 2 * q1 * q2 / 2 * x if not m else abs(q1 * q2) * x)
    ok = near(x, 1 / (4 * math.pi * d), 2e-3) and len({v[0] for v in sums.values()}) == 1 \
        and sums[1, 1][1] > 0 > sums[1, -1][1] and near(sums[1, 1][1], -sums[1, -1][1])
    ok = ok and all(near(sums[a, b][1], sums[-a, -b][1]) for a, b in sums)              # G2: all signs over at once
    return ok, "cross term %.5f (1/4 pi d = %.5f); like +, unlike -, the own parts alike in all four; all over: " \
        "unchanged" % (x, 1 / (4 * math.pi * d))


def pull(kind, d=1.0):
    """the push or pull through the middle plane, from the stress of the lines alone (minus: they draw together)"""
    z = d / 2

    def t(r):
        q = math.hypot(r, z)
        if kind in ('like', 'unlike'):
            en, er = ((0, 2 * r / q ** 3), (2 * z / q ** 3, 0))[kind == 'unlike']
        else:
            en, er = ((2 * (3 * z * z - q * q) / q ** 5, 0), (0, 6 * r * z / q ** 5))[kind == 'against']
        return (er * er - en * en) / 2 / (4 * math.pi) ** 2 * 2 * math.pi * r
    return quad(t, 0, np.inf, limit=300)[0]


def n5(m=0):
    """two magnets: the lines' own cross term is + m.B, the bond's energy - m.B; the stress gives the second"""
    d = 1.0
    al, si = cross('along', d), cross('side', d)
    want = 1 / (4 * math.pi)
    sign = -1 if not m else 1                                   # wrong: take the lines' energy for the whole
    slope = [-(sign * 2 * want) * (-3), -(sign * 2 * want) * 3]                         # -dE/dd along, E = sign 2w/d^3
    f = {k: pull(k) for k in ('like', 'unlike', 'with', 'against')}
    ok = near(al, 2 * want, 1e-2) and near(si, -want, 1e-2) and near(f['with'], slope[0], 1e-6) \
        and near(f['against'], slope[1], 1e-6) and near(f['like'], want, 1e-6) and near(f['unlike'], -want, 1e-6)
    return ok, \
        "lines' cross term head to tail %+.4f, side by side %+.4f (+m.B: %+.4f, %+.4f); pull by stress %+.4f = " \
        "-d(-m.B); charges %+.4f, %+.4f" % (al, si, 2 * want, -want, f['with'], f['like'], f['unlike'])


def n6(m=0):
    """hydrogen's 21 cm: what the two moments on one spot cost, sign and size"""
    red = 1 / (1 + ME / MP)
    dens = 1 / (math.pi * (A0 / red) ** 3)
    ge, gp = 2.00231930436, 5.5856946893
    de = 2 / 3 * MU0 * ge * MUB * gp * MUN * dens               # threefold less single, from -(2/3) mu0 m1.m2
    de = de if not m else -de                                   # wrong: the lines' own term alone
    nu = de / H
    return near(nu, 1420.4057518e6, 1.5e-3), \
        "threefold above single by %.2f MHz (seen 1420.41), %.2e eV: the sign is " \
        "that of -m.B; by the lines alone the single would lie on top" % (nu / 1e6, de / E)


def n7(m=0):
    """magnets head to tail: inner poles cancel, the two ends are left; how strong such an end is"""
    N, s = 20, 1.0
    zs = (np.arange(N) - (N - 1) / 2) * s
    P = np.array([[r, z] for r in (6.0, 9.0) for z in (0.0, 7.0, 12.0)])

    def dip(p):
        r, z = p[0], p[1] - zs
        q = np.hypot(r, z)
        return np.array([(3 * r * z / q ** 5).sum(), ((3 * z * z - q * q) / q ** 5).sum()])

    def two(p):
        out = 0
        for z0, g in ((N * s / 2, 1 / s), (-N * s / 2, -1 / s if not m else 1 / s)):
            v = np.array([p[0], p[1] - z0])
            out = out + g * v / np.hypot(*v) ** 3
        return out
    err = max(np.linalg.norm(dip(p) - two(p)) / np.linalg.norm(dip(p)) for p in P)
    step = H / (MU0 * E)                                        # one whole magnetic charge, A m
    iron = 2.22 * MUB / 2.48e-10 / step
    germ = 0.48e6 * (50e-9) ** 3 / 60e-9 / step
    return err < 0.02 and iron < 1e-4, \
        "20 in a line are two poles to %.1e; one end's strength: a row of iron atoms " \
        "%.1e of a whole charge, a bacterium's chain %.2f" % (err, iron, germ)


def rank2(rows):
    rows, r = list(rows), 0
    piv = {}
    for v in rows:
        while v:
            b = v.bit_length() - 1
            if b in piv:
                v ^= piv[b]
            else:
                piv[b] = v
                r += 1
                break
    return r


def n8(m=0):
    """a network of signs: bonds fix all but one sign a piece; the other bonds are checks"""
    rng = np.random.default_rng(826)
    N = 60
    out = []
    for M in (45, 70, 120):
        ed = set()
        while len(ed) < M:
            a, b = sorted(rng.choice(N, 2, replace=False).tolist())
            ed.add((a, b))
        up = list(range(N))

        def root(x):
            while up[x] != x:
                x = up[x]
            return x
        for a, b in ed:
            up[root(a)] = root(b)
        c = len({root(x) for x in range(N)})
        want = N - c if not m else N
        s = rng.choice([-1, 1], N)
        bond = {e: s[e[0]] * s[e[1]] for e in ed}
        got = {}
        for x0 in range(N):                                     # read one sign in each piece, walk the bonds
            if x0 in got:
                continue
            got[x0], todo = s[x0], [x0]
            while todo:
                x = todo.pop()
                for (a, b), v in bond.items():
                    for p, q in ((a, b), (b, a)):
                        if p == x and q not in got:
                            got[q] = got[x] * v
                            todo.append(q)
        good = rank2((1 << a) | (1 << b) for a, b in ed) == want and all(got[x] == s[x] for x in range(N))
        out.append((good, c, M - N + c))
    water = (1 / 2, 1 / 1.75)
    return all(o[0] for o in out), \
        "60 signs with 45, 70, 120 bonds: pieces %d, %d, %d; checks left %d, %d, %d; water: " \
        "%.0f to %.0f in 100 of its bonds fix the rest" % (
            *(o[1] for o in out), *(o[2] for o in out), *(100 * w for w in water))


def n9(m=0):
    """a chain of signs in warmth, exact; three examples at 310 K"""
    N, k = 10, 0.8
    z, cor = 0.0, np.zeros(N)
    for s in itertools.product((1, -1), repeat=N):
        w = math.exp(k * sum(a * b for a, b in zip(s, s[1:])))
        z += w
        cor += w * np.array([s[0] * x for x in s])
    cor /= z
    th = [math.tanh(k) ** n if not m else math.exp(-n / 5) for n in range(N)]
    ok = max(abs(a - b) for a, b in zip(cor, th)) < 1e-12
    right = []
    for gap in (600 * CM, 690 * CM):                            # single under threefold by gap
        pt = 3 * math.exp(-gap / KT) / (1 + 3 * math.exp(-gap / KT))
        right.append((1 + (1 - 4 / 3 * pt)) / 2)
    bond = math.exp(-4.5 / KT) * 3
    nuc = H * 7 / E / (4 * KT)
    reach = {x: -1 / math.log(math.tanh(x / KT)) for x in (KT, 0.1, 0.226)}
    return ok, \
        "tanh^n to 1e-12; crab's copper pair opposite in %.0f to %.0f of 100; a chemical pair fails 1 in 1e%.0f;" \
        " two nuclei by 7 Hz: likeness %.0e; a file told on for %.1f steps at one kT a bond, %.0f at 0.1 eV" % (
            100 * right[0], 100 * right[1], -math.log10(bond), nuc, reach[KT], reach[0.1])


def ring(N, lam=1.0):
    st = np.array([x for x in range(1 << N) if bin(x).count('1') == N // 2])
    pos = -np.ones(1 << N, dtype=int)
    pos[st] = np.arange(len(st))
    dg, ro, co, va = np.zeros(len(st)), [], [], []
    for i in range(N):
        j, J = (i + 1) % N, 1.0 if i % 2 == 0 else lam
        a, b = (st >> i) & 1, (st >> j) & 1
        dg += J * np.where(a == b, .25, -.25)
        f = np.nonzero(a != b)[0]
        ro.append(f)
        co.append(pos[st[f] ^ (1 << i) ^ (1 << j)])
        va.append(np.full(len(f), J / 2))
    n = np.arange(len(st))
    Hm = coo_matrix((np.concatenate(va + [dg]), (np.concatenate(ro + [n]), np.concatenate(co + [n])))).tocsr()
    v0 = np.random.default_rng(1).normal(size=len(st))
    v = eigsh(Hm, k=1, which='SA', v0=v0)[1][:, 0] ** 2
    s = [1 - 2 * ((st >> i) & 1) for i in range(N)]
    return [float((v * s[0] * s[i]).sum()) for i in range(N)]


def n10(m=0):
    """quantum chains at rest: a uniform ring, and bonds that alternate; a full pair tells nothing of the rest"""
    u = ring(16)
    lone = ring(12, 0.0 if not m else 1.0)
    half = ring(12, 0.25)
    bethe = (1 - 4 * math.log(2)) / 3
    ok = near(u[1], bethe, 0.012) and near(lone[1], -1, 1e-9) and max(abs(x) for x in lone[2:]) < 1e-9
    return ok, \
        "even ring of 16: %s; bits told %.2f, %.2f, %.2f (endless chain, next one: %.4f); alternating 1 to 1/4: " \
        "%.2f, then %.2f, %.2f; lone pairs: -1, then 0" % (
            ' '.join('%+.2f' % x for x in u[1:6]), told(u[1]), told(u[2]), told(u[3]), bethe, half[1],
            half[11], half[10])


def n11(m=0):
    """how strong, how fast: the moments' own field against what really orders; a step takes h-bar/J"""
    dipole = MU0 * (2.22 * MUB) ** 2 / (4 * math.pi * (2.48e-10) ** 3) / E
    ratio = 17.7e-3 / dipole if not m else 17.7e-3 / dipole / 1e4
    haem = MU0 * (4.9 * MUB) ** 2 / (4 * math.pi * (25e-10) ** 3) / KB
    rows = [('DNA bond, nuclei', H * 6.5 / E, 2.9e-10), ('C-C, nuclei', H * 35 / E, 1.54e-10),
            ('radicals, 5 rings', H * 17.5e6 / E, 30e-10), ('radicals, 1 ring', H * 235e9 / E, 12e-10),
            ('two irons', 182 * CM, 2.7e-10), ('copper chain', 0.226, 3.9e-10), ('iron', 17.7e-3, 2.48e-10),
            ('gadolinium', 3.5 * 156e-6, 3.6e-10)]
    txt = '; '.join('%s %.0e eV %.0e s %.0e m/s' % (n, j, HB / (j * E), j * E * a / HB) for n, j, a in rows)
    spin = math.pi / 2 * 0.226 * E * 3.9e-10 / HB
    wave = 2 * 281e-3 * 0.5 * E / HB * 1e-10
    gd = 3.6 * (T / 293 - 1) ** -0.7
    return 500 < ratio < 2000 and spin < C, \
        "iron: moments' own %.1e eV, order %.0f times that; haem to haem %.0e K; %s; " \
        "copper's true pace %.1e, iron's waves to %.0e m/s; gadolinium at 310 K: %.0f angstrom" % (
            dipole, ratio, haem, txt, spin, wave, gd)


def n12(m=0):
    """the tie that all matter has: two things with an unrest and an answer; 23 for like, 7 with the other sign"""
    fac = lambda n: F(math.factorial(n), 2 ** (n + 1))          # integral of x^n e^(-2x)
    like = fac(4) + 2 * fac(3) + 5 * fac(2) + 6 * fac(1) + 3 * fac(0)
    mixed = fac(4) + 2 * fac(3) + (1 if not m else 5) * fac(2)
    water = 9.05e-6 / (1.333 ** 2 - 1)
    return like == F(23, 4) and mixed == F(7, 4), \
        "electric-electric and magnetic-magnetic -%s, mixed +%s (in h-bar c/pi r^7);" \
        " in water the magnetic side is %.0e of it" % (like, mixed, 2 * F(7, 23) * F(water))


def spot(z):
    """weight of two electrons on one spot in a full inner shell, 1/a0^3: 1 - a/Z + b/Z^2, fixed on He and Li+"""
    r = [0.1063453705 / (8 / (8 * math.pi)), 0.5337225 / (27 / (8 * math.pi))]
    a = 4 * (1 - r[0]) * -1 + 9 * (1 - r[1])
    b = 2 * a - 4 * (1 - r[0])
    return z ** 3 / (8 * math.pi) * (1 - a / z + b / z ** 2)


def n13(m=0):
    """what the magnetic cross term between paired electrons weighs, in a bond and in a body"""
    R, ze = 1.4, 1.166
    w = 2 * ze * R
    e2, e0 = math.exp(-w) * (1 / w + 2 / w ** 2 + 2 / w ** 3), math.exp(-w) / w
    ab = ze ** 6 / math.pi ** 2 * (R / 2) ** 3 * 2 * math.pi * (2 * e2 - 2 / 3 * e0)
    S = math.exp(-ze * R) * (1 + ze * R + (ze * R) ** 2 / 3)
    hl = 2 * ab / (1 + S * S)
    c = 2 * math.pi * ALPHA ** 2 * HA * (1 if not m else -1)    # opposite moments on one spot: it costs
    h2b = c * 0.016743
    body = sum(BODY[k] * c * spot(ZZ[k]) for k in ZZ) + BODY['H'] / 2 * h2b
    elec = sum(BODY[k] * {'C': 1030, 'N': 1486, 'O': 2043, 'P': 9290, 'Ca': 18510}[k] for k in ZZ)
    kg = body * E / C ** 2
    ok = near(spot(4), 1.522895, 6e-3) and hl > 0.016743 and h2b > 0 and 3e-10 < kg < 1e-9
    return ok, \
        "one spot in H2 %.4f (first guess %.4f): %+.1e eV of a 4.48 eV bond, %.0e of its rest; oxygen's inner pair " \
        "%.2f eV; a body: %.0e J, %.1e kg, %.0e of it; its electrons' whole hold %.1e kg" % (
            0.016743, hl, h2b, h2b / 1.878e9, c * spot(8), body * E, kg, kg / 70, elec * E / C ** 2)


def n14(m=0):
    """whole orders and their weight: iron, two magnets, a body in the Earth's field, the colour force's magnetism"""
    ms = 1.71e6
    field = MU0 * ms ** 2 / 2 / (7874 * C ** 2)
    exch = 0.75 * KB * 1414 / E / (55.845 * 931.494e6)
    mom = 1.2 / MU0 * 1e-3
    turn = 4 if not m else 2                                    # head to tail less head on: 2 - (-2)
    pair = turn * MU0 * mom ** 2 / (4 * math.pi * 0.1 ** 3)     # 10 cm apart, a litre each
    man = 9.05e-6 * (5e-5) ** 2 / (2 * MU0) * 0.07 / (70 * C ** 2)
    col = (1232 - 938.9) / 2 / 938.9
    nuc = [3 / (20 * math.pi) * 25 * 1.6 * a / (1.2 * a ** (1 / 3) * 197.327) / (931.494 * a) for a in (12, 16)]
    ok = field < exch < 1e-10 and 3e-6 < nuc[1] < nuc[0] < 5e-6 and near(pair / C ** 2, 4e-15, .1) \
        and near(col, 0.156, 0.01)
    return ok, \
        "iron: lines %.0e, order %.0e of its weight; two magnets: %.0f J, %.0e kg between draw and push; a body " \
        "in the Earth's field %.0e; nuclei of carbon, oxygen, unrest's magnetism: %.1e, %.1e; colour's magnetic " \
        "term %.0f in 100 of a proton" % (field, exch, pair, pair / C ** 2, man, *nuc, 100 * col)


def n15(m=0):
    """how light a single sign can be: lines through a throat, lines round a point, lines with the unrest's answer"""
    throat = E / math.sqrt(4 * math.pi * EPS0 * G)
    r1 = ALPHA * HB / (ME * C) / 2                              # outside this the lines alone weigh an electron
    lp = math.sqrt(HB * G / C ** 3)
    out = r1 / lp
    mp = math.sqrt(HB * C / G)
    log = 3 * ALPHA / (2 * math.pi) * (math.log(mp / ME) if not m else mp / ME)
    return near(throat / ME, 2.04e21, 5e-3) and log < 1, \
        "throat with one e: %.2e electrons; lines weigh one electron " \
        "outside %.2f fm and %.1e down to the Planck length; with the unrest's cross term %.2f" % (
            throat / ME, r1 * 1e15, out, log)


def n16(m=0):
    """signs a list of bonds doesn't hold: nuclei, free electrons, the hand of a molecule; one sign that is a fact"""
    spins = BODY['H'] + math.log2(3) * BODY['N'] + BODY['P']
    lean = 2.7928 * MUN * 5e-5 / (KB * T)
    iron = 4e-3 / 0.055845 * NA * math.log2(5)
    left = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1.0]])
    right = left * np.array([1, 1, -1 if not m else 1])
    same = [[round(float(np.linalg.norm(a[i] - a[j])), 9) for i in range(4) for j in range(4)] for a in (left, right)]
    hand = [np.sign(np.linalg.det(a[1:] - a[0])) for a in (left, right)]
    hands = 0.93 * 5.7e25
    kl = 0.332 / 0.006
    return same[0] == same[1] and hand[0] == -hand[1] and kl > 50, \
        "nuclei %.1e bits, %.0f in 100 of the README, lean %.0e " \
        "in the Earth's field; iron's free electrons %.0e; mirror molecules: bonds, lengths the same, hand %+d, %+d, " \
        "some %.0e in protein; a kaon tells plus from minus, %.0f times its error" % (
            spins, 100 * spins / 2.5e28, lean, iron, *hand, hands, kl)


def n17(m=0):
    """two magnets once more, lines inside and outside each counted apart; turning charge against two true poles"""
    d, a = 1.0, 0.35
    x, w = np.polynomial.legendre.leggauss(160)

    def shell(rr):                                              # around ball 1, ball 2 cut out; both moments along z
        top = 1.0 if abs(rr - d) >= a else (rr * rr + d * d - a * a) / (2 * rr * d)
        c = (x + 1) * (top + 1) / 2 - 1
        z, p2 = rr * c, rr * rr * (1 - c * c)
        q = np.sqrt(p2 + (z - d) ** 2)
        f1 = (3 * z * z - rr * rr) / rr ** 5, 3 * z / rr ** 5
        f2 = (3 * (z - d) ** 2 - q * q) / q ** 5, 3 * (z - d) / q ** 5
        return float(((f1[0] * f2[0] + f1[1] * f2[1] * p2) * w).sum() * (top + 1) / 2 * 2 * math.pi * rr * rr)
    out = sum(quad(shell, lo, hi, limit=200)[0] for lo, hi in ((a, d - a), (d - a, d + a), (d + a, np.inf)))
    out /= (4 * math.pi) ** 2
    mb = 2 / (4 * math.pi * d ** 3)                             # m1.B2
    part = out / mb
    turn, pole = part + 2 * F(2, 3), part - 2 * F(1, 3)         # inside each: 2/3 of mu0 M, or -1/3
    if m:
        turn = part                                             # wrong: the lines inside left out
    seen = 1420.4 * float(F(-1, 3) / F(2, 3))                   # hydrogen, if its two magnets were pairs of poles
    whole = H / E
    germ, iron = MU0 * 0.48e6 * (50e-9) ** 2 / whole, 2.15 * 1e-12 / whole
    return near(part, -1 / 3, 1e-4) and near(turn, 1, 1e-4) and near(pole, -1, 1e-4), \
        "in m1.B2: outside %+.4f; turning charge, inside too: %+.4f; true poles in pairs: %+.4f, and hydrogen's " \
        "line would be %.0f MHz, upside down; lines through a bacterium's chain %.2f whole ones, through 1 square " \
        "micron of iron %.0f" \
        % (part, turn, pole, seen, germ, iron)


CHECKS = [n1, n2, n3, n4, n5, n6, n7, n8, n9, n10, n11, n12, n13, n14, n15, n16, n17]


def main():
    mode = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    bad = 0
    for f in CHECKS:
        name = f.__name__.upper()
        if mode == '--mutants':
            try:
                ok = f(1)[0]
            except Exception:                                   # a wrong version that breaks down is caught as well
                ok = False
            bad += bool(ok)
            print(name, "NOT CAUGHT" if ok else "caught")
        else:
            ok, msg = f()
            bad += not ok
            print("%-4s %s %s" % (name, "ok  " if ok else "FAIL", msg))
    print("%d of %d %s" % (len(CHECKS) - bad, len(CHECKS), "caught" if mode == '--mutants' else "pass"))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
