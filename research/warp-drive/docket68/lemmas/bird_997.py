#!/usr/bin/env python3
"""Item 997: what two electrons born sharing (cryptochrome 4) do in a weak field, and what it says for this work.
Own code. numpy only.  --selftest (all checks)  --mutants (wrong versions, each must be caught)  --words (the page).
Two electron spins, each with its own nuclei. Couplings: READ from Xu 2021 (SI, 'Spin dynamics calculations') and from
arXiv 2612.41083, Table 2. Labels: exact (an identity, run here on random cases), computed, estimate."""
import math, os, re, sys, time
import numpy as np

G = 1.760859630e11                      # the electron's turning, rad/s per tesla
MT = G * 1e-3                           # the same per millitesla
MUB, KB, NA = 5.7883818e-5, 8.617333e-5, 6.02214e23   # eV/T, eV/K, per mol
EARTH = 50e-6
MUT = ""                                # the name of the wrong version that runs now
def bad(n): return MUT == n

SX = np.array([[0, 1], [1, 0]], complex); SY = np.array([[0, -1j], [1j, 0]]); SZ = np.diag([1, -1]).astype(complex)
P = [SX, SY, SZ]
SING = np.array([0, 1, -1, 0], complex) / math.sqrt(2)
BELL = [SING, np.array([0, 1, 1, 0]) / math.sqrt(2), np.array([1, 0, 0, 1]) / math.sqrt(2),
        np.array([1, 0, 0, -1]) / math.sqrt(2)]
# couplings in millitesla
def mhz(f): return 2 * math.pi * f * 1e6 / MT
ISO = (np.eye(3) * mhz(14.65), np.eye(3) * mhz(5.28), np.eye(3) * mhz(9.00))           # N5, N10; N1 (Xu 2021)
TEN = (np.diag([-.01470, .00280, 1.71925]),
       np.array([[.00501, .00019, -.00812], [.00019, .0155, .00777], [-.00812, .00777, .57609]]),
       np.array([[.54818, -.03906, -.45739], [-.03906, .04261, .04645], [-.45739, .04645, .45515]]))
PUSH = np.array([[-.32445, -.1989, .42318], [-.1989, .26868, .12887], [.42318, .12887, .05578]])   # electron to electron

def kron(*a):
    o = np.eye(1)
    for x in a: o = np.kron(o, x)
    return o
def spin(j):
    d = int(2 * j + 1); m = j - np.arange(d); u = np.zeros((d, d), complex)
    for k in range(d - 1): u[k, k + 1] = math.sqrt(j * (j + 1) - m[k + 1] * (m[k + 1] + 1))
    return [(u + u.conj().T) / 2, (u - u.conj().T) / 2j, np.diag(m).astype(complex)]
def h2(x): return 0.0 if x <= 0 or x >= 1 else -x * math.log2(x) - (1 - x) * math.log2(1 - x)
def entropy(r):
    w = np.linalg.eigvalsh(r); w = w[w > 1e-14]; return float(-(w * np.log2(w)).sum())
def conc(r):
    yy = np.kron(SY, SY)
    e = np.sqrt(np.abs(np.sort(np.linalg.eigvals(r @ yy @ r.conj() @ yy).real)[::-1]))
    return max(0.0, e[0] - e[1] - e[2] - e[3])
def bits(c): return h2((1 + math.sqrt(max(0.0, 1 - c * c))) / 2)          # shared bits from the concurrence
def halves(r):
    q = r.reshape(2, 2, 2, 2); return np.einsum('abcb->ac', q), np.einsum('abac->bc', q)
def turn(v):                                                              # the turn exp(-i v.sigma/2)
    t = np.linalg.norm(v); n = np.asarray(v) / (t or 1)
    return math.cos(t / 2) * np.eye(2) - 1j * math.sin(t / 2) * sum(a * p for a, p in zip(n, P))
def so3(u): return np.array([[np.trace(a @ u @ b @ u.conj().T).real / 2 for b in P] for a in P])

# --- one electron with its nuclei, by itself ---------------------------------------------------------------------
def one(B, tensors):
    D = 3 ** len(tensors); H = sum(G * B[a] * np.kron(P[a] / 2, np.eye(D)) for a in range(3)).astype(complex); I = spin(1)
    for k, A in enumerate(tensors):
        for a in range(3):
            for b in range(3):
                ops = [np.eye(3)] * len(tensors); ops[k] = I[b]; H = H + MT * A[a][b] * kron(P[a] / 2, *ops)
    return H, D
def arrows(H, D, ts):                     # how the electron's own arrow is carried along: a 3 x 3 table at each time
    w, V = np.linalg.eigh(H); S = [V.conj().T @ np.kron(p, np.eye(D)) @ V for p in P]; dw = w[:, None] - w[None, :]
    out = np.zeros((len(ts), 3, 3))
    for i, t in enumerate(ts):
        ph = np.exp(-1j * dw * t)
        for b in range(3):
            X = S[b] * ph
            for a in range(3): out[i, a, b] = np.sum(X * S[a].T).real / (2 * D)
    return out
def electrons(M):                         # the two electrons' own state, nuclei left out
    r = np.eye(4, dtype=complex)
    for a in range(3):
        for b in range(3): r = r - M[a, b] * np.kron(P[a], P[b])
    return r / 4
def dies(tens, B, ts):
    R1 = arrows(*one(B, tens[:2]), ts); R2 = arrows(*one(B, tens[2:]), ts)
    for i, t in enumerate(ts):
        if conc(electrons(R1[i] @ R2[i].T)) < 1e-9: return t
    return None
def dies_all(bhalf):                      # all nuclei, as many small random fields (Schulten and Wolynes' form, recalled)
    s = bhalf / 3 * MT                    # Weller: B1/2 = sqrt(3) B for two like radicals, B^2/3 a direction (recalled)
    for t in np.arange(0, 2e-8, 1e-12):
        x = s * t; r = (1 + 2 * (1 - x * x) * math.exp(-x * x / 2)) / 3
        if (1 + 3 * r * r) / 4 <= 0.5: return t

# --- the whole: electron 1, N5, electron 2, N1 (36 states) --------------------------------------------------------
def whole(B, a5, a1, push=None):
    dims = [2, 3, 2, 3]; I = spin(1)
    def op(k, X):
        o = [np.eye(d) for d in dims]; o[k] = X; return kron(*o)
    S1 = [op(0, p / 2) for p in P]; S2 = [op(2, p / 2) for p in P]; H = np.zeros((36, 36), complex)
    for a in range(3):
        H += G * B[a] * (S1[a] + S2[a])
        for b in range(3):
            H += MT * a5[a][b] * S1[a] @ op(1, I[b]) + MT * a1[a][b] * S2[a] @ op(3, I[b])
            if push is not None: H += MT * push[a][b] * S1[a] @ S2[b]
    return H, S1, S2, np.eye(36) / 4 - sum(x @ y for x, y in zip(S1, S2))
def expm(A):                              # scaling and squaring; A is small here
    n = max(0, int(math.ceil(math.log2(max(1e-9, np.abs(A).sum(0).max())))) + 4); A = A / 2 ** n
    o = np.eye(len(A), dtype=complex); t = o.copy()
    for k in range(1, 14): t = t @ A / k; o = o + t
    for _ in range(n): o = o @ o
    return o
def share_sides(r):                       # log negativity between (electron 1 + N5) and (electron 2 + N1)
    X = r.reshape(6, 6, 6, 6).transpose(0, 3, 2, 1).reshape(36, 36)
    return math.log2(np.abs(np.linalg.eigvalsh(X)).sum())
def run(W, T, dt, loss=0.0, r1=0.0, r2=0.0, kS=0.0, kf=0.0):
    H, S1, S2, PS = W; PT = np.eye(36) - PS; U = expm(-1j * (H - 0.5j * (kS * PS + kf * np.eye(36))) * dt); r = PS / 9
    e, d = math.exp(-loss * dt), [math.exp(-r1 * dt), math.exp(-r2 * dt)]
    for i in range(int(round(T / dt)) + 1):
        yield i * dt, r
        r = U @ r @ U.conj().T
        if loss: r = e * r + (1 - e) * (PS @ r @ PS + PT @ r @ PT)
        for S, q in ((S1, d[0]), (S2, d[1])):
            if q < 1: r = q * r + (1 - q) * (r + 4 * sum(s @ r @ s for s in S)) / 4
def lean(W, r):
    n = np.trace(r).real; return max(abs(2 * np.einsum('ij,ji', s, r).real / n) for s in W[1] + W[2])

# --- the law of an end: here swings to there at w; something takes it off there at k (and here at kh); a looker at g -----
def end(w, k, kh=0.0, g=0.0):             # mean time and the chance to end there, by linear algebra on the law itself
    kap = (k + kh) / 2 + g
    # unknowns: time spent here X, there Z, and the swing's coherence Y (integrated over all time)
    M = np.array([[-kh, 0, -w], [0, -k, w], [w / 2, -w / 2, -kap]]); X, Z, Y = np.linalg.solve(M, [-1, 0, 0])
    return X + Z, k * Z
def end_formula(w, k, g=0.0):
    return 2 / k + ((k + 2 * g) / w ** 2 if not bad("one-sided-law") else k / (2 * w ** 2))

CHECKS = {}
def check(f): CHECKS[f.__name__] = f; return f
V = {}                                    # the numbers for the page

@check
def c1_common_turn():
    """exact: any turn that is the same for both leaves the born pair as it is; the other three pairs it doesn't"""
    rng = np.random.default_rng(1); worst = 0; others = 1
    for _ in range(200):
        a = rng.normal(size=3) * 3; u = turn(a); v = turn(a * (1.01 if bad("unlike-turn") else 1))
        worst = max(worst, 1 - abs(SING.conj() @ np.kron(u, v) @ SING) ** 2)
        others = min(others, min(abs(b.conj() @ np.kron(u, v) @ b) ** 2 for b in BELL[1:]))
    V['common'] = worst
    return worst < 1e-12 and others < 0.05
@check
def c2_unlike_fields():
    """exact: two unlike fields: the singlet's share is cos^2 of half the angle of the one turn against the other"""
    rng = np.random.default_rng(2); e = 0
    for _ in range(200):
        u, v = turn(rng.normal(size=3) * 2), turn(rng.normal(size=3) * 2)
        R = so3(u).T @ so3(v); ang = math.acos(max(-1, min(1, (np.trace(R) - 1) / 2)))
        f = math.cos(ang / (1 if bad("whole-angle") else 2)) ** 2
        e = max(e, abs(abs(SING.conj() @ np.kron(u, v) @ SING) ** 2 - f))
    return e < 1e-7
@check
def c3_halves_blank():
    """exact: with nuclei and field, each half stays blank, and the two sides share one whole bit for ever"""
    W = whole([2e-5, 3e-5, 4e-5], TEN[0], TEN[2], PUSH if bad("push-on") else None); w, Q = np.linalg.eigh(W[0]); L = S = 0
    for t in (1e-9, 7e-9, 4e-8, 1e-7, 7e-7, 1e-5):
        U = Q @ np.diag(np.exp(-1j * w * t)) @ Q.conj().T; r = U @ (W[3] / 9) @ U.conj().T
        L = max(L, lean(W, r)); S = max(S, abs(share_sides(r) - 1))
    return L < 1e-11 and S < 1e-11
@check
def c4_sign_of_the_field():
    """exact: north for south changes nothing in the pair, with its own push and its end in the sum"""
    b = np.array([2e-5, 3e-5, -4e-5]); d = 0
    for push in (None, PUSH):
        A = whole(b, TEN[0], TEN[2], push); C = whole(-b * (1.3 if bad("other-field") else 1), TEN[0], TEN[2], push)
        for t in np.linspace(1e-8, 1e-6, 12):
            p = []
            for W in (A, C):
                U = expm(-1j * (W[0] - 2e6j * W[3]) * t); p.append(np.trace(W[3] @ U @ W[3] @ U.conj().T).real / 9)
            d = max(d, abs(p[0] - p[1]))
    return d < 1e-10
@check
def c5_electrons_alone():
    """computed: when the two electrons, without their nuclei, stop sharing for the first time"""
    ts = np.arange(0, 20.01, .25) * 1e-9; B = np.array([0, 0, EARTH if not bad("strong-field") else 50e-3])
    a, b = dies(ISO, B, ts), dies(TEN, B, ts); c, d = dies_all(3.0), dies_all(2.46)
    V.update(t_iso=(a or 9) * 1e9, t_ten=(b or 9) * 1e9, t_all=c * 1e9, t_all2=d * 1e9,
             deg=math.degrees(G * EARTH * c), period=2 * math.pi / (G * EARTH) * 1e9)
    return a and b and 10 < a * 1e9 < 12 and 6 < b * 1e9 < 7.5 and 4.0 < c * 1e9 < 4.2 and 4.9 < d * 1e9 < 5.1 \
        and abs(V['deg'] - 2.1) < .1 and abs(V['period'] - 714) < 2
@check
def c6_with_loss():
    """computed: the sharing between the two sides, nuclei and all, under the loss measured in Cry4a and the fitted one"""
    hv, z = [], []
    for a5, a1 in ((ISO[0], ISO[2]), (TEN[0], TEN[2])):
        for loss in (3e7, 6e7):
            W = whole([0, 0, EARTH], a5, a1); L = [(t, share_sides(r)) for i, (t, r) in enumerate(
                run(W, 8e-7, 1e-9, 0 if bad("no-loss") else loss, 1.19e6, 7.36e5)) if i % 2 == 0]
            hv.append(next((t for t, l in L if l < .5), 1)); z.append(next((t for t, l in L if l < 1e-9), 1))
    V.update(half=(min(hv) * 1e9, max(hv) * 1e9), gone=(min(z) * 1e6, max(z) * 1e6))
    return 20 < V['half'][0] < 30 and 40 < V['half'][1] < 55 and .45 < V['gone'][0] and V['gone'][1] < .75
@check
def c7_lean():
    """computed: once the two electrons push on each other, a half doesn't stay blank; a second way of summing agrees"""
    out = []
    for f in (1, .01):
        W = whole([0, 0, EARTH], TEN[0], TEN[2], PUSH * (0 if bad("push-off") else f)); w, Q = np.linalg.eigh(W[0])
        A = [Q.conj().T @ s @ Q for s in W[1] + W[2]]; r0 = Q.conj().T @ (W[3] / 9) @ Q; m = m2 = 0
        for i, (t, r) in enumerate(run(W, 1e-6, 1e-9)):
            m = max(m, lean(W, r)); X = r0 * np.exp(-1j * (w[:, None] - w[None, :]) * t)
            m2 = max(m2, max(abs(2 * np.sum(s.T * X).real) for s in A))
        if abs(m - m2) > 1e-8: return False
        out.append(m)
    V['lean'] = out
    return .45 < out[0] < .55 and .08 < out[1] < .13
@check
def c8_yield():
    """computed: how far the yield moves when an Earth's field turns, without and with the electrons' push on each other"""
    dirs = [(0, 0, 1), (1, 0, 0), (0, 1, 0), (1, 1, 1), (1, -1, 1), (1, 1, -1), (-1, 1, 1)]; got = []
    for push in (None, None if bad("push-forgotten") else PUSH):
        y = []
        for d in dirs:
            W = whole(54.7e-6 * np.array(d) / np.linalg.norm(d), TEN[0], TEN[2], push)
            n = [np.trace(r).real for _, r in run(W, 2.4e-6, 4e-9, 0, 1.19e6, 7.36e5, 2.67e6, 3.10e6)]
            y.append(3.10e6 * 4e-9 * (sum(n) - (n[0] + n[-1]) / 2))
        got.append((max(y) - min(y)) / np.mean(y) * 100)
    V['swing'] = got
    return 2.3 < got[0] < 2.7 and .06 < got[1] < .11
@check
def c9_the_end():
    """exact on the pair's law: mean time 2/k + (k + 2g)/w^2; the end is always there if nothing else ends it"""
    rng = np.random.default_rng(3)
    for _ in range(200):
        w, k, g = np.exp(rng.uniform(-2, 2, 3)); t, p = end(w, k, 0, g)
        if abs(t / end_formula(w, k, g) - 1) > 1e-9 or abs(p - 1) > 1e-9: return False
        kh = math.exp(rng.uniform(-2, 2)); q = w * w / (k + kh); p = end(w, k, kh)[1]
        if abs(p - k * q / (k * q + k * kh + kh * q)) > 1e-9: return False
    # the same by stepping the law itself, for one case
    w, k, g = 1.0, 3.0, .7; H = np.array([[0, w / 2], [w / 2, 0]], complex); Pn = np.diag([0., 1]); r = np.diag([1., 0]).astype(complex)
    dt, t = 2e-3, 0.0; U = expm(-1j * (H - .5j * k * Pn) * dt); e = math.exp(-g * dt); s = 0
    while t < 60:
        n0 = np.trace(r).real; r = U @ r @ U.conj().T; r[0, 1] *= e; r[1, 0] *= e; s += dt * (n0 + np.trace(r).real) / 2; t += dt
    V['end'] = (s, end_formula(w, k, g))
    ks = np.linspace(.3, 6, 5701); best = ks[np.argmin([end_formula(1, x) for x in ks])]
    V['best'] = (best, end_formula(1, best), math.pi, 2 / math.pi ** 2)
    return abs(s / end_formula(w, k, g) - 1) < 1e-3 and abs(best - math.sqrt(2)) < 2e-3
@check
def c10_relation():
    """exact: the four pairs have the same blank halves; all of it, two bits, lies between them"""
    for b in BELL:
        if bad("unshared-pair"): b = np.array([0, 1, 0, 0], complex)
        r = np.outer(b, b.conj()); x, y = halves(r)
        if max(np.abs(x - np.eye(2) / 2).max(), np.abs(y - np.eye(2) / 2).max()) > 1e-12: return False
        if abs(entropy(x) + entropy(y) - entropy(r) - 2) > 1e-9 or abs(bits(conc(r)) - 1) > 1e-9: return False
    return True
@check
def c11_body():
    """estimate: how many such pairs a person holds at one instant, and a robin's eye on a moonless night"""
    el = 250e-3 / 60 / 22.4 * 4 * NA                       # electrons handed to oxygen a second (250 mL a minute, recalled)
    n = el * 15 * (1e-6 if not bad("a-second-each") else 1); V.update(pairs=n, pbits=2 * n, part=2 * n / 2.5e28, eye=860 * 266e-9)
    return 6e15 < n < 8e15 and V['part'] < 1e-12 and 2e-4 < V['eye'] < 2.5e-4
@check
def c12_total_nought():
    """exact: a total of nought along one line forces no sharing; along all three it forces all there can be"""
    for j in (.5, 1, 1.5):
        S = spin(j); d = len(S[0]); E = np.eye(d); T = [np.kron(s, E) + np.kron(E, s) for s in S]
        w, Q = np.linalg.eigh(sum(t @ t for t in (T[2:] if bad("one-line") else T))); null = Q[:, w < 1e-9]
        if null.shape[1] != 1: return False
        s = np.linalg.svd(null[:, 0].reshape(d, d), compute_uv=False) ** 2
        if abs(-(s * np.log2(s)).sum() - math.log2(d)) > 1e-9: return False
        prod = np.zeros(d * d); prod[0 * d + d - 1] = 1     # one up, the other down: no sharing at all
        if np.abs(T[2] @ prod).max() > 1e-12: return False
    return True
@check
def c13_field_or_middle():
    """exact: a given field that reaches both makes no sharing; a third thing with a state of its own can"""
    rng = np.random.default_rng(4); r = np.zeros((4, 4), complex); start = np.kron([1, 0], [.6, .8]).astype(complex)
    for _ in range(300):
        a = rng.normal(size=3) * 2; v = np.kron(turn(a), turn(a * 1.7)) @ start; r += np.outer(v, v.conj()) / 300
    c0 = conc(r); S = lambda k: [kron(*[p / 2 if i == k else np.eye(2) for i in range(3)]) for p in P]
    H = sum(a @ c + b @ c for a, b, c in zip(S(0), S(1), S(2))) * (0 if bad("no-middle") else 1); best = 0
    v = kron(np.array([[1], [0]]), np.array([[1], [0]]), np.array([[0], [1]]))[:, 0].astype(complex)
    for t in np.linspace(0, 6, 61):
        x = (expm(-1j * H * t) @ v).reshape(4, 2); best = max(best, conc(x @ x.conj().T))
    V['middle'] = bits(best)
    return c0 < 1e-7 and best > .5
@check
def c14_amounts():
    """computed: a fiftieth of a bit in an electron pair; a birth with 7 in 100 off; energies; the field's own size"""
    def info(p): return 2 - entropy(np.diag([p] + [(1 - p) / 3] * 3))
    f = lambda lo, hi: next(x for x in np.linspace(lo, hi, 20001) if info(x) >= .02)
    hi, lo = f(.25, .6), f(.25, 0); c = 2 * .93 - 1
    V.update(p_hi=hi * 100, p_lo=lo * 100, birth=bits(c), e=2 * MUB * EARTH, rel=KB * 310.15 / (2 * MUB * EARTH),
             gap=2 * .1 / (G * 266e-9) * 1e6, push=8.37e6 * 2 * math.pi / (G * EARTH), r1=(7.8e4 / 8.37) ** (1 / 3), r2=(7.8e4 / 13.95) ** (1 / 3))
    if bad("all-singlet"): V['birth'] = bits(1.0)
    return 31 < V['p_hi'] < 33 and 17 < V['p_lo'] < 19 and .79 < V['birth'] < .82 and 4.5e6 < V['rel'] < 4.7e6 \
        and 4 < V['gap'] < 4.5 and 5.8 < V['push'] < 6.2 and abs(V['r1'] - 21.04) < .05 and abs(V['r2'] - 17.75) < .05
@check
def c15_two_laws():
    """computed: the two laws in print for the pair's end differ in how fast the swing is forgotten: k/2 or k"""
    w, k = 1.0, 20.0; old = end_formula(w, k); new = end_formula(w, k, 0 if bad("same-law") else k / 2); V['laws'] = new / old
    return 1.9 < new / old < 2.01

MUTANTS = {"unlike-turn": "c1_common_turn", "whole-angle": "c2_unlike_fields", "push-on": "c3_halves_blank",
           "other-field": "c4_sign_of_the_field", "strong-field": "c5_electrons_alone", "no-loss": "c6_with_loss",
           "push-off": "c7_lean", "push-forgotten": "c8_yield", "one-sided-law": "c9_the_end", "unshared-pair": "c10_relation",
           "a-second-each": "c11_body", "one-line": "c12_total_nought", "no-middle": "c13_field_or_middle",
           "all-singlet": "c14_amounts", "same-law": "c15_two_laws"}

def selftest():
    bad_ = 0
    for n, f in CHECKS.items():
        t = time.time(); ok = bool(f()); bad_ += not ok; print(f"{'ok  ' if ok else 'FAIL'} {n:22s} {time.time()-t:5.1f} s  {f.__doc__}")
    for k, v in V.items(): print("   ", k, "=", ", ".join(f"{x:.4g}" for x in v) if isinstance(v, (tuple, list)) else f"{v:.4g}")
    print(f"{len(CHECKS)-bad_} of {len(CHECKS)} checks hold"); return bad_
def mutants():
    global MUT
    left = 0
    for m, c in MUTANTS.items():
        MUT = m
        try: ok = bool(CHECKS[c]())
        except Exception: ok = False
        left += ok; print(f"{'SURVIVED' if ok else 'caught  '} {m:16s} by {c}")
    MUT = ""; print(f"{len(MUTANTS)-left} of {len(MUTANTS)} wrong versions caught"); return left
def words():
    print("the changes of words have been carried (WORDS-997.tsv); --words belongs to the page as first written")
    return 0


def words_first():
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "BIRD-997.md"); L = open(p, encoding="utf8").read().split("\n")
    while L and not L[-1]: L.pop()
    body = [x for x in L if not x.startswith("|")]; err = []
    if len(body) > 90: err.append(f"{len(body)} lines")
    err += [f"line {i+1}: {len(x)} signs" for i, x in enumerate(L) if len(x) > 121 and not x.startswith("|")]
    t = "\n".join(L); flat = " ".join(t.split())
    for s in ("No second reader yet.", "**The answer.**", "What goes against it, strongest first", "**For M, in plain words.**"):
        if s not in flat: err.append("missing: " + s)
    last = flat.split("**For M, in plain words.**")[-1].split()
    if len(last) > 140: err.append(f"last paragraph {len(last)} words")
    if selftest(): err.append("selftest")
    for s in (f"{V['t_all']:.0f} to {V['t_iso']:.0f} ns", f"{V['half'][0]:.0f} to {V['half'][1]:.0f} ns", "0.5 to 0.7 µs",
              f"{V['deg']:.0f}°", f"{V['swing'][0]:.1f} in 100", f"{V['swing'][1]:.2f}", "7e15", f"{V['birth']:.1f} of a bit",
              f"{V['p_hi']:.0f}", f"{V['p_lo']:.0f}", f"{V['gap']:.0f} µT", "2/k + (k + 2g)/w²", "a fifth of a swing", "six times as hard",
              "5e-13", "2e-4"):
        if s not in flat: err.append("number not on the page: " + s)
    print("\n".join(err) or f"page ok: {len(body)} lines beside the tables, last paragraph {len(last)} words"); return len(err)

if __name__ == "__main__":
    a = sys.argv[1:] or ["--selftest"]
    sys.exit(1 if sum({"--selftest": selftest, "--mutants": mutants, "--words": words}[x]() for x in a) else 0)
