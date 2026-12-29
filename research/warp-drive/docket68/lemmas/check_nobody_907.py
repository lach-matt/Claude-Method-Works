#!/usr/bin/env python3
"""CHECK-NOBODY-907: second reader of NOBODY-907 (own sums, nothing imported from nobody_907.py).

usage: python3 check_nobody_907.py [--selftest | --mutants | --words]
--words writes CHECK-NOBODY-907.tsv from the list below and tests it against the six files as they stand.
exact:    b1 (few-bit steps), b2 (2 bits missing), e1 (a twist without spin)
computed: a1 (one tone at a time, both movers), a2 (packets, own road), a3 (no wave shorter than the grain)
estimate: c1 (which l the law for 850 holds to), d1 (the example README on the one hole)
READ:     lines 0.96 to 1.9e9, ten kinds, eight get off, leans 0.647; 0.933, borne 9.7; 9.9 (CHECK-EDGE-850, k3, k4,
k15);
          glow without lines 5.1e-29 E a clock (GLOW-743); 2.5e28; 2.74e15 bits (chainmap)
Units: pull 1, light's speed 1.  Pairs: 0.667 nm (an example); 10.607 um.  Closed here: how a side finds or reads a
partner."""
import csv
import subprocess
import html
import json
import math
import os
import re
import sys
import time
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

HERE = os.path.dirname(os.path.abspath(__file__))
REV = '9704530b5b90'      # the commit that holds the six files as they were read

def then(f):
    """the file as it stood on 28 December, before the new words went in, out of the history (bytes)"""
    top = os.path.join(HERE, '..')
    r = subprocess.run(['git', '-C', top, 'show', '%s:./%s' % (REV, f)], capture_output=True)
    return r.stdout if r.returncode == 0 else open(os.path.join(top, f), 'rb').read()

PI, LN2 = math.pi, math.log(2)
warm = lambda w: 1 / math.expm1(2 * PI * w)


# ---- a: the glow of an edge ----
def tone(w, k0, A=.4):
    """one tone, light with a fourth-power law, both movers: turned share of what comes out (matched, no packet)"""
    v = lambda x: -1 + A * math.tanh(x / A)
    vp = lambda x: 1 / math.cosh(x / A)**2

    def f(x, y):
        V, P = v(x), vp(x)
        return [y[1], y[2], y[3], k0 * k0 * (y[2] * (V * V - 1) + y[1] * (2 * V * P - 2j * w * V)
                                             - y[0] * (w * w + 1j * w * P))]
    roots = lambda V: np.roots([1 / k0**2, 0, V * V - 1, -2 * w * V, w * w])
    r = roots(v(-9 * A))
    k = r[np.argmin(r.imag)]                                # inside only what dies away inward
    s = solve_ivp(f, (-9 * A, 9 * A), 1e-20 * (1j * k)**np.arange(4), method='DOP853', rtol=1e-10, atol=1e-30)
    V, r = v(9 * A), np.sort(roots(v(9 * A)).real)
    M = np.array([(1j * r)**n * np.exp(1j * r * 9 * A) for n in range(4)])
    c = np.linalg.solve(M, s.y[:, -1])
    J = abs(c)**2 * ((w - V * r) * V + r - 2 * r**3 / k0**2)
    out = J[np.argmin(abs(r - w / (1 + V)))]
    return abs(J[0] / out), abs(J.sum()) / abs(J).max()


def a1(mut=False):
    """one tone at a time: warm as the pull asks for fine grains, and NOT for coarse ones (so the test can fail)"""
    got = {k0: tone(.2, k0) for k0 in (32., 8., 4., 2.)}
    q = {k0: g[0] / warm(.2 if not mut else .1) for k0, g in got.items()}
    ok = abs(q[32.] - 1) < 1e-3 and abs(q[8.] - 1) < .01 and q[4.] < .95 and q[2.] < .6 and \
        max(g[1] for g in got.values()) < 1e-6
    return ok, 'share over the warm one, with 32, 8, 4, 2 grains in the length of the pull: %.4f, %.4f, %.3f, %.2f' % \
        tuple(q.values())


def packet(F, T=110., dx=.035, left=-60., box=260., A=.4, x0=24., wide=6., k1=.5, dt=.05, P=10, slow=1.):
    """followed back in time by turns: carried with the flow by place, turned by the law in wave number"""
    n = int(round(box / dx))
    x, k = left + dx * np.arange(n), 2 * PI * np.fft.fftfreq(n, dx)
    end = left + box - 20
    v = lambda y: np.where(y < end / 2, -1 + A * np.tanh(y / A), -1 - A * np.tanh(.5 * (y - end) / A))
    X, h = x.copy(), dt / 20
    for _ in range(20):
        a = v(X)
        b = v(X + h / 2 * a)
        c = v(X + h / 2 * b)
        X = X + h / 6 * (a + 2 * b + 2 * c + v(X + h * c))
    s = (X - left) / dx
    i0 = np.floor(s).astype(int) - P // 2 + 1
    W = [np.prod([(s - i0 - m) / (j - m) for m in range(P) if m != j], axis=0) for j in range(P)]
    at = [(i0 + j) % n for j in range(P)]
    f = np.fft.ifft(np.fft.fft(np.exp(-(x - x0)**2 / (2 * wide**2) + 1j * k1 * x)) * (k > 0))
    norm = k * abs(np.fft.fft(f))**2
    w = np.where(k > 0, F(k) - (1 - A) * k, 1.)
    want = float((norm * np.where(k > 0, 1 / np.expm1(2 * PI * slow * np.clip(w, 1e-6, 50)), 0)).sum() / norm.sum())
    ph = np.exp(1j * F(k) * dt / 2)
    for _ in range(int(round(T / dt))):
        f = np.fft.ifft(np.fft.fft(f) * ph)
        f = np.fft.ifft(np.fft.fft(sum(W[j] * f[at[j]] for j in range(P))) * ph)
    g = k * abs(np.fft.fft(f))**2
    return float(-g[k < 0].sum() / norm.sum()), want, float(g.sum() / norm.sum())


def a2(mut=False):
    """the page's three laws and one more, by another road: the same warm glow"""
    q, ok, say = 8., True, []
    for name, F in (('level off', lambda k: q * np.tanh(k / q)), ('die away', lambda k: k / (1 + (k / q)**2)),
                    ('run faster', lambda k: k * np.sqrt(1 + (k / q)**2)), ('mine: '
                        'arctan', lambda k: q * np.arctan(k / q))):
        g, w, kept = packet(F, slow=1. if not mut else 2.)
        ok &= abs(g / w - 1) < .01 and abs(kept - 1) < .002
        say.append('%s %.4f (%.4f)' % (name, g, w))
    return ok, '; '.join(say)


def a3(mut=False):
    """light's one cone kept, and no wave shorter than the grain: the glow stops when the plain waves run out of room"""
    u = np.linspace(-8, 8, 400001)
    f = np.exp(-.3j * u - u * u / 8) * np.cos(PI * u / 16)**2
    e, du, lk = np.exp(-u), u[1] - u[0], np.linspace(-9, 3, 97)
    m = np.array([abs((f * e * np.exp(1j * math.exp(q) * e)).sum() * du)**2 * math.exp(2 * q) for q in lk])
    c = math.log(2.1e-16 / 2.5e-25)                         # clocks till a wave is shorter than the grain, README's hole
    left = [m[lk < (c if not mut else 1e3) - t].sum() / m.sum() for t in (15., c, 25., 29.)]
    ok = left[0] > .999 and .3 < left[1] < .8 and left[2] < .02 and left[3] < 1e-4
    return ok, 'of the glow left at 15, %.1f, 25, 29 clocks: %.3f, %.2f, %.3f, %.0e' % (c, *left)


# ---- b: is the corridor there at once? ----
def b1(mut=False):
    """steps that touch one bit here and one there: s of them give the whole a chance of 4^s/2^N at the most"""
    rng, N, top = np.random.default_rng(7), 4, []
    unit = lambda d: np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))[0]
    for s in (0, 1, 2):
        worst = 0.
        for _ in range(60):
            M = np.outer(unit(16)[0], unit(16)[0])          # nothing shared
            for _ in range(s):
                T = np.einsum('abcd,cxdy->axby', unit(4).reshape(2, 2, 2, 2), M.reshape(2, 8, 2, 8)).reshape(16, 16)
                M = unit(16) @ T @ unit(16).T
            sv = np.linalg.svd(M, compute_uv=False)
            worst = max(worst, sv.sum()**2 / 16)            # the best chance after any turns made on one side alone
        top.append(worst / min(1, 4.**s / 2**N))
    if mut:
        top[1] *= 4
    return max(top) <= 1 + 1e-9 and top[0] > .999, 'best of 60 tries over the bound, for 0, 1, 2 steps: %.3f, ' \
        '%.3f, %.3f' \
        % tuple(top)


def b2(mut=False):
    """all evenly: at even odds just 2 bits are missing; and what three rules of the record say"""
    n = 1e10
    c2 = 4 * LN2 / n                                        # pair's tilt squared, from (1 - c2/4)^n = 1/2
    miss = n * (c2 / 2 + c2**2 / 12) / LN2 * (1 if not mut else 2)
    t = 4 / PI * math.sqrt(LN2 / 2.5e28)
    joined = [1 / (1 + 2.**m) for m in (10, 1, 0, -10)]     # print's rule, PRINT-873 a3: 2^(put in - room)
    third = .5**(1 / 3)                                     # SHARE-873, 3: the way's width with half shared
    ok = abs(miss - 2) < 1e-6 and abs(t / 6.7e-15 - 1) < .01 and joined[2] == .5 and abs(third - .794) < 1e-3
    return ok, 'missing %.6f bits, the last %.1e of the time.  Print\'s rule, 10 and 1 short, full, 10 over: %.3f, ' \
        '%.2f, %.2f, %.3f.  By the third rule the way is %.2f wide with half shared: not at once' % (
            miss, t, *joined, third)


# ---- c, d: the README's hole and its lines ----
HC, GN, SEC = 1.973269804e-16, 6.70883e-39, 299792458.
MASS = dict(e=(5.11e-4, 1, 1), mu=(.1057, 1, 2), tau=(1.777, 1, 3), u=(.0022, 2, 1), d=(.0047, 1, 1), s=(.093, 1, 2),
            c=(1.27, 2, 2), b=(4.18, 1, 3), t=(172.6, 2, 3))    # weight, lanes a line, family
_u = np.linspace(0, 60, 60001)


def full(x):
    return float(np.trapezoid(np.where(_u > x, _u / (np.exp(_u) + 1), 0), _u)) / (PI**2 / 12)


def hole(l, bits):
    S = bits * LN2
    r = (2 * GN * l / HC * S / PI**2)**(1 / 3)              # 1/GeV
    return S, r * HC, 1 / (2 * PI * r), r * HC / SEC, (PI**2 / (2 * S))**(1 / 3)


def lanes(T, near=True):
    """lanes a line that get off: three a family at most where the field is far over the electroweak one"""
    fam = [0., 0., 0.]
    for m, k, f in MASS.values():
        fam[f - 1] += k * full(m / T)
    return sum(min(3., v) for v in fam) if near else sum(fam)


def c1(mut=False):
    """how far up does the law put in for 850 hold, if the lean that grows fastest counts?"""
    N, a0 = 2.5e28, .667e-9

    def fold(l, lines, lean, near):
        S, r, T, clock, q = hole(l, N)
        return 18 * S / (lines * (l / a0)**(-1 / 3) * lanes(T, near)) * lean * q * q
    pg = [fold(a0, 1.9e9, .647, False), fold(a0, 9.6e8, .933, False)]
    lean, borne = (.933, 9.9) if not mut else (.647, 9.7)
    top = [1e9 * brentq(lambda l: fold(l, n, lean, near) - borne, 1e-12, 1e-6) for n, near in (
        (1.9e9, False), (1.9e9, True), (9.6e8, True))]
    ok = abs(pg[0] / 4.75 - 1) < .06 and abs(pg[1] / 13.5 -
        1) < .06 and 1.5 < top[0] < 3 and .8 < top[1] < 1.6 and top[2] < .25
    return ok, 'at 0.667 nm %.1f (three lobes) to %.1f (five) e-folds; by the five-lobed one it holds up to ' \
        '%.1f nm with ' \
        'every lane, %.1f with those that get off, %.2f with half the lines' % (*pg, *top)


def d1(mut=False):
    """the example README (2.74e15 bits) on the one hole at the smallest l: whole lines, write and leaving"""
    S, r, T, clock, q = hole(.667e-9, 2.74e15)
    big = hole(.667e-9, 2.5e28)
    few = [n * (r / big[1])**2 for n in (9.6e8, 1.9e9)]
    other = 5.1e-29 * big[0] * 1.5 * T * r / HC            
        # glow off the lines, a clock, for any bits (in 1/clock units)
    t = 1 / (2 * PI)
    rows = []
    for n in (2, 3, 4):
        for k in (lanes(T), lanes(T, False)):
            loss = 2 * n * k * PI * t * t / 12 + other
            hot = math.sqrt(12 * loss / (n * k * PI))
            rows.append((S / (n * k * PI * hot / 6) * clock, 4.5 * S / (n * lanes(T)) * clock))
    a, b = zip(*rows)
    if mut:
        few = [f * 100 for f in few]
    ok = 1.8 < few[0] < 2.6 and 3.8 < few[1] < 4.8 and abs(clock / 1.35e-30 -
        1) < .02 and 3e-16 < min(a) < max(a) < 1.2e-15
    return ok, 'heat %.0f TeV, %.1f to %.1f lines, %.0f to %.0f lanes a line; write %.1e to %.1e s, leaving %.1e to ' \
        '%.1e s' % (T / 1e3, *few, lanes(T), lanes(T, False), min(a), max(a), min(b), max(b))


# ---- e: can a twist of the bulk's gravity stand without spin? ----
def twist(d, sign=-1):
    """the plain law's part in the twist: K_a K^a - K_ab,c K^cb,a, by hand from the bend of a turned step; its rank"""
    eta, base = np.diag([-1.] + [1.] * (d - 1)), []
    for a in range(d):
        for b in range(a):
            for c in range(d):
                K = np.zeros((d, d, d))
                K[a, b, c], K[b, a, c] = 1, -1              # K_ab,c: a turn in the ab sheet as one steps along c
                base.append(K)
    B = np.array(base)
    up = np.einsum('nabc,ax,by,cz->nxyz', B, eta, eta, eta)
    tr = np.einsum('nabc,bc->na', B, eta)                   # K_ab^b
    Q = np.einsum('na,mb,ab->nm', tr, tr, eta) + sign * np.einsum('nabc,mcba->nm', B, up)
    return int(np.linalg.matrix_rank(Q + Q.T, tol=1e-9)), len(base)


def e1(mut=False):
    """the plain law with twist (Einstein, Cartan): does any of its 224 numbers stay free if nothing spins?"""
    r = {d: twist(d, -1 if not mut else 0) for d in (2, 3, 4, 8)}
    ok = r[2][0] == 0 and all(r[d][0] == r[d][1] for d in (3, 4, 8)) and r[8][1] == 224
    return ok, 'free of spin the twist is nought: rank %d of %d in eight directions, %d of %d in four (0 of 2 ' \
        'in two, as ' \
        'known)' % (*r[8], *r[4])


# ---- w: the wordings ----
CM, BM, WT, ST, QU = 'chainmap.html', 'bulkmap.html', 'WARPTHEOREM.md', 'STATEMENT-829.md', 'QUESTIONS-828.md'
A = '&#x27;'
RL = 'FACE-END-726.md; FAR-MOUTH-743.md; EDGE-850.md'
NEU = 'EVIDENCE-888.md'
TWO = 'GRAVITY-853.md; STATEMENT-829.md'
# kept: the first helper's words, taken over by row number.  Mended or added: (row or 'new', file, old, new, source, why)
KEPT = [1, 5, 7, 12, 15, 19, 21, 25, 26, 27, 30, 33, 42, 43, 75, 83, 86, 108, 109, 111, 115, 129, 151, 152, 181, 230]
MEND = [
    (3, CM, None, '<td style="white-space:normal">at the smallest ℓ 0.4 to 0.9×10⁻¹⁵ s, on 2 to 4 lines (estimate, '
        '907). At the '
     'largest its mouth has room for a sixth of one line, and lines come whole, so this way isn&#x27;t there</td>',
     'CHECK-NOBODY-907.md, d1; WALK-F2-828.md, 3', 'the sum took minutes, so it is done'),
    (4, CM, None, '<tr><th>on the one hole (849): the leaving</th><td style="white-space:normal">at the smallest ℓ 0.3 '
        'to '
     '0.6×10⁻¹⁵ s (estimate, 907)</td>', 'CHECK-NOBODY-907.md, d1', 'the same'),
    (6, CM, None, 'We can&#x27;t show it yet. We worked it with empty space round position n&#x27;s face, and there it '
     'doesn&#x27;t hold', RL, 'the first half had dropped out'),
    (29, CM, None, 'By our sum it comes all at once, if the sharing is made in steps that each touch a few bits: the '
        'chance is no '
     'more than a half until the last bit or two (907). Only one act on the whole README could let it grow slowly. '
     'What does the '
     'sharing is still open, and so is this.', 'CHECK-NOBODY-907.md, b1, b2; PRINT-873.md, a3',
     'which way it is made is not settled by 842 or 877'),
    (31, CM, 'Nobody has followed it with the one hole between them. These sums have had no second reader.',
     'With the one hole between them we haven&#x27;t followed it yet: a sum of ours, some hours. The first sums here '
     'were '
     'worked again at 873 and 903, each time with a second reader.', 'CHECK-SHARE-873.md; CHECK-ACROSS-903.md, 4',
     'the stale next sentence goes with it'),
    (35, CM, None, 'for a mouth with a face, whether waves shorter than the bulk&#x27;s own grain are there at all, '
        'and what they '
     'do to one another. If they are there and start at their least motion, the glow comes out the same, by four rules '
     'for how '
     'they run (907).', 'CHECK-NOBODY-907.md, a1 to a3; LITERATURE-743.md, 0.3', 'too wide; "at rest" (908)'),
    (54, CM, None, 'A thick throat</b> was worked at 761. Round, it keeps its size, but with its gates open a dent in '
        'it grows '
     'nearly threefold in 4 clocks. One that spins isn&#x27;t worked.', 'OPEN-NUMERICS-761.md, 0 to 3', 'plainer'),
    (56, CM, None, 'Gravity&#x27;s own part isn&#x27;t covered by that proof. A first sum of it, the bulk&#x27;s own '
        'waves with '
     'the skin as a mirror, has the wrong sign (767). All of it would take gravity&#x27;s quantum '
     'law.', 'QUANTUM-767.md, 1',
     'shorter'),
    (60, CM, None, 'A twist in the bulk&#x27;s own gravity can&#x27;t stand by itself: by the plain law it is nought '
        'wherever '
     'nothing spins (exact, 907). A law in which the twist moves by itself isn&#x27;t worked.', 'CHECK-NOBODY-907.md, '
     'e1',
     'the sum took minutes, so it is done'),
    (67, CM, None, 'nearly all of our glow starts as waves shorter than the bulk&#x27;s own grain. If such waves are '
        'there and '
     'start at their least motion, the glow comes out the same, by four rules for how they run (907). If they '
     'aren&#x27;t there, '
     'or if they push hard on one another, it may stop after some 21 clocks. Then',
     'CHECK-NOBODY-907.md, a1 to a3; LITERATURE-743.md, 0.3', 'too wide; "at rest" (908)'),
    (72, CM, None, '<tr><td><b>What the turn stirs up</b></td><td>there is no turn. Handing over once costs at most a '
        'thousandth of '
     'the README&#x27;s energy, bit by bit 2 to 6 times it (estimates, 735)</td>', 'HANDOVER-735.md, 4, 5, 9', '"its" '
     'was unclear'),
    (73, CM, None, 'How the hole ends along the walls we know by an estimate only: it thins until quantum gravity ends '
        'it, before '
     'plain gravity could break it into beads (761).', 'OPEN-OPENING-761.md, O035', 'the record has it, so it is stale'),
    ('11', CM, 'How the hole ends along the walls isn&#x27;t worked out (',
     'How the hole ends along the walls we know by an estimate only (761; ', 'OPEN-OPENING-761.md, O035',
     'the same claim, had no new words'),
    (78, CM, None, 'and that takes a law we don&#x27;t have. Gravity&#x27;s quantum law, as far as it is on paper, '
        'never cuts space '
     '(903).', 'ACROSS-LAW-903.md, 0.6 and 3', 'the law named there can\'t do what this place asks'),
    (85, CM, None, 'None of the searches we read has found that half (888),', NEU, 'only what 888 read'),
    (88, CM, None, 'we can&#x27;t show that a half is missing, for our own neutrinos could hold '
        'it.', 'OTHERHALF-881.md, 0.1',
     '"it can\'t be shown" is too wide'),
    (89, CM, None, 'it names one thing: the neutrino&#x27;s other hand, which none of the searches we read has found '
        '(888).', NEU,
     'only what 888 read'),
    (102, CM, None, 'Today&#x27;s balances can&#x27;t tell where we are on the ruler (853).', 'GRAVITY-853.md', 'word '
        'order'),
    (106, CM, None, 'And by the plain rule in print the tiny ones of our bulk last a minute at the most (854). To last '
        'longer they '
     'need another rule, and we have none for our bulk.', 'HALO-854.md, 3', 'print has one for plain gravity'),
    (107, CM, None, 'could be all of the dark matter in your bulk. The searches have found none for sure, and leave '
        'one range of '
     'weights open (887).', 'OLDHOLES-PRINT-887.md, 1', 'claims stand in its second table'),
    (112, CM, None, 'is your idea still. We can&#x27;t show it yet.', 'THREADS-805.md', 'not too wide'),
    (114, CM, None, 'A cell with no gravity of its own still feels gravity: there is one, and the planes hold it '
        'together (839, exact '
     'for a plane that leans).', 'CHECK-SLOPE-839.md, 1.5', 'plainer'),
    (118, CM, 'Nobody has shown that light', 'At 824 we tried, and couldn&#x27;t show, that '
        'light', 'CHECK-CLAIM-824A.md, 4',
     'shorter piece, so that it goes in before or after the changes of 908'),
    (125, CM, None, 'As a tube between two planes the coin doesn&#x27;t reach that size: by measured gravity such a '
        'gap holds no '
     'throat wider than a hundredth of a millimetre (781).', 'WIDTH-781.md, 3', 'word order'),
    (126, CM, None, 'By the plain rule in print those of our bulk last a minute at the most, and black alone would do '
        'too.',
     'HALO-854.md, 3', 'as row 106'),
    (130, CM, None, 'a law in which the twist of the bulk&#x27;s gravity moves by itself; by the plain law it is '
        'nought wherever '
     'nothing spins (907)', 'CHECK-NOBODY-907.md, e1', 'as row 60'),
    (149, CM, None, 'How two unlike planes join was worked since (788, 790):</b> in the tube, by a skin across it, for '
        'another push, '
     'another light or a turned sign. Gravity&#x27;s own strength hardly goes over. For two whole planes it is as '
     'follows. '
     'Where the number changes', 'CHECK-NEAR-788.md, 0.3; BRIDGE-790.md, 0 and 1',
     'this place is about half our gravity, and just that hardly goes over'),
    (154, BM, None, 'Gravity\'s own⏎      law is of that kind. On paper it leads the README from here to n, if n\'s '
        'plane is there '
     'already. Why only for so long as the corridor exists, it doesn\'t say (903).', 'ACROSS-LAW-903.md, 3; '
     'CHECK-ACROSS-903.md, 4',
     '"half of it" didn\'t say which half'),
    (155, BM, None, 'None of the searches we read has found that half (888), and nothing says', NEU, 'only what 888 '
        'read'),
    (163, BM, None, 'none of the searches we read has found the neutrino\'s other half (888)', NEU, 'only what 888 '
        'read'),
    (185, WT, None, 'We can\'t show that a half is missing,', 'OTHERHALF-881.md, 0.1', 'as row 88'),
    (186, WT, None, 'which none of the⏎  searches we read has found (888); that is a hint.', NEU, 'only what 888 read'),
    ('new', WT, 'Whether the corridor is there at once when all is shared, or by a chance that grows until it⏎  is '
        'sure, is open (',
     'By our sum (907) the corridor is there at once when the last bit or two is shared, if the⏎  sharing is made in '
     'steps of a '
     'few bits; what makes it is open (', 'CHECK-NOBODY-907.md, b1, b2', 'the same claim as row 29'),
    (184, WT, None, 'With 23 things that nothing known gives,⏎  and two amounts that no data settle yet,', TWO, 'line '
        'length only'),
    (221, ST, None, 'They ask for 23 things that nothing known gives, and for two amounts that no data⏎   settle '
        'yet.', TWO,
     'line length only'),
    (226, ST, None, '23 things that nothing known gives, and two amounts that no data⏎settle yet.', TWO, 'line length '
        'only'),
    (231, QU, None, '*Against it (worked again at⏎873 and 903, each with a second reader):*',
     'CHECK-SHARE-873.md; CHECK-ACROSS-903.md, 4', 'line length only'),
    (232, QU, None, 'With⏎the one hole between them it isn\'t followed yet: a sum of ours,⏎some '
        'hours.', 'CHECK-GAP-769.md, 1',
     'line length only'),
    (223, ST, None, 'Between them it may⏎   do up to an ℓ of some 2 nm at the best, and beyond that it is too weak '
        '(907).',
     'CHECK-NOBODY-907.md, c1', 'the five-lobed ripple grows faster than the three-lobed one'),
    (224, ST, None, 'gravity\'s own quantum law is of that⏎   kind: on paper it leads the README from here to n, if '
        'n\'s plane is '
     'there already, and it doesn\'t say why⏎   only then (`ACROSS-LAW-903.md`, 3; `CHECK-ACROSS-903.md`, 4).',
     'ACROSS-LAW-903.md, 3; CHECK-ACROSS-903.md, 4', 'as row 154'),
    ('new', QU, 'and whether the corridor is there at once when all is⏎shared, or by a chance that grows until it is '
        'sure.]*',
     'and with it⏎whether the corridor is there at once: by a sum of 907 it is, if the sharing is made in steps of a '
     'few bits.]*',
     'CHECK-NOBODY-907.md, b1, b2', 'the same claim as row 29'),
]


def first():
    p = os.path.join(HERE, '..', 'NOBODY-907.tsv')
    with open(p, encoding='utf8') as h:
        return {int(t['no']): t for t in csv.DictReader(h, delimiter='\t', quoting=csv.QUOTE_NONE) if t['new']}


def words():
    F, out = first(), []
    for n in KEPT:
        t = F[n]
        out.append((n, t['file'], t['old'], t['new'], t['page'].split(' has it')[0].split(', the '
            'next')[0] or '-', 'kept'))
    for n, f, old, new, page, why in MEND:
        out.append((n, f, old or F[n]['old'], new, page, why))
    order = [CM, BM, WT, ST, QU]
    src = {f: then(f).decode('utf8') for f in order}
    out.sort(key=lambda w: (order.index(w[1]), src[w[1]].find(w[2].replace('⏎', '\n'))))
    return out, src, F


TAGS = re.compile(r'</?(\w+)[^>]*>')


def w1(mut=False):
    """each old wording stands once in its file; all go in together; tags stay in balance; words keep the rules"""
    W, src, F = words()
    bad, done = [], dict(src)
    if mut:
        W = [W[0][:2] + (W[0][2] + '#',) + W[0][3:]] + W[1:]
    for n, f, old, new, page, why in W:
        o, v = old.replace('⏎', '\n'), new.replace('⏎', '\n')
        say = html.unescape(re.sub(r'<[^>]*>', '', v))
        if src[f].count(o) != 1 or done[f].count(o) != 1:
            bad.append((n, 'count %d' % src[f].count(o)))
        if [t.group(0).split()[0].rstrip('>') for t in TAGS.finditer(o)] != \
                [t.group(0).split()[0].rstrip('>') for t in TAGS.finditer(v)]:
            bad.append((n, 'tags'))
        if re.search(r'\bnobody\b|\bno one\b|\bat rest\b|\bstatic\b|\bmotionless\b|\bquiet\b|\bnever been\b', say, re.I):
            bad.append((n, 'word'))
        if '\t' in new or '\n' in new or (f.endswith('html') and "'" in v and f == CM):
            bad.append((n, 'sign'))
        done[f] = done[f].replace(o, v)
    for f in src:
        if f.endswith('.md'):
            was = set(src[f].split('\n'))
            bad += [(f, 'line of %d' % len(t)) for t in done[f].split('\n') if t not in was and len(t) > 121]
        for m in re.finditer(r'<script type="application/json"[^>]*>(.*?)</script>', done[f], re.S):
            json.loads(m.group(1))
    left = set(F) - {w[0] for w in W}
    if left or len(set(F)) != 64:
        bad.append(('missing', sorted(left)))
    return not bad, '%d wordings: %d of the first 64 kept, %d mended, %d added; wrong: %s' % (
        len(W), len(KEPT), sum(w[0] in F for w in W) - len(KEPT), sum(w[0] not in F for w in W), bad)


def write_words():
    W, src, F = words()
    with open(os.path.join(HERE, '..', 'CHECK-NOBODY-907.tsv'), 'w', encoding='utf8') as h:
        h.write('file\told\tnew\tsource page\trow in NOBODY-907.tsv\twhat the second reader did\n')
        for n, f, old, new, page, why in W:
            h.write('\t'.join((f, old, new, page, str(n), why)) + '\n')
    print(w1())


CHECKS = [a1, a2, a3, b1, b2, c1, d1, e1, w1]


def main():
    arg = sys.argv[1] if len(sys.argv) > 1 else '--selftest'
    if arg == '--words':
        return write_words()
    t0, bad = time.time(), 0
    for c in CHECKS:
        ok, say = c(arg == '--mutants')
        good = bool(ok) != (arg == '--mutants')
        bad += not good
        word = ('ok  ' if good else 'FAIL') if arg != '--mutants' else ('caught' if good else 'MISSED')
        print(word, c.__name__, '-', c.__doc__.split('\n')[0], '|', say if arg != '--mutants' else '', flush=True)
    print('%d of %d, %.0f s' % (len(CHECKS) - bad, len(CHECKS), time.time() - t0))
    return bool(bad)


if __name__ == '__main__':
    sys.exit(main())
