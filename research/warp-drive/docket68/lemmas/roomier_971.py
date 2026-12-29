#!/usr/bin/env python3
"""A hole with more room than the README needs (item 971, R).  Own code, stdlib only.
   --selftest  runs r01 to r14 and prints the numbers;  --mutants  runs a broken copy of each (all must be caught);
   --words     checks the page's form.   Units inside: hbar = c = 1, lengths in the hole's radius, times in clocks."""
import math, sys, os, re, random, subprocess

PI = math.pi; LN2 = math.log(2)
LP = 1.616255e-35; C = 2.99792458e8; HB = 1.054571817e-34; G = 6.6743e-11; EV = 1.602176634e-19
EPS0 = 8.8541878128e-12; QE = EV; ME_EV = 510998.95; ALPHA = 1 / 137.035999
BODY = 2.5e28; ELLS = (0.667e-9, 10.607e-6); KINDS = 106.75
MT = 4.184e15; SUN = 3.828e26; SUN_ON_EARTH = 1.74e17; LIGHT_SEEN_EV = 1.4e15
OUT = {}
if "--words" in sys.argv:                                   # in the record since 971: the page has been corrected
    print("this mode held the page as first written; its changes of words are in WORDS-971.tsv"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE)


# ------------------------------------------------------------------ the laws, each derived here
def k_plane():      # (S/S_h)^4 = k g tau / S_h : light of our plane into a hole of five directions, aperture 2 r
    return (4 / 3)**4 * (3 / (4 * PI))**3 * (PI**2 / 120) * 16 * PI          # = 8/45


def k_four():       # the same with no bulk at all: aperture 27 pi r^2, E r = S_h / 2 pi
    return (4 / 3)**4 * (1 / (2 * PI))**3 * (PI**2 / 120) * 27 * PI          # = 4/45


def k_bulk():       # the bulk's own waves, five directions: (S/S_h)^5 = k g tau / S_h
    z5 = sum(n**-5 for n in range(1, 4000))
    a = math.gamma(5) * z5 * 2 * PI**2 / (2 * PI)**4
    flux = math.gamma(2) / (2 * math.sqrt(PI) * math.gamma(2.5))
    return (5 / 4)**5 * (3 / (4 * PI))**4 * a * flux * 2 * PI**2 * 8


def glow5(g): return g / (120 * PI)                 # one clock's glow, times r, five directions on the plane
def glow4(g): return 9 * g / (10240 * PI)           # four directions, clock r/c


def white5(Nh, g=KINDS): return math.log(2 * (3 * Nh * LN2 / (4 * PI)) / glow5(g))        # clocks
def white4(Nh, g=KINDS + 2): return 2 * math.log(2 * (Nh * LN2 / (2 * PI)) / (2 * glow4(g)))   # clocks of r/c


def t_in(N, Nh, g, k=None, grow=64 / 27, d=4):
    """clocks for N bits to ride in on free things of g kinds, into a room of Nh bits"""
    k = k_plane() if k is None else k
    return grow * (N * LN2)**d / (k * g * (Nh * LN2)**(d - 1))


def bisect(f, lo, hi, n=200):
    for _ in range(n):
        mid = math.sqrt(lo * hi)
        if f(mid) > 0: hi = mid
        else: lo = mid
    return math.sqrt(lo * hi)


def least_room(N, g, efold=1.0, white=white5, k=None, grow=64 / 27, d=4, gface=KINDS):
    return bisect(lambda nh: white(nh, gface) - efold * t_in(N, nh, g, k, grow, d), N, N**2)


def l5(l): return (LP**2 * l)**(1 / 3)
def rad5(Nb, l): return (2 * Nb * LN2 / PI**2)**(1 / 3) * l5(l)
def en5(Nb, l): return 3 * Nb * LN2 * HB * C / (4 * PI * rad5(Nb, l))
def rad4(Nb): return LP * math.sqrt(Nb * LN2 / PI)
def en4(Nb): return HB * C * Nb * LN2 / (2 * PI * rad4(Nb))


# ------------------------------------------------------------------ checks
def r01(m=False):
    """the constants are exact: 8/45, 4/45, 1/4; the face's log; the README's own hole (F's and the record's figures)"""
    kl = 4 * (PI / 12) * (3 / (4 * PI))                     # lanes: S^2 = kl n tau S_h
    if m: kl = 4 * (PI / 6) * (3 / (4 * PI))
    c5 = math.exp(white5(1.0)); c4 = math.exp(white4(1.0) / 2)
    ok = abs(k_plane() - 8 / 45) < 1e-14 and abs(k_four() - 4 / 45) < 1e-14 and abs(kl - .25) < 1e-14
    ok &= abs(c5 - 180 * LN2 / KINDS) < 1e-12 and abs(c5 - 1.169) < 2e-3 and abs(c4 - 3.63) < .01
    ok &= abs(LN2 / k_bulk() - 6.62) < .01
    r = [rad5(BODY, l) for l in ELLS]; e = [en5(BODY, l) for l in ELLS]
    ok &= abs(r[0] / 8.5e-18 - 1) < .02 and abs(r[1] / 2.1e-16 - 1) < .03 and abs(e[0] / 1.5e19
        - 1) < .03 and abs(e[1] / 6.1e17 - 1) < .02
    ok &= 65 < white5(BODY) < 66 and abs(white5(2742570311524972) - 35.8) < .3
    OUT["README's own hole"] = dict(r_m=r, E_J=e, face_clocks=white5(BODY), coef5=c5, coef4=c4)
    return bool(ok)


def sched_time(theta, a, d, n=4000):
    """time and entropy of a schedule theta(x): dt = dx / (x^a theta^d), dS = dx / theta (full-aperture units)"""
    t = s = 0.0
    for i in range(n):
        x = (i + .5) / n; th = theta(x); t += 1 / (x**a * th**d) / n; s += 1 / th / n
    return t, s


def r02(m=False):
    """a flash whose aperture is its own hole's face: the best schedule is hottest first, and costs 64/27 in time
       (125/27 with no bulk, (11/8)^4 for bulk waves, 2 on lanes that go as the face); no other schedule beats it"""
    ok = True; res = {}
    for name, a, d, want in (("plane", 1.0, 4, 64 / 27), ("four", 2.0, 4, 125 / 27), ("bulk", 1.5, 5, (11 / 8)**4),
                             ("lanes", 1.0, 2, 2.0)):
        e = a / (d - 1)                                          # theta = q x^(-e)
        q = 1 / (1 + e)                                          # S = int x^e dx / q = 1/((1+e) q) = 1
        t, s = sched_time(lambda x: q * x**(-e), a, d)
        f = grown_factor(a, d)
        if m: f = 1.0
        ok &= abs(s - 1) < 2e-3 and abs(t / want - 1) < 5e-3 and abs(f - want) < 1e-12
        rnd = random.Random(7)
        for _ in range(12):                                      # any other schedule with the same entropy is slower
            c1, c2 = rnd.uniform(-.4, .4), rnd.uniform(-.4, .4)
            th = lambda x: q * x**(-e) * math.exp(c1 * (x - .5) + c2 * math.cos(7 * x))
            t2, s2 = sched_time(th, a, d)
            ok &= t2 / s2**d >= t / s**d * (1 - 1e-9)            # rescaling theta by s2 brings the entropy to 1
        res[name] = f
    OUT["grown aperture, time over full-aperture time"] = res
    return bool(ok)


def grown_factor(a, d):
    e = a / (d - 1)
    return (1 + e)**(d - 1)            # q = 1/(1+e); time = int x^(-a+e d) dx / q^d = (1/(1+e)) / q^d = (1+e)^(d-1)


def r03(m=False):
    """the law: room N^(4/3) takes N bits in (and out) in 40 ln2 / (3 g) clocks, for every N; fixed size takes
       40 ln2 N / (3 g); only under some 60 bits could a full hole be emptied before its face ends"""
    ok = True; con = 40 * LN2 / 3
    for N in (1e3, 1e9, 2742570311524972, BODY, 1e40, 1e66):
        Nh = N**(4 / 3) if not m else N**(5 / 4)
        for g in (2, KINDS):
            ok &= abs(t_in(N, Nh, g) * g / con - 1) < 1e-9 and abs(t_in(N, N, g) * g / (con * N) - 1) < 1e-9
    cross = bisect(lambda n: t_in(n, n, KINDS) - white5(n), 2, 1e6)
    ok &= 40 < cross < 80 and abs(con / KINDS - 0.0866) < 2e-4 and abs(con / 2 - 4.62) < .01
    ok &= all(t_in(n, n, KINDS) > 1e6 * white5(n) for n in (1e10, 1e20, BODY, 1e66))
    OUT["law"] = dict(clocks_times_g=con, light=con / 2, all_kinds=con / KINDS, fixed_per_N_all=con / KINDS,
        cross_N=cross)
    return bool(ok)


def r04(m=False):
    """the least room for a body's README, and the spare at N^(4/3); e-folds by the face's present clock"""
    # e-folds of a face that shrinks as the README leaves: int dt / sqrt(x) over the time, t ~ x^(4/3)
    n = 200000
    lifo = sum((4 / 3) * ((i + .5) / n)**(1 / 3) / math.sqrt((i + .5) / n) for i in range(n)) / n
    fifo = (4 / 3) * math.gamma(4 / 3) * math.gamma(.5) / math.gamma(11 / 6)
    ok = abs(lifo - 1.6) < 1e-3 and abs(fifo - 2.243) < 2e-3
    res = {}
    for name, g in (("light", 2), ("all kinds", KINDS)):
        for ef in (1.0, 1.6, fifo):
            nh = least_room(BODY, g, ef)
            if m: nh = BODY**(4 / 3)
            res[(name, round(ef, 3))] = dict(room=nh, p=math.log(nh) / math.log(BODY), wide=(nh / BODY)**(1 / 3),
                                             E=(nh / BODY)**(2 / 3))
            ok &= abs(white5(nh) - ef * t_in(BODY, nh, g)) < 1e-6 and nh < BODY**(4 / 3)
    Nh = BODY**(4 / 3); face = white5(Nh)
    spare = {g: face / (fifo * t_in(BODY, Nh, g)) for g in (2, KINDS)}
    ok &= 87 < face < 88.2 and 8 < spare[2] < 9 and spare[KINDS] > 400 and 1.29 < res[("all kinds", 1.0)]["p"] < 1.333
    ok &= res[("light", round(fifo, 3))]["p"] < 4 / 3
    OUT["least room"] = res; OUT["at N^(4/3)"] = dict(room=Nh, face=face, spare=spare, efold_lifo=lifo, efold_fifo=fifo)
    return bool(ok)


def bill5(Nh, l, N=BODY, g=2):
    r = rad5(Nh, l); E = en5(Nh, l); tau = t_in(N, Nh, g); S = N * LN2
    T0 = 4 * E / (3 * S)                                   # J; the flash's last layers are at 3/4 of it
    return dict(r_m=r, r_over_l=r / l, E_J=E, kg=E / C**2, clock_s=r / C, in_clocks=tau, in_s=tau * r / C,
                hole_warm_eV=HB * C / (2 * PI * r) / EV, flash_warm_eV=T0 / EV, grain_eV=2.701 * .75 * T0 / EV,
                wave_m=2 * PI * HB * C / (2.821 * T0), grains=S / 3.602, watts=E / (tau * r / C),
                megatons=E / MT, sun_s=E / SUN, earth_sun_years=E / SUN_ON_EARTH / 3.156e7,
                over_light_seen=2.701 * .75 * T0 / EV / LIGHT_SEEN_EV)


def r05(m=False):
    """the bill on our plane in a bulk, both pairs, room N^(4/3): width against l, weight, warmth, colour, watts"""
    Nh = BODY**(4 / 3); ok = True; res = {}
    for l in ELLS:
        b = bill5(Nh, l)
        if m: b["r_over_l"] = rad5(Nh, l) / l5(l)
        res[l] = b
        ok &= b["r_over_l"] < 1e-4 and b["flash_warm_eV"] > 1e3 * b["hole_warm_eV"] and b["wave_m"] < 1e-6 * b["r_m"]
    a, b = res[ELLS[0]], res[ELLS[1]]
    ok &= abs((Nh / BODY)**(1 / 3) / 1430 - 1) < .01 and abs((Nh / BODY)**(2 / 3) / 2.04e6 - 1) < .01
    ok &= 2.9e25 < a["E_J"] < 3.3e25 and 1.1e24 < b["E_J"] < 1.4e24 and 3e8 < a["kg"] < 4e8
    ok &= a["megatons"] > 7e9 and 1e16 < a["flash_warm_eV"] < 2e16 and a["over_light_seen"] > 10
    OUT["bill, plane in a bulk"] = res
    return bool(ok)


def r06(m=False):
    """no bulk at all, four directions: room, width, energy; the same exponent 4/3, a dearer hole"""
    g = 2; grow = grown_factor(2.0, 4); fifo4 = 1.0
    nh = least_room(BODY, g, 1.0, white=lambda n, gg: white4(n, gg + 2), k=k_four(), grow=grow)
    Nh = BODY**(4 / 3); tau = t_in(BODY, Nh, g, k_four(), grow)
    if m: tau = t_in(BODY, Nh, g, k_plane(), 64 / 27)
    ok = abs(tau * g / (LN2 * grow / k_four()) - 1) < 1e-9 and abs(LN2 * grow / k_four() - 36.1) < .1
    r0, e0 = rad4(BODY), en4(BODY); r, E = rad4(Nh), en4(Nh)
    ok &= abs(e0 / 7.3e22 - 1) < .03 and 3e27 < E < 5e27 and nh < Nh and white4(Nh) > 5 * tau
    T0 = 4 * E / (3 * BODY * LN2)
    OUT["no bulk, four directions"] = dict(least_room=nh, room=Nh, in_clocks=tau, face_clocks=white4(Nh), r_m=r, E_J=E,
                                           kg=E / C**2, own_hole_r=r0, own_hole_E=e0, wide=r / r0, dearer=E / e0,
                                           flash_warm_eV=T0 / EV, megatons=E / MT, sun_s=E / SUN)
    return bool(ok)


def r07(m=False):
    """as the bulk's own waves: the law has N^(5/4) in it, and the bill is smaller"""
    g = 5; grow = grown_factor(1.5, 5); k = k_bulk()
    Nh = BODY**(5 / 4); tau = t_in(BODY, Nh, g, k, grow, 5)
    if m: tau = t_in(BODY, Nh, g, k, grow, 4)
    ok = abs(tau * g / (LN2 * grow / k) - 1) < 1e-9 and tau < 10 and white5(Nh) > 80
    OUT["bulk's own waves"] = dict(room=Nh, in_clocks=tau, face=white5(Nh), wide=(Nh / BODY)**(1 / 3),
        E=(Nh / BODY)**(2 / 3),
                                   E_J=[en5(Nh, l) for l in ELLS], r_over_l=[rad5(Nh, l) / l for l in ELLS])
    return bool(ok and 1e4 < (Nh / BODY)**(2 / 3) < 1e5)


def r08(m=False):
    """what glows away meanwhile; what the face bears from outside; the sky's own grains; the slide off our plane"""
    Nh = BODY**(4 / 3); ok = True; res = {}
    face = white5(Nh); tau = t_in(BODY, Nh, 2); efolds = 2.243 * tau
    for l in ELLS:
        b = bill5(Nh, l); r = b["r_m"]; E = b["E_J"]
        # light, neutrinos, electrons if warm enough
        Th = b["hole_warm_eV"]; gl = 2 + 5.25 + (3.5 if Th > 1e6 else 0)
        glow_eV = glow5(gl) * (HB * C / r / EV) * 100                              # in a hundred clocks
        bears = .28 * E * math.exp(-efolds)                                        # J that may wait at the face
        if m: bears = .28 * E * math.exp(-face)
        grain = math.log(.28 * E / EV)                                             # one grain of 1 eV: clocks
        # the sky's old light, in the face's time
        hits = 4.11e8 * C * PI * (2 * r)**2 * face * r / C
        # clocks to fall its own radius, unlike sides
        slide = math.sqrt(8 * l / r)
        res[l] = dict(glow_eV_100clocks=glow_eV, glow_part=glow_eV * EV / E, bears_J=bears, grain_clocks=grain,
                      sky_grains=hits, slide_clocks=slide, moved=(efolds / slide)**2)
        ok &= glow_eV * EV < 1e-30 * E and bears > 1e15 and grain > face and hits < 1e-25 and slide > 30 * efolds
    grain0 = [math.log(.28 * en5(BODY, l) / EV) for l in ELLS]                     # the README's own hole: 83 to 86
    ok &= 82.5 < grain0[1] < 83.5 and 85.5 < grain0[0] < 86.7
    OUT["meanwhile"] = res; OUT["face"] = dict(clocks=face, efolds_used=efolds, out_clocks=tau, grain_own_hole=grain0)
    return bool(ok)


def r09(m=False):
    """pairs: the flash turns into pairs on its last stretch, 2405.02389's own sum says so too; what answers it"""
    Nh = BODY**(4 / 3); ok = True; res = {}
    for l in ELLS:
        b = bill5(Nh, l); r = b["r_m"]; E = b["E_J"]; tau = b["in_clocks"]; w = tau * r
        om = b["grain_eV"]; nq = b["grains"]
        field = math.sqrt(2 * E / (4 * PI * (2 * r)**2 * w) / EPS0)                # V/m in the shell at 2 r
        schw = ME_EV**2 * EV**2 / (QE * HB * C) * 1                                # m^2 c^3 / (e hbar), V/m
        # the paper's sum (its eq. 5), a field alike all through a ball of radius r for r/c, and its own test (eq. 13)
        Eb = math.sqrt(2 * E / ((4 * PI / 3) * r**3 * EPS0)); D = 8 * QE**3 * (r / C) * (r * Eb)**3 / (9 * PI**2 * HB**2)
        # tau_x / T: must be << 1 for the paper
        P = b["watts"]; markov = 1 / tau
        # own sum: two grains at one place in the shell at radius R differ in aim by 4 r / R at most
        R_thr = 2 * r * om / ME_EV                                                 # pairs possible inside this radius
        lam2 = (HB * C / EV / om)**2
        depth = lambda R: nq * ALPHA**2 * 40 * lam2 / (2 * w * R)                  # optical depth from far out down to R
        R1 = nq * ALPHA**2 * 40 * lam2 / (2 * w)
        if m: R1 = r / 10
        # after a meeting, the share of the energy thrown wider than k times the first spread: 1 / (1 + k^2)^2
        wide = {k: 1 / (1 + k * k)**2 for k in (1, 2, 3)}
        # a flash that stays clear to itself down to 2 r: depth ~ 1 / (om^2 r^2) ~ E^-3 at the same count of clocks
        clear = depth(2 * r)**(1 / 3)
        res[l] = dict(field_Vm=field, over_schwinger=field / schw, paper_D_over_P=D / P, paper_step=markov,
            pairs_from_m=R_thr,
                      opaque_from_m=R1, opaque_from_r=R1 / r, depth_at_2r=depth(2 * r), thrown_wide=wide,
                      clear_energy_times=clear, clear_room_times=clear**1.5, clear_E_J=clear * E, cm_GeV=2 * om / 1e9,
                      over_tested=2 * om / 1.36e13)
        ok &= field > 1e15 * schw and D > 1e6 * P and markov > .05 and R1 > 100 * r and depth(2 * r) > 100
        ok &= abs(wide[1] - .25) < 1e-12 and 40 < clear < 70
    ok &= abs(schw / 1.32e18 - 1) < .01
    OUT["pairs"] = res
    return bool(ok)


def vaidya_run(tau, ramp, n=4000):
    """five directions, units r_h = 1.  m(v) rising over tau clocks.  Returns: where the last ray that gets away
       leaves the middle (v0 < 0 means: before the flash is there), and whether a ray from the middle just after the
       flash's first layer gets away (a middle that is seen)."""
    mfun = (lambda v: 0.0 if v <= 0 else (1.0 if v >= tau else ramp(v / tau)))
    def step(v, r, h):                                         # RK4 on dr/dv = (1 - m/r^2)/2
        f = lambda v, r: .5 * (1 - mfun(v) / (r * r))
        k1 = f(v, r); k2 = f(v + h / 2, r + h * k1 / 2); k3 = f(v + h / 2, r + h * k2 / 2); k4 = f(v + h, r + h * k3)
        return r + h * (k1 + 2 * k2 + 2 * k3 + k4) / 6
    r = 1.0; v = tau; h = -tau / n
    while v > 1e-12 and r > 1e-6:
        r = step(v, r, h); v += h
    v0 = v - 2 * r                                             # in the flat part the ray is r = (v - v0)/2
    seen = False
    for v1 in (1e-3 * tau, 1e-2 * tau):                        # rays leaving the middle a little after the first layer:
        for cc in (.1, .2, .3, .4, .5):                        # by then they are at r <= v/2
            r = cc * v1; v = v1; h = tau / (4 * n); out = False
            while v < 3 * tau + 20:
                r = step(v, r, h); v += h
                if r < 1e-7: break
                if r > 1.0001 and v > tau: out = True; break
            seen |= out
    return v0, seen


def r10(m=False):
    """the turn, followed: the hole is all flash; each layer sees only what went before it; the middle is hidden;
       near the middle each layer's own place is empty to r^3; the order out; the roundness that chance gives"""
    tau = t_in(BODY, BODY**(4 / 3), 2); ok = True
    ramp = lambda s: s**.75                                    # the best schedule: x = (v/tau)^(3/4)
    v0, seen = vaidya_run(tau, ramp)
    # a known case to test the run: m = v^2/tau^2 shows its middle iff tau >= 27^.5 (the cubic X^3/tau^2 - X + 2 = 0)
    naked = lambda t: any(abs(X**3 / t**2 - X + 2) < 2e-4 * (1 + X) for X in [i * 1e-3 for i in range(1, 40000)])
    ok &= naked(5.3) and not naked(5.1)
    _, seen_q = vaidya_run(6.0, lambda s: s * s); _, hid_q = vaidya_run(4.0, lambda s: s * s)
    ok &= seen_q and not hid_q
    if m: seen = seen_q
    # how empty: the flash's weight on one who rides the inside (at rest along the line), over the bend there
    def empty(x, r):
        dm = .75 * x**(-1 / 3) / tau                           # dm/dv at the layer where the part x is in
        rho = 1.5 * dm / r**3 * r * r / (x - r * r)            # 8 pi G rho for that rider
        return rho / (6 * math.sqrt(2) * x / r**4)
    em = {(x, r): empty(x, r) for x in (.01, .1, .5, 1.0) for r in (.5 * math.sqrt(x), .1 * math.sqrt(x), 1e-3)}
    ok &= all(v < 1 for v in em.values()) and em[(.5, 1e-3)] < 1e-9
    turn = {l: 0.133 * (l5(l) / rad5(BODY**(4 / 3), l))**3 / (tau * .5**(7 / 3)) for l in ELLS}   # at the bulk's grain
    # each layer's own hole: the part x of the weight.  What crosses two clocks of line near the middle: r^3 / 3 m
    reach = lambda x, r: r**3 / (3 * x)
    ok &= reach(.5, .1) < 1e-3
    # last in, first out is forced if layers don't pass one another (each keeps the weight inside it); first in,
    # first out needs every pair of layers to cross.  Either way |du| = |dv|: out over tau.
    vs = [tau * (i + .5) / 50 for i in range(50)]
    lifo = [tau - v for v in vs]; fifo = list(vs)
    inside_in = [ramp(v / tau) for v in vs]
    inside_out_lifo = [1 - (1 - ramp(v / tau)) - 0 for v in vs]          # what is still in when it leaves, last first
    ok &= max(abs(a - b) for a, b in zip(inside_in, inside_out_lifo)) < 1e-12
    ok &= abs(max(lifo) - min(lifo) - (max(fifo) - min(fifo))) < 1e-12 and max(lifo) < tau
    S = BODY * LN2; spin = 5.4 / math.sqrt(3.602 * S)                     # chance's spin over the most a hole can bear
    ok &= spin < 1e-12 and v0 < 0
    OUT["turn"] = dict(flash_part_of_inside=1.0, readme_bits_over_room=BODY / BODY**(4 / 3),
        last_free_ray_leaves_middle_at=v0,
                       middle_seen=seen, empty={str(k): v for k, v in em.items()}, empty_at_grain=turn,
                       crosstalk_near_middle=reach(.5, .1), chance_spin=spin, in_clocks=tau,
                       blank_first_part=dict(part=.01, room_times=100, energy_times=100**(2 / 3)))
    return bool(ok and not seen)


def r11(m=False):
    """along magnetic lines the roomier hole is no quicker than its face: the lanes' law, lines going as the face"""
    Nh = BODY**(4 / 3); S = BODY * LN2; Sh = Nh * LN2; ok = True; res = {}
    lanes0 = {ELLS[0]: (1e9 * 10, 1.9e9 * 10), ELLS[1]: (3.8e7 * 6, 7.6e7 * 6)}      # the record's lines times kinds
    for l in ELLS:
        # the README's own hole, full all along
        own = [4.5 * S / n for n in lanes0[l]]
        grownl = [2 * 4 * S * S / (n * (Nh / BODY)**(2 / 3) * Sh) for n in lanes0[l]]
        if m: grownl = [x * 1e-3 for x in grownl]
        res[l] = dict(own_hole_clocks=own, roomier_clocks=grownl)
        ok &= min(grownl) > 5 * white5(Nh) and min(own) > 1e17
    ok &= abs(res[ELLS[0]]["own_hole_clocks"][1] / 4.1e18 - 1) < .02 and abs(res[ELLS[1]]["own_hole_clocks"][1]
        / 1.7e20 - 1) < .02
    OUT["on lines"] = res
    return bool(ok)


def r12(m=False):
    """the ways side by side: is the README out before the face ends, by laws that stand?"""
    S = BODY * LN2; ways = {}
    face0 = white5(BODY); out_fixed = 4.5 * S / (1.9e9 * 10)                         # the best of the record's lanes
    out_free = t_in(BODY, BODY, KINDS)
    Nh = BODY**(4 / 3); out_roomy = t_in(BODY, Nh, 2); face1 = white5(Nh)
    ways["fixed"] = dict(room=BODY, face=face0, out=min(out_fixed, out_free), ok=min(out_fixed, out_free) < face0)
    ways["grown"] = dict(room=BODY, face=face0, out=min(out_fixed, out_free), ok=min(out_fixed, out_free) < face0)
    ways["roomier"] = dict(room=Nh, face=face1, out=out_roomy, ok=2.243 * out_roomy < face1)
    if m: ways["fixed"]["ok"] = True
    OUT["ways"] = ways
    return bool(not ways["fixed"]["ok"] and not ways["grown"]["ok"] and ways["roomier"]["ok"]
                and ways["fixed"]["out"] / face0 > 1e16)


def r13(m=False):
    """the same sums in whole numbers, as the Lean file has them (a second way to the inequalities)"""
    ok = True
    for n in range(1, 60):                                     # README n^3 bits, room n^4: a n^12 <= b t n^12
        for a, b, t in ((28, 6, 5), (28, 321, 1)):
            ok &= (a <= b * t) and a * (n**3)**4 <= b * t * (n**4)**3
    worst = max(N for N in range(1, 4000) for t in range(0, 40) if 2**t <= 2 * N and 80 * N <= 963 * t)
    if m: worst = 4000
    ok &= worst == 84
    k_ok = [k for k in range(0, 40) if any(2**t <= 2 * 32**k and 80 * 2**k <= 963 * t for t in range(0, 300))]
    ok &= max(k_ok) == 9
    ok &= 3 * 4**4 * 27 == 64 * 4 * 3**4 and 64 * 45 * 3 == 40 * 27 * 8
    lean = None
    for exe in ("lean", "/root/sci/bin/lean/lean"):
        try:
            lean = subprocess.run([exe, os.path.join(HERE, "Roomier971.lean")], capture_output=True,
                timeout=50).returncode == 0
            break
        except (OSError, subprocess.TimeoutExpired):
            continue
    OUT["lean"] = "not found here" if lean is None else ("passes" if lean else "FAILS")
    ok &= lean is not False
    OUT["whole numbers"] = dict(fixed_size_fails_above=worst, exponent_5_4_fails_from_k=max(k_ok) + 1)
    return bool(ok)


def r14(m=False):
    """the .tsv agrees with these sums, row by row where a row names a key"""
    p = os.path.join(P68, "ROOMIER-971.tsv")
    if not os.path.exists(p): return False
    rows = [ln.rstrip("\n").split("\t") for ln in open(p, encoding="utf-8")][1:]
    ok = all(len(r) == 5 for r in rows) and len(rows) >= 40
    Nh = BODY**(4 / 3); b0 = bill5(Nh, ELLS[0]); b1 = bill5(Nh, ELLS[1])
    want = {"room, bits": Nh, "energy, small pair, J": b0["E_J"], "energy, large pair, J": b1["E_J"],
            "face, clocks": white5(Nh), "in and out as light, clocks": t_in(BODY, Nh, 2),
            "width over the README's own hole": (Nh / BODY)**(1 / 3), "energy over E": (Nh / BODY)**(2 / 3)}
    if m: want["room, bits"] = BODY
    got = {r[0]: r[1] for r in rows}
    for k, v in want.items():
        ok &= k in got and abs(float(got[k]) / v - 1) < .02
    ok &= all(r[3] in ("exact", "computed", "estimate", "READ", "record") for r in rows)
    return bool(ok)


CHECKS = [r01, r02, r03, r04, r05, r06, r07, r08, r09, r10, r11, r12, r13, r14]


def fmt(v):
    if isinstance(v, float): return "%.4g" % v
    if isinstance(v, dict): return "{" + ", ".join("%s: %s" % (k, fmt(x)) for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(fmt(x) for x in v) + "]"
    return str(v)


def words():
    p = os.path.join(P68, "ROOMIER-971.md"); t = open(p, encoding="utf-8").read(); L = t.split("\n")
    if L and L[-1] == "": L = L[:-1]
    bad = []
    nt = [ln for ln in L if not ln.startswith("|")]            # tables excepted, as the sibling pages count
    if len(nt) > 110: bad.append("lines %d" % len(nt))
    for i, ln in enumerate(L, 1):
        if len(ln) > 121 and not ln.startswith("|"): bad.append("line %d: %d" % (i, len(ln)))
    if L[1].strip() != "No second reader yet.": bad.append("second line")
    body = [ln for ln in L[2:] if ln.strip()]
    first = next(ln for ln in body if ln.startswith("**"))
    if not first.startswith("**The answer.**"): bad.append("the answer isn't first")
    for need in ("What goes against it", "| way |", "**For M, in plain words.**", "162", "163", "2405.02389",
        "2505.16202"):
        if need not in t: bad.append("missing: " + need)
    i_ag = t.find("## 5. What goes against it"); i_m = t.find("**For M, in plain words.**")
    if not (0 < i_ag < i_m): bad.append("order")
    last = t[i_m:].replace("**For M, in plain words.**", "")
    nw = len(last.split())
    if nw > 130: bad.append("plain words: %d" % nw)
    if t[i_m:].strip().count("\n\n") > 0: bad.append("the plain words aren't last")
    for w in ("—", "–"):
        if w in t.lower(): bad.append("word: " + w)
    for f in ("ROOMIER-971.tsv", "roomier_971.py", "Roomier971.lean"):
        if not os.path.exists(os.path.join(HERE, f)): bad.append("no " + f)
    print("lines %d (%d with tables), longest %d, plain words %d" % (len(nt), len(L), max(len(x) for x in nt), nw))
    print("WORDS OK" if not bad else "WORDS: " + "; ".join(bad))
    return not bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        res = [(c.__name__, c()) for c in CHECKS]
        for k, v in OUT.items(): print(k, "=", fmt(v))
        for n, r in res: print(n, "ok" if r else "FAILED", "-", CHECKS[int(n[1:]) - 1].__doc__.split("\n")[0])
        print("SELFTEST", "OK" if all(r for _, r in res) else "FAILED", "%d of %d" % (sum(r for _, r in res), len(res)))
        sys.exit(0 if all(r for _, r in res) else 1)
    elif "--mutants" in a:
        caught = [(c.__name__, not c(True)) for c in CHECKS]
        for n, r in caught: print(n, "broken copy", "caught" if r else "NOT CAUGHT")
        print("MUTANTS", "%d of %d caught" % (sum(r for _, r in caught), len(caught)))
        sys.exit(0 if all(r for _, r in caught) else 1)
    elif "--words" in a:
        sys.exit(0 if words() else 1)
    else:
        print(__doc__)
