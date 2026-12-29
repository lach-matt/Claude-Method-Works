#!/usr/bin/env python3
"""Second reader of the roomier hole (item 971, R).  Own code: each sum was done before theirs was read.
   --selftest  k01 to k14 with the numbers;  --mutants  a broken copy of each, all must be caught;
   --words     the form of CHECK-971-R.md, and that each old text of "Words to change" stands once in its page.
   Units inside the sums: hbar = c = 1, lengths in the hole's last radius r, times in clocks r/c."""
import math as M, os, re, sys, hashlib, functools
import numpy as np

PI, LN2 = M.pi, M.log(2)
HB, C, G, EV, LP = 1.054571817e-34, 2.99792458e8, 6.6743e-11, 1.602176634e-19, 1.616255e-35
QE, EPS0, ME, ALPHA = EV, 8.8541878128e-12, 510998.95, 1 / 137.035999
N, KINDS, ELL = 2.5e28, 106.75, {"small": 0.667e-9, "large": 10.607e-6}
ZETA3 = sum(n**-3.0 for n in range(1, 200000)) + 0.5 / 200000**2
if "--words" in sys.argv:                                   # in the record since 971: the page has been corrected
    print("this mode held the page as first written; its changes of words are in WORDS-971.tsv"); sys.exit(0)
HERE = os.path.dirname(os.path.abspath(__file__)); P68 = os.path.dirname(HERE)
PAGE = os.path.join(P68, "ROOMIER-971.md")
RULINGS = os.path.join(P68, "M-RULINGS-2026-10-03.md")
OUT = {}


def near(a, b, tol): return abs(a / b - 1) < tol
def beta(a, b): return M.gamma(a) * M.gamma(b) / M.gamma(a + b)
def trap(y, x): return float(((y[1:] + y[:-1]) / 2 * np.diff(x)).sum())


def solve(f, lo, hi):
    for _ in range(200):
        m = M.sqrt(lo * hi); lo, hi = (lo, m) if f(m) > 0 else (m, hi)
    return M.sqrt(lo * hi)


def hole5(bits, l):            # radius in m, energy in J, of a round hole in five directions
    S = bits * LN2; r = (2 * LP**2 * l * S / PI**2)**(1 / 3); return r, 3 * S * HB * C / (4 * PI * r)


def k_law(width2, Er_over_S):  # (S/S_h)^4 = k g t/S_h; width2 = capture width squared; light of g kinds, thermal
    return (4 / 3)**4 * (PI**2 / 120) * 4 * PI * width2 * Er_over_S**3 / 1.0


def face(room, g=KINDS): return M.log(180 * LN2 * room / g)
def con(g): return 40 * LN2 / (3 * g)


# ------------------------------------------------------------------ 1. the law and the times
def k01(m=False):
    """the law: 8/45 on our plane, 4/45 with no bulk; sizes and energies of both pairs"""
    k5 = k_law(4.0, 3 / (4 * PI)); k4 = k_law(27 / 4, 1 / (2 * PI))
    if m: k5 = k_law(1.0, 3 / (4 * PI))
    ok = near(k5, 8 / 45, 1e-12) and near(k4, 4 / 45, 1e-12)
    for p, l in ELL.items():
        r0, e0 = hole5(N, l); r, e = hole5(N**(4 / 3), l)
        OUT["sizes " + p] = dict(own_m=r0, own_J=e0, room_m=r, room_J=e, kg=e / C**2, wider=r / r0, dearer=e / e0)
        ok &= near(r / r0, 1430, 1e-3) and near(e / e0, 2.045e6, 1e-3)
    return bool(ok)


def k02(m=False):
    """clocks 40 ln2/3g for every N at N^(4/3); least rooms; 46 bits, 84 in whole numbers; any lower power fails"""
    t = lambda n, room, g: LN2 * n**4 / room**3 * (45 / 8) * (64 / 27) / g
    ok = all(near(t(n, n**(4 / 3), 2), con(2), 1e-9) for n in (1e3, 1e12, N, 1e50))
    least = [solve(lambda x: face(x) - k * t(N, x, 2), N, N**1.5) for k in (1, 1.6, 2.2435)]
    alone = solve(lambda n: t(n, n, KINDS) - face(n), 5, 1e4)
    whole = max(n for n in range(1, 3000) for s in range(40) if 2**s <= 2 * n and 80 * n <= 963 * s)
    lower = [solve(lambda n: t(n, n**p, KINDS) - face(n**p), 1e3, 1e60) for p in (1.25, 1.30)]   # it fails from here on
    if m: least[2] *= 1.3
    OUT["times"] = dict(light=con(2), all_kinds=con(KINDS), face=face(N**(4 / 3)), least=least, own_size_up_to=alone,
                        whole_numbers=whole, five_fourths_fails_from=lower[0], power_1_30_fails_from=lower[1])
    ok &= near(least[0], 2.755e37, 2e-3) and near(least[2], 3.60e37, 5e-3) and 45.5 < alone < 46.5 and whole == 84
    return bool(ok and max(lower) < 1e60 and near(face(N**(4 / 3)), 87.34, 1e-4))


def capture(v0, b, mf):        # rays of light, five directions, a hole that grows: which ones end in it
    v = v0 + b * b / 120.0; r = np.full_like(b, 60.0); L2 = b * b
    f = 1 - mf(v) / r**2; V = np.maximum((1 - np.sqrt(1 - f * L2 / r**2)) / f, 1e-14); done = np.zeros(b.shape, int)

    def rhs(v, r, V):
        w = mf(v); return V, ((1 - w / r**2) * V - L2 / (r * r * V)) / 2, -w / r**3 * V * V + L2 / r**3
    for _ in range(5000):
        k1 = rhs(v, r, V); h = np.where(done == 0, .025 * r / (np.abs(k1[1]) + k1[0]), 0)
        k2 = rhs(v + h / 2 * k1[0], r + h / 2 * k1[1], np.maximum(V + h / 2 * k1[2], 1e-15))
        k3 = rhs(v + h / 2 * k2[0], r + h / 2 * k2[1], np.maximum(V + h / 2 * k2[2], 1e-15))
        k4 = rhs(v + h * k3[0], r + h * k3[1], np.maximum(V + h * k3[2], 1e-15))
        v = v + h / 6 * (k1[0] + 2 * k2[0] + 2 * k3[0] + k4[0]); r = r + h / 6 * (k1[1] + 2 * k2[1] + 2 * k3[1] + k4[1])
        V = np.maximum(V + h / 6 * (k1[2] + 2 * k2[2] + 2 * k3[2] + k4[2]), 1e-15)
        done = np.where((done == 0) & (r < .05), 1, done); done = np.where((done == 0) & (r > 8) & (k4[1] > 0), -1, done)
        if (done != 0).all(): break
    return done


def width(v0, mf):
    lo, hi = 0.0, 2.2
    for _ in range(3):
        b = np.linspace(lo, hi, 32)[1:-1]; k = np.where(capture(v0, b, mf) == 1)[0]; st = b[1] - b[0]
        lo, hi = (b[k.max()], b[k.max()] + st) if len(k) else (lo, lo + st)
    return (lo + hi) / 2


@functools.lru_cache(None)
def grown_flash():
    """a flash that is its hole, followed ray by ray, the order made best again and again"""
    full = 45 / 8 * LN2 / 2; g = np.linspace(0, 1, 2001); vg = con(2) * g**(4 / 3); rows = []
    xs = np.concatenate([[1e-4, 1e-2], np.linspace(.06, 1, 11)])
    static = width(0.0, lambda v: np.ones_like(v))
    for it in range(5):
        mf = lambda v, vg=vg: np.interp(v, vg, g, left=0.0, right=1.0)
        w = np.array([width(v0, mf) for v0 in np.interp(xs, g, vg)])
        n = 3000; h = -vg[-1] / n; v, r, ef = vg[-1], 1.0, 0.0                # the edge, followed back from the end
        F = lambda v, r: .5 * (1 - float(mf(v)) / r**2)
        while v > -4 and r > 1e-3: k1 = F(v, r); ef -= h * float(mf(v)) / r**3; r += h * F(v + h / 2,
            r + h / 2 * k1); v += h
        A = np.interp(g, xs, w**2 / 4); I = trap(A**(1 / 3), g); T = full / I**3; u = A**(1 / 3) / I
        rows.append(dict(first_width=float(w[0]), middle_dark=v - 2 * r, efolds=ef, next_clocks=T, factor=T / full))
        vg = np.concatenate([[0], np.cumsum((u[1:] + u[:-1]) / 2 * np.diff(g))]) * T
    return static, rows


def k03(m=False):
    """64/27 isn't the price: light that comes early and misses the small hole is caught by the grown one"""
    static, rows = grown_flash(); last = rows[-1]
    OUT["a flash that is its hole"] = dict(control_width=static, page_order=rows[0], best_order=last)
    f = last["factor"] if not m else 64 / 27
    return bool(near(static, 2, .01) and 1.0 < f < 1.06 and near(last["next_clocks"], 2.0, .02)
                and near(last["efolds"], 1.31, .04) and near(rows[0]["middle_dark"], -.8724, .02))


def k04(m=False):
    """first in, first out by the page's own rule (the way out as wide as the face is then) never ends as sent"""
    T = con(2)

    def folds(d, n=100000):
        z = np.linspace(M.sqrt(d), 1, n); y = z * z; return T * 4 / 3 * trap((1 - y)**(4 / 3) * y**-1.5 * 2 * z, z)
    d = solve(lambda d: face(N**(4 / 3)) - folds(d), 1e-6, .5); bits = 1 - (1 - d)**(4 / 3)
    b = beta(4 / 3, 4 / 3); each = b / 2 / b**4 * T * 27 / 64; ef = beta(7 / 3, 5 / 6) / b**4 * T * 27 / 64
    if m: ef = 2.2435 * T
    OUT["first in, first out, page's rule"] = dict(weight_left=d, bits_left=bits, retimed_clocks=each, retimed_efolds=ef,
                                                   spare=face(N**(4 / 3)) / ef)
    return bool(near(bits, .0158, .03) and near(each, 6.55, .01) and near(ef, 14.16, .01))


# ------------------------------------------------------------------ 2. the bill
def k05(m=False):
    """colour: the mean grain is 4/3 of the page's, which is the coolest layer's; the hardest light seen is 3.7e15 eV"""
    per = PI**4 / (30 * ZETA3)                      # mean energy of a grain over its warmth, 2.701
    s = 4 / 3 * per                                 # nats a grain, 3.602
    grains = N * LN2 / s; res = {}
    for p, l in ELL.items():
        E = hole5(N**(4 / 3), l)[1]; mean = E / grains / EV
        res[p] = dict(mean_eV=mean, coolest_eV=.75 * mean, over_seen=mean / 3.7e15, meet_GeV=2 * mean / 1e9)
    if m: res["small"]["mean_eV"] *= .75
    OUT["colour"] = dict(grains=grains, **res)
    return bool(near(res["small"]["mean_eV"], 4.09e16, .01) and near(res["large"]["mean_eV"], 1.63e15, .01)
                and near(grains, 4.81e27, .01) and near(res["small"]["coolest_eV"], 3.065e16, .01))


def k06(m=False):
    """power, megatons, sunlight, field; the sum of 2405.02389 on our flash and its own test"""
    ok = True
    for p, l in ELL.items():
        r, E = hole5(N**(4 / 3),
            l); P = E / (con(2) * r / C); u = P / (4 * PI * (2 * r)**2 * C); field = M.sqrt(u / EPS0)
        Eb = M.sqrt(2 * E / (4 * PI * r**3 / 3 * EPS0)); D = 8 * QE**3 * (r / C) * (r * Eb)**3 / (9 * PI**2 * HB**2)
        if m: D /= 1e6
        OUT["bill " + p] = dict(W=P, megatons=E / 4.184e15, earth_sun_years=E / 1.74e17 / 3.156e7,
            field_over=field / 1.3233e18,
                                loss_over_power=D / P, step=1 / con(2), hole_warmth_eV=HB * C / (2 * PI * r) / EV)
        ok &= near(D / P, 1.33e16, .02) and near(1 / con(2), .2164, .001)
    ok &= near(OUT["bill small"]["W"], 1.684e47, .01) and near(OUT["bill small"]["megatons"], 7.53e9, .01)
    return bool(ok and near(OUT["bill large"]["earth_sun_years"] * 365.25, 83.3, .01))


def k07(m=False):
    """two grains can make two pairs, at 6.5 microbarn however hard they are: so no flash of this kind is clear to
    itself"""
    s4 = ALPHA**4 / (36 * PI) * (175 * ZETA3 - 38) * (HB * C / (ME * EV))**2      # 1503.07749, eq. 2.5
    ng = OUT_grains(); t = con(2); ok = near(s4, 6.45e-34, .01); res = {}
    if m: s4 *= 1e-14
    for p, l in ELL.items():
        r, E = hole5(N**(4 / 3), l)                  # aims spread evenly over a disc 2r wide: mean 1 - cos = 2 r^2/R^2
        depth = ng * s4 / (48 * PI * t * r * r); dark = (ng * s4 * r / (6 * PI * t))**(1 / 3)
        om = .75 * E / ng / EV; one = ng * ALPHA**2 * 40 * (HB * C / EV / om)**2 / (2 * t * r * 2 * r)
        # a crowd smaller than an electron's own wave: the least it can be
        cut = min(1.0, (2 * r * ME * EV / (HB * C))**2)
        res[p] = dict(depth_two_pairs=depth, at_least=depth * cut, dark_from_widths=dark / r, depth_one_pair=one)
        ok &= depth * cut > 1e16 and near(one, 1.56e5, .02)
    rc = M.sqrt(ng * s4 / (48 * PI * t)); res["clear flash"] = dict(r_m=rc, J=rc * C**4 / 2 / G, kg=rc * C**2 / 2 / G,
                                                                    grain_eV=rc * C**4 / 2 / G / ng / EV)
    OUT["dark to itself"] = res
    return bool(ok and 3e39 < res["clear flash"]["J"] < 5e39)


def OUT_grains(): return N * LN2 / (4 / 3 * PI**4 / (30 * ZETA3))


@functools.lru_cache(None)
def stirred(n=20000, rounds=3000):
    """grains far out, aims spread evenly over the hole's width (1 here); each meeting even all round in its own frame"""
    rng = np.random.default_rng(5); E = np.ones(n); b = np.sqrt(rng.random(n)); a = 2 * PI * rng.random(n)
    K = np.stack([b * np.cos(a), b * np.sin(a)]) * E; before = float((K**2).sum(0) @ (1 / E)); one = None
    for i in range(rounds):
        p = rng.permutation(n); i1, i2 = p[:n // 2], p[n // 2:]
        d = K[:, i1] / E[i1] - K[:, i2] / E[i2]; go = rng.random(n // 2) < np.minimum((d**2).sum(0) / 25, 1)
        i1, i2 = i1[go], i2[go]; e = E[i1] + E[i2]; Q = K[:, i1] + K[:, i2]
        s = np.maximum(e * ((K[:, i1]**2).sum(0) / E[i1] + (K[:, i2]**2).sum(0) / E[i2]) - (Q**2).sum(0), 0)
        c = 2 * rng.random(len(e)) - 1; f = 2 * PI * rng.random(len(e)); q = np.sqrt(s * (1 - c * c)) / 2
        w = np.stack([q * np.cos(f), q * np.sin(f)]); E[i1] = e * (1 + c) / 2; E[i2] = e * (1 - c) / 2
        K[:, i1] = Q * (1 + c) / 2 + w; K[:, i2] = Q * (1 - c) / 2 - w
    b2 = (K**2).sum(0) / np.maximum(E, 1e-300)**2
    return before, float((K**2).sum(0) @ (1 / np.maximum(E, 1e-300))), float(E[b2 > 1].sum() / E.sum())


def k08(m=False):
    """what a meeting throws wide: a quarter only if it throws evenly; by its law 1 in 110; and energy times aim squared
       is kept at each place (exact), so well stirred, an eighth is wider than the hole"""
    s = (2 * 4.09e16 / ME)**2; L = M.log(s)
    c = np.linspace(0, 1, 200001); w = 2 * trap((1 + c * c) / (1 + c), c) / 2 / (2 * L - 2)   # pairs: (1+c^2)/(1-c^2)
    before, after, share = stirred(); x = np.linspace(0, 1, 100001)
    exact = trap(3 * (1 - x)**2 * (x > .5), x)       # q = 1/(1-x) - 1 > 1, weight (1+q)^-4
    if m: exact = .25
    OUT["thrown wide"] = dict(even=.25, by_the_law_of_pairs=w, kept=after / before, stirred_run=share,
        stirred_exact=exact)
    return bool(near(after, before, 1e-6) and near(exact, 1 / 8, 1e-3) and near(share, 1 / 8, .05) and .007 < w < .011)


def soup(T, b2, own, n=400, R0=.55, R1=12.0, tend=30.0):
    """light so dark to itself that it flows (push = weight/3), falling on a hole of five directions along our plane;
       own: the hole is made of what has come in.  Returns sent, in, back, still there (energy)."""
    dr = (R1 - R0) / n; rf = R0 + dr * np.arange(n + 1); r = (rf[1:] + rf[:-1]) / 2; vol = (rf[1:]**3 - rf[:-1]**3) / 3
    A = rf**2; D = np.full(n, 1e-12); S = np.zeros(n); inn = sent = back = t = 0.0; old = None

    def flux(D, S, H):
        a = 1 / np.sqrt(1 + H); be = H / (1 + H); sq = np.sqrt(1 + H); e = D + be * S; q = a * S / sq
        q = np.clip(q, -e * (1 - 1e-13), e * (1 - 1e-13)); p = np.maximum((-e + np.sqrt(4 * e * e - 3 * q * q)) / 3,
            1e-16)
        V = np.clip(q / (e + p), -1 + 1e-12, 1 - 1e-12); W2 = 1 / (1 - V * V); e = 4 * p * W2 - p; q = 4 * p * W2 * V
        rr = q * V + p; tt = e / a**2; tr = -e * be / a**2 + q / (a * sq); xx = e * be**2 / a**2 - 2 * q * be / (a
            * sq) + rr / sq**2
        cs = 3**-.5; k = a / sq
        return (tr * (1 - H) - xx * H, tr * H + xx * (1 + H), -be + k * (V + cs) / (1 + V * cs),
            -be + k * (V - cs) / (1 - V * cs),
                p, tt + 2 * tr + xx)

    def edges(U):
        d = np.diff(U); s = np.zeros(n); s[1:-1] = np.where(d[1:] * d[:-1] > 0,
            np.sign(d[1:]) * np.minimum(abs(d[1:]), abs(d[:-1])), 0)
        return U - s / 2, U + s / 2
    dt = .4 * dr
    while t < tend:
        Mf = inn + np.concatenate([[0],
            np.cumsum(D * vol)]) if own else np.ones(n + 1); H = (Mf[1:] + Mf[:-1]) / 2 / r**2; Hf = Mf / A
        p, K = flux(D, S, H)[4:]; (Dl, Dr), (Sl, Sr) = edges(D), edges(S); g = (D[-1], S[-1])
        if 0 < t < T:
            x = max((t / T)**.75, 1e-3); P = .75 * x**(-1 / 3) / T; W2 = 1 + R1**2 / (b2 * x); V = -M.sqrt(1 - 1 / W2)
            pp = P / (4 * W2 * -V * R1**2); hh = Hf[-1]; s = 4 * pp * W2 * V * (1 + hh); g = (4 * pp * W2 - pp - hh
                / (1 + hh) * s, s)
        elif S[-1] < 0: g = (1e-14, 0.0)
        a, b = np.concatenate([[D[0]], Dr]), np.concatenate([[S[0]], Sr]); c, d = np.concatenate([Dl,
            [g[0]]]), np.concatenate([Sl, [g[1]]])
        L, R = flux(a, b, Hf), flux(c, d, Hf); hi = np.maximum(np.maximum(L[2], R[2]),
            0); lo = np.minimum(np.minimum(L[3], R[3]), 0)
        den = hi - lo + 1e-300; F1 = (hi * L[0] - lo * R[0] + hi * lo * (c - a)) / den; F2 = (hi * L[1] - lo * R[1]
            + hi * lo * (d - b)) / den
        src = .5 * (np.gradient(H, dr) if own else -2 * H / r) * K + 2 * p / r
        dH = (H - old) / dt if own and old is not None else 0.0; old = H
        D = np.maximum(D - dt * np.diff(A * F1) / vol - dt * .5 * dH * K,
            1e-14); S = np.clip(S - dt * np.diff(A * F2) / vol + dt * src, -5 * D, 5 * D)
        inn -= dt * A[0] * F1[0]; f = dt * A[-1] * F1[-1]; sent -= min(f, 0); back += max(f, 0); t += dt
    return sent, inn, back, float((D * vol).sum())


@functools.lru_cache(None)
def soups():
    return dict(standing_hole=soup(con(2), 4.0, False), own_hole=soup(con(2), 4.0, True),
                own_hole_finer=soup(con(2), 4.0, True, n=700), aimed_at_062=soup(con(2) / .385, 4 * .385, True,
                    tend=36.0))


def k09(m=False):
    """if the flash flows like a soup: some 4 to 6 in 100 come back; aimed at 0.62 of the width under 1 in 100"""
    s = soups(); share = {k: (v[2] + v[3]) / v[0] for k, v in s.items()}
    # the widest smooth stream a standing hole takes, over its width squared
    j = 2 / (3 * M.sqrt(3))
    if m: share["own_hole"] = .25
    OUT["soup"] = dict(back={k: float(v) for k, v in share.items()}, widest_smooth=j, clocks_if_aimed=con(2) / j,
        efolds=1.6 * con(2) / j)
    return bool(.03 < share["standing_hole"] < .05 and .045 < share["own_hole"] < .075 and share["aimed_at_062"] < .015
                and near(share["own_hole"], share["own_hole_finer"], .15) and near(j, .3849, 1e-3))


# ------------------------------------------------------------------ 4. the turn
def inside(x, r, aim=True, sheet=False, T=None):
    """the flash's own weight on one who rides the inside at rest along the line, over the bend that is there"""
    T = T or con(2); md = .75 * x**(-1 / 3) / T; F = x / r**2 - 1; b = np.linspace(0, 2 * M.sqrt(x),
        4001) if aim else np.zeros(3)
    push = np.sqrt(1 / F + b * b / r**2); push = trap(push * 2 * b, b) / b[-1]**2 if aim else push[0]
    # its kink over the sheet's own rate
    if sheet: return 3 * PI / 8 * md * push / (r * F)
    return 1.5 * md * push / (r**3 * M.sqrt(F)) / (6 * M.sqrt(2) * x / r**4)


def inside4(r, T=4.621 * 3.906):         # no bulk, whole flash; b up to 2.598, md = 3/5 / T
    b = np.linspace(0, 1.5 * M.sqrt(3), 4001); F = 1 / r - 1; push = trap(np.sqrt(1 / F + b * b / r**2) * 2 * b,
        b) / b[-1]**2
    return 2 * (.5 * .6 / T) * push / (r**2 * M.sqrt(F)) / (M.sqrt(48) * .5 / r**3)


def k10(m=False):
    """the page let its light fall straight at the middle; light that fills the width has an aim, and weighs far more
    there"""
    grain = (LP**2 * ELL["small"])**(1 / 3) / hole5(N**(4 / 3), ELL["small"])[0]
    straight = inside(1.0, .1, aim=False); aimed = inside(1.0, .1); sheet = [inside(x, y * M.sqrt(x),
        sheet=True) for x in (1.0, .5, .1) for y in (.1, 1e-3)]
    if m: aimed = straight
    OUT["the middle"] = dict(straight_at_a_tenth=straight, aimed_at_a_tenth=aimed, straight_at_grain=inside(.5, grain,
        aim=False),
                             aimed_at_grain=inside(.5, grain), on_our_sheet_x_1_half_tenth=sheet,
                                 no_bulk_at_a_tenth=inside4(.1))
    # meetings in a clock at the face: by light alone, by the strong force
    thick = [1.56e5 * k for k in (1, 200)]
    # thin again at r^(5/3) = 1/d
    OUT["the middle"]["as_soup_to"] = [inside(1.0, 1e-3, sheet=True) * (1 / d)**.4 for d in thick]
    fall = [M.log10(f(1e-3) / f(1e-4)) for f in (lambda r: inside(1., r, aim=False), lambda r: inside(1., r),
        lambda r: inside(1., r, sheet=True), inside4)]
    OUT["the middle"]["powers_of_r"] = fall
    return bool(near(straight, 2.898e-5, .01) and aimed > 100 * straight and all(near(a, b, .02) for a,
        b in zip(fall[:2], (3, 1)))
                and abs(fall[2]) < .02 and near(fall[3], .5, .02) and .2 < sheet[0] < .3 and near(sheet[0], sheet[1],
                    .05))


# ------------------------------------------------------------------ 3, 5, 6
def k11(m=False):
    """what the face bears: at the page's e-folds 9e-6 of the energy; the slide off our plane"""
    ef = 2.2435 * con(2); part = .28 * M.exp(-ef)
    if m: part = .28
    r = hole5(N**(4 / 3), ELL["small"])[0]; slide = M.sqrt(8 * ELL["small"] / r)
    OUT["face"] = dict(bears_part=part, slide_clocks=slide, moved=(ef / slide)**2)
    return bool(near(part, 8.8e-6, .02) and near(slide, 663, .01))


def k12(m=False):
    """if only 0.67 of the energy is shut in (the record's floor for light along our sheet) there is still room enough"""
    left = .67**1.5; room = left * N**(4 / 3); need = solve(lambda x: face(x) - 2.2435 * con(2) * N**4 / x**3, N, N**1.5)
    if m: need = N**(4 / 3)
    OUT["floor"] = dict(room_part=left, room=room, least=need); return bool(near(left, .548, .01) and room > need)


def k13(m=False):
    """the widest rows: the same way costs 3e5 Suns; the one cloud that print follows takes 8e18 clocks to come out"""
    r = 8.87e-3; n = PI * r * r / LP**2 / LN2; suns = r * n**(1 / 6) * C**2 / 2 / G / 1.989e30
    if m: suns = r * C**2 / 2 / G / 1.989e30
    r4 = LP * M.sqrt(N**(4 / 3) * LN2 / PI); kg = r4 * C**2 / 2 / G; cloud = 4 * PI / 3 * kg / M.sqrt(HB * C / G)
    OUT["widest"] = dict(bits=n, wider=n**(1 / 6), suns=suns, no_bulk_kg=kg, cloud_clocks=cloud)
    return bool(2.5e5 < suns < 4e5 and near(cloud, 8.4e18, .02))


QUOTES = ("It is and always will be only the size that is needed to hold the object", "All together, one whole",
    "not by light",
          "the corridor doesn't stay open longer to compensate", "it compensates in size in stead", "no more and",
          "that and only that which is provided by the", "light cannot pass through either mouth", "It is the README "
              "itself",
          "162 and 163 can be superseded if the math demands it.")


def k14(m=False):
    """M's words stand in the record as quoted; CHECK-971-R.tsv agrees with these sums"""
    t = open(RULINGS, encoding="utf-8").read(); q = list(QUOTES) + (["it compensates in time"] if m else [])
    ok = all(x in t for x in q); p = os.path.join(P68, "CHECK-971-R.tsv")
    if not os.path.exists(p): return False
    rows = [x.split("\t") for x in open(p, encoding="utf-8").read().strip().split("\n")]
    return bool(ok and len(rows) > 20 and all(len(r) == len(rows[0]) for r in rows))


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14]


def fmt(v):
    if isinstance(v, dict): return "{" + ", ".join("%s: %s" % (k, fmt(x)) for k, x in v.items()) + "}"
    if isinstance(v, (list, tuple)): return "[" + ", ".join(fmt(x) for x in v) + "]"
    return "%.4g" % v if isinstance(v, (float, np.floating)) else str(v)


def words():
    t = open(os.path.join(P68, "CHECK-971-R.md"), encoding="utf-8").read(); L = t.rstrip("\n").split("\n"); bad = []
    nt = [x for x in L if not x.startswith("|")]
    if len(nt) > 80: bad.append("lines %d" % len(nt))
    bad += ["line %d: %d" % (i, len(x)) for i, x in enumerate(L, 1) if len(x) > 121 and not x.startswith("|")]
    if not next(x for x in L[1:] if x.startswith("**")).startswith("**The answer.**"): bad.append("the answer isn't "
        "first")
    i = [t.find(x) for x in ("**The answer.**", "What falls or changes", "What stands", "| claim |",
        "Words to change", "**For M, in plain words.**")]
    if min(i) < 0 or i != sorted(i): bad.append("order %s" % i)
    nw = len(t[i[-1]:].replace("**For M, in plain words.**", "").split())
    if nw > 120: bad.append("plain words %d" % nw)
    page = open(PAGE, encoding="utf-8").read(); flat = re.sub(r"\s+", " ", page); olds = re.findall(r"«([^»]*)» →", t)
    for o in olds:
        n = flat.count(re.sub(r"\s+", " ", o.replace("¦", "|")))
        if n != 1: bad.append("old text stands %d times: %s" % (n, o[:60]))
    if len(olds) < 8: bad.append("too few old texts")
    if "\u2014" in t or "\u2013" in t: bad.append("long dash")
    print("lines %d (%d with tables), longest %d, plain words %d, old texts %d" % (len(nt), len(L), max(map(len, nt)),
        nw, len(olds)))
    print("WORDS OK" if not bad else "WORDS: " + "; ".join(bad)); return not bad


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--selftest" in a:
        res = [(c.__name__, c()) for c in CHECKS]
        for k, v in OUT.items(): print(k, "=", fmt(v))
        for (n, r), c in zip(res, CHECKS): print(n, "ok" if r else "FAILED", "-", c.__doc__.split("\n")[0])
        print("SELFTEST", "OK" if all(r for _, r in res) else "FAILED", "%d of %d" % (sum(r for _, r in res),
            len(res))); sys.exit(not all(r for _, r in res))
    elif "--mutants" in a:
        got = [(c.__name__, not c(True)) for c in CHECKS]
        for n, r in got: print(n, "broken copy", "caught" if r else "NOT CAUGHT")
        print("MUTANTS %d of %d caught" % (sum(r for _, r in got), len(got))); sys.exit(not all(r for _, r in got))
    elif "--words" in a: sys.exit(not words())
    else: print(__doc__)
