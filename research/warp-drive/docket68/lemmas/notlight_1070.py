#!/usr/bin/env python3
"""NOTLIGHT-1070: what carries an inverse charge, behaves like light and isn't light.
Second reader: CHECK-NOTLIGHT-1070.md; its corrections are worked in (n04, n07, n12, n18 to n20, n26, n28 to n30).

Own sums, n01 to n30. Units: eV, metre, tesla, joule; hbar = c = 1 where nothing is said.
Pairs of numbers: ell = 0.667 nm (an example); 10.607 um.
  python3.11 -B notlight_1070.py             prints the numbers
  python3.11 -B notlight_1070.py --selftest  numbered checks
  python3.11 -B notlight_1070.py --mutants   broken copies, each has to fail
  python3.11 -B notlight_1070.py --words DIR FILE  each old text stands once in its file
"""
import sys
import csv
import os
from math import pi, sqrt, log, log10, exp, expm1, log1p, isclose
import numpy as np
from scipy.integrate import quad
from scipy.optimize import brentq
from scipy.special import erfcx

BUG = None                       # name of the broken step, for --mutants


def bug(name):
    return BUG == name


# --- given numbers -----------------------------------------------------------------------------
HC = 1.973269804e-7              # hbar c, eV m
HBAR = 6.582119569e-16           # eV s
H_E = 4.135667696e-15            # one magnetic line, h/e, Wb
LP2 = 2.612280e-70               # Planck length squared, m^2
EV = 1.602176634e-19             # J
AL = 1 / 137.035999              # light's strength far off
MW, GW = 80.3692e9, 2.085e9      # the W: weight and width, eV
MH, MZ = 125.20e9, 91.188e9
ME, MMU, MTAU = 0.51099895e6, 105.6583755e6, 1776.93e6
S2 = 1 - (MW / MZ) ** 2          # the weak force's mixing, from the two weights
ELL = (0.667e-9, 10.607e-6)
NBITS = 1.4e28
FEW = (43000, 8600)
FEWTOP = (62000, 12400)          # the upper end of the fewest lines, statement's body (1067)
MOST = (3.5e9, 1.3e8)
GRIP = (1.7e9, 6.6e7)            # lines of n's that end in the hole, by light of strength 1/126 (GRIP-1068)
ALGRIP = 1 / 126                 # that page's strength of light
SHIFT = 0.68                     # the W's change begins at this share of the plain sum's field (READ 2206.14008, p. 2)
GRIPBEATS = (7e7, 4e10)
POLE = (37000e12, 310e12)        # weight of an end that isn't torn out, for n (1068)
KAPPA = (0.66, 0.70)             # what lines weigh over far light's law, one loop (1005)
ALEDGE = (1 / 90, 1 / 95)        # light's strength at the edge (1005)


def grip_soft(i):
    "a line pulls as one over the root of light's strength: so many more are asked where that is greater"
    return GRIP[i] * sqrt(ALEDGE[i] / (ALGRIP if not bug('soft') else AL))


# --- the hole ----------------------------------------------------------------------------------
def radius(ell):
    "area law in five directions, G5 = G4 ell"
    return (4 * NBITS * log(2) * LP2 * ell / (2 * pi ** 2)) ** (1 / 3)


R = tuple(radius(x) for x in ELL)
STEP = tuple(HC / r for r in R)                      # hbar c / r, eV
TH = tuple(s / (2 * pi) for s in STEP)               # heat
ROOM = NBITS * log(2)
EHOLE = tuple(1.5 * t * ROOM for t in TH)            # eV


def tesla_of_eB(eB):
    "a field from charge times field in eV^2"
    return eB * HBAR / HC ** 2


def eB_edge(n, i, rho=1.0):
    "charge times field at rho radii, eV^2: N/2 over the radius squared"
    return n / 2 * (STEP[i] / rho) ** 2


def field(n, i, rho=1.0):
    return n * H_E / (4 * pi * (R[i] * rho) ** 2)


# --- the W on lines ----------------------------------------------------------------------------
def step2(n, s, m, eB):
    "square of the lowest energies across a line: m^2 + eB(2n + 1 - 2s), magnet of strength two"
    g = 1.0 if bug('magnet') else 2.0
    return m * m + eB * (2 * n + 1 - g * s)


def reach(n, i, m):
    "how many radii out charge times field has fallen to m^2"
    return sqrt(n / 2) * STEP[i] / m


def w_lanes(n):
    "turning number n/2 - 1, so this many lanes for each sign"
    j = n / 2 - (0 if bug('wlanes') else 1)
    return 2 * j + 1


def skin(eps):
    "how deep below the W's threshold radius (as a share of it) its weight stays under eps, outside"
    return 1 / sqrt(1 - (eps / MW) ** 2) - 1


def lines_at_threshold(i):
    return 2 * (MW / STEP[i]) ** 2


# --- what lines weigh where the W's gather -----------------------------------------------------
def u_plain(b):
    "b = charge times field in units of the W's weight squared; energy times e^2 / mW^4"
    return b * b / 2


def u_deep(b, h2):
    "hypercharge lines alone, and the Higgs value lifted to nought; h2 = (mH/mW)^2"
    c2 = 1.0 if bug('hyper') else 1 - S2
    return c2 * b * b / 2 + h2 * S2 / 2


def u_belt(b):
    "the exact belt for a Higgs as heavy as the Z"
    return b - 0.5


# --- bits and bill on lanes --------------------------------------------------------------------
def s_f(x):
    return log1p(exp(-x)) + x / (exp(x) + 1) if x < 700 else 0.0


def s_b(x):
    if x > 700:
        return 0.0
    return -log(-expm1(-x)) + x / expm1(x)


def lane_s(x0, boson=False):
    "nats a second on a lane, both signs, over T/pi, all under x0 cut off"
    if x0 > 600:
        return 0.0
    f = s_b if boson else s_f
    mid = x0 + 1
    return quad(f, x0, mid, limit=400)[0] + quad(f, mid, x0 + 60, limit=200)[0]


def lane_p(x0, boson=False):
    if x0 > 600:
        return 0.0
    if boson:
        return quad(lambda x: x / expm1(x), x0, x0 + 60, limit=200)[0]
    return quad(lambda x: x / (exp(x) + 1), x0, x0 + 60, limit=200)[0]


OUT = (8, 5)


def price(sent, i, out=None):
    "share of E for a hole kept at its size; sent = list of (weight, boson)"
    out = OUT[i] if out is None else out
    glow = out * pi ** 2 / 12 * TH[i] ** 2

    def need(T):
        return sum(lane_p(max(m / T, 1e-9), b) for m, b in sent) * T * T - glow
    T = brentq(need, TH[i] * 0.05, TH[i] * 50, xtol=1e-6 * TH[i])
    s = sum(lane_s(max(m / T, 1e-9), b) for m, b in sent) * T
    if bug('price'):
        s *= 2
    return glow * ROOM / s / EHOLE[i], T


def w_share_of_glow(n, i):
    "W's that get far off, by energy, over what the lanes carry; rays, nothing turned back: a roof"
    x0 = MW / TH[i]
    if x0 > 600:
        return 0.0
    ways = 2 * 3
    integ = quad(lambda x: x ** 3 / expm1(x), x0, x0 + 80)[0]
    area = 4 * pi * R[i] ** 2 * 4            # a ball of two radii, more than the hole's shadow
    p3 = ways / (8 * pi ** 2) * integ * TH[i] ** 4 * area / HC ** 2
    return p3 / (OUT[i] * n * pi / 12 * TH[i] ** 2)


# --- light and charge on a ball's lines --------------------------------------------------------
def waves(l, n, charges):
    "squares of weight (in radii) of the joint waves of light and F kinds of charge, pattern l"
    g = [sqrt(AL * n / pi) * q for q in charges]
    w = np.array(([sqrt(l * (l + 1))] if l > 0 else []) + g)
    m = np.outer(w, w)
    if bug('joint'):
        m = np.diag(w * w)
    ev, vec = np.linalg.eigh(m)
    return ev, vec, w


def light_share_edge(n, q2=1.0):
    "patterns that are more light than charge, l(l + 1) under g^2: that many lanes"
    g2 = AL * n / pi * q2
    l = int((sqrt(1 + 4 * g2) - 1) / 2)
    return g2, l


# --- one over the charge -----------------------------------------------------------------------
def pole_force(n, i, al=AL):
    "push on a least end at the edge of a hole with n lines, eV^2"
    a = al if not bug('pole') else 1 / (4 * al)
    return n / (4 * a) * STEP[i] ** 2


def life_weightless(n, i, al=AL):
    "beats: no pair of ends forms quicker than one over the root of the push; then it's torn"
    return 1 / (sqrt(pole_force(n, i, al)) / STEP[i])


def torn_a_beat(n, i, m, al=AL):
    "ends torn a beat outside the hole, first order, with the two ends' own pull on each other"
    f = pole_force(n, i, al) / STEP[i] ** 2
    mm = (m / STEP[i]) ** 2
    own = pi / (4 * al)
    a = pi * mm / f
    integ = 1 - sqrt(pi * a) * float(erfcx(sqrt(a))) if a < 1e4 else 1 / (2 * a)
    return f * f / pi ** 2 * integ, a - own


def weight_that_lasts(n, i, beats, al=AL):
    def g(logm):
        pre, ex = torn_a_beat(n, i, 10 ** logm, al)
        return log(pre * beats / n) - ex
    return 10 ** brentq(g, log10(sqrt(pole_force(n, i, al))) - 1, log10(sqrt(pole_force(n, i, al))) + 3)


def climb(n, i, al):
    "push that the last end needs to get to the edge, eV"
    return n / (4 * al) * STEP[i]


def drift_per_tenfold():
    "how much light's strength would grow for each tenfold of distance with one weightless end about"
    k = 2 / (3 * pi)
    return (k * log(10) / 4) * (-1 if bug('drift') else 1)


# --- a filling of ends in the bulk: loose or gathered ------------------------------------------
def answer_to_still_lines(n0_share):
    """a gas of free charges without spin, its answer to still, slowly changing lines, over n/m:
    the plain term less what the moving ones give back. Done by sum over speeds, above and below
    the heat where they gather; n0_share is what stands in one wave"""
    # moving ones: heat 1, weight 1, z = 1 where gathered, z below 1 else
    z = 1.0 if n0_share > 0 else 0.5
    f = lambda p: 1 / (exp(p * p / 2) / z - 1)
    dens = quad(lambda p: 4 * pi * p * p * f(p), 1e-9, 12)[0]
    dfe = lambda p: -(f(p) + f(p) ** 2)
    back = -quad(lambda p: 4 * pi * p ** 4 / 3 * dfe(p), 1e-9, 12)[0]
    total = dens / (1 - n0_share)
    if bug('filling'):
        back = 0.0
    return (total - back) / total


def leak(years, i):
    """how deep a still charge's lines have crept into a loose, weightless filling after so long, at the most
    that the bulk's own scale allows: k^3 = (pi/4) m^2 / t, m the filling's own pitch"""
    m = (1.2e19, 4.8e17)[i] / HC
    t = years * 9.4607e15
    return (4 * t / (pi * m * m)) ** (1 / 3) if not bug('leak') else 1 / m


# --- the end of a thread -----------------------------------------------------------------------
def thread_end_speed(pull_on_end):
    "free thread in its plane: no stretch at the end, so the end runs at 1; a push on it slows it"
    # at the end: stretch' = k * speed, speed^2 + stretch'^2 = 1 (light-cone condition)
    k = pull_on_end
    return 1 / sqrt(1 + k * k) if not bug('thread') else 0.5


def rod_end(t, radius_=2.0, h=1e-5):
    "a turning open thread solved: x = r cos(sig)(cos, sin)(t/r): speed of its end, by steps"
    def x(tt):
        return radius_ * np.array([np.cos(tt / radius_), np.sin(tt / radius_)])
    return float(np.linalg.norm((x(t + h) - x(t - h)) / (2 * h)))


# --- on a desk ---------------------------------------------------------------------------------
def desk_gap(B, v=3e5, eps=20.0, pairs=12):
    "gap of the wave that has one sign all over, in a crystal of weightless charge, eV"
    e, hbar, eps0, h = EV, 1.054571817e-34, 8.8541878128e-12, 6.62607015e-34
    w2 = e * e * v / (pi * hbar * eps0 * eps) * (e * B / h) * pairs
    if bug('desk'):
        w2 = w2 * w2
    return hbar * sqrt(w2) / e


def higgs_hill(n, i):
    "least energy of the Higgs field's four parts at the edge: each sees n/2 lines and has no twist, eV"
    return sqrt(n) / 2 * STEP[i] * (0 if bug('higgs') else 1)


def half_way(al):
    "how many times the distance halves the strength of a weightless charge, as a logarithm"
    return 3 * pi / (2 * al) if not bug('halves') else 1.0


def lanes_out(i):
    "own count: three lanes a line and family inside; outside what is light enough beside the heat"
    open_lep = (ME, MMU, MTAU)
    up = (2.2e6, 1.27e9, 172.6e9)
    down = (4.7e6, 93.5e6, 4.18e9)
    n = 0
    for f in range(3):
        lim = 4 * TH[i]
        n += 1 if open_lep[f] < lim else 0
        outside = (2 if up[f] < lim else 0) + (1 if down[f] < lim else 0)
        n += min(3 if bug('lanes') else 2, outside)
    return n


# --- checks ------------------------------------------------------------------------------------
def near(a, b, tol=0.03):
    return abs(a - b) <= tol * abs(b)


def checks():
    c = []

    def add(name, ok, what):
        c.append((name, bool(ok), what))
    add('n01', near(R[0], 7.0e-18, .01) and near(R[1], 1.76e-16, .01) and near(TH[0], 4.5e9, .01)
        and near(TH[1], 0.178e9, .01) and near(EHOLE[0] * EV, 1.05e19, .02) and
        near(EHOLE[1] * EV, 4.2e17, .02), 'the hole: r %.3g; %.3g m, heat %.3g; %.3g eV, E %.3g; %.3g J'
        % (R + TH + tuple(x * EV for x in EHOLE)))
    b1, b2 = tesla_of_eB(MW ** 2), tesla_of_eB(MH ** 2)
    add('n02', near(b1, 1.09e20, .01) and near(b2, 2.65e20, .01), 'fields %.3g, %.3g T' % (b1, b2))
    f = [field(FEW[i], i) for i in (0, 1)]
    add('n03', near(f[0], 2.9e23) and near(f[1], 9.1e19) and
        near(tesla_of_eB(eB_edge(FEW[0], 0)), f[0], 1e-3), 'at the edge, fewest lines: %.3g; %.3g T' % tuple(f))
    rr = [(reach(n[i], i, MH), reach(n[i], i, MW)) for n in (FEW, MOST, GRIP) for i in (0, 1)]
    add('n04', near(rr[0][0], 33) and near(rr[0][1], 51.4) and rr[1][0] < 1 and rr[1][1] < 1 and
        near(rr[4][1], 1.0e4, .05) and near(rr[5][1], 80, .05), 'bubble and belt in radii ' +
        ', '.join('%.3g/%.3g' % x for x in rr))
    num = [reach(n[i], i, MW * sqrt(SHIFT)) for i in (0, 1) for n in (FEW, FEWTOP)]
    add('n31', near(num[0], 62.4) and near(num[1], 74.9) and near(num[2], 1.11) and near(num[3], 1.33) and
        near(tesla_of_eB(SHIFT * MW ** 2), 7.4e19, .01), 'by numbers the belt reaches out to %.3g, %.3g; %.3g, %.3g radii' % tuple(num))
    add('n05', abs(step2(0, 1, MW, MW ** 2)) < 1e-6 * MW ** 2 and step2(0, .5, 1.0, 7.0) == 1.0 and
        step2(0, 0, 1.0, 7.0) == 8.0, 'lowest steps: spin one nought at eB = m^2, one half stays, none goes up')
    add('n06', w_lanes(FEW[0]) == FEW[0] - 1 and w_lanes(2) == 1, 'the W has N - 1 lanes a sign')
    sk = skin(8.7e9), skin(0.32e9)
    nt = lines_at_threshold(1)
    near_line = MW / sqrt(nt)
    add('n07', near(sk[0], 0.0059, .03) and near(sk[1], 7.9e-6, .03) and 8600 < nt < 12400 and
        SHIFT * nt < 8600 and near_line > 3 * TH[1], 'light-like only in a skin of %.2g; %.2g of the belt; threshold at %.5g lines, '
        'by numbers %.4g' % (sk[0], sk[1], nt, SHIFT * nt))
    hz, hh = (MZ / MW) ** 2, (MH / MW) ** 2
    add('n08', isclose(u_belt(1), u_plain(1)) and isclose(u_belt(hz), u_deep(hz, hz), rel_tol=1e-9) and
        near(u_deep(hh, hh) / u_plain(hh), 0.869, .01) and u_belt(1.2) / u_plain(1.2) > 0.96 and
        near(u_deep(1e6, hh) / u_plain(1e6), 0.777, .01),
        'lines weigh %.3f of plain at the inner rim, %.3f at 1.2 times the threshold, %.3f deep in'
        % (u_deep(hh, hh) / u_plain(hh), u_belt(1.2) / u_plain(1.2), u_deep(1e6, hh) / u_plain(1e6)))
    add('n09', lanes_out(0) == 8 and lanes_out(1) == 5, 'lanes that get off: %d; %d, the W adds none' %
        (lanes_out(0), lanes_out(1)))
    pe = [price([(ME, False)], i)[0] for i in (0, 1)]
    pm = [price([(ME, False), (MMU, False)], i)[0] for i in (0, 1)]
    pa = [price([(0.0, False)] * OUT[i], i)[0] for i in (0, 1)]
    add('n10', near(pe[0], .943, .005) and near(pe[1], .746, .005) and near(pm[0], .668, .005) and
        near(pm[1], .566, .01) and near(pa[0], 1 / 3, .001), 'price: electrons %.3f; %.3f, with muons %.3f; %.3f, '
        'every lane %.3f' % (pe[0], pe[1], pm[0], pm[1], pa[0]))
    pw = [price([(ME, False), (MW, True)], i)[0] for i in (0, 1)]
    pmw = [price([(ME, False), (MMU, False), (MW, True)], i)[0] for i in (0, 1)]
    add('n11', pe[0] - pw[0] < 0.03 and pe[1] - pw[1] < 1e-6 and pm[0] - pmw[0] < 0.005 and pw[0] < pe[0],
        'with W\'s sent as well: %.3f; %.3f, beside muons %.3f; %.3f' % (pw[0], pw[1], pmw[0], pmw[1]))
    roads = [sum((m < 4 * TH[i]) * k for m, k in ((ME, 1), (MMU, 1), (MTAU, 1), (2.2e6, 2), (1.27e9, 2), (172.6e9, 2), (4.7e6, 1),
             (93.5e6, 1), (4.18e9, 1))) for i in (0, 1)]
    add('n12', roads == [10, 6] and MW > 4 * TH[0] and lanes_out(0) <= min(9, roads[0]) and lanes_out(1) <= min(9, roads[1]),
        'roads far off: %d; %d a line, lanes at the edge 9: no more gets off, whatever gathers between; the W has none' % tuple(roads))
    wg = [w_share_of_glow(FEW[i], i) for i in (0, 1)]
    add('n13', wg[0] < 1e-8 and wg[1] == 0 or wg[1] < 1e-100, 'W\'s in the glow far off, at most %.1g; %.1g of it' % tuple(wg))
    way = HC / GW * 2 * sqrt(1 - .25)
    add('n14', near(HC / GW, 9.46e-17, .01) and way < 30 * R[0], 'a W of twice its weight lasts %.3g m, %.3g radii; %.3g'
        % (way, way / R[0], way / R[1]))
    q = [1.0, -1.0, 2 / 3, -1 / 3]
    ev1, v1, w1 = waves(1, 43000, q)
    ev0, v0, w0 = waves(0, 43000, q)
    z1 = int(np.sum(np.abs(ev1) < 1e-9 * ev1[-1]))
    z0 = int(np.sum(np.abs(ev0) < 1e-9 * ev0[-1]))
    net = max(abs(float(w0 @ v0[:, k])) for k in range(3))
    add('n15', z1 == 4 and z0 == 3 and net < 1e-9 * np.linalg.norm(w0) and isclose(ev1[-1], float(w1 @ w1), rel_tol=1e-9),
        'four kinds: %d weightless waves a pattern, %d in the even one, each of those with no net charge' % (z1, z0))
    g = [light_share_edge(FEW[i]) for i in (0, 1)]
    add('n16', near(g[0][0], 99.9, .01) and g[0][1] == 9 and near(g[1][0], 20, .02) and g[1][1] == 3 and
        near(g[0][0] / FEW[0], AL / pi, 1e-9), 'more light than charge: %.3g; %.3g lanes (l to %d; %d), 1 in %.0f'
        % (g[0][0], g[1][0], g[0][1], g[1][1], pi / AL))
    one = [AL * STEP[i] / 2 for i in (0, 1)]
    add('n17', near(one[0], 103e6, .02) and near(one[1], 4.1e6, .02), 'a first charge on the hole: %.3g; %.3g eV' % tuple(one))
    lw = [life_weightless(grip_soft(i), i, ALEDGE[i]) for i in (0, 1)]
    add('n18', near(lw[0], 4.7e-6, .03) and near(lw[1], 2.35e-5, .03) and lw[0] * 1e12 < GRIPBEATS[0] and
        lw[1] * 1e12 < GRIPBEATS[1], 'weightless ends: the hold is torn in %.2g; %.2g beats, asked %.1g; %.1g'
        % tuple(lw + list(GRIPBEATS)))
    wl = [weight_that_lasts(grip_soft(i), i, GRIPBEATS[i], ALEDGE[i]) for i in (0, 1)]
    add('n19', near(wl[0], 35e15, .05) and near(wl[1], .29e15, .05), 'lasts from %.3g; %.3g TeV a pole (1068: 37,000; 310)'
        % tuple(x / 1e12 for x in wl))
    cl = [climb(grip_soft(i), i, ALEDGE[i]) / wl[i] for i in (0, 1)]
    en = [grip_soft(i) * climb(grip_soft(i), i, ALEDGE[i]) / 2 / EHOLE[i] for i in (0, 1)]
    root = [cl[i] / sqrt(grip_soft(i)) for i in (0, 1)]
    add('n20', near(cl[0], 3.6e4, .05) and near(cl[1], 7.0e3, .05) and near(en[0], 2.0e-8, .1) and near(en[1], 3.0e-11, .1)
        and all(near(x, .8, .04) for x in root),
        'the last end comes in with %.2g; %.2g times its weight; all of them %.2g; %.2g E; that is %.2f; %.2f of the root of the '
        'lines, whatever the radius' % tuple(cl + en + root))
    d = drift_per_tenfold()
    add('n21', near(d, .122, .01) and near(d / AL, 16.7, .01) and isclose((1 / (4 * AL)) * 4 * AL, 1),
        'a weightless end would add %.3f to light\'s strength each tenfold, %.3g times what it is' % (d, d / AL))
    add('n22', near(1 / (2 * AL), 68.518, .001) and near(1 / (4 * AL * AL), 4694.7, .001) and
        isclose(sqrt(4 * pi * AL) * (2 * pi / sqrt(4 * pi * AL)), 2 * pi), 'one over: 68.5 charges, force 4,695 times')
    a = answer_to_still_lines(0.0), answer_to_still_lines(0.4)
    add('n23', abs(a[0]) < 1e-3 and abs(a[1] - .4) < 1e-3, 'still lines: loose ends answer %.1e, gathered ones %.3f of 0.4' % a)
    lk = [leak(1, i) for i in (0, 1)] + [leak(1.38e10, i) for i in (0, 1)]
    room = [(1.6e-19 / leak(1, i)) ** 3 * 9.4607e15 / 2.99792458e8 for i in (0, 1)]
    add('n28', max(room) < 1e-13 and lk[0] > 1e-12 and near(lk[0], 1.5e-12, .1) and near(lk[1], 1.3e-11, .1) and lk[2] > 1e-9,
        'loose ends: a still charge\'s lines creep in %.2g; %.2g m in a year, %.2g; %.2g m since our sky began, as deep as light\'s room '
        'after %.1g; %.1g s' % tuple(lk + room))
    add('n24', isclose(rod_end(.7), 1, rel_tol=1e-8) and thread_end_speed(0) == 1 and thread_end_speed(1) < .71,
        'a thread\'s free end runs at light\'s pace')
    dg = desk_gap(10), desk_gap(40)
    add('n25', near(dg[0], .041, .03) and isclose(dg[1] / dg[0], 2, rel_tol=1e-9), 'on a desk: %.3g eV at 10 T, twice that at 40' % dg[0])
    k = [grip_soft(i) for i in (0, 1)]
    add('n26', near(k[0], 2.0e9, .02) and near(k[1], 7.6e7, .01) and near(AL / ALEDGE[0], KAPPA[0], .01) and near(AL / ALEDGE[1], KAPPA[1], .02),
        'lines for the grip by light of 1/90; 1/95: %.3g; %.3g' % tuple(k))
    hh_ = higgs_hill(FEW[0], 0)
    add('n29', near(hh_, 2.92e12, .01) and hh_ / TH[0] > 600, 'the Higgs field\'s own parts at the edge: a hill of %.3g eV, %.3g heats' % (hh_, hh_ / TH[0]))
    hw = half_way(AL), half_way(1 / (4 * AL))
    add('n30', near(hw[0], 646, .01) and near(exp(min(hw[1], 9)), 1.147, .01), 'a weightless charge is halved after e^%.3g times the distance; an end after %.3g times' % (hw[0], exp(min(hw[1], 9))))
    turn = (FEW[0] / 2 - 1) / 2
    add('n27', near(turn * STEP[0] / rr[0][0], 9.2e12, .03), 'a neutrino that is to find a lane needs %.3g eV' % (turn * STEP[0] / rr[0][0]))
    return c


MUTANTS = ('magnet', 'wlanes', 'hyper', 'price', 'joint', 'pole', 'drift', 'filling', 'leak', 'thread', 'desk', 'lanes', 'soft', 'higgs', 'halves')
NUMBERS = {'AL': 1 / 128, 'MW': 91e9, 'MH': 91e9, 'GW': .21e9, 'NBITS': 2.5e28, 'FEW': (15800, 15800),
           'GRIP': (5.5e8, 2.2e7), 'KAPPA': (1., 1.), 'SHIFT': 1.3, 'OUT': (10, 6), 'H_E': 2.07e-15}


def run(quiet=False):
    bad = []
    for n, ok, w in checks():
        if not quiet:
            print(('ok   ' if ok else 'FAIL ') + n + '  ' + w)
        if not ok:
            bad.append(n)
    return bad


def rebuild():
    global R, STEP, TH, ROOM, EHOLE, S2
    R = tuple(radius(x) for x in ELL)
    STEP = tuple(HC / r for r in R)
    TH = tuple(s / (2 * pi) for s in STEP)
    ROOM = NBITS * log(2)
    EHOLE = tuple(1.5 * t * ROOM for t in TH)
    S2 = 1 - (MW / MZ) ** 2


def mutants():
    global BUG
    caught = 0
    for m in MUTANTS:
        BUG = m
        try:
            bad = run(True)
        except Exception as x:                          # a copy that can't even run doesn't count
            print(m, 'broke off:', type(x).__name__)
            bad = []
        BUG = None
        print('%-10s %s' % (m, 'caught by ' + ' '.join(bad) if bad else 'NOT CAUGHT'))
        caught += bool(bad)
    for k, v in NUMBERS.items():
        old = globals()[k]
        globals()[k] = v
        rebuild()
        try:
            bad = run(True)
        except Exception as x:
            print(k, 'broke off:', type(x).__name__)
            bad = []
        globals()[k] = old
        rebuild()
        print('%-10s %s' % (k, 'caught by ' + ' '.join(bad) if bad else 'NOT CAUGHT'))
        caught += bool(bad)
    n = len(MUTANTS) + len(NUMBERS)
    print('%d of %d broken copies caught' % (caught, n))
    return caught == n and not run(True)


def words(d, f):
    ok = True
    for row in csv.reader(open(f, encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE):
        if row and row[0].startswith('words'):
            t = open(os.path.join(d, row[1]), encoding='utf-8').read()
            n = t.count(row[2])
            print(row[1], 'stands', n, 'time(s)')
            ok &= n == 1
    return ok


if __name__ == '__main__':
    a = sys.argv[1:]
    if a[:1] == ['--mutants']:
        sys.exit(0 if mutants() else 1)
    if a[:1] == ['--words']:
        sys.exit(0 if words(a[1], a[2]) else 1)
    b = run()
    print('%d checks, %d failed' % (len(checks()), len(b)))
    sys.exit(1 if b else 0)
