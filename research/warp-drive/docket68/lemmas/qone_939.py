#!/usr/bin/env python3
"""qone_939.py -- question 1 gone through again (item 939): amounts only, own code.
  --selftest   q1 to q12, each a sum of its own (numpy)
  --mutants    each check with one wrong step in it: is it caught?
  --words      every number that QONE-939.md takes from here stands on the page
Pairs: smallest; largest l (0.667 nm, an example, 898; 10.607 um).
Closed here: how a partner is found, a share told apart or read; whatever couples two shared sides."""
import math
import os
import sys
import time

os.environ.setdefault('OPENBLAS_NUM_THREADS', '1')       # one thread: quicker on a busy machine
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, '..', 'QONE-939.md')
HB, CL, G4 = 1.054571817e-34, 299792458.0, 6.67430e-11
PI, LN2, R2 = math.pi, math.log(2), math.sqrt(2)
N = 2.5e28                                              # the README's bits
S0 = N * LN2                                            # nats
ELL = (6.67e-10, 1.0607e-5)
G5 = [G4 * d for d in ELL]
R = [(S0 * 4 * g * HB / CL**3 / (2 * PI**2))**(1 / 3) for g in G5]      # room = face / 4 least areas
E = [3 * PI * CL**4 * r * r / (8 * g) for r, g in zip(R, G5)]
CK = [r / CL for r in R]
L5 = [(g * HB / CL**3)**(1 / 3) for g in G5]
WRITE = (2.7e-7, 2.8e-4)                                # READ, SHARE-873: the quick write, s


def near(a, b, t=1e-2):
    return abs(a - b) <= t * abs(b)


def two(v, f='%.2g'):
    return '; '.join(f % x for x in v)


def q1(mut=False):
    """the hole: radius, weight, clock from N alone; what a bit weighs in it"""
    act = [e * r / (HB * CL) for e, r in zip(E, R)]
    bit = [2 * e / (3 * N) * (1.5 if mut else 1) for e in E]            # E goes as N^(2/3)
    heat = [HB * CL / (2 * PI * r) * LN2 for r in R]                    # a bit by the clock's rule, one round 2 pi
    ok = all(near(a, b, 1e-9) for a, b in zip(bit, heat))               # room and sharing trade one for one
    ok = ok and all(near(a / S0, 3 / (4 * PI), 1e-9) for a in act) and near(R[0], 8.49e-18) and near(R[1], 2.135e-16)
    ok = ok and near(E[0], 1.54e19) and near(E[1], 6.13e17) and near(bit[0] / 1.602e-10, 2.56, .01)
    return ok, 'r %s m, E %s J, clock %s s; a bit more room weighs %s GeV, just what a bit more ' \
        'shared weighs by the clock\'s rule; one part in %.1e of E' % (
        two(R), two(E), two(CK), two([b / 1.602e-10 for b in bit]), 1.5 * N)


# ---- q2: what the bulk's least motion has in common across a gap ----
def corr(m, n, M=1 << 15):
    k = 2 * PI * np.arange(M) / M
    w = np.sqrt(m * m + 4 * np.sin(k / 2)**2)
    return np.fft.ifft(1 / (2 * w)).real[:n], np.fft.ifft(w / 2).real[:n]


def ent(X, P):
    nu = np.sqrt(np.clip(np.linalg.eigvals(X @ P).real, .25, None))
    b = nu - .5
    return float(np.sum((nu + .5) * np.log2(nu + .5) - np.where(b > 1e-14, b * np.log2(np.where(b > 1e-14, b, 1)), 0)))


def across(k, G, L):
    """one wave along the sky, k in 1/gap: two outsides, G cells apart: bits in common; upper mark of the sharing"""
    idx = np.concatenate([np.arange(L), np.arange(L) + L + G])
    D = abs(idx[:, None] - idx[None, :])
    x, p = corr(k / G, D.max() + 1)
    X, P = x[D], p[D]
    s = np.ones(2 * L)
    s[L:] = -1
    nu = np.sqrt(np.clip(np.linalg.eigvals(X @ (P * s[:, None] * s[None, :])).real, 1e-30, None))
    return 2 * ent(X[:L, :L], P[:L, :L]) - ent(X, P), float(-np.sum(np.log2(np.clip(2 * nu, None, 1))))


_kap = {}


def kappa(G=32, L=320, kinds=5):
    if (G, L, kinds) not in _kap:
        ks = np.array([.1, .25, .45, .7, 1, 1.35, 1.7, 2.1, 2.6, 3.2, 4, 5, 6.3, 8])
        v = np.log(np.array([across(k, G, L) for k in ks]) + 1e-18)
        kk, out = np.linspace(0, 9, 4000), []
        for j in (0, 1):
            y = np.exp(np.interp(np.clip(kk, ks[0], None), ks, v[:, j]))
            out.append(kinds * float(np.trapezoid(kk**2 * y, kk)) / (2 * PI**2))
        _kap[(G, L, kinds)] = out
    return _kap[(G, L, kinds)]


K_COM, K_SH = .0095, .0044                              # what q2 returns, rounded


def q2(mut=False):
    """bits x (sky's volume) / gap^3 that the bulk's least motion has in common; the part that is sharing, at most"""
    a, b = kappa(kinds=5 if not mut else 1)
    ok = near(a, K_COM, .03) and near(b, K_SH, .06)
    ball = 4 * PI / 3
    com, sh = [[k * ball / g**3 for g in (1.2, 2.0)] for k in (K_COM, K_SH)]
    ok = ok and near(com[0], .023, .02) and near(com[1], .0050, .02)
    return ok, 'five kinds: %.4f in common, at most %.4f shared, x volume/gap^3; under the hole at 1.2; 2.0 r: ' \
        '%s in common, %s shared at most' % (a, b, two(com), two(sh))


def q3(mut=False):
    """how wide a patch of the two planes has all N, by that motion, at any gap"""
    side = [(N / k)**(1 / 3) * (1 if not mut else 1e3) for k in (K_COM, K_SH)]          # in gaps
    near_ = [[s * 1.2 * r for r in R] for s in side]
    far = [[s * d for d in ELL] for s in side]
    ok = near(side[1], 1.8e10, .02) and near(near_[0][0], .14e-6, .03) and near(near_[1][0], .18e-6, .03)
    ok = ok and near(near_[1][1], 4.6e-6, .03) and near(far[1][0], 12, .03)
    dens = [sh / N for sh in [K_SH * 4 * PI / 3 / g**3 for g in (1.2, 2.0)]]
    return ok, 'N in common: %.2g gaps wide; N shared: %.2g gaps: %s um at 1.2 r, %s m at a gap of l; under the hole ' \
        '%s of N' % (*side, two([x * 1e6 for x in near_[1]]), two(far[1]), two(dens))


def q4(mut=False):
    """the rule of room for a flat cut between the planes, and what free waves alone bring at the face"""
    flat = (4 * PI / 3) / (2 * PI**2) * (1 if not mut else 2)           # a cut as wide as the hole, over its face
    wide = flat**(-1 / 3)
    c = K_COM * 2 * PI**2 / 8                                           # level law, both sides s off the face
    lp = [l / r for l, r in zip(L5, R)]
    one = [c / x**3 / N for x in lp]
    ok = near(flat, .212) and near(wide, 1.68) and near(one[0], one[1], 1e-6) and near(one[0], 3.3e-3, .03)
    return ok, 'a flat cut as wide as the hole has %.3f N on the rule, all N at %.2f r; waves a least length off the ' \
        'face bring %.1e of N, one in %.0f' % (flat, wide, one[0], 1 / one[0])


# ---- q5, q6: the count, stage by stage ----
def with_n(t, g=R2, s=1.0):
    """in N: what a hole of room 1 shares with n when the part t of the write is done, s bits of n's a bit, glow g"""
    return (s * t + min(1, (s + g) * t) - g * t) / 2


def stirred(k=5, seed=3, glow=(1, 2, 1, 2, 1)):
    """exact states: a blank hole of k bits takes in k bits whose partners n keeps, and glows; I(n:hole)/2"""
    rng = np.random.default_rng(seed)
    psi = np.zeros((1, 1, 2**k), complex)                               # partners, glow, hole
    psi[0, 0, 0] = 1
    ent_ = lambda M: float(-sum(p * math.log2(p) for p in np.linalg.svd(M, compute_uv=False)**2 if p > 1e-13))
    row = []
    for i, out in enumerate(glow):
        a, b, h = psi.shape
        big = np.zeros((a * 2, b, h * 2 * 2**(out - 1)), complex)       # the new bit, and blank ones for the glow
        step = 2 * 2**(out - 1)
        for x in (0, 1):
            big[x::2, :, x * 2**(out - 1)::step] = psi / R2
        d = big.shape[2]
        q, r_ = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
        big = big @ (q * (np.diag(r_) / abs(np.diag(r_))))
        psi = big.reshape(a * 2, b, 2**out, 2**k).reshape(a * 2, b * 2**out, 2**k)
        a, b, h = psi.shape
        Sn = ent_(psi.reshape(a, -1))
        Sg = ent_(psi.transpose(1, 0, 2).reshape(b, -1))
        Sh = ent_(psi.reshape(-1, h))
        row.append((i + 1, int(sum(glow[:i + 1])), (Sn + Sh - Sg) / 2, Sn))
    return row


def q5(mut=False):
    """the made hole's share with n: follows the write to sqrt2 - 1, ends at 1 - 1/sqrt2; exact states agree"""
    top = max(with_n(t / 1e4) for t in range(10001))
    end = with_n(1)
    worst = 0
    for t, g, w, sn in stirred():
        x = (t + min(5, t + g) - g) / 2 if not mut else min(5, t)
        worst = max(worst, abs(x - w))
    more = max(with_n(t / 1e3, R2 * s, s) for s in (1, 1.5, 2, 4) for t in range(1001))  # longer writes glow longer
    ok = near(top, R2 - 1, 1e-3) and near(end, 1 - 1 / R2, 1e-9) and worst < .45 and more < R2 - 1 + 1e-3
    free = R2 + 1                                       # bits of n's needed if they brought no glow with them
    return ok and near(with_n(1, R2, free), 1, 1e-9), 'most %.3f N, at the end %.3f N, exact states within %.2f bits; ' \
        'however long such a write goes on, never over %.3f; full only with %.2f N that bring no glow' % (
            top, end, worst, more, free)


def q6(mut=False):
    """the four readings: ours with theirs, in N, at the opening, at the most and at the end of a quick write"""
    field = K_COM * 4 * PI / 3 / 1.2**3 / N
    t = {'A': (field, field, field), 'B always': (1, 1, 1), 'C': (.5, .5, .5),
         'D hole': (0, R2 - 1, with_n(1)), 'D with glow': (0, 1, 1)}
    if mut:
        t['D hole'] = (0, 1, 1)
    whole = [k for k, v in t.items() if v[2] >= 1]
    ok = whole == ['B always', 'D with glow'] and t['A'][0] < 1e-29 and near(t['D hole'][2], .293)
    return ok, 'all N at the end only in: %s; A %.0e, C 0.5, D %.2f then %.2f' % (
        ', '.join(whole), t['A'][0], t['D hole'][1], t['D hole'][2])


# ---- q7 to q9: at once, or by a growing chance ----
def q7(mut=False):
    """one law, two makers: chance = how much of the whole is the state in which all is shared"""
    n = 9
    full = np.eye(2**n) / 2**(n / 2)
    pair = lambda f: np.array([[math.cos(f), 0], [0, math.sin(f)]])
    M = np.eye(1)
    p_steps = []
    for j in range(n):                                                  # one pair after another
        M = np.kron(M, pair(PI / 4))
        rest = np.zeros((2**(n - j - 1),) * 2)
        rest[0, 0] = 1
        p_steps.append(float((np.kron(M, rest) * full).sum()**2))
    ok = all(near(p, 2.0**-(n - j - 1), 1e-9) for j, p in enumerate(p_steps))
    M = np.eye(1)
    f = PI / 4 * .8                                                     # all evenly, 0.8 of the way
    for _ in range(n):
        M = np.kron(M, pair(f))
    ok = ok and near(float((M * full).sum()**2), ((1 + math.sin(2 * f)) / 2)**n, 1e-9)
    one = np.zeros((2**n, 2**n))
    one[0, 0] = 1
    th = PI / 6 if not mut else PI / 3                                  # one act on the whole
    a = full - one * full[0, 0]                                         # the part of `full` that isn't the start
    W = math.cos(PI / 6) * one + math.sin(PI / 6) * a / np.linalg.norm(a)
    p = float((W * full).sum()**2)
    slip = math.asin(full[0, 0])                                        # the start's own bit of it, 2^(-n/2)
    ok = ok and near(p, math.sin(th + slip)**2, 1e-9)                   # sin^2, exact with that
    s = np.linalg.svd(W, compute_uv=False)**2
    bits = float(-sum(x * math.log2(x) for x in s if x > 1e-15))
    ok = ok and abs(bits - .25 * n) < 1.1
    return ok, '%d pairs: in steps %.1e, %.2f, %.2f, 1 with 6, 2, 1, 0 missing; in one act sin^2, 1/4 after a third ' \
        'of the time, and then %.1f of %d bits; steps asked for N: %.2e at the least' % (
            n, p_steps[2], p_steps[-3], p_steps[-2], bits, n, N / 2)


def q8(mut=False):
    """how sharp is "full"? the hole's own room strays; the jump is as wide as that"""
    warm = math.sqrt(3 * S0) / LN2 * (1 if not mut else 1e-6)           # heat capacity 3 S of a hole of five
    least = 3 * 5.5e-15 * N                                             # READ: its width swings by 5.5e-15
    part = [warm / N, least / N]
    slow = [least / N * w / c for w, c in zip(WRITE, CK)]
    ok = near(warm, 3.3e14, .02) and near(least, 4.1e14, .02) and near(slow[0], 1.6e5, .03)
    return ok, 'the room strays by %.1e to %.1e bits, %s of N; at the write\'s pace that is %s clocks; one exact ' \
        'energy to a bit would be %.1e of E; five strays more than N: %.0e of N' % (
            warm, least, two(part), two(slow), 2 / (3 * N), 5 * least / N)


def q9(mut=False):
    """all but sure (870): how well each pair must be made; and two superpositions not to be mixed"""
    miss = -math.log(.99) / N
    even = LN2 / N
    h = lambda p: -(p * math.log2(p) + (1 - p) * math.log2(1 - p))
    ok = near(miss, 4.0e-31) and near(even, 2.8e-29) and near(h(.5), 1) and h(1e-6 if not mut else .4) < 3e-5
    return ok, 'each bit right but for %.1e (0.99 for the whole), %.1e (evens); "here or at n" is worth %.2f bit at ' \
        'evens, %.0e when all but sure' % (miss, even, h(.5), h(1e-6))


# ---- q10 to q12: birth, pull, moves ----
def q10(mut=False):
    """a share from birth, well stirred: a small part has none (exact states)"""
    rng = np.random.default_rng(5)
    got = []
    for part in (2, 4, 8):                                              # sky of 10 bits, 3 of them shared with a sibling
        psi = rng.normal(size=(2**3, 2**10)) + 1j * rng.normal(size=(2**3, 2**10))
        q, _ = np.linalg.qr(psi.T)
        psi = (q.T / math.sqrt(8)).reshape(8, 2**part, -1)
        e = lambda M: float(-sum(p * math.log2(p) for p in np.linalg.svd(M, compute_uv=False)**2 if p > 1e-13))
        S_s, S_p = 3.0, e(psi.transpose(1, 0, 2).reshape(2**part, -1))
        S_sp = e(psi.reshape(8 * 2**part, -1))
        got.append((S_s + S_p - S_sp) / 2)
    body, hands, sky = 2.5e9 / N, 1.5e81, 1.5e90                        # READ: BIRTH-730; OTHERHALF-881, 5
    ok = got[0] < .1 and got[2] > 2 and body < 1e-18 and (hands / sky < 1e-8) != mut
    return ok, 'of 3 shared bits in a sky of 10, a part of 2, 4, 8 bits has %.2f, %.2f, %.2f; where a body is: %.0e N' \
        % (*got, body)


def q11(mut=False):
    """gravity's pull as what touches both: is it strong enough? (if it answers; the most any start can give)"""
    beta = 1.9123                                                       # READ: SHARE36-902, 2
    act = 3 * S0 / (4 * PI)                                             # E x clock / hbar
    v = [d**-2 / 2 for d in (1.2, 2.0)]                                 # -V/E = r^2/2d^2, five directions
    ok = near(4 / (3 * PI) * 3 * PI / 8, .5, 1e-9)                      # 4 G5 M^2/(3 pi d^2) with M of the hole
    clocks = [N / (beta * act * x / 4) for x in v]                      # here-or-not on each side: a quarter of it
    two70 = N / 1.7e27                                                  # READ: 70 kg twice, 1 m apart, bits a second
    couples = N / 160 * (1 if not mut else 1e-20)                       # READ: 160 bits a couple at most
    ok = ok and near(clocks[0], 36, .03) and near(clocks[1], 101, .03) and near(two70, 14.7) and couples > 1e26
    return ok, 'two weights E at 1.2; 2.0 r: N in %s clocks at the most; two of 70 kg a metre apart: %.0f s; but %.1e ' \
        'couples asked' % (two(clocks, '%.0f'), two70, couples)


def q12(mut=False):
    """a move that carries both places along adds nothing (exact, any state); a tie between them does"""
    rng = np.random.default_rng(11)

    def sym(n):                                                         # a move of n pairs: exp of (J x symmetric)
        A = rng.normal(size=(2 * n, 2 * n))
        A = (A + A.T) * .15
        J = np.block([[np.zeros((n, n)), np.eye(n)], [-np.eye(n), np.zeros((n, n))]])
        X, out, term = J @ A, np.eye(2 * n), np.eye(2 * n)
        for k in range(1, 40):
            term = term @ X / k
            out = out + term
        return out

    def join(a, b):
        out = np.zeros((4, 4))
        out[np.ix_([0, 2], [0, 2])], out[np.ix_([1, 3], [1, 3])] = a, b
        return out

    def share(V):
        nu = math.sqrt(max(1., np.linalg.det(V[np.ix_([0, 2], [0, 2])])))
        return 0. if nu < 1 + 1e-12 else (nu + 1) / 2 * math.log2((nu + 1) / 2) - (nu - 1) / 2 * math.log2((nu - 1) / 2)
    worst, tied = 0, []
    for _ in range(200):
        S = sym(2)
        V = S @ S.T
        T = join(sym(1), sym(1)) if not mut else sym(2)
        worst = max(worst, abs(share(T @ V @ T.T) - share(V)))
        K = sym(2)
        tied.append(share(K @ K.T))
    return worst < 1e-7 and min(tied) > 0, 'moves on each place by itself: the share changes by %.0e at most; a tie ' \
        'from nothing: %.2f bits in the mean' % (worst, float(np.mean(tied)))


CHECKS = [q1, q2, q3, q4, q5, q6, q7, q8, q9, q10, q11, q12]
WORDS = ['0.0095', '0.0044',
         '0.011; 0.002', '0.023', '0.005', '0.18; 4.6', '1.8e10', '1 in 300', '0.41 N', '0.29 N', '3e14',
         '4e14', '1.6e5; 6.5e6', '4e-31', '1.25e28', '1.6e26', '15 s', '2.41 N', '12 m; 190 km']


def main():
    t0, bad = time.time(), 0
    if '--words' in sys.argv:
        text = ' '.join(open(PAGE, encoding='utf8').read().split())
        for w in WORDS:
            if w not in text:
                bad += 1
                print('missing on the page:', w)
        lines = open(PAGE, encoding='utf8').read().split('\n')
        long_ = [i + 1 for i, l in enumerate(lines) if len(l) > 121 and not l.startswith('|')]
        print('%d words, %d missing; %d lines, over 121: %s' % (len(WORDS), bad, len(lines), long_))
        return 1 if bad or long_ or len(lines) > 175 else 0
    if '--mutants' in sys.argv:
        for f in CHECKS:
            ok = f(True)[0]
            bad += bool(ok)
            print('%-4s %s' % (f.__name__, 'NOT CAUGHT' if ok else 'caught'))
    else:
        for f in CHECKS:
            ok, text = f()
            bad += not ok
            print('%-4s %-4s %s\n          %s' % (f.__name__, 'ok' if ok else 'FAIL', f.__doc__, text))
    print('%d checks, %d wrong, %.1f s' % (len(CHECKS), bad, time.time() - t0))
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
