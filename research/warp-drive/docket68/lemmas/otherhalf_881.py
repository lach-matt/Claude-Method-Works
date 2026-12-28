#!/usr/bin/env python3
"""otherhalf_881.py (item 881, the sum): c(n) as the other half of our own lines.  Own code, stdlib only.

  h1  exact     closed lines cut every moment as often up as down, by turns along the line; open ones; many lines;
                which piece belongs to which line is no fact; each side may choose its own moment
  h2  exact     what is counted for good, by known law and with each thing that might break it (ranks, whole fractions)
  h3  exact     the count's own sums come to nought with the neutrinos' unseen hands, are 3 out without them
  h4  exact*    the hot start's rule: heavies 28/79 of the count, lights -51/79 (*its balance is recalled)
  h5  computed  today's amounts: heavies, light, disorder; how small an excess of neutrinos would close our sky at home
  h6  computed  a symmetrical start on one plane: warmth and age when what is needed must be parted; along or across
  h7  computed  how many hands must be sorted, what chance alone gives, whether hand and neutrino even out again
  h8  computed  a twin beside us: heat, warmth allowed, weight as a share of dark matter, against READ limits
  h9  computed  one hole at the start (BIRTH-730's law): when we came out, how hot; the least extra heat a plane bears
  h10 exact     the still clock of such a hole runs up on one side and down on the other; its swap is MIRROR's map
  h11 exact     charge: each plane's own sum is nought, a shared hole or not; a tube for light joins the two sums
  h12 computed  bits shared at the start, a body's worth; what a touched part keeps (exact mean over all stirrings)
  h13 exact     8 regions, 12 with the sign: the sign counts only where a plane is
  h14 computed  fast growth after the parting; ground at a like spot by chance; patches that match
  h15 exact     a line's cuts by turns are M's 877: one bit, all steps "unlike"
READ in the record: BIRTH-730 (H1 to H3), WEIGHT-853 and its check (5.36; 0.107; 0.63; 4 to 8; 2 to 5; disc 0.10, 0.26),
  BORN-675, 6 (no start over 10 TeV), WRITE-877 (N, a body's 4.2e28 heavies).
Usage: otherhalf_881.py [--selftest] [--mutants] [--tsv]
"""
import os
import math
import random
import sys
from fractions import Fraction as F

HBAR, GN, C0, KB, EV = 1.054571817e-34, 6.67430e-11, 2.99792458e8, 1.380649e-23, 1.602176634e-19
ELLS = (0.667e-9, 10.607e-6)
MPL = math.sqrt(HBAR * C0 / GN) * C0**2 / EV * 1e-9                    # GeV
MP, MSUN, MEARTHV = 0.9389, 1.989e30, 1.083e21                        # GeV (mean heavy); kg; m^3
Z3, PI = 1.2020569031595942, math.pi
T0 = 2.7255 * KB / EV                                                 # eV
OBH2, NBODY, NREADME = 0.0224, 4.2e28, 2.5e28
SKY = 4 / 3 * PI * (46.3e9 * 9.4607e15)**3                            # m^3, the sky we see today
MUT = None


# ------------------------------------------------------------------ h1 lines
def cuts(line, level):
    """ups and downs of a polygon of whole heights at a half-odd level, in order along the line"""
    out = []
    for a, b in zip(line, line[1:]):
        if (a - level) * (b - level) < 0:
            out.append(1 if b > a else -1)
    return out


def h1():
    rng, ok = random.Random(881), True
    for _ in range(400):
        pts = [rng.randint(-9, 9) for _ in range(rng.randint(4, 40))]
        loop = pts + ([pts[0]] if MUT != 'open' else [30])
        for lev in range(-9, 9):
            c = cuts(loop, lev + 0.5)
            ok &= sum(c) == 0 and all(x != y for x, y in zip(c, c[1:]))
    start, end = -10, 10
    kinds = {}
    for name, a, b in (('start to end', start, end), ('end to start', end, start), ('start to start', start, start),
                       ('end to end', end, end)):
        s = set()
        for _ in range(100):
            ln = [a] + [rng.randint(-9, 9) for _ in range(rng.randint(2, 30))] + [b]
            s |= {sum(cuts(ln, lev + 0.5)) for lev in range(-9, 9)}
        kinds[name] = s
    ok &= kinds == {'start to end': {1}, 'end to start': {-1}, 'start to start': {0}, 'end to end': {0}}
    # two loops that meet at one height: swapping partners there makes one loop, and no cut changes
    a, b = [0, 5, -3, 0], [0, -7, 4, 0]
    one = a[:-1] + b
    ok &= all(sorted(cuts(a, l + .5) + cuts(b, l + .5)) == sorted(cuts(one, l + .5)) for l in range(-8, 8))
    # a loop through two worlds: ours above the start (level > 0), theirs also reckoned upward from it.  Any moment of
    # ours beside any moment of theirs: the sum is nought
    for _ in range(200):
        up = [0] + [rng.randint(1, 9) for _ in range(9)] + [12]         # ours: from the start on, for good
        th = [12] + [rng.randint(1, 9) for _ in range(9)] + [0]         # theirs: the same line comes down to the start
        for l1 in range(0, 11):
            for l2 in (0, 5, 10):
                ok &= sum(cuts(up, l1 + .5)) + sum(cuts(th, l2 + .5)) == 0
    return ok, kinds


# ------------------------------------------------------------------ h2 what is counted
NAMES = ['u', 'c', 't', 'd', 's', 'b', 'nu_e', 'nu_m', 'nu_t', 'e', 'm', 'tau', 'W+']


def vec(**k):
    v = [F(0)] * 13
    for n, x in k.items():
        v[NAMES.index({'W': 'W+'}.get(n, n))] = F(x)
    return v


def rank(rows):
    m, r = [list(x) for x in rows], 0
    for c in range(13):
        p = next((i for i in range(r, len(m)) if m[i][c] != 0), None)
        if p is None:
            continue
        m[r], m[p] = m[p], m[r]
        m[r] = [x / m[r][c] for x in m[r]]
        for i in range(len(m)):
            if i != r and m[i][c] != 0:
                q = m[i][c]
                m[i] = [x - q * y for x, y in zip(m[i], m[r])]
        r += 1
    return r


CH = {'charge': [F(2, 3)] * 3 + [F(-1, 3)] * 3 + [F(0)] * 3 + [F(-1)] * 3 + [F(1)],
      'heavies': [F(1, 3)] * 6 + [F(0)] * 7, 'lights': [F(0)] * 6 + [F(1)] * 6 + [F(0)]}
CH['count'] = [a - b for a, b in zip(CH['heavies'], CH['lights'])]


def h2():
    ups, dns, nus, els = NAMES[:3], NAMES[3:6], NAMES[6:9], NAMES[9:12]
    quarks = [vec(**{u: 1, d: -1, 'W': -1}) for u in ups for d in dns]
    own = [vec(**{n: 1, e: -1, 'W': -1}) for n, e in zip(nus, els)]
    mix = [vec(**{n: 1, e: -1, 'W': -1}) for n in nus for e in els]
    hot = [vec(u=2, d=1, e=1, c=2, s=1, m=1, t=2, b=1, tau=1)]          # nine quarks and three lights from nothing
    selfopp = [vec(nu_e=2)]                                             # two neutrino lines run into each other
    pdec = [vec(u=-2, d=-1, e=-1)]                                      # proton to opposite electron and light
    nnbar = [vec(u=-2, d=-4)]                                           # neutron to its opposite
    if MUT == 'hot':
        hot = [vec(u=2, d=1, e=1)] + [vec(c=2, s=1)]
    cases = {'known, neutrinos keep family': quarks + own, 'known, as measured': quarks + mix,
             '+ hot rule': quarks + mix + hot, '+ neutrino its own opposite': quarks + mix + selfopp,
             '+ hot rule + own opposite': quarks + mix + hot + selfopp, '+ proton falls apart': quarks + mix + pdec,
             '+ neutron turns to opposite': quarks + mix + nnbar}
    out = {}
    for k, rows in cases.items():
        kept = [n for n, q in CH.items() if all(sum(a * b for a, b in zip(q, r)) == 0 for r in rows)]
        out[k] = (13 - rank(rows), kept)
    want = {'known, neutrinos keep family': 5, 'known, as measured': 3, '+ hot rule': 2,
            '+ neutrino its own opposite': 2,
            '+ hot rule + own opposite': 1, '+ proton falls apart': 2, '+ neutron turns to opposite': 2}
    ok = all(out[k][0] == want[k] for k in want)
    ok &= out['+ hot rule'][1] == ['charge', 'count'] and out['+ hot rule + own opposite'][1] == ['charge']
    ok &= out['+ neutrino its own opposite'][1] == ['charge', 'heavies'] and 'count' in out['+ proton falls apart'][1]
    return ok, out


def h3():
    fam = [(6, F(1, 3)), (3, F(-1, 3)), (3, F(-1, 3)), (2, F(-1)), (1, F(1))]
    hand = [(1, F(1))] if MUT != 'nohand' else []
    s = lambda L, p: 3 * sum(n * q**p for n, q in L)
    # if the count has a light of its own that runs through the bulk: what its lines weigh from plane to plane, over our
    # matter, at 1.6e-13 of gravity's pull (READ, FORCE-702, 7) and 79/28 of the count a heavy; the size only (estimate)
    rho = h5()[1]['nb'] * MP * 1e9 * EV / C0**2
    cost = [2 * PI * 1.6e-13 * (79 / 28)**2 * GN * rho * l**2 / C0**2 for l in ELLS]
    ok = s(fam + hand, 1) == 0 and s(fam + hand, 3) == 0 and s(fam, 1) == -3 and s(fam, 3) == -3
    return ok and max(cost) < 1e-60, (s(fam, 1), s(fam, 3), cost)


def h4():
    """balance above the weak force's change: unknowns Q,u,d,L,e,H (chemical heights); all taken from Q, H by the ties"""
    nf, nh = 3, 1
    # u = Q + H, d = Q - H, e = L - H; hot rule 3Q + L = 0; charge of the weak light nought fixes H
    L = F(-3)                                                           # in units of Q
    # Y = nf*(Q + 2u - d - L - e) + 2 nh H = 0   (weights: 6*1/6, 3*2/3, 3*(-1/3), 2*(-1/2), -1; Higgs twice)
    # with u = 1+H, d = 1-H, e = L-H:  nf*(1 + 2+2H - 1 + H - L - L + H) + 2 nh H = 0
    if MUT == 'rule':
        L = F(-1)
    H = F(-nf * (2 - 2 * L), 4 * nf + 2 * nh)
    u, d, e = 1 + H, 1 - H, L - H
    B = nf * (2 + u + d)
    Lt = nf * (2 * L + e)
    b, l = B / (B - Lt), Lt / (B - Lt)
    return (b, l) == (F(28, 79), F(-51, 79)), (b, l)


# ------------------------------------------------------------------ amounts
def today():
    k3 = (T0 * EV / (HBAR * C0))**3
    ng = 2 * Z3 / PI**2 * k3
    nb = OBH2 * 3 * (1e5 / 3.0856776e22)**2 / (8 * PI * GN) / (MP * 1e9 * EV / C0**2)
    s = 2 * PI**2 / 45 * 3.909 * k3
    return nb, ng, s


def h5():
    nb, ng, s = today()
    nnu = 3 * 3 / 11 * ng                                               # neutrinos and opposites, three kinds
    prot = 1 - 0.2454 / 2                                               # protons per heavy, helium a quarter by weight
    lights = prot * nb / nnu                                            # opposites over: lights come to nought
    count = (1 - prot) * nb / nnu                                       # neutrinos over: the count comes to nought
    b, l = h4()[1]
    ours = float(-l / b) + prot                                         # opposites over, per heavy, by the hot rule
    limit = PI**2 / (9 * Z3) * 0.05                                     # chemical height under 0.05 (recalled)
    if MUT == 'eta':
        nb *= 100
    ok = 5.9e-10 < nb / ng < 6.3e-10 and 8.4e-11 < nb / s < 9.0e-11 and 5e-10 < lights < 8e-10
    return ok, dict(nb=nb, ng=ng, s=s, eta=nb / ng, bs=nb / s, nnu=nnu, lights=lights, count=count, over=ours,
                    over_share=ours * nb / nnu, prot=prot, limit=limit, sky=nb * SKY)


def gstar(t):
    """energy and disorder count of the known kinds between 5 and 100 MeV: light, electrons, neutrinos, some muons"""
    x = 105.66 / t
    mu = 4 * 7 / 8 * min(1.0, 0.5 * x**2.5 * math.exp(-x)) if x > 1 else 3.5
    return 10.75 + mu


def h6():
    bs = h5()[1]['bs']

    def rel(t):                                                         # nucleons of one sign over disorder, at t MeV
        n = 4 * (MP * 1e3 * t / (2 * PI))**1.5 * math.exp(-MP * 1e3 / t)
        return n / (2 * PI**2 / 45 * gstar(t) * t**3)
    lo, hi = 10.0, 100.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if rel(mid) < bs else (lo, mid)
    t = lo if MUT != 'warm' else lo * 3
    age = 2.42 / math.sqrt(gstar(t)) / t**2                              # s
    s = 2 * PI**2 / 45 * gstar(t) * (t * 1e6 * EV / (HBAR * C0))**3
    reach = 2 * C0 * age
    suns = bs * s * 4 / 3 * PI * reach**3 * MP * 1e9 * EV / C0**2 / MSUN
    cross = [l / C0 for l in ELLS]
    return 36 < t < 44 and 1e-8 < suns < 1e-6 and max(cross) < 1e-9 * age, dict(t=t, age=age, suns=suns, cross=cross,
                                                                               ratio=[age / c for c in cross])


def h7():
    a = h5()[1]
    x = a['bs'] * 79 / 28                                               # the count that must come over, per disorder
    hand = 0.75 * Z3 / PI**2 / (2 * PI**2 / 45 * 106.75)                # one kind of hand, one sign, full
    if MUT == 'hands':
        hand *= 1e-4
    one, three = x / (2 * hand), x / (6 * hand)                         # sorted share of hands and opposites
    total = 6 * hand * a['s'] * SKY
    need = x * a['s'] * SKY
    # would neutrino and hand even out again before the hot rule stops?  rate 0.01 y^2 T (recalled) against the growth
    most = math.sqrt(1.66 * math.sqrt(106.75) * 130 / MPL / 0.01)
    tie = 0.05e-9 / 174.1
    return 1e-8 < three < 1e-7 and tie < 1e-3 * most, dict(
        most=most, tie=tie, x=x, hand=hand, one=one, three=three, total=total, need=need,
                                     short=need / math.sqrt(total), noise_n=(1 / three)**2)


def h8():
    per = 7 / 8 * (4 / 11)**(4 / 3)
    kinds = 1 / per + 3.044                                             # a twin's light and neutrinos, in kinds
    warm = (0.107 / kinds)**0.25
    if MUT == 'twin':
        kinds = 0.1
    share = 1 / 5.36
    return 7.3 < kinds < 7.6 and 0.33 < warm < 0.36, dict(
        kinds=kinds, over=kinds / 0.107, warm=warm, grains=warm**3, matter=1 / warm**3, share=share,
        best=(share / 0.08, share / 0.04), likely=(share / 0.05, share / 0.02), stars=1 / 0.63,
        disc=(1 / 0.26, 1 / 0.10))


def face(dn, ell):
    """BIRTH-730's law, own code: energy over push at the face, warmth in TeV, age in s"""
    per = dn * 7 / 8 * (4 / 11)**(4 / 3)
    early = per / (106.75 / 2 * (3.909 / 106.75)**(4 / 3))
    eps = 1 / (2 * early)
    sigma = 3 * C0**4 / (4 * PI * GN * ell**2)
    gev4 = 1e9 * EV / (HBAR * C0 / (1e9 * EV))**3
    t = (eps * sigma / gev4 / (PI**2 / 30 * 106.75))**0.25 / 1e3
    n, tau = 20000, 0.0
    for i in range(n):
        x = (i + 0.5) / n
        tau += 1 / (x * math.sqrt((1 + eps / x**4)**2 - 1 + 1 / x**4)) / n
    return eps, t, tau * ell / C0


def h9():
    a = {dn: [face(dn, l) for l in ELLS] for dn in (0.3, 0.17, 0.107, 0.05)}
    # what our plane bears, as warmth over the fourth root of its push: 1 (BIRTH-730, 0.5), or BORN-675's 10 TeV at the
    # largest l.  Both warmth at the face and the push's root go as l^(-1/2), so the least extra heat is one for all l
    gev4 = 1e9 * EV / (HBAR * C0 / (1e9 * EV))**3
    root = [(3 * C0**4 / (4 * PI * GN * l**2) / gev4)**0.25 / 1e3 for l in ELLS]
    bear = (1.0, 10 / root[1]) if MUT != 'poles' else (9.0, 9.0)
    rel = [a[0.107][i][1] / root[i] for i in (0, 1)]
    dnmin = [0.107 * (rel[1] / b)**4 for b in bear]
    ok = abs(a[0.3][0][1] / 806 - 1) < 0.02 and abs(a[0.3][1][1] / 6.4 - 1) < 0.02 and abs(rel[0] - rel[1]) < 1e-9
    ok &= 0.035 < dnmin[0] < dnmin[1] < 0.06
    ok &= abs(a[0.3][0][2] / 1.1e-19 - 1) < 0.1
    # the hot rule stops at some 130 GeV (recalled): age then, by the plain law
    stop = 2.42e-6 / math.sqrt(106.75) / 130**2                       # s; 130 GeV
    reach = C0 * ELLS[1] / C0 / (1 + a[0.107][1][0])                    # light's reach at the face, m
    grow = a[0.107][1][1] * 1e12 / T0 * (106.75 / 3.909)**(1 / 3)
    patch = reach * grow
    return ok, dict(a=a, root=root, rel=rel, dnmin=dnmin, stop=stop, patch=patch,
                    patchkg=4 / 3 * PI * patch**3 * today()[0] * MP * 1e9 * EV / C0**2)


def h10():
    ok = True
    rng = random.Random(5)
    for _ in range(200):
        x, y = rng.uniform(.1, 9), rng.uniform(.1, 9)
        up = lambda U, V: (V - U) / 2                                   # rate of T = (U+V)/2 along the still clock
        if MUT == 'clock':
            up = lambda U, V: abs(V - U) / 2
        ours, theirs = (-x, y), (x, -y)                                 # U < 0 < V here; the swap (U,V) -> (-U,-V)
        ok &= up(*ours) > 0 and up(*theirs) < 0 and abs(up(*ours) + up(*theirs)) < 1e-12
        ok &= (ours[0] * ours[1] < 0) and (theirs[0] * theirs[1] < 0)   # both outside
    return ok, None


def h11():
    """closed planes as nets of lines of force: charge at a knot = what flows out.  Knot 0 of each is the hole's rim."""
    rng, ok, seen = random.Random(11), True, False
    for _ in range(200):
        n = 12
        q = [[0] * n, [0] * n]
        for p in (0, 1):
            for i in range(n):
                for j in range(i):
                    f = rng.randint(-5, 5)
                    q[p][i] += f
                    q[p][j] -= f
        if MUT == 'leak':
            q[0][0] += 1
        ok &= sum(q[0]) == 0 and sum(q[1]) == 0                         # light held to its plane: each nought by itself
        f = rng.randint(1, 5)                                           # a tube through which light runs too
        q[0][0] += f
        q[1][0] -= f
        ok &= sum(q[0]) + sum(q[1]) == 0
        seen |= sum(q[0]) != 0
    # one electron dragged over: its lines leave our plane as one string and end on it there.  Ours reads the string's
    # near end, -1 as before; theirs reads the electron and the string's far end, -1 + 1
    ours, theirs = -1, -1 + 1
    ok &= (ours, theirs) == (-1, 0)
    # the string's price (estimate): the square of the push's root, over a gap of two radii of the README's hole
    root = h9()[1]['root']
    cost = [(a * 1e3)**2 * 2 * r0 / (HBAR * C0 / (1e9 * EV)) for a, r0 in zip(root, (8.489e-18, 2.135e-16))]
    return ok and seen, dict(string_GeV=cost, string_J=[c * 1e9 * EV for c in cost])


def purity_mean(da, db, r):
    """a pure state shared by R (r even ways) and AB, then AB stirred in every way alike: mean purity of A with R"""
    d = da * db
    a = F(da * db * db - da, d * d - 1)
    b = F(da * da * db - db, d * d - 1)
    return a / r + b


def stirred(da, db, r, rng, runs):
    d, tot = da * db, 0.0
    for _ in range(runs):
        cols = []
        for _ in range(r):
            v = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(d)]
            for c in cols:
                z = sum(x.conjugate() * y for x, y in zip(c, v))
                v = [y - z * x for x, y in zip(c, v)]
            nrm = math.sqrt(sum(abs(x)**2 for x in v))
            cols.append([x / nrm for x in v])
        # rho_AR = (1/r) sum_b  c_k(a,b) c_l*(a',b)
        idx = [(k, a) for k in range(r) for a in range(da)]
        p = 0.0
        for k, a in idx:
            for l, a2 in idx:
                z = sum(cols[k][a * db + b] * cols[l][a2 * db + b].conjugate() for b in range(db)) / r
                p += abs(z)**2
        tot += p
    return tot / runs


def h12():
    per = (7 / 8 * 2 * PI**2 / 45) / (0.75 * Z3 / PI**2) / math.log(2)   # bits of disorder a grain of a full hot sea
    net = 79 / 28 * per
    a = h7()[1]
    allh = 6 * a['hand'] / h5()[1]['bs'] * per / 2                      # hands on our side, every pair, per heavy
    body = NBODY * net
    if MUT == 'bits':
        per, body = per / 1e3, body / 1e3
    rng = random.Random(3)
    mc = stirred(2, 4, 2, rng, 1500)
    ex = float(purity_mean(2, 4, 2))
    # what is left over nothing shared, in powers of two: S_A + S_R - S_B (deduced from the exact mean)
    test = purity_mean(4, 4096, 16) * 4 * 16 - 1
    log2left = math.log2(float(test))
    skybits = today()[2] / math.log(2) * SKY
    shared = h5()[1]['sky'] * net
    tie = 0.5 * math.log2(2 * PI * math.e * a['total'])
    ok = 5.9 < per < 6.2 and abs(mc / ex - 1) < 0.03 and abs(log2left - (2 + 4 - 12)) < 1 and body > NREADME
    return ok, dict(per=per, net=net, body=body, times=body / NREADME, allh=allh, mc=mc, exact=ex, log2left=log2left,
                    skybits=skybits, shared=shared, tie=tie)


def h13():
    regs = [(plane, walls) for plane in (0, 1) for walls in range(4)]
    signed = [r for r in regs if r[0] or MUT == 'sign']
    return len(regs) == 8 and len(regs) + len(signed) == 12, (len(regs), len(signed))


def h14():
    thin = 3 * 60 / math.log(10) if MUT != 'slow' else 1.0
    stars = 1e9 / (3.0856776e22)**3                                     # a m^3; recalled, round
    return thin > 70, dict(thin=thin, ground=stars * MEARTHV)


def h15():
    ok = True
    for n in (2, 5, 9):
        seqs = [tuple(s * (-1)**i for i in range(n)) for s in (1, -1)]
        steps = {tuple(a == b for a, b in zip(q, q[1:])) for q in seqs}
        if MUT == 'steps':
            seqs.append((1,) * n)
        ok &= len(seqs) == 2 and steps == {(False,) * (n - 1)}
    return ok, None


CHECKS = [h1, h2, h3, h4, h5, h6, h7, h8, h9, h10, h11, h12, h13, h14, h15]
MUTANTS = dict(open=h1, hot=h2, nohand=h3, rule=h4, eta=h5, warm=h6, hands=h7, twin=h8, poles=h9, clock=h10, leak=h11,
               bits=h12, sign=h13, slow=h14, steps=h15)


def tsv():
    o5, o6, o7, o8, o9, o11, o12, o14 = (f()[1] for f in (h5, h6, h7, h8, h9, h11, h12, h14))
    e = lambda x: '%.3g' % x
    rows = [('what', 'smallest l', 'largest l', 'unit', 'how sure', 'check')]
    one = lambda w, x, u, s, c: rows.append((w, e(x), e(x), u, s, c))
    for k, (n, kept) in h2()[1].items():
        rows.append(('kept for good: ' + k, str(n), str(n), 'sums: ' + ', '.join(kept),
                     'exact, given the changes listed', 'h2'))
    b, l = h4()[1]
    rows.append(('heavies; lights, after the hot rule', str(b), str(l), 'of the count', 'exact on its balance', 'h4'))
    one('heavies a cubic metre today', o5['nb'], '1/m3', 'computed, 0.0224 recalled', 'h5')
    one('heavies a grain of light', o5['eta'], '', 'computed', 'h5')
    one('heavies in the sky we see', o5['sky'], '', 'computed', 'h5')
    one('neutrinos over that close the lights at home', o5['lights'], 'of all neutrinos', 'computed', 'h5')
    one('neutrinos over that close the count at home', o5['count'], 'of all neutrinos', 'computed', 'h5')
    one('what the sky lets be over', o5['limit'], 'of all neutrinos', 'recalled limit', 'h5')
    one('opposite neutrinos over a heavy, by the hot rule', o5['over'], '', 'computed', 'h5')
    one('warmth when a symmetrical start has too few left', o6['t'], 'MeV', 'computed', 'h6')
    one('age then', o6['age'], 's', 'computed', 'h6')
    one('heavies within reach of light then', o6['suns'], 'Suns', 'computed', 'h6')
    rows.append(('light across one l', e(o6['cross'][0]), e(o6['cross'][1]), 's', 'exact', 'h6'))
    one('hands sorted, three kinds', o7['three'], 'of all', 'computed', 'h7')
    one('hands sorted, one kind', o7['one'], 'of all', 'computed', 'h7')
    one('tie of a neutrino of 0.05 eV', o7['tie'], '', 'exact, by the plain law', 'h7')
    one('the most that keeps neutrino and hand apart to 130 GeV', o7['most'], '', 'estimate, rate recalled', 'h7')
    one('chance alone falls short by', o7['short'], 'times', 'estimate', 'h7')
    one('a twin as warm: extra heat', o8['kinds'], 'kinds of neutrino', 'computed', 'h8')
    one('warmth allowed, 95 in 100', o8['warm'], 'of ours', 'computed on a READ limit 0.107', 'h8')
    one('its heavies a grain of light', o8['matter'], 'times ours, or more', 'computed', 'h8')
    one('a twin in matter weighs', o8['share'], 'of the dark matter', 'exact on 5.36 (READ)', 'h8')
    rows.append(('over what may be there', e(o8['best'][0]), e(o8['likely'][1]), 'times (from, to)',
                 'on READ limits', 'h8'))
    for dn in (0.17, 0.107, 0.05):
        a = o9['a'][dn]
        rows.append(('out of the common hole, extra heat %g: warmth' % dn, e(a[0][1]), e(a[1][1]), 'TeV',
                     'computed', 'h9'))
        rows.append(('the same: age', e(a[0][2]), e(a[1][2]), 's', 'computed', 'h9'))
    rows.append(('least extra heat a plane bears', e(o9['dnmin'][0]), e(o9['dnmin'][1]), 'kinds (two marks)', 'estimate',
                 'h9'))
    one('the hot rule stops, at 130 GeV', o9['stop'], 's', 'recalled warmth', 'h9')
    one('patch that matches, today, largest l', o9['patch'], 'm', 'estimate', 'h9')
    one('bits shared a heavy, at the start, at most', o12['net'], 'bits', 'computed', 'h12')
    one('a body of heavies then', o12['body'], 'bits', 'computed', 'h12')
    one('the same over a README', o12['times'], 'times', 'computed', 'h12')
    one('all of ours shared with theirs, at most', o12['shared'], 'bits', 'estimate', 'h12')
    one('what our sky has stirred since', o12['skybits'], 'bits', 'computed', 'h12')
    one('the tie of the number itself, whole sky', o12['tie'], 'bits', 'estimate', 'h12')
    rows.append(('an electron dragged over: its string', e(o11['string_J'][0]), e(o11['string_J'][1]), 'J',
                 'estimate', 'h11'))
    o3 = h3()[1][2]
    rows.append(('lines of the count from plane to plane, over our matter', e(o3[0]), e(o3[1]), '', 'estimate', 'h3'))
    one('fast growth, 60 e-folds, thins what was there by 10 to the', -o14['thin'], '', 'exact', 'h14')
    one('ground at a like spot by chance', o14['ground'], '', 'estimate', 'h14')
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'OTHERHALF-881.tsv'), 'w') as fh:
        fh.write('\n'.join('\t'.join(r) for r in rows) + '\n')
    print(len(rows) - 1, 'rows')


def main():
    global MUT
    if '--tsv' in sys.argv:
        return tsv()
    if '--mutants' in sys.argv:
        bad = 0
        for m, f in MUTANTS.items():
            MUT = m
            try:
                caught = not f()[0]
            except (ZeroDivisionError, OverflowError, ValueError):
                caught = True
            bad += not caught
            print('%-8s %-4s %s' % (m, f.__name__, 'caught' if caught else 'NOT CAUGHT'))
        print('%d of %d caught' % (len(MUTANTS) - bad, len(MUTANTS)))
        return bool(bad)
    bad = 0
    for f in CHECKS:
        ok, o = f()
        bad += not ok
        print(f.__name__, 'pass' if ok else 'FAIL')
        if '--selftest' not in sys.argv and o is not None:
            for k, v in (o.items() if isinstance(o, dict) else [('', o)]):
                print('    ', k, v)
    print('%d of %d pass' % (len(CHECKS) - bad, len(CHECKS)))
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
