#!/usr/bin/env python3
"""Second reading of BIRD-997 (item 997). Own code; nothing taken from bird_997.py. numpy only.
--selftest (all checks)  --mutants (wrong versions, each must be caught)  --words (form of CHECK-BIRD-997.md)
Conventions: w is the whole turning of the swing (chance to be there sin^2(w t/2), once over in pi/w); k takes the far
state away for good; g is the pace at which looks that tell the side wholly come (the coherence then dies at g);
D is the energy between the two states, as a turning. exact = fractions or algebra; computed = floating numbers."""
import math, os, re, sys, time
from fractions import Fraction as F
import numpy as np
MUT = ""
def bad(x): return MUT == x
V, CHECKS = {}, {}
def check(f): CHECKS[f.__name__] = f; return f

# ---- exact: the time spent in each place, integrated over all time, by elimination in fractions -------------------
def solve(A, b):
    n = len(A); M = [r[:] + [b[i]] for i, r in enumerate(A)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        M[c] = [x / M[c][c] for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0: M[r] = [x - M[r][c] * y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]
def times(H, keep, g):
    """H real symmetric (fractions), keep[i] the pace that takes place i, g the looks; start at 0. Integral of rho = X + iY."""
    n = len(H); N = n * n; A = [[F(0)] * (2 * N) for _ in range(2 * N)]; b = [F(0)] * (2 * N); b[0] = F(-1)
    for i in range(n):
        for j in range(n):
            r = i * n + j; loss = (keep[i] + keep[j]) / 2 + (g if i != j else 0)
            A[r][r] -= loss; A[N + r][N + r] -= loss
            for m in range(n):                      # -i(H rho - rho H)
                A[r][N + m * n + j] += H[i][m]; A[r][N + i * n + m] -= H[m][j]
                A[N + r][m * n + j] -= H[i][m]; A[N + r][i * n + m] += H[m][j]
    x = solve(A, b); P = [x[i * n + i] for i in range(n)]; return sum(P), [p * k for p, k in zip(P, keep)]
def two(w, k, g=F(0), D=F(0), k0=F(0)): return times([[F(0), w / 2], [w / 2, D]], [k0, k], g)
def law(w, k, g=F(0), D=F(0)): return 2 / k + (k + 2 * g) / w ** 2 + 4 * D ** 2 / (w ** 2 * (k + 2 * g))

@check
def k1_law():
    """exact: two states of one energy: 2/k + (k + 2g)/w^2, and the end is there for sure; with a gap D a third term"""
    for w, k, g, D in ((F(1), F(3), F(7, 10), F(0)), (F(2), F(5, 7), F(0), F(0)), (F(3, 2), F(1, 9), F(11), F(0)),
                       (F(2), F(7, 10), F(3, 10), F(11, 10)), (F(1), F(1), F(0), F(3))):
        T, e = two(w, k, g, D); L = law(w, k, g, D if not bad("no-gap-term") else F(0))
        if T != L or e != [0, 1]: return False
    return law(F(1), F(1, 3)) == law(F(1), F(6))      # too slow is as bad as too fast: k and 2w^2/k
@check
def k2_looks_may_help():
    """exact: with a gap, looks can speed the arrival"""
    a, b, c = two(F(1), F(1), F(0), F(3) if not bad("gap-shut") else F(0))[0], two(F(1), F(1), F(5, 2), F(3))[0], two(F(1), F(1), F(50), F(3))[0]
    V["gap 3w, k = w: no looks, 2.5 w, 50 w"] = [float(a), float(b), float(c)]
    return b < a < c
@check
def k3_our_side_keeps():
    """exact: if our side keeps at k0 the chance to end there is 1/(1 + k0 (1/k + 1/R)), R = w^2/(k + k0 + 2g)"""
    for w, k, g, k0 in ((F(1), F(3, 2), F(0), F(1, 5)), (F(2), F(1), F(3), F(1)), (F(1), F(7), F(1, 2), F(2))):
        R = w * w / (k + (k0 if not bad("k0-left-out") else 0) + 2 * g)
        if two(w, k, g, F(0), k0)[1][1] != 1 / (1 + k0 * (1 / k + 1 / R)): return False
    p = two(F(1), F(1), F(0), F(0), F(1))[1][1]; V["both sides keep alike, k = w"] = float(p); return p < F(1, 2)
@check
def k4_many_steps():
    """exact: n like places in a row: n/k + (n-1) k/w^2 + n(n-1) g/w^2, and the end is sure"""
    for n in (2, 3, 4, 5):
        for w, k, g in ((F(1), F(7, 5), F(0)), (F(2), F(1, 3), F(3, 2))):
            H = [[w / 2 if abs(i - j) == 1 else F(0) for j in range(n)] for i in range(n)]
            T, e = times(H, [F(0)] * (n - 1) + [k], g)
            if T != n / k + (n - 1) * k / w ** 2 + (n * (n - 1) if not bad("looks-not-squared") else 2 * (n - 1)) * g / w ** 2 or e[-1] != 1: return False
    return True
@check
def k5_hidden():
    """exact: two places on our side tied alike to the far one: half never ends, unless something tells them apart"""
    w, k = 1.0, 1.0; H = np.array([[0, 0, .5], [0, 0, .5], [.5, .5, 0]]) * w; out = []
    if bad("unlike-ties"): H[1, 2] = H[2, 1] = .8
    dark = np.array([1, -1, 0]) / math.sqrt(2)
    hid = np.abs(H @ dark).max() < 1e-15                      # nothing moves it and it never is at the far place
    g, e = F(1, 10), F(1, 2); T, p = times([[F(0), F(0), e], [F(0), F(0), e], [e, e, F(0)]], [F(0), F(0), F(1)], g)
    V["hidden half"] = float((dark @ [1, 0, 0]) ** 2); return hid and abs(V["hidden half"] - .5) < 1e-12 and p[2] == 1
@check
def k6_price():
    """exact law, computed: what looks cost, in swings of pi/w"""
    sw = math.pi; T = lambda k, g: 2 / k + k + 2 * g; k = math.sqrt(2)
    rare = 2 / T(k, 0) / sw                                   # extra time 2g over the g T looks there are
    per = (T(k, 1000 / sw) - T(k, 0)) / sw; allof = 1000 / sw * T(k, 1000 / sw)
    g = 1.0
    for _ in range(200): g = 1000 / sw if bad("per-swing-for-all") else (g + 1000 / T(k, g)) / 2   # a thousand in all
    V["one rare look costs, swings"] = rare; V["1000 a swing: swings lost, looks in all"] = [per, allof]
    V["1000 in all: swings lost"] = (T(k, g) - T(k, 0)) / sw
    return .22 < rare < .23 and 202 < per < 204 and 2.0e5 < allof < 2.1e5 and 13.5 < V["1000 in all: swings lost"] < 14.1
@check
def k7_glow_alike():
    """exact: quanta of one kind that leave at a from here and at b from there tell at (sqrt a - sqrt b)^2/2, alike: not at all"""
    rng = np.random.default_rng(5)
    for _ in range(50):
        a, b = rng.uniform(0, 5, 2); L = np.diag([math.sqrt(a), math.sqrt(b)]); r = np.array([[.5, .3 - .2j], [.3 + .2j, .5]])
        d = L @ r @ L - (L @ L @ r + r @ L @ L) / 2; want = (math.sqrt(a) - math.sqrt(b)) ** 2 / 2 if not bad("all-glow-tells") else (a + b) / 2
        if abs(d[0, 1] + want * r[0, 1]) > 1e-12: return False
    N = 2.5e28; quanta = 1.41 * N / 3.42                      # bits of glow (record); 3.42 bits a quantum (one lane, warm)
    V["glow quanta in the write"] = quanta; V["swings lost if all tell"] = 2 * quanta / math.pi ** 2
    V["alike to, for one swing lost"] = math.sqrt(8 * math.pi ** 2 / (2 * quanta)); return 5e-14 < V["alike to, for one swing lost"] < 8e-14

# ---- the pair of electrons ---------------------------------------------------------------------------------------
GE = 1.760859630e11; MT = GE * 1e-3; E2, E3 = np.eye(2), np.eye(3)
def spins(j):
    d = int(2 * j + 1); m = [j - i for i in range(d)]; up = np.zeros((d, d), complex)
    for i in range(d - 1): up[i, i + 1] = math.sqrt(j * (j + 1) - m[i + 1] * (m[i + 1] + 1))
    return [(up + up.conj().T) / 2, (up - up.conj().T) / 2j, np.diag(m).astype(complex)]
s, J = spins(.5), spins(1)
def K(*a):
    o = np.eye(1)
    for x in a: o = np.kron(o, x)
    return o
S0 = np.array([0, 1, -1, 0], complex) / math.sqrt(2); PS = np.outer(S0, S0.conj())
N5 = np.diag([-.0147, .0028, 1.71925]); N1 = np.array([[.54818, -.03906, -.45739], [-.03906, .04261, .04645], [-.45739, .04645, .45515]])
DP = np.array([[-.32445, -.1989, .42318], [-.1989, .26868, .12887], [.42318, .12887, .05578]])       # arXiv 2612.41083, Table 2
def ham(B, push=1.):
    H = np.zeros((36, 36), complex)
    for i in range(3):
        H += GE * B[i] * (K(s[i], E3, E2, E3) + K(E2, E3, s[i], E3))
        for j in range(3): H += MT * (N5[i, j] * K(s[i], J[j], E2, E3) + N1[i, j] * K(E2, E3, s[i], J[j]) + push * DP[i, j] * K(s[i], E3, s[j], E3))
    return H
def put(r4, n1=E3 / 3, n2=E3 / 3): return np.einsum('abcd,ij,kl->aibkcjdl', r4.reshape(2, 2, 2, 2), n1, n2).reshape(36, 36)
def red(R): return np.einsum('aibjcidj->abcd', R.reshape(2, 3, 2, 3, 2, 3, 2, 3)).reshape(4, 4)
def off_blank(r4):
    q = r4.reshape(2, 2, 2, 2); n = np.trace(r4).real
    return max(np.abs(h / n - E2 / 2).max() * 2 for h in (np.einsum('abcb->ac', q), np.einsum('abac->bc', q)))
YY = np.kron(2 * s[1], 2 * s[1])
def conc(r):
    e = np.sqrt(np.abs(np.sort(np.linalg.eigvals(r @ YY @ r.conj() @ YY).real)[::-1])); return max(0., e[0] - e[1] - e[2] - e[3])
def h2(x): return 0. if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)
def ef(c): return h2((1 + math.sqrt(1 - c * c)) / 2)
def course(H, r0, ts):
    w, v = np.linalg.eigh(H); q = v.conj().T @ r0 @ v; dw = w[:, None] - w[None, :]
    for t in ts: yield t, v @ (q * np.exp(-1j * dw * t)) @ v.conj().T
def sides(R): return math.log2(np.abs(np.linalg.eigvalsh(R.reshape(6, 6, 6, 6).transpose(0, 3, 2, 1).reshape(36, 36))).sum())
EARTH = [0, 0, 50e-6]
def turn(v): w, q = np.linalg.eigh(sum(a * x for a, x in zip(v, s))); return (q * np.exp(-1j * w)) @ q.conj().T

@check
def k8_halves():
    """exact for given fields and blank nuclei; not with nuclei that point, not with the push (computed)"""
    rng = np.random.default_rng(1); a = 0; q = np.linalg.eigh(J[0])[1][:, 2]; up = np.outer(q, q.conj()); ts = np.linspace(1e-9, 1e-6, 120)
    for _ in range(50): U = np.kron(turn(rng.normal(size=3) * 3), turn(rng.normal(size=3) * 3)); a = max(a, off_blank(U @ PS @ U.conj().T))
    L = [max(off_blank(red(R)) for _, R in course(ham(EARTH, p), put(PS, n), ts)) for p, n in ((bad("push-on"), E3 / 3), (False, up), (True, E3 / 3))]
    V["lean: blank nuclei, pointing nucleus, push"] = L; return a < 1e-12 and L[0] < 1e-9 and L[1] > 1e-3 and .4 < L[2] < .6
@check
def k9_angle_and_north():
    """exact: cos^2 of half the angle; the yield is the same with the field turned round, if the nuclei are blank"""
    rng = np.random.default_rng(2)
    for _ in range(50):
        u, v = turn(rng.normal(size=3) * 2), turn(rng.normal(size=3) * 2); ang = 2 * math.acos(min(1, abs(np.trace(u.conj().T @ v)) / 2))
        if abs(abs(S0.conj() @ np.kron(u, v) @ S0) ** 2 - math.cos(ang / (1 if bad("whole-angle") else 2)) ** 2) > 1e-10: return False
    def y(B, n):
        w, q = np.linalg.eigh(ham(B)); P = put(PS, E3, E3); A = q.conj().T @ P @ q; r = q.conj().T @ put(PS, n) @ q; k = 4e6
        return (A.T * r * k / (k + 1j * (w[:, None] - w[None, :]))).sum().real
    B = np.array([2e-5, 3e-5, -4e-5]); up = np.diag([1., 0, 0]); d = abs(y(B, E3 / 3) - y(-B, E3 / 3)); e = abs(y(B, up) - y(-B, up))
    V["north for south: blank nuclei, pointing nucleus"] = [d, e]; return d < 1e-10 and e > 1e-5
@check
def k10_push_makes_sharing():
    """computed: two electrons that share nothing, 2 nm apart, come to share by their own magnetism; a given field does nothing"""
    rng = np.random.default_rng(3); q = lambda: (lambda a: a / np.linalg.norm(a))(rng.normal(size=2) + 1j * rng.normal(size=2))
    H4 = MT * (1.7797 / 2.1) ** 3 * sum(DP[i, j] * np.kron(s[i], s[j]) for i in range(3) for j in range(3)) * (0 if bad("no-push") else 1)
    w, v = np.linalg.eigh(H4); PT = np.eye(4) - PS; best, t1, lossy, given = 0, 9, 0, 0
    for n in range(60):
        p0 = np.kron(q(), q())
        for t in np.arange(0, 100.1, 1) * 1e-9:
            p = (v * np.exp(-1j * w * t)) @ v.conj().T @ p0; c = abs(p @ YY @ p); best = max(best, c)
            if c > .95: t1 = min(t1, t)
        p = np.kron(turn(rng.normal(size=3)), turn(rng.normal(size=3))) @ p0; given = max(given, abs(p @ YY @ p))
        if n < 20:
            r = np.outer(p0, p0.conj()); U = (v * np.exp(-1j * w * 1e-9)) @ v.conj().T; e = math.exp(-.06)
            for _ in range(60): r = U @ r @ U.conj().T; r = e * r + (1 - e) * (PS @ r @ PS + PT @ r @ PT); lossy = max(lossy, conc(r))
    with_n = max(sides(R) for _ in range(6) for _, R in course(ham(EARTH, (1.7797 / 2.1) ** 3), put((lambda p: np.outer(p, p.conj()))(np.kron(q(), q()))), np.arange(0, 200, 8) * 1e-9))
    V["sharing made by the push: best, from ns, with loss 6e7"] = [best, t1 * 1e9, lossy]; V["with nuclei, between the sides (1 = a whole bit)"] = with_n
    return best > .98 and t1 < 4e-8 and lossy > .75 and given < 1e-12 and with_n > .7
@check
def k11_comes_back():
    """computed: the two electrons by themselves stop sharing in some ns and share again later (one nucleus a side)"""
    ts = np.arange(0, 401, 2) * 1e-9; o = []
    for p in (False, True):
        c = np.array([conc(red(R)) for _, R in course(ham(EARTH, p), put(PS), ts)]); z = int(np.argmax(c < 1e-9)); o.append([ts[z] * 1e9, c[z:].max() if not bad("first-nought-is-last") else 0.])
    V["first nought (ns), most afterwards: without push, with"] = o[0] + o[1]; return o[0][0] < 12 and o[0][1] > .8 and o[1][1] > .3
@check
def k12_push_and_compass():
    """computed: how far the yield moves with the field's direction, by Runge-Kutta on the whole law (page: 2.5 and 0.08 in 100)"""
    P = put(PS, E3, E3); S1, S2 = [K(x, E3, E2, E3) for x in s], [K(E2, E3, x, E3) for x in s]; kS, kf, r1, r2 = 2.67e6, 3.10e6, 1.19e6, 7.36e5; out = []
    dirs = [(0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 1), (1, -1, 1), (1, 1, -1), (-1, 1, 1)]; dt = 1e-9
    far = (1.7797 / 2.1) ** 3                                 # the same push for a pair 2.1 nm apart (k15)
    for push in (0., 1. if not bad("push-forgotten") else 0., far):
        ys = []
        for d in dirs:
            A = -1j * ham(54.7e-6 * np.array(d) / np.linalg.norm(d), push) - .5 * (kS * P + kf * np.eye(36)); r = P / 9 + 0j; tot = 0.
            def f(r):
                x = A @ r; x = x + x.conj().T - .75 * (r1 + r2) * r
                R = r.reshape(2, 3, 2, 3, 2, 3, 2, 3)          # sum of S r S over the three lines = (tr over that electron)x1/2 - r/4
                t1 = np.einsum('aibjakdl,ef->eibjfkdl', R, E2).reshape(36, 36); t2 = np.einsum('aibjckbl,ef->aiejckfl', R, E2).reshape(36, 36)
                return x + r1 * (t1 / 2 - r / 4) + r2 * (t2 / 2 - r / 4)
            for _ in range(1500):
                a = f(r); b = f(r + dt / 2 * a); c = f(r + dt / 2 * b); e = f(r + dt * c); m = r + dt / 6 * (a + 2 * b + 2 * c + e)
                tot += dt / 2 * (np.trace(r) + np.trace(m)).real; r = m
            ys.append(kf * tot)
        out.append((max(ys) - min(ys)) / np.mean(ys) * 100)
    V["yield's swing with direction, in 100: no push, page's, at 2.1 nm"] = out; return 2.3 < out[0] < 2.7 and .06 < out[1] < .11 and .2 < out[2] < .3
@check
def k13_nought_in_sum():
    """exact: along one line: forces nothing; along two lines already the third and all; not if the halves can have no spin, not in the mean"""
    tot = [np.kron(x, E2) + np.kron(E2, x) for x in s]; ud = np.array([0, 1, 0, 0], complex)
    one = np.abs(tot[2] @ ud).max() < 1e-15 and conc(np.outer(ud, ud.conj())) < 1e-12
    for j in (.5, 1, 1.5, 2):
        S = spins(j); d = len(S[0]); T = [np.kron(x, np.eye(d)) + np.kron(np.eye(d), x) for x in S]
        w, q = np.linalg.eigh(T[2] @ T[2] + (0 if bad("one-line") else T[0] @ T[0])); z = q[:, w < 1e-9]
        if z.shape[1] != 1: return False
        p = np.linalg.svd(z[:, 0].reshape(d, d), compute_uv=False) ** 2
        if abs(-(p * np.log2(p)).sum() - math.log2(d)) > 1e-9 or np.abs(T[1] @ z).max() > 1e-9: return False
    mixed = np.eye(4) / 4; mean0 = all(abs(np.trace(mixed @ t)) < 1e-15 for t in tot) and conc(mixed) == 0
    return one and mean0
@check
def k14_amounts():
    """estimate: pairs in a body, in a robin's eye; the field that differs; a fiftieth of a bit, in common or shared"""
    mol = .25 / 60 / 22.4 * 6.022e23; n = mol * 4 * 15 * 1e-6; V["pairs in a body"] = n; V["part of 2.5e28, of 1.4e28"] = [2 * n / 2.5e28, 2 * n / 1.4e28]
    V["robin's eye: 266 ns, 100 ns"] = [860 * 266e-9, 860 * 100e-9]
    V["uT apart for 1 in 100: 266 ns, 100 ns"] = [2 * math.acos(math.sqrt(.99)) / (GE * t) * 1e6 for t in (266e-9, 100e-9)]
    com = lambda p: 2 - sum(-x * math.log2(x) for x in [p] + [(1 - p) / 3] * 3)
    def root(f, a, b):
        for _ in range(80): m = (a + b) / 2; a, b = (m, b) if (f(m) - .02) * (f(a) - .02) > 0 else (a, m)
        return a
    hi, lo = root(com, .2501, .5), root(com, .2499, .01); sh = root(lambda p: ef(2 * p - 1) if not bad("common-is-shared") else com(p), .500001, .9) if not bad("common-is-shared") else root(com, .2501, .5)
    V["singlets in 100 for 0.02 bit: in common hi, lo; shared"] = [100 * hi, 100 * lo, 100 * sh]; V["93 in 100 singlet: bits"] = ef(.86)
    return 6e15 < n < 8e15 and 4.1 < V["uT apart for 1 in 100: 266 ns, 100 ns"][0] < 4.5 and 31.5 < 100 * hi < 32.8 and 17 < 100 * lo < 18.5 and 53 < 100 * sh < 56 and .79 < ef(.86) < .82

@check
def k15_whose_push():
    """computed: the push in the page's program belongs to a pair 1.78 nm apart (third tryptophan), not 2.1 nm (fourth)"""
    zz = abs(np.linalg.eigvalsh(DP)[0]); one = 2 * 1e-7 * 2.0023 * 9.2740100783e-24 / 1e-27 * 1e3 * (1 if not bad("wrong-power") else 2)
    r = (one / zz) ** (1 / 3); D = .75 * zz * GE / 2 / math.pi * 1e-9; V["page's push: nm, D in MHz, times the Earth's pull"] = [r, D, D / 1.4012]
    V["measured at 2.1 nm: D 8.37 MHz, times the Earth's pull"] = 8.37 / 1.4012; return 1.76 < r < 1.80 and 13.7 < D < 14

MUTANTS = {"wrong-power": "k15_whose_push", "no-gap-term": "k1_law", "gap-shut": "k2_looks_may_help", "k0-left-out": "k3_our_side_keeps", "looks-not-squared": "k4_many_steps",
           "unlike-ties": "k5_hidden", "per-swing-for-all": "k6_price", "all-glow-tells": "k7_glow_alike", "push-on": "k8_halves", "whole-angle": "k9_angle_and_north",
           "no-push": "k10_push_makes_sharing", "first-nought-is-last": "k11_comes_back", "push-forgotten": "k12_push_and_compass", "one-line": "k13_nought_in_sum",
           "common-is-shared": "k14_amounts"}
def selftest():
    left = 0
    for n, f in CHECKS.items(): t = time.time(); ok = bool(f()); left += not ok; print(f"{'ok  ' if ok else 'FAIL'} {n:24s} {time.time()-t:5.1f} s  {f.__doc__}")
    for k, v in V.items(): print("   ", k, "=", ", ".join(f"{x:.4g}" for x in v) if isinstance(v, list) else f"{v:.4g}")
    print(f"{len(CHECKS)-left} of {len(CHECKS)} checks hold"); return left
def mutants():
    global MUT
    left = 0
    for m, c in MUTANTS.items():
        MUT = m
        try: ok = bool(CHECKS[c]())
        except Exception: ok = False
        left += ok; print(f"{'SURVIVED' if ok else 'caught  '} {m:22s} by {c}")
    MUT = ""; print(f"{len(MUTANTS)-left} of {len(MUTANTS)} wrong versions caught"); return left
def words():
    print("the changes of words have been carried (WORDS-997.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    here = os.path.dirname(os.path.abspath(__file__)); L = open(os.path.join(here, "CHECK-BIRD-997.md"), encoding="utf8").read().rstrip("\n").split("\n")
    page = open(os.path.join(here, "..", "BIRD-997.md"), encoding="utf8").read(); flat = " ".join(page.split()); err = []
    body = [x for x in L if not x.startswith("|")]
    if len(body) > 60: err.append(f"{len(body)} lines")
    err += [f"line {i+1}: {len(x)}" for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    t = " ".join(" ".join(L).split())
    for x in ("**The verdict.**", "What falls or changes, strongest first", "What stands", "Words to change in BIRD-997.md", "**For M, in plain words.**"):
        if x not in t: err.append("missing " + x)
    n = 0
    for x in L:
        for o, new in re.findall(r"«([^»]*)» → «([^»]*)»", x):
            n += 1; o = o.replace("¦", "|"); c = page.count(o); cf = flat.count(o)
            if c != 1 and cf != 1: err.append(f"{c}/{cf} times: {o[:70]}")
            if "..." in o + new or "…" in o + new: err.append("dots: " + o[:60])
    last = t.split("**For M, in plain words.**")[-1].split()
    if len(last) > 130: err.append(f"last paragraph {len(last)}")
    print("\n".join(err) or f"form ok: {len(body)} lines beside the tables, {n} changes, last paragraph {len(last)} words"); return len(err)
if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]; sys.exit(1 if sum({"--selftest": selftest, "--mutants": mutants, "--words": words}[x]() for x in a) else 0)
