#!/usr/bin/env python3
"""check_chains_826.py: the second reader's own sums on CHAINS-826.md (item 826).  Beside CHECK-CHAINS-826.md.

  exact, tried in numbers  C1 C2 C4 C6 C9 C10        computed  C3 C5 C7 C11 C12        estimate  C8 C13
  Read from the record (imported by path, nothing written there): encode_labels.py, body_bits.py, body_now.py.
  Recalled: constants (CODATA 2022); two electrons' weight on one spot in H2, 0.016743; water's answer 1.45 A^3; W's
  moment by theory; the endless even row's second neighbour; 8 pi/3 for a ring's lines.   Assumed: Einstein's law.
  Closed here: how a share is read at position n.
Usage: --selftest (one line a check), --mutants (one wrong version a check, every one must fail).
"""
import contextlib
import io
import math
import os
import sys
from fractions import Fraction as F

sys.dont_write_bytecode = True
import numpy as np  # noqa: E402
from scipy.integrate import dblquad, quad  # noqa: E402
from scipy.special import ellipe, ellipk, gamma as Gam  # noqa: E402

REC = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
C, G, HB, E = 299792458.0, 6.6743e-11, 1.054571817e-34, 1.602176634e-19
MU0, KB, NA = 1.25663706127e-6, 1.380649e-23, 6.02214076e23
ME, MP, AL, HA = 9.1093837139e-31, 1.67262192595e-27, 7.2973525643e-3, 27.211386246


def near(x, y, tol):
    return abs(x - y) <= tol * max(abs(y), 1e-300)


def rec(name):
    for p in (os.path.join(REC, "lemmas"), REC, os.path.dirname(REC)):
        if p not in sys.path:
            sys.path.append(p)
    with contextlib.redirect_stdout(io.StringIO()):
        return __import__(name)


def loop(a, r, z):
    """a ring of radius a with one ampere: B_r, B_z over mu0/2pi"""
    q, k2 = (a + r) ** 2 + z * z, 4 * a * r / ((a + r) ** 2 + z * z)
    K, EE, d = ellipk(k2), ellipe(k2), (a - r) ** 2 + z * z
    return (z / r * (-K + (a * a + r * r + z * z) / d * EE) / np.sqrt(q),
            (K + (a * a - r * r - z * z) / d * EE) / np.sqrt(q))


def mutual(a, b, d):
    """mutual inductance of two rings on one axis, over mu0 (Maxwell)"""
    k2 = 4 * a * b / ((a + b) ** 2 + d * d)
    k = math.sqrt(k2)
    return math.sqrt(a * b) * ((2 / k - k) * ellipk(k2) - 2 / k * ellipe(k2))


def c1(m=0):
    """two rings of current: the lines' cross term over all space, ring wires and insides counted, is +M I1 I2"""
    a, b, d = 1.0, 0.7, 1.5
    g, w = np.polynomial.legendre.leggauss(60)

    def nodes(cuts):                                            # crowd the points at the wires
        x, y = [], []
        for lo, hi in zip(cuts, cuts[1:]):
            t = (g + 1) / 2
            s = t * t * (3 - 2 * t)
            x.append(lo + (hi - lo) * s)
            y.append(w / 2 * (hi - lo) * 6 * t * (1 - t))
        return np.concatenate(x), np.concatenate(y)
    R, wr = nodes([0, b, 0.85, a, 1.5, 4, 15, 60])
    Z, wz = nodes([-60, -15, -5, -1.5, -0.5, 0, 0.75, d, 2.2, 5, 15, 60])
    r, z = np.meshgrid(R, Z, indexing='ij')
    b1, b2 = loop(a, r, z), loop(b, r, z - d)
    dens = (b1[0] * b2[0] + b1[1] * b2[1]) * 2 * math.pi * r / (4 * math.pi ** 2)
    if m:                                                       # wrong: the insides of the rings left out
        dens = np.where(r < 1.05, 0, dens)
    tot = float(wr @ dens @ wz)
    far = mutual(1e-3, 1e-3, 1.0) / (math.pi * 1e-6) / (2 * math.pi * 1e-6 / (4 * math.pi))
    return near(tot, mutual(a, b, d), 3e-3) and tot > 0 and near(far, 1, 1e-4), \
        "over all space %.4f, M %.4f (over mu0 I1 I2); far apart M I1 I2 = m1.B2 to %.0e" % (
            tot, mutual(a, b, d), abs(far - 1))


def c2(m=0):
    """who pays, exact in fractions: rings on batteries, rings that hold their lines, and moments that can't change"""
    L1, L2, M, I1, I2 = F(3), F(5), F(1, 1000), F(2), F(-7)
    x = M * I1 * I2
    lines = x
    batt = -(2 if not m else 1) * x                             # each keeps its current while its count goes up by M I
    onbatt = lines + batt
    P1, P2 = L1 * I1, L2 * I2                                   # counts held, no battery: all the energy is the lines'
    held = (L2 * P1 ** 2 + L1 * P2 ** 2 - 2 * M * P1 * P2) / (2 * (L1 * L2 - M * M)) - (P1 ** 2 / L1 + P2 ** 2 / L2) / 2
    own = -2 * x
    return onbatt == -x and abs(held / -x - 1) < F(1, 100) and lines + own == -x, \
        "in M I1 I2: on batteries lines %+d, batteries %+d, all %+d; no battery, lines alone %+.4f; two electrons: " \
        "lines +1, each electron's own energy -1, all -1" % (lines / x, batt / x, onbatt / x, float(held / x))


def c3(m=0):
    """an electron needs no battery: its own energy falls by m.B (Dirac's law, lowest shell of charge Z, field B)"""
    out = []
    for Z in (1, 30, 80):
        za = Z * AL
        g = math.sqrt(1 - za * za)
        lam = za                                                # m = c = hbar = 1; g ~ r^(g-1) e^(-lam r), f = -k g
        k = (1 - g) / za
        n = (2 * lam) ** (2 * g + 1) / Gam(2 * g + 1) / (1 + k * k)
        i3 = n * k * Gam(2 * g + 2) / (2 * lam) ** (2 * g + 2)  # integral r^3 f g
        mom = 4 / 3 * i3 * (1 if not m else 0.5)                # <(r x alpha)_z>, so the shift is eB/2 times it: mu_B B
        out.append((mom, (1 + 2 * g) / 3))
    return all(near(a, b, 1e-9) for a, b in out), \
        "-<J.A> over -mu_B.B: %s; the known moment (1 + 2 root(1 - Z^2 a^2))/3: %s" % (
            ', '.join('%.6f' % a for a, _ in out), ', '.join('%.6f' % b for _, b in out))


def c4(m=0):
    """21 cm: a ring's lines 2/3 inside, a pair of poles -1/3; and a turning mouth's magnet is of the ring's kind"""
    a, top = 1.0, 400.0                                         # E + iB = -grad 1/sqrt(rho^2 + (z - ia)^2), charge 1
    g, w = np.polynomial.legendre.leggauss(400)
    s = 0.0
    for lo, hi in ((0, .02), (.02, .3), (.3, 3), (3, 30), (30, top)):
        for x, wx in zip(*np.polynomial.legendre.leggauss(60)):
            r = lo + (hi - lo) * (x + 1) / 2
            cc = np.sinh((g + 1) / 2 * math.asinh(1 / max(r, 1e-6))) * max(r, 1e-6)
            jac = np.cosh((g + 1) / 2 * math.asinh(1 / max(r, 1e-6))) * max(r, 1e-6) * math.asinh(1 / max(r, 1e-6)) / 2
            q = r - 1j * a * cc
            v = ((r * cc - 1j * a) / q ** 3).imag
            if m:
                v = np.abs(v)                                   # wrong: lines taken without their sense
            s += 2 * float((v * (r * r + cc * cc) * jac * w).sum()) * wx * (hi - lo) / 2 * 2 * math.pi
    red = 1 / (1 + ME / MP)
    a0 = HB / (ME * C * AL) / red
    mub, mun = E * HB / 2 / ME, E * HB / 2 / MP
    ring = 2 / 3 * MU0 * 2.00231930436 * mub * 5.5856946893 * mun / (math.pi * a0 ** 3) / (2 * math.pi * HB)
    return near(s, 8 * math.pi / 3, 2e-3) and near(ring, 1.4204e9, 1e-3), \
        "ring %.0f MHz (seen 1420), pairs of poles %.0f; a turning mouth: lines within it %.4f, a ring's 8 pi/3 = " \
        "%.4f, a pole pair's %.4f" % (ring / 1e6, -ring / 2e6, s, 8 * math.pi / 3, -4 * math.pi / 3)


def c5(m=0):
    """the table's moments, in the electron's unit"""
    me = 0.51099895
    mom = {'mu': 1.00116592 * me / 105.6583755, 'tau': 1.00117721 * me / 1776.93, 'W': 2 * me / 80369.2,
           'up, bare': 2 / 3 * me / 2.16, 'top': 2 / 3 * me / 172560}
    r = MP / ME
    up = (4 * 2.79284734 + -1.91304276) / 5 / r                 # what the up quark shows in proton and neutron
    seen = up if not m else mom['up, bare']
    nu = 3 * 1.1663788e-5 * me * 1e-3 * 1e-9 / (4 * math.sqrt(2) * math.pi ** 2)        # 3 e G_F m/(8 rt2 pi^2), 1 eV
    ok = near(seen, 1.0084e-3, 1e-3) and near(nu, 3.2e-19, 0.02)
    return ok, "%s; the up quark in a proton shows %.2e, %.0f times under its bare %.2f; neutrino %.2e for 1 eV" % (
        ', '.join('%s %.2e' % kv for kv in mom.items()), up, mom['up, bare'] / up, mom['up, bare'], nu)


def c6(m=0):
    """the tie between any two things, from the lines of one shaken charge; and its sign for matter that answers
    against the field"""
    f = lambda n: F(math.factorial(n), 2 ** (n + 1))
    mul = lambda p, q: [sum(p[i] * q[k - i] for i in range(len(p)) if 0 <= k - i < len(q))
                        for k in range(len(p) + len(q) - 1)]
    side, along, turn = [1, 1, 1], [2, 2], [0, 1, 1]            # (1 + x + x^2), 2(1 + x), x(1 + x), times e^-x
    pad = lambda p: p + [0] * (5 - len(p))
    ee = [2 * a + b for a, b in zip(pad(mul(side, side)), pad(mul(along, along)))]
    em = [2 * a for a in pad(mul(turn, turn))]
    EE, EM = (sum(c * f(n) for n, c in enumerate(p)) / 2 for p in (ee, em))
    be = -1 if not m else 1                                     # answers against the field: minus
    terms = [-EE * 1, -EE * be * be, EM * be, EM * be]
    return (EE, EM) == (F(23, 4), F(7, 4)) and all(t < 0 for t in terms), \
        "%s and %s; with both answers against the field the four parts are %s: all draw; with it the last two push" % (
            EE, EM, ', '.join('%+d' % (4 * t) for t in terms))


def c7(m=0):
    """how much that tie tells: two neighbours in water as swings that feel each other"""
    s = 1.45 / 2.8 ** 3
    bits = 0
    for lam in (2 * s, -s, -s):
        a, b = 1 / math.sqrt(1 - lam), 1 / math.sqrt(1 + lam)
        c = (a - b) / (a + b)
        bits += -0.5 * math.log2(1 - c * c) if not m else abs(c)
    h = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    z3 = 1.2020569031595942
    row = [(1 - 4 * math.log(2)) / 3, (1 - 16 * math.log(2) + 9 * z3) / 3]
    told = [1 - h((1 + abs(x)) / 2) for x in row]
    st = [-1 / math.log(math.tanh(x)) for x in (1, 0.1 / (KB * 310 / E))]
    return bits < 0.01 and near(told[0], .268, .01) and near(told[1], .043, .02) and near(st[1], 892, .01), \
        "one water tells %.4f bits of the next; the even row %.3f, %.3f; a file %.1f and %.0f steps" % (
            bits, *told, *st)


def c8(m=0):
    """weights: the shut pair in H2, a body's; two strong magnets, by the push of their end faces"""
    h2 = 2 * math.pi * AL ** 2 * HA * 0.016743
    body = {6: 8.0e26, 7: 7.7e25, 8: 1.58e27, 15: 1.2e25, 20: 1.5e25}
    ev = sum(n * 2 * math.pi * AL ** 2 * HA * (z - 0.5) ** 3 / (8 * math.pi) for z, n in body.items())
    kg = (ev + 2.1e27 * h2) * E / C ** 2
    face = lambda d: 4 * dblquad(lambda x, y: (1 - x) * (1 - y) / math.sqrt(x * x + y * y + d * d), 0, 1, 0, 1,
                                 epsabs=1e-5, epsrel=1e-5)[0]
    fc = {0: 2.97320, 1: face(1), 2: face(2), 3: face(3)}
    unit = 1.2 ** 2 * 1e-3 / (4 * math.pi * MU0)
    touch = 2 * unit * -(2 * fc[1] - fc[0] - fc[2])             # draw less push; middles 10 cm apart: they touch
    gap = 2 * unit * -(2 * fc[2] - fc[1] - fc[3])               # a gap of 10 cm
    mom = 1.2 / MU0 * 1e-3
    point = 4 * MU0 * mom ** 2 / (4 * math.pi * 0.1 ** 3)
    said = gap if not m else point
    return near(h2, 1.52e-4, .01) and 4e-10 < kg < 8e-10 and near(said, 46, .15), \
        "H2 %+.2e eV, %.0e of it; body %.1e kg, %.0e; magnets of a litre: point sum %.0f J, touching %.0f J, with a " \
        "gap of 10 cm %.0f J = %.0e kg" % (h2, h2 / 1.878e9, kg, kg / 70, point, touch, gap, gap / C ** 2)


def c9(m=0):
    """one charge's own lines, and their cross term with its own kind's unrest: linear, then a logarithm"""
    lam = math.sqrt(HB * C / G) / ME                            # the Planck weight in electrons, the finest place
    alone = AL / math.pi * lam
    elec = lambda M: AL / math.pi * M * math.asinh(lam / M)     # electric part, at rest, all its kind's seats taken
    chk = quad(lambda k: AL / math.pi / math.sqrt(1 + k * k), 0, 50)[0]
    full = AL / 2 / math.pi * quad(lambda x: (2 - x) * (2 * math.log(lam) + math.log(x) - 2 * math.log(1 - x)), 0, 1)[0]
    run = 1 / (1 - 2 * AL / 3 / math.pi * math.log(lam))
    ordr = 1 - run ** -2.25
    heavy = elec(2.04e21) / (AL / math.pi * lam) if not m else elec(1.0) / (AL / math.pi * lam)
    ok = near(chk, AL / math.pi * math.asinh(50), 1e-9) and near(full, .180, .01) and .16 < ordr < .18 and \
        heavy > 0.2 and near(elec(2.0) / elec(1.0), 2 * math.asinh(lam / 2) / math.asinh(lam), 1e-9)
    return ok, "to the Planck length: alone %.1e electrons; with the cross term %.3f, electric part %.3f; steps of " \
        "every order %.3f; a charge as heavy as the throat keeps %.0f in 100 of its lines" % (
            alone, full, elec(1.0), ordr, 100 * heavy)


def place(Z, bonds, seed):
    """atoms in space: each one's bonds point to the corners of a pyramid of four; tried until none come too near"""
    rng = np.random.default_rng(seed)
    corner = np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1.0]]) / math.sqrt(3)
    nb = [[] for _ in Z]
    for a, b in bonds:
        nb[a].append(b)
        nb[b].append(a)
    while True:
        x, todo = {0: np.zeros(3)}, [0]
        while todo:
            v = todo.pop()
            q = np.linalg.qr(rng.normal(size=(3, 3)))[0]
            q *= np.linalg.det(q)
            dirs = corner @ q
            old = [u for u in nb[v] if u in x]
            if old:                                             # turn one corner onto the bond already there
                t = x[old[0]] - x[v]
                s, c = np.cross(dirs[0], t), dirs[0] @ t
                K = np.array([[0, -s[2], s[1]], [s[2], 0, -s[0]], [-s[1], s[0], 0]])
                dirs = dirs @ (np.eye(3) + K + K @ K / (1 + c)).T
            free = list(dirs[1:] if old else dirs)
            for u in nb[v]:
                if u not in x:
                    x[u] = x[v] + free.pop(0)
                    todo.append(u)
        x = np.array([x[i] for i in range(len(Z))])
        d = np.linalg.norm(x[:, None] - x[None], axis=2)
        if d[np.triu_indices(len(Z), 1)].min() > 0.99 and (d < 1.1).sum() - len(Z) == 2 * len(bonds):
            return x


def look(Z, x):
    """from the places alone: which are bonded, and for each atom of four bonds the sense of its neighbours"""
    d = np.linalg.norm(x[:, None] - x[None], axis=2)
    n = len(Z)
    bonds = [(i, j) for i in range(n) for j in range(i + 1, n) if d[i, j] < 1.1]
    o4 = {}
    for v in range(n):
        q = [u for u in range(n) if u != v and d[u, v] < 1.1]
        if len(q) == 4:
            left = np.linalg.det(np.array([x[q[0]] - x[v], x[q[1]] - x[v], x[q[2]] - x[v]])) > 0
            o4[v] = tuple(q) if left else (q[1], q[0], q[2], q[3])
    return bonds, o4


def hand_code(enc, Z, bonds, order4, m=0):
    """ENCODE's own code with one sign for each atom of four bonds: the sense of its neighbours in the code's order.
    order4: {atom: its four neighbours, so that the first three run left about the fourth}"""
    adj = [set() for _ in Z]
    for a, b in bonds:
        adj[a].add(b)
        adj[b].add(a)
    best = None
    for leaf in enc._leaves(Z, adj, list(Z)):
        order = sorted(range(len(Z)), key=lambda v: leaf[v])
        pos = {v: k for k, v in enumerate(order)}
        s = ""
        for v in order:
            if v in order4:
                p = [pos[u] for u in order4[v]]
                odd = sum(p[i] > p[j] for i in range(4) for j in range(i + 1, 4)) % 2
                s += str(odd) if not m else "0"                 # wrong: the sense left out
        c = enc._code_for(Z, adj, order) + s
        best = c if best is None or c < best else best
    return best


def c10(m=0):
    """left and right: ENCODE's code and body_bits' code can't tell them; with one sign an atom they can"""
    enc, bb = rec("encode_labels"), rec("body_bits")
    turn = np.array([1, 1, -1.0])
    # alanine: N, CA, C, O, OH, CB, then hydrogens; glycine; bonds only say how to put them in space
    al = ([7, 6, 6, 8, 8, 6] + [1] * 7, [(0, 1), (1, 2), (2, 3), (2, 4), (1, 5), (0, 6), (0, 7), (1, 8), (4, 9), (5, 10),
                                         (5, 11), (5, 12)])
    gl = ([7, 6, 6, 8, 8] + [1] * 5, [(0, 1), (1, 2), (2, 3), (2, 4), (0, 5), (0, 6), (1, 7), (1, 8), (4, 9)])
    old, new = {}, {}
    for name, (Z, b) in (("al", al), ("gl", gl)):
        x = place(Z, b, 826)
        for side, y in (("left", x), ("right", x * turn)):
            bonds, o4 = look(Z, y)
            old[name, side] = enc.encode_body(Z, bonds), bb.mol_code(Z, bonds)
            new[name, side] = hand_code(enc, Z, bonds, o4, m)
    blind = all(old[k, "left"] == old[k, "right"] for k in ("al", "gl"))
    # tartaric acid: C0 C1 C2 C3; O4 O5 on C0, O6 on C1, O7 on C2, O8 O9 on C3; H10 H11 on C1 C2, H12.. on O5 O6 O7 O9
    ta = ([6] * 4 + [8] * 6 + [1] * 6, [(0, 1), (1, 2), (2, 3), (0, 4), (0, 5), (1, 6), (2, 7), (3, 8), (3, 9), (1, 10),
                                        (2, 11), (5, 12), (6, 13), (7, 14), (9, 15)])
    p, q = (0, 2, 6, 10), (3, 1, 7, 11)
    sw = lambda t: (t[1], t[0], t[2], t[3])
    forms = [{1: p, 2: q}, {1: sw(p), 2: sw(q)}, {1: p, 2: sw(q)}, {1: sw(p), 2: q}]
    tc = [hand_code(enc, *ta, f, m) for f in forms]
    # listed in another order the code is the same, and the old part is read back as before
    x = place(*al, 826)
    perm = np.random.default_rng(1).permutation(13)
    bonds, o4 = look([al[0][i] for i in perm], x[perm])
    same = hand_code(enc, [al[0][i] for i in perm], bonds, o4, m) == new["al", "left"]
    base = len(old["al", "left"][0])
    back = sorted(enc.decode_body(new["al", "left"][:base])[0]) == sorted(al[0])
    ok = blind and new["al", "left"] != new["al", "right"] and new["gl", "left"] == new["gl", "right"] \
        and len(set(tc)) == 3 and tc[2] == tc[3] and same and back
    return ok, "alanine, from its places: %d bits (ENCODE), %d (the list), left and right alike: %s; with signs " \
        "%d bits, " \
        "unlike; glycine one code; tartaric acid's four ways %d codes; the list's order doesn't matter: %s" % (
            base, len(old["al", "left"][1]), blind, len(new["al", "left"]), len(set(tc)), same)


def c11(m=0):
    """how many bits the hands take, and where a figure could move"""
    N, units, water = 2.5e28, 5.7e25, 1.4e27
    h = lambda p: -p * math.log2(p) - (1 - p) * math.log2(1 - p)
    kinds = 3e5 * 450 + 6.4e9 * 2 * 3 + 1e5 * 5                 # proteins, the genome's sugars, small kinds, one by one
    odd = units * h(0.002)                                      # units turned over by age, 0.2 in 100, where they sit
    each = 0.93 * units
    p4, p3 = .875 ** 4, 4 * .875 ** 3 * .125
    w = water * (p4 + p3) * (1 if not m else 20)                # wrong: 20 bits a water
    return kinds < 1e11 and odd / N < 1e-4 and w / N < 0.06, \
        "at least 1 (a whole body and its mirror image); by kinds %.0e; units that age turned %.0e, %.0e of N; every " \
        "unit by itself %.0e, %.1f in 100; water's own hands at most %.1e, %.1f in 100" % (
            kinds, odd, odd / N, each, 100 * each / N, w, 100 * w / N)


def c12(m=0):
    """what the nuclei's spins would cost, by the record's own functions"""
    bb, bn = rec("body_bits"), rec("body_now")
    body, _ = {'H': 4.2e27, 'N': 7.7e25, 'P': 1.2e25}, 0
    spins = body['H'] + math.log2(3) * body['N'] + body['P']
    n0 = 2.5e28
    n1 = n0 + spins * (1 if not m else 0)
    t0, t1 = bb.trip(n0), bb.trip(n1)
    q0, q1 = bn.charges(n0)["n"][1], bn.charges(n1)["n"][1]
    x = n1 / n0
    r = [t1["rh"][0] / t0["rh"][0], t1["E"][0] / t0["E"][0], t1["write"][0] / t0["write"][0], q1 / q0]
    ok = near(x, 1.1734, 1e-3) and near(r[0], x ** (1 / 3), 1e-6) and near(r[1], x ** (2 / 3), 1e-6) \
        and near(r[2], x ** (4 / 3), 1e-6) and 1.05 < r[3] < 1.06
    return ok, "%.2e bits; N x %.3f; hole x %.3f (%.2e, %.2e m); energy x %.3f (%.2e, %.2e J); write x %.3f; charges " \
        "%.0f to %.0f" % (spins, x, r[0], *t1["rh"], r[1], *t1["E"], r[2], q0, q1)


def c13(m=0):
    """time run backward: a spin is turned over, as a speed is; a pair's likeness, a place and a hand are not"""
    rng = np.random.default_rng(826)
    s = [np.array([[0, 1], [1, 0]]), np.array([[0, -1j], [1j, 0]]), np.array([[1, 0], [0, -1]])]
    one = np.eye(2)
    v = rng.normal(size=4) + 1j * rng.normal(size=4)
    v /= np.linalg.norm(v)
    T = 1j * s[1]
    w = np.kron(T, T) @ (np.conj(v) if not m else v)            # wrong: time's turn without the conjugate
    val = lambda u, op: float((np.conj(u) @ op @ u).real)
    up = [[val(u, np.kron(a, one)) for a in s] for u in (v, w)]
    pair = [val(u, sum(np.kron(a, a) for a in s)) for u in (v, w)]
    ok = np.allclose(up[0], [-a for a in up[1]]) and near(pair[0], pair[1], 1e-9)
    return ok, "a spin %s becomes %s; the pair's likeness %+.4f stays %+.4f; water's lie is gone some %.0e " \
        "times sooner " \
        "than a spin in the brain, and 706 has it in" % (
            ['%+.2f' % a for a in up[0]], ['%+.2f' % a for a in up[1]], *pair, 0.1 / 2e-12)


CHECKS = [c1, c2, c3, c4, c5, c6, c7, c8, c9, c10, c11, c12, c13]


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
