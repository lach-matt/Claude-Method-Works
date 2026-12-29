#!/usr/bin/env python3
"""Item 941: more than one universe next to us, and unlike ones. Standard library only; own code.

One seated road is borrowed by path and named: the cooling curve and halo of lemmas/check_weight_853.py (h2 only).
R: a neighbour's gravity over ours. W: what its matter weighs on us, our ordinary matter = 1. th: its warmth read from
here, ours 1. N: how many neighbours.
  many_941.py             print the sums        --selftest  the checks
  many_941.py --mutants   break one law at a time; a check has to catch each       --words PAGE  the page's lines and
  numbers
"""
import importlib.util, math, os, random, sys
from functools import lru_cache

sys.dont_write_bytecode = True                      # nothing is written beside the borrowed file
L = {}                                              # mutants change these
def ex(k, d): return L.get(k, d)

DARK = 0.120 / 0.0224                               # READ in the record, 1807.06209
KIND = 7 / 8 * (4 / 11) ** (4 / 3)                  # one kind of neutrino over light
SKY = 1 / KIND + 3.044                              # a sky like ours, in kinds
XTRA = 0.107                                        # the most extra heat, 95 in 100 (record, 2603.13226)
GF = 1.1664e-11; MPL = 1.2209e22; ME = 0.51100; HB = 197.327      # MeV
MN = 939.565; MP = 938.272; T0 = 2.3486e-10         # MeV; our light today
CM2G = 1.782662e-27                                 # g in one MeV
C = 2.99792458e8; HUB = 67.4e3 / 3.0857e22; OM = 0.315; OR = 9.2e-5; OL = 1 - OM

# ---------- 1  the rule for many
def piece(R): return R ** ex('metre', 0.5)
def room(R, full): return full * piece(R) ** 4      # matter: R^2 x full
# the same by their own sky's law: G there is R times ours, their clock root R quicker
def sky_road(R, own=1.0):
    beat_there2 = R * own; return beat_there2 * math.sqrt(R) ** 2        # the beat, squared, by our clock = what we feel
def heat(ths, kinds=None):
    """what the neighbours' warmth weighs, in kinds of neutrino; each by its own content"""
    kinds = kinds or [SKY] * len(ths)
    return sum(k * t ** ex('heatpow', 4) for k, t in zip(kinds, ths))
def warm_each(n, kinds=SKY): return (XTRA / (kinds * n)) ** 0.25
def zeta(s, n=20000): return sum(k ** -s for k in range(1, n)) + n ** (1 - s) / (s - 1)
@lru_cache(None)
def endless_first(p): return (XTRA / SKY / zeta(4 * p)) ** 0.25      # warmths falling as 1/k^p, k without end

def rho_pair(T, m):                                 # one kind of charged pair, energy and push, in T^4
    x = m / T; e = q = 0.0; n = 60; top = 25.0
    for i in range(n):
        y = (i + .5) * top / n; w = math.sqrt(y * y + x * x); f = y * y / (math.exp(w) + 1) * top / n
        e += f * w; q += f * y * y / (3 * w)
    return 2 / math.pi ** 2 * e, 2 / math.pi ** 2 * q
_tab = None
def bath():
    """our own light, pairs and neutrinos: T, energy without neutrinos, and the neutrinos' T, on a grid"""
    global _tab
    if _tab: return _tab
    g = []; s0 = 4 / 3 * (math.pi ** 2 / 15 + 7 / 4 * math.pi ** 2 / 30 * 2)
    for i in range(240):
        T = 12 * (0.05 / 12) ** (i / 239); e, q = rho_pair(T, ME); s = 4 / 3 * math.pi ** 2 / 15 + e + q
        g.append((T, math.pi ** 2 / 15 + e, T * (s / s0) ** (1 / 3), s))
    _tab = g; return g
def turn_rates(T, Tn, Q=1.2933):                      # n to p, p to n: Weinberg's integrals, electron's rest counted
    a = b = 0.0; n = 90
    for lo, hi in ((-Q - ME - 25 * T - 2, -Q - ME), (-Q + ME, 25 * T + 2)):
        for i in range(n):
            u = (i + .5) / n; q = (lo + (hi - lo) * u * u) if hi > 0 else (hi - (hi - lo) * u
                * u); w = 2 * u * abs(hi - lo) / n
            e = Q + q; k = math.sqrt(max(0.0, 1 - ME * ME / e / e)) * e * e * q * q * w
            p = min(600, max(-600, q / Tn)); r = min(600, max(-600, e / T))
            a += k / (1 + math.exp(p)) / (1 + math.exp(-r)); b += k / (1 + math.exp(-p)) / (1 + math.exp(r))
    return a, b
_rt = None
def helium(times=1.0, tau=878.4, Tn=0.0735):
    """share of ordinary matter that ends as helium, if all that weighs in the young sky is `times` ours; no net of
    nuclei"""
    global _rt
    g = bath(); sec = 6.582e-22; X = None
    if _rt is None:
        A = 1 / (tau * decay_room(1.2933 / ME) * ME ** 5); _rt = []
        for (T1, e1, v1, s1), (T2, e2, v2, s2) in zip(g, g[1:]):
            T = math.sqrt(T1 * T2); v = math.sqrt(v1 * v2); a, b = turn_rates(T, v)
            rho = (e1 + e2) / 2 * T ** 4 + 3.044 * 7 / 8 * math.pi ** 2 / 15 * v ** 4
            _rt.append((T, A * a, A * b, math.sqrt(8 * math.pi / 3 * rho) / MPL / sec, math.log(v1 / v2)))
    for T, a, b, H, d in _rt:
        if T < Tn: break
        dt = d / (H * times ** ex('hubble', 0.5))
        if X is None: X = b / (a + b)
        X = b / (a + b) + (X - b / (a + b)) * math.exp(-(a + b) * dt)
    return 2 * X

def equality(dW, dheat):                            # when matter overtakes heat, over ours: the two pull opposite ways
    return (1 + dW / (1 + DARK)) / (1 + dheat) ** ex('equal', 1)
def streaming(parts):
    """share of all heat that runs free before atoms form; ours, and each neighbour as (light, free) in kinds x th^4"""
    li = 1 / KIND + sum(p[0] for p in parts); fr = 3.044 + sum(p[1] for p in parts); return fr / (li + ex('free',
        1) * fr)
def below_nought(ell=1.0607e-5, ok=0.002):
    """the most negative warmth a hole of the bulk can lend a sky that bends outward: -l^2/4 a^4, over our own heat"""
    a = C / HUB / math.sqrt(ok); return (ell ** 2 / 4 / a ** ex('holepow', 4)) / (OR * (HUB / C) ** 2)

# ---------- 2  how many
def copies_by_rule(cut_MeV, kinds=107, plain=False):  # READ 0812.1940, eq. 1.1: cut = M_Pl / root(N of kinds)
    return (MPL / (1 if plain else math.sqrt(8 * math.pi)) / cut_MeV) ** ex('species', 2) / kinds
# the bulk's own scale in five directions, MeV: M^3 = M_Pl^2 / l (reduced)
def bulk_cut(ell):
    return (MPL ** 2 / (8 * math.pi) * HB * 1e-15 / ell) ** (1 / 3)
QM = 0.302822 / 0.938272; QMLIM = 2.0e-14            # charge over mass, 1/GeV; READ 2411.11958, eq. 7
# rate ~ (q/m) root(density), READ eq. 2
def copies_whole(R=1.0): return (QM / math.sqrt(R) / QMLIM) ** ex('plasma', 2)
def copies_two(sm, lim): return (sm / lim) ** ex('two', 1)             # a grain meets its own kind only

HERE = os.path.dirname(os.path.abspath(__file__))
def seated():
    s = importlib.util.spec_from_file_location('cw853', os.path.join(HERE, 'check_weight_853.py'))
    m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
def disc_of(n, M, z, m=None):                        # all n copies' matter that cools, our own disc = 1
    m = m or seated(); return DARK * m.cooled(M, z, DARK / n) / m.cooled(M, z, 1.0)
def copies_cool(M, z, lim):
    m = seated(); lo, hi = 1.0, 1e9
    for _ in range(80):
        c = math.sqrt(lo * hi)
        if disc_of(c, M, z, m) > lim: lo = c
        else: hi = c
    return hi

# ---------- 3  unlike neighbours
def split_speed(bind_eV, mass_MeV):                  # two like atoms meet; half the pair's motion can free an electron
    return math.sqrt(ex('split', 4) * bind_eV * 1e-6 / mass_MeV) * C / 1e3
RY = 13.6057
ATOMS = {                                            # outermost electron, eV; atom, MeV
    'x, c, d(n): hydrogen': (13.598, 938.78), 'x, c, d(n): helium': (24.587, 3728.4),
    'y, e(n): hydrogen at 0.305': (RY * .305 ** 2, 938.78), 'b(n): hydrogen at 0.195': (RY * .195 ** 2, 938.78),
    'a(n): its first element': (24.587 / 16, 938.78), 'z(n): carbon of 18': (11.26, 18 * 931.5),
    'electron as heavy as proton': (RY * MP / 2 / ME, 2 * MP), 'the same, light 3 times ours': (9 * RY * MP / 2 / ME,
        2 * MP)}
ANN = -18.9; RNN = 2.75                              # fm, extract
def neutron_bump(v_kms, a=None, r=RNN):              # two neutrons, all spins alike likely, cm^2 a gram
    a = a or ex('ann', ANN); k = MN * v_kms / 2.998e5 / (2 * HB)
    f2 = 1 / ((-1 / a + r * k * k / 2) ** 2 + k * k)
    return 2 * math.pi * f2 * 1e-26 / (MN * CM2G)
def plain_ball(): return math.pi * (HB / 139.57) ** 2 * 1e-26 / (MN * CM2G)      # print's rule, pi/m_pi^2 (2401.12286)
def atom_bump(light, el_MeV, nucleus=MP, times=4):    # a tight atom as a ball of `times` pi its own radius squared
    mu = el_MeV * nucleus / (el_MeV + nucleus); a0 = HB / (light / 137.036 * mu)
    return times * math.pi * a0 ** 2 * 1e-26 / ((el_MeV + nucleus) * CM2G)
def neutron_pass(lim, v): return neutron_bump(v) / lim ** ex('npass', 1)              # = N x R^1.5 needed
def decay_room(q):                                   # phase space of a decay with q = energy over the electron's rest
    n = 400; s = 0.0
    for i in range(n):
        e = 1 + (q - 1) * (i + .5) / n; s += e * math.sqrt(e * e - 1) * (q - e) ** 2
    return s * (q - 1) / n
def fall_apart_time(th): return 0.8 * th ** ex('outpow', -2 / 3)     # MeV of theirs at which n and p stop turning
# the same found from the turning rates themselves: rate = our sky's beat
def let_go(th):
    A = 1 / (878.4 * decay_room(1.2933 / ME) * ME ** 5); lo, hi = .3, 60.0
    for _ in range(40):
        T = math.sqrt(lo * hi); H = 1.66 * math.sqrt(10.75) * (T / th) ** 2 / MPL / 6.582e-22
        if A * sum(turn_rates(T, T)) > 2 * H: hi = T
        else: lo = T
    return hi
def charged_share(gap, th, Tbind=0.09):              # neutron lighter by gap MeV: what is left in helium, by weight
    pn = math.exp(-gap / fall_apart_time(th)); tau = 878.4 * decay_room(1.2933 / ME) / decay_room(gap / ME)
    t = 1.32 * (th / Tbind) ** 2; pn *= math.exp(-t / tau); return min(1.0, 4 * pn / (1 + pn) / 2 * 1.0)

def gs(T):                                           # our own count of light kinds, rough (recalled)
    pts = ((.05, 3.91), (1, 10.75), (100, 14), (170, 30), (300, 55), (1000, 70), (5000, 84), (2e5, 106.75))
    if T <= pts[0][0]: return 3.91
    for (a, x), (b, y) in zip(pts, pts[1:]):
        if T <= b: return x + (y - x) * math.log(T / a) / math.log(b / a)
    return 106.75
_nq = {}
def neq(T, m):                                       # one kind, particle or its opposite, MeV^3
    x = m / T; key = round(math.log(x), 2)
    if key not in _nq:
        xx = math.exp(key); n = 200; top = 25 + xx; s = 0.0
        for i in range(n):
            y = (i + .5) * top / n; s += y * y / (math.exp(math.sqrt(y * y + xx * xx)) + 1) * top / n
        _nq[key] = s / (2 * math.pi ** 2) * (1 + xx / math.sqrt(xx * xx + 9))
    return _nq[key] * T ** 3
def heavy_neutrinos(m, thf, c=0.56, fams=3, hot=6.0, empty=False):
    """z(n)'s heavy neutrinos left over. thf: its warmth over ours at the time. Returns W and today's warmth.
    c: the weak force's own numbers for falling into electron pairs, mean of three kinds."""
    n = 6000; T = hot * m; d = math.log(hot * 40) / n; Y = 0.0 if empty else neq(T, m) / T ** 3; Tf = None
    for i in range(n):
        T = hot * m * math.exp(-(i + .5) * d); To = T / thf
        H = 1.66 * math.sqrt(gs(To)) * To ** 2 / MPL
        sv = GF ** 2 * c * (m * m / (2 * math.pi) + 1.4 * T * T); q = neq(T, m) / T ** 3
        k = sv * T ** 3 / H * d                       # implicit step of Y' = -k (Y^2 - q^2)
        Yn = (-1 + math.sqrt(1 + 4 * k * (Y + k * q * q))) / (2 * k) if k > 1e-14 else Y
        if Tf is None and T < m * 5 and sv * Yn * T ** 3 < H: Tf = T
        Y = Yn
    Tf = Tf or hot * m; g = gs(Tf / thf)
    n0 = Y * (thf * T0) ** 3 * 3.91 / g
    # over 8.0959e-35 MeV^4, the critical weight at h = 1
    rho = 2 * fams * m ** ex('nurest', 1) * n0
    om = rho / 8.0959e-35; th0 = thf * (3.91 / g) ** (1 / 3) * (5.5 / 2) ** (1 / 3)
    return om / 0.0224, th0, Tf
def neutrino_fit(m, **k):                            # the warmth at which they weigh just what is unseen
    lo, hi = 1e-4, 0.2
    for _ in range(40):
        c = math.sqrt(lo * hi)
        if heavy_neutrinos(m, c, **k)[0] > DARK: hi = c
        else: lo = c
    return c, heavy_neutrinos(m, c, **k)
def turning(m, thf, start, Q=1.2933):                # how often a neutron turns or a proton does, from the start on
    """with neutrinos of m MeV; both ways added; from T = start MeV of theirs down"""
    A = 1 / (878.4 * decay_room(Q / ME) * ME ** 5); s = 0.0; T = start; d = 0.1
    while T > start / 8:
        t = T * math.exp(-d / 2); To = t / thf; r = 0.0; n = 120; top = 30 * t + m
        for i in range(n):                            # e: the electron's or positron's energy; k: the neutrino's
            m1 = m * ex('nustop', 1); k = m1 + (i + .5) * top / n; w = top / n; kk = k * math.sqrt(max(0,
                k * k - m1 * m1))
            for e, sg in ((k + Q, 1), (k - Q, -1)):
                if e <= ME: continue
                ph = e * math.sqrt(e * e - ME * ME) * kk * w; fe = 1 / (math.exp(min(600,
                    e / t)) + 1); fk = 1 / (math.exp(min(600, k / t)) + 1)
                r += ph * (fe * (1 - fk) + fk * (1 - fe))
        H = 1.66 * math.sqrt(gs(To)) * To ** 2 / MPL / 6.582e-22; s += A * r / H * d; T *= math.exp(-d)
    return s
# begun at `start` MeV of theirs with no neutrinos (or full): warmth asked
def cool_start(m, start, full=False, c=0.56):
    lo, hi = 1e-4, 1.0
    for _ in range(36):
        x = math.sqrt(lo * hi)
        if heavy_neutrinos(m, x, c=c, hot=start / m, empty=not full)[0] > DARK: hi = x
        else: lo = x
    return x, heavy_neutrinos(m, x, c=c, hot=start / m, empty=not full)[1], turning(m, x, start)
def print_warmth(m_total, d=2, g=84):               # READ 0912.2346, eq. 3, solved for the warmth at letting go
    return 0.1 * (0.040 * (0.120 / 0.11) * (4 / d) * (g / 83) / m_total) ** (1 / 3)
def neutrino_bump(m): return GF ** 2 * m * m / math.pi * (HB * 1e-13) ** 2 / (m * CM2G)
# MeV: size and weight of one scale
def lump_scale(lim): return (4 * math.pi / (lim * CM2G / (HB * 1e-13) ** 2)) ** ex('lump', 1 / 3)

# ---------- 4  one or many
RIP = 0.0245                                         # READ 2606.11312, table 2, flat, Planck: 95 in 100
# n equal neighbours with ripples of their own, over ours
def ripples(n, own=1.0): return own / n ** ex('ripple', 1)
def drawn(n, tries=4000):                            # the same by drawing: n alike neighbours, each with its own ripples
    r = random.Random(941); return sum((sum(r.gauss(0, 1) for _ in range(n)) / n) ** 2 for _ in range(tries)) / tries
def ripples_need(own=1.0): return own / (RIP / (1 - RIP))
# how even a neighbour's warmth has to be
def even_to(): return math.sqrt(RIP / (1 - RIP) * 2.1e-9) / ex('even', 3)
def dead_star(R): return 1.4 / R ** ex('dead', 1)

# ---------- 5  the trip
def near_for(t): return HUB * t ** ex('near', 1)       # how much our sky grows while n lies near
def side_by_side(R=1.0):                              # as full and as warm by its own metre, for good
    return heat([piece(R)]), helium(1 + piece(R) ** 4)

def show():
    print('1  a sky like ours, in kinds: %.2f; the most: %.3f; share %.4f' % (SKY, XTRA, XTRA / SKY))
    for n in (1, 2, 8, 80, 1000, 1e10, 3e11): print('   N %.0e: warmth each %.4f, matter each %.2e' % (n,
        warm_each(n), DARK / n))
    print('   without light neutrinos (z): %.3f' % warm_each(1, 1 / KIND))
    print('   endless, falling as k^-1/2: first %.3f; as k^-1/3: %.3f' % (endless_first(.5), endless_first(1 / 3)))
    print('   helium: ours %.3f; one more kind %+.4f; at the most heat %+.4f' % (helium(),
        helium(1 + 1 / SKY) - helium(), helium(1 + XTRA / SKY) - helium()))
    for n in (1, 2, 3, 8): print('   %d as warm as we: helium %.3f, kinds %.1f' % (n, helium(1 + n), heat([1] * n)))
    print('   matter over heat, W 1 and warmth 1: %.3f; W 0.0914 with 0.0144: %.4f' % (equality(1, 1),
        equality(XTRA / SKY * (1 + DARK), XTRA / SKY)))
    print('   free share: ours %.4f; +x at .3 %.4f; +z at .35 %.4f; z and a sky of free heat %.4f' % (streaming([]),
        streaming([(.0081 / KIND, .0081 * 3.044)]),
          streaming([(.35 ** 4 / KIND, 0)]), streaming([(.35 ** 4 / KIND, .35 ** 4 * 3.044)])))
    print('   warmth below nought at the most: %.1e; %.1e of ours' % (below_nought(0.667e-9), below_nought()))
    print('2  kinds by print\'s rule, cut 7.1 TeV: %.1e (softer %.1e); 1 TeV %.1e; 4.8e8 GeV %.1e' % (copies_by_rule(
        7.1e6), copies_by_rule(7.1e6, plain=True), copies_by_rule(1e6), copies_by_rule(4.8e11)))
    print('   copies so that charged gas passes whole: %.1e' % copies_whole())
    print('   two by two, 3000 cm2/g: %.0f; strictest group %.0f' % (copies_two(3000, .63), copies_two(3000, .16)))
    for M, z in ((1e12, 0), (1e11, 2), (1e10, 4)): print('   cooling, halo %.0e at z %g: copies %.0f to %.0f' % (M, z,
        copies_cool(M, z, .26), copies_cool(M, z, .10)))
    print('   in our bulk\'s own scale, smallest; largest l: %.0e; %.0e' % (copies_by_rule(bulk_cut(0.667e-9)),
        copies_by_rule(bulk_cut(1.0607e-5))))
    print('3  speed that splits an atom, km/s:')
    for k, (b, m) in ATOMS.items(): print('   %-32s %7.0f' % (k, split_speed(b, m)))
    for v in (30, 220, 350, 1000, 3000, 4700): print('   neutrons at %4d km/s: %.2f cm2/g' % (v, neutron_bump(v)))
    print('   plain ball %.3f; N R^1.5 for clusters %.1f, strictest group %.0f; R alone %.1f, %.0f' % (plain_ball(),
        neutron_pass(.63, 3000), neutron_pass(.16, 350),
          neutron_pass(.63, 3000) ** (2 / 3), neutron_pass(.16, 350) ** (2 / 3)))
    for th in (.35, .2, .1,
        .01): print('   warmth %.2f: n and p part at %.1f MeV; helium left at gap 3, 5, 8, 14: %s' % (th,
            fall_apart_time(th), ', '.join('%.1e' % charged_share(q, th) for q in (3, 5, 8, 14))))
    print('   heavy neutrinos, our own start, 33 MeV: W %.2e at T %.1f' % heavy_neutrinos(33, .7138)[0:3:2])
    for m in (33, 60, 100, 139):
        c, (W, th0, Tf) = neutrino_fit(m); e = neutrino_fit(m, empty=True)[1][1]; lo = neutrino_fit(m,
            c=.19)[1][1]; hi = neutrino_fit(m, c=1.7)[1][1]
        print('   %3d MeV: warmth then %.4f, today %.4f (begun empty at 6 m %.4f; force x1/3 %.4f, x3 %.4f), loose at '
              '%.0f MeV, bump %.0e, heat %.0e kinds' % (m, c, th0, e, lo, hi, Tf, neutrino_bump(m), th0 ** 4 * SKY))
    print('   print\'s own law, 33 MeV three times over: %.4f' % print_warmth(99))
    for m, st, full in ((33, 5, False), (33, 5, True), (33, 12, True), (60, 5, False), (60, 12, True), (100, 12, True)):
        x, th0, tn = cool_start(m, st, full)
        print('   begun at %2d MeV, neutrinos of %3d, %s: today %.4f, turnings %.3f' % (st, m,
            'full ' if full else 'empty', th0, tn))
    print('   tight atoms, electron as the proton: light 3, 9 times: %.1f, %.2f cm2/g' % (atom_bump(3, MP),
        atom_bump(9, MP)))
    print('   closed light: scale over %.0f MeV; %.0f for the strictest group' % (lump_scale(.63), lump_scale(.16)))
    print('4  own ripples: at least %.0f neighbours; warmth even to %.1e' % (ripples_need(), even_to()))
    print('   dead stars at R .5, 1, 2, 4: ' + ', '.join('%.2f' % dead_star(r) for r in (.5, 1, 2, 4)))
    print('5  our sky grows by %.0e in a thousandth of a second' % near_for(1e-3))
    print('   side by side for good, as warm: %.2f kinds, helium %.3f; d(n) %.2f, %.3f' % (*side_by_side(1),
        *side_by_side(.5)))


def near(a, b, f=0.02): return abs(a - b) <= f * abs(b)
CHECKS = {                                           # name: (what has to hold, the broken copies that must fail it)
 'c01 a sky like ours is 7.45 kinds; one neighbour under 0.346': lambda: near(SKY, 7.45,
     .001) and near(heat([warm_each(1)]), XTRA, 1e-9) and near(warm_each(8), .206, .01),
 'c02 a full room weighs R^2, a piece root R': lambda: all(near(room(R, 1), sky_road(R), 1e-9) for R in (.5, 2, 2.31,
     7)) and near(piece(4), 2, 1e-9) and near(side_by_side(.5)[0], SKY / 4, 1e-6),
 'c03 an endless list fits if warmth falls as k^-1/2': lambda: near(sum(heat([endless_first(.5) / math.sqrt(k)])
     for k in range(1, 20000)), XTRA, .001) and near(zeta(2), math.pi ** 2 / 6, 1e-6),
 'c04 helium: ours as measured, 0.31 with one twin, slope 0.010 to 0.014 a kind': lambda: near(helium(), .2453,
     .02) and near(helium(2), .31, .03) and .010 < helium(1 + 1 / SKY) - helium() < .014,
 'c05 more weight never makes less helium': lambda: all(helium(1 + x) > helium(1 + y) + 1e-6 for x, y in ((.02, 0),
     (.1, .02), (1, .1), (3, 1), (8, 3))),
 'c06 matter and heat in our own proportion leave the change of rule where it was': lambda: near(equality(.3 * (1
     + DARK), .3), 1, 1e-9) and equality(1, 1) < 1 < equality(1, 0),
 'c07 the free share is kept by our own recipe, lowered by z(n)': lambda: near(streaming([(.02 / KIND, .02 * 3.044)]),
     streaming([]), 1e-9) and near(streaming([]), 3.044 / SKY, 1e-9) and streaming([(.02 / KIND, 0)]) < streaming([]),
 'c08 warmth below nought: under 1e-60 of ours': lambda: 1e-66 < below_nought() < 1e-60,
 'c09 print rule: 1e32 kinds put the cut near a TeV': lambda: near(copies_by_rule(MPL / 1e16, kinds=1, plain=True),
     1e32, 1e-6),
 'c10 charged gas as a whole: 2.6e26 copies': lambda: near(copies_whole(), 2.6e26,
     .02) and near(QM / math.sqrt(copies_whole()), QMLIM, 1e-6),
 'c11 two by two each kind meets its own only': lambda: near(copies_two(3000, .63), 4762, .001),
 'c12 cooling borrowed: one twin gives 5.36 discs, a late big halo asks 2,300 copies': lambda: near(disc_of(1, 1e10,
     4), DARK, .01) and near(copies_cool(1e12, 0, .26), DARK ** 3 / .26 ** 2, .02),
 'c13 hydrogen splits at 72 km/s': lambda: near(split_speed(13.598, 938.78), 72.2,
     .005) and split_speed(*ATOMS['the same, light 3 times ours']) > 4500,
 'c14 neutrons bump 13.4 when slow, 10.9 at 3,000 km/s, 300 times the plain ball': lambda: near(neutron_bump(30),
     13.40, .01) and near(neutron_bump(3000), 10.87, .01) and neutron_bump(30) / plain_ball() > 300,
 'c15 neutron worlds: more than 17 of our strength, or one at 6.7': lambda: near(neutron_pass(.63, 3000), 17.3,
     .01) and near(neutron_pass(.63, 3000) ** (2 / 3), 6.68, .01),
 'c16 a colder sky lets go sooner: 0.8 MeV over warmth^(2/3)': lambda: near(let_go(.125) / let_go(1),
     fall_apart_time(.125) / fall_apart_time(1), .06) and charged_share(5, .1) > charged_share(5, .3),
 'c17 heavy neutrinos agree with print (0912.2346, eq. 3)': lambda: near(neutrino_fit(33)[0], print_warmth(99), .06),
 'c18 heavy neutrinos of a sky as hot as ours: 1e5 times all matter today, as the record has it': lambda: 5e4 <
     heavy_neutrinos(33, .7138)[0] / (1 + DARK) < 5e5,
 'c19 light neutrinos even out n and p, heavy ones let a cool start keep its stock': lambda: turning(33, .0225,
     5) < .01 < 1 < turning(0.0, .4, 5),
 'c20 closed light: a scale over 163 MeV': lambda: near(4 * math.pi / lump_scale(.63) ** 3 * (HB * 1e-13) ** 2 / CM2G,
     .63, 1e-6),
 'c21 own ripples: 40 neighbours': lambda: near(ripples(ripples_need()), RIP / (1 - RIP), 1e-9) and near(ripples(40),
     drawn(40), .06),
 'c22 a neighbour as warm to 2.4e-6 everywhere': lambda: near((3 * even_to()) ** 2 / 2.1e-9, RIP / (1 - RIP), 1e-6),
 'c23 dead stars go as 1/R': lambda: near(dead_star(2) * 2, dead_star(1), 1e-9),
 'c24 a thousandth of a second: 2e-21': lambda: near(near_for(1e-3), 2.18e-21, .02)}
MUT = {'c01': {'heatpow': 3}, 'c02': {'metre': 1.0}, 'c03': {'heatpow': 3}, 'c04': {'hubble': 0.8},
    'c05': {'hubble': -0.5}, 'c06': {'equal': .5}, 'c07': {'free': 1.2},
       'c08': {'holepow': 3}, 'c09': {'species': 1}, 'c10': {'plasma': 1}, 'c11': {'two': .5}, 'c12': None,
           'c13': {'split': 2}, 'c14': {'ann': -5.0}, 'c15': {'npass': 2},
       'c16': {'outpow': 2 / 3}, 'c17': {'nurest': 1.3}, 'c18': {'nurest': .3}, 'c19': {'nustop': 0.0},
           'c20': {'lump': .5}, 'c21': {'ripple': .5}, 'c22': {'even': 1}, 'c23': {'dead': .5}, 'c24': {'near': 2}}
def selftest():
    ok = 0
    for k, f in CHECKS.items():
        r = bool(f()); ok += r; print(('ok   ' if r else 'FAIL ') + k)
    print('%d of %d' % (ok, len(CHECKS))); return ok == len(CHECKS)
def mutants():
    global DARK
    caught = 0
    for k, f in CHECKS.items():
        m = MUT[k[:3]]; L.clear(); old = DARK
        if m is None: DARK = 3.0; what = 'DARK 3, and the borrowed curve asked at the old numbers'
        else: L.update(m); what = str(m)
        try: r = bool(f()) if m is not None else bool(near(copies_cool(1e12, 0, .26), 2274, .02))
        except Exception: r = False
        L.clear(); DARK = old; caught += not r; print(('caught ' if not r else 'MISSED ') + k[:3] + ' ' + what)
    print('%d of %d caught' % (caught, len(CHECKS))); return caught == len(CHECKS)
def cut(x): return '%.3f' % (math.floor(x * 1000) / 1000)            # limits are cut, not rounded up
def big(x): return ('%.0e' % x).replace('e+', 'e')
def words(path):
    t = open(path, encoding='utf-8').read(); lines = t.rstrip('\n').split('\n'); bad = 0
    long = [i + 1 for i, x in enumerate(lines) if len(x) > 121 and not x.startswith('|')]
    last = t[t.index('**For M, in plain words.**'):]; n = len(last.split()) - 5
    print('lines %d (110), too long: %s, last part %d words (150)' % (len(lines), long,
        n)); bad += len(lines) > 175 or bool(long) or n > 150
    z = neutrino_fit(33)[1][1], neutrino_fit(139)[1][1]; one = ' '.join(t.split())
    want = {'warmth of one': cut(warm_each(1)), 'two alike': cut(warm_each(2)), 'eight': cut(warm_each(8)),
        'eighty': cut(warm_each(80)), 'thousand': cut(warm_each(1000)), 'z': cut(warm_each(1, 1 / KIND)),
            'helium, one': '%.2f' % helium(2), 'two': '%.2f' % helium(3), 'three': '%.2f' % helium(4),
                'kinds': '%.2f' % SKY, 'below nought': '%.0e' % below_nought(),
            'whole': big(copies_whole()), 'rule': big(copies_by_rule(7.1e6)), 'rule, soft': big(copies_by_rule(7.1e6,
                plain=True)),
            'bulk rule': big(copies_by_rule(bulk_cut(0.667e-9))) + '; ' + big(copies_by_rule(bulk_cut(1.0607e-5))),
                'cool': '{:,.0f}'.format(round(copies_cool(1e12, 0, .26), -2)),
            'cool, small': '{:,.0f}'.format(round(copies_cool(1e10, 4, .10), -4)),
                'split': '%.0f km/s' % split_speed(13.598, 938.78), 'neutrons': '%.1f' % neutron_bump(220),
            'fast': '%.0f' % neutron_bump(3000), 'ball': '%.2f' % plain_ball(),
                'number, two clusters': 'at least %d' % math.ceil(neutron_pass(.63, 3000)),
                    'number, group': '%d to 100' % math.ceil(neutron_pass(.16, 350)),
            'one strong': '%.1f' % neutron_pass(.63, 3000) ** (2 / 3), 'group, strong': '%.0f' % neutron_pass(.16,
                350) ** (2 / 3), 'nu 33': '%.4f' % z[0], 'nu 139': '%.4f' % z[1],
            'closed': '%.0f' % lump_scale(.63), 'ripples': '%.0f' % ripples_need(),
                'even': ('%.1e' % even_to()).replace('e-06', 'e-6'), 'endless': cut(endless_first(.5)),
            'cool start': '%.2f' % cool_start(33, 5)[1], 'full start': '%.3f' % cool_start(33, 5, True)[1],
                'trip': '%.0e' % near_for(1e-3), 'heavy atom': '%.0f' % atom_bump(3, MP)}
    for k, v in want.items():
        r = v in one; bad += not r; print(('ok   ' if r else 'NOT ON THE PAGE ') + k + ': ' + v)
    return not bad

if __name__ == '__main__':
    a = sys.argv[1:]
    if '--selftest' in a: sys.exit(not selftest())
    if '--mutants' in a: sys.exit(not mutants())
    if '--words' in a: sys.exit(not words(a[a.index('--words') + 1] if len(a) > 1 else os.path.join(HERE, '..',
        'MANY-941.md')))
    show()
