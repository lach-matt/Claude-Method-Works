#!/usr/bin/env python3
"""handover_735.py -- item 735: the bounce as a hand-over, state for state, with the light in it.  Amounts only.

M, 735: "... start on the hand-over, but pertaining to the white hole please consider how wormhole lasts considering that
in our model the white hole is just a mouth of a wormhole".  The page is HANDOVER-735.md.

GIVEN (not worked here): 689's sharing says which map it is.  Nothing here finds, sorts or reads a share.
ASSUMED: a hole is N bits and no more (734's picture A); each side's own energy, light and all, is kept (gravity's own
law, 336, 732); the map is one to one; a hole stirs what it holds.
  C1 (exact) THE BOOKS.  A map that keeps both totals can carry a README only between states of the same energy, and
     leaves our side with all its energy, in a state that doesn't depend on the README.  With no two states of equal
     energy it passes at most half of one quantum bit.
  C2 (exact) TWO-WAY.  For any one-to-one law on two rooms that stay as they are and start evenly mixed, what it carries
     over equals what it carries back.  From other starts it can be uneven (check_735.py, B1), but never nought one way
     only.  Only the state of the other room can make it one-way in effect.
  C3 (exact model, 3 bits a hole, pulls between the bits) The whole exchange keeps the energy at every moment, for any
     pulls.  Bit by bit doesn't, and the README is spoiled unless it is quick.
  C4 (exact model: 2 bits a hole, 2 waves of light a side, at most 2 quanta each) Energy put in by the exchange, by its
     length.  With all the light taken along: none.  The holes alone, at once: just the pull between hole and light.
  C5 (exact model) The glow.  A map that keeps only the TOTAL energy can make light out of the holes' energy.
  C6 (exact) Unlike levels: only the spread of the mismatch counts, not the offset.
  C7 (exact; sampled) A quantum of glow during a whole exchange leaves behind a quarter of the README's pairing on
     average, and a half in the middle.
  C8 (exact) What 734 found is another thing: a kick on the light itself makes light with the holes untouched.
  C9 (exact states, up to 130 quantum bits, stirred at random) When: once at the end, steadily, or each bit as it lands.
  C10 (computed from write_massless) A hole of N bits by itself: its life, when the README is out, what is left.
  C11 (estimate) Sizes for a body's hole: tearing at the face, pulls, unlike gravities.
  C12 (computed) C4 again with at most 3 quanta in each wave.
python3 handover_735.py [--selftest | --mutants]        (about 35 s; numpy, scipy; imports the record read only)
"""
import math
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np  # noqa: E402
from scipy import sparse as sp  # noqa: E402
from scipy.linalg import eigh, expm  # noqa: E402
from scipy.sparse.linalg import eigsh, expm_multiply  # noqa: E402

MUT, LN2, PI = {}, math.log(2), math.pi
X, Y, Z = np.array([[0, 1], [1, 0.]]), np.array([[0, -1j], [1j, 0]]), np.diag([1., -1])
BODY, L5 = 2.5e28, 1.52e9                                          # READ: a body's bits, its r_h in l5 (HOLD-8D-727)


def ent(m):
    """bits, of the part whose index is the rows of the amplitudes m"""
    w = np.linalg.svd(m, compute_uv=False) ** 2
    w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def haar(d, rng):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return q * (np.diag(r) / abs(np.diag(r)))


def swap(d):
    s = np.zeros((d * d, d * d))
    for a in range(d):
        for b in range(d):
            s[b * d + a, a * d + b] = 1
    return s


# ------------------------------------------------------------------ C1, C2: books and ways
def passed(u, blank, code, d1, d2):
    """a README of log2(len(code)) quantum bits, held in the states `code` of side 1; theirs starts as `blank`.
    Half the pairing, on their side after u, in quantum bits; and side 1's state for each README"""
    k = len(code)
    out = np.stack([(u @ np.kron(c, blank)).reshape(d1, d2) for c in code]) / math.sqrt(k)
    s2, s1 = ent(out.transpose(2, 0, 1).reshape(d2, -1)), ent(out.transpose(1, 0, 2).reshape(d1, -1))
    return (math.log2(k) + s2 - s1) / 2, [o @ o.conj().T * k for o in out]


def c1():
    # side 1 and side 2 each: energies 0 and 1 (side 2: 0 and 1.7), two states of each.  State = (energy, label)
    h1, h2 = np.kron(np.diag([0, 1.]), np.eye(2)), np.kron(np.diag([0, 1.7]), np.eye(2))
    H1, H2 = np.kron(h1, np.eye(4)), np.kron(np.eye(4), h2)
    u = np.zeros((16, 16))
    for e in (0, 1):
        for i in (0, 1):
            for f in (0, 1):
                for j in (0, 1):                                   # the labels change places; the energies stay
                    u[(e * 2 + j) * 4 + f * 2 + i, (e * 2 + i) * 4 + f * 2 + j] = 1
    if MUT.get("energy goes along"):                               # the mutant: the whole states change places
        u = swap(4)
    keeps = max(abs(u @ H1 - H1 @ u).max(), abs(u @ H2 - H2 @ u).max())
    band = np.array([.6, .8])                                      # an energy that isn't sharp
    code = [np.kron(band, v) for v in np.eye(2)]
    got, ours = passed(u, np.kron(np.array([.28, .96]), np.eye(2)[0]), code, 4, 4)
    same = abs(ours[0] - ours[1]).max()
    e_after = np.trace(ours[0] @ h1).real
    # no two states of one energy: a map that keeps both totals can only turn phases
    best, rng = 0.0, np.random.default_rng(1)
    for t in range(4000):
        ph = np.exp(1j * rng.uniform(0, 2 * PI, 4)) if t else np.array([1, 1, 1, -1])
        b = rng.normal(size=2) + 1j * rng.normal(size=2) if t else np.ones(2) + 0j
        best = max(best, passed(np.diag(ph), b / np.linalg.norm(b), list(np.eye(2) + 0j), 2, 2)[0])
    shell = 0.5 * math.log2(PI * BODY / 2)
    ok = keeps < 1e-12 and abs(got - 1) < 1e-9 and same < 1e-12 and abs(e_after - .64) < 1e-12 and .499 < best < .5001
    return ok, ("both totals kept to %.0e; %.3f of 1 quantum bit goes over; our side ends in one state (%.0e apart) "
                "with its energy, %.2f of 0.64; with no two states of one energy at most %.3f goes over; room lost by "
                "keeping to one energy, for a body, %.0f bits" % (keeps, got, same, e_after, best, shell))


def ways(u, d1, d2):
    """what their side can tell of ours, their own start known, I(in1 : in2 out2); and the same the other way.  Bits.
    Both are the entropy of (in1, out1) in one pure state, so they are equal, and nought only for rooms apart"""
    psi = u.reshape(d1, d2, d1, d2) / math.sqrt(d1 * d2)           # out1, out2, in1, in2
    s = lambda *k: ent(psi.transpose(*k, *[i for i in range(4) if i not in k]).reshape(
        int(np.prod([psi.shape[i] for i in k])), -1))
    return s(2) + s(3, 1) - s(2, 3, 1), s(3) + s(2, 0) - s(3, 2, 0)


def c2():
    rng, worst, seen = np.random.default_rng(2), 0.0, []
    cnot = np.eye(4)[[0, 1, 3, 2]]
    part = expm(-1j * 0.4 * swap(2))
    for name, u, d1, d2 in (("two rooms apart", np.kron(haar(2, rng), haar(4, rng)), 2, 4),
                            ("a copy (CNOT)", cnot, 2, 2), ("part of an exchange", part, 2, 2),
                            ("whole exchange", swap(4), 4, 4), ("any, rooms 2 and 3 bits", haar(32, rng), 4, 8),
                            ("any, rooms 3 and 1 bits", haar(16, rng), 8, 2)):
        a, b = ways(u, d1, d2)
        if MUT.get("one way") and name == "a copy (CNOT)":         # the mutant: a copy sends nothing back
            b = 0.0
        worst = max(worst, abs(a - b)); seen.append("%s %.2f, %.2f" % (name, a, b))
    return worst < 1e-9 and seen[1].endswith("1.00, 1.00"), (
        "over and back, bits: " + "; ".join(seen) + "; largest gap %.0e" % worst)


# ------------------------------------------------------------------ C3: pulls between the bits
def on(d, n):
    m = np.eye(1)
    for j in range(n):
        m = np.kron(m, d.get(j, np.eye(2)))
    return m


def c3():
    rng, k, n = np.random.default_rng(1), 3, 6
    pull = [(i, j, rng.normal(size=(3, 3))) for i in range(k) for j in range(i)]
    if MUT.get("no pulls"):
        pull = [(i, j, 0 * c) for i, j, c in pull]
    P, one = (X, Y, Z), []
    for off in (0, 3):
        one.append(sum(c[a, b] * on({off + i: P[a], off + j: P[b]}, n) for i, j, c in pull for a in range(3)
                       for b in range(3)))
    H = one[0] + one[1]
    S = [(np.eye(64) + sum(on({j: p, j + 3: p}, n) for p in P)).real / 2 for j in range(3)]
    W = S[0] @ S[1] @ S[2]
    per = np.std(np.linalg.eigvalsh(one[0])) / 3 or 1.0            # the pull on one bit
    mid = {"whole": [], "bits": []}
    for s in range(60):
        v = np.kron(haar(8, rng)[0], haar(8, rng)[0]); e = np.vdot(v, H @ v).real
        for name, gens in (("whole", [W]), ("bits", S)):
            w = v
            for g in gens:
                w = (w - 1j * (g @ w)) / math.sqrt(2)              # half way
            mid[name].append(abs(np.vdot(w, H @ w).real - e) / per)
    rows = []
    for tau in (0.03, 0.1, 0.3, 1, 3, 30):                         # in units of hbar over the pull on one bit
        f = []
        for g in (W, sum(S)):
            ev, V = eigh(H + PI / 2 / tau * per * g)
            u = (V * np.exp(-1j * ev * tau / per)) @ V.conj().T
            f.append(abs(np.trace((W @ expm(-1j * H * tau / per)).conj().T @ u)) ** 2 / 64 ** 2)
        rows.append((tau, f[0], f[1]))
    big = max(mid["bits"])
    ok = max(mid["whole"]) < 1e-12 and big > 1 and all(r[1] > 1 - 1e-9 for r in rows) and rows[0][2] > .98 \
        and rows[3][2] < .5 and rows[5][2] < .5
    return ok, ("half way, energy off by, in pulls on one bit: whole %.0e, bit by bit %.2f (mean), %.2f (most); "
                "how true the end is, by length: " % (max(mid["whole"]), np.mean(mid["bits"]), big)
                + "; ".join("%g: %.3f and %.3f" % r for r in rows))


# ------------------------------------------------------------------ C4, C5, C12: with light
def model(cut=3, waves=(0.7, 1.3), lam=0.3, keep=False, x2=1.0):
    """each hole two quantum bits of level 1 with a pull 0.35 between them; each side its own waves of light, fewer than
    `cut` quanta in each; lam ties hole and light.  keep: the tie only trades a level for a quantum"""
    if MUT.get("no tie"):
        lam = 0.0
    dims, m = [2, 2, 2, 2] + [cut] * (2 * len(waves)), len(waves)
    N = int(np.prod(dims))

    def op(d):
        o = sp.identity(1, format="csr")
        for i, n in enumerate(dims):
            o = sp.kron(o, d.get(i, sp.identity(n)), format="csr")
        return o
    sx, n1, dn = sp.csr_matrix(X), sp.csr_matrix(np.diag([0., 1])), sp.csr_matrix([[0, 1.], [0, 0]])
    a, num = sp.diags(np.sqrt(np.arange(1, cut)), 1, format="csr"), sp.diags(np.arange(cut) * 1.0, format="csr")
    hole, light, tie = [sp.csr_matrix((N, N))] * 3
    for s, x in ((0, 1.0), (1, x2)):
        q = 2 * s
        hole = hole + x * (op({q: n1}) + op({q + 1: n1}) + 0.35 * (op({q: dn.T, q + 1: dn}) + op({q: dn, q + 1: dn.T})))
        for k, w in enumerate(waves):
            j = 4 + s * m + k
            light = light + w * op({j: num})
            for bit, c in ((q, 1.0), (q + 1, 0.6)):
                g = lam * c * math.sqrt(w)
                tie = tie + g * (op({bit: dn, j: a.T}) + op({bit: dn.T, j: a}) if keep else op({bit: sx, j: a + a.T}))

    def change(pairs):
        ax = list(range(len(dims)))
        for u, v in pairs:
            ax[u], ax[v] = ax[v], ax[u]
        p = np.arange(N).reshape(dims).transpose(ax).ravel()
        return sp.csr_matrix((np.ones(N), (np.arange(N), p)), shape=(N, N))
    holes = [(0, 2), (1, 3)]
    return {"hole": hole, "light": light, "tie": tie, "H": hole + light + tie, "N": N, "dims": dims,
            "holes only": change(holes), "with one wave": change(holes + [(4 + m - 1, 4 + 2 * m - 1)]),
            "with all light": change(holes + [(4 + k, 4 + m + k) for k in range(m)])}


def ex(a, p):
    return float(np.vdot(p, a @ p).real)


def go(M, w, psi, tau):
    """the exchange w, switched on and off smoothly over a time tau (0: at once), everything else running on"""
    if tau == 0:
        return -1j * (M[w] @ psi)
    n = max(24, int(4 * tau)); dt = tau / n
    for i in range(n):
        g = PI / tau * math.sin(PI * (i + .5) / n) ** 2
        psi = expm_multiply(-1j * dt * (M["H"] + g * M[w]), psi)
    return psi


def c4(cut=3, taus=(0, .3, 1, 3, 10, 30)):
    M = model(cut)
    e, v = eigsh(M["H"], k=1, which="SA"); g = v[:, 0].astype(complex)
    cost = {w: [ex(M["H"], go(M, w, g, t)) - e[0] for t in taus]
            for w in ("holes only", "with one wave", "with all light")}
    pull = -ex(M["tie"], g)
    turns = 1j * (M["holes only"] @ M["tie"] - M["tie"] @ M["holes only"])
    most = PI / 2 * float(eigsh(turns, k=1, which="LA", return_eigenvectors=False)[0]) if turns.nnz else 0.0
    a = cost["holes only"]
    ok = abs(a[0] - pull) < 1e-6 and pull > .1 and max(map(abs, cost["with all light"])) < 1e-6 and max(a) < most
    if cut == 3:
        ok = ok and a[-1] < 1e-4 and max(a) < 2 * pull and 0 < cost["with one wave"][0] < a[0]
    return ok, ("%d states; energy put in (level = 1), both holes at rest in their light; exchange lasts " % M["N"]
                + ", ".join("%g" % t for t in taus) + ": " + "; ".join(
                    "%s " % k + ", ".join("%.4f" % abs(x) for x in r) for k, r in cost.items())
                + "; the pull between holes and light %.4f; never more than %.2f" % (pull, most)), a


def c5():
    # a map that keeps the total and makes light: a level traded for a quantum
    u, h, l = np.eye(4)[[0, 2, 1, 3]], np.kron(np.diag([0, 1.]), np.eye(2)), np.kron(np.eye(2), np.diag([0, 1.]))
    tot, made = abs(u @ (h + l) - (h + l) @ u).max(), (u @ np.eye(4)[2]) @ l @ (u @ np.eye(4)[2])
    apart = abs(u @ l - l @ u).max()
    M = model(lam=.12, keep=True); d = M["dims"]; rest = (0,) * (len(d) - 4)
    psi = np.zeros(d, complex); psi[(0, 1, 0, 1) + rest], psi[(1, 0, 0, 1) + rest] = .6, .8; psi = psi.ravel()
    low = np.zeros(M["N"], complex); low[0] = 1
    if MUT.get("holes not at rest"):                               # the mutant: takes a hole with energy in it
        low = psi
    T, rows = 12.0, []
    free = lambda p, t: expm_multiply(-1j * t * M["H"], p)
    base = free(psi, T)
    rows.append(("none", ex(M["light"], base), ex(M["hole"], psi) - ex(M["hole"], base)))
    for tau in (0, 1, 4):
        p = free(go(M, "holes only", free(psi, (T - tau) / 2), tau), (T - tau) / 2)
        rows.append(("%g" % tau, ex(M["light"], p), ex(M["hole"], psi) - ex(M["hole"], p)))
    dark = max(ex(M["light"], go(M, "holes only", low, t)) for t in (0, 1, 4))
    ok = tot < 1e-12 and made > .99 and apart > .5 and dark < 1e-12 and all(r[1] > 1 for r in rows) \
        and all(r[1] < r[2] + .15 for r in rows)
    return ok, ("a map that keeps the total to %.0e makes %.0f quantum of light; both holes at rest, tie that trades: "
                "light %.0e at any speed; with energy in the holes, light at the end and what the holes gave: " % (
                    tot, made, dark) + "; ".join("exchange %s: %.2f, %.2f" % r for r in rows))


def c6():
    rng = np.random.default_rng(6); W = swap(6); lev = np.sort(rng.uniform(0, 3, 6)); rows, ok = [], True
    for name, other in (("the same but for an offset of 5", lev + 5), ("stretched by a tenth", lev * 1.1),
                        ("any", np.sort(rng.uniform(0, 3, 6)))):
        H = np.kron(np.diag(lev), np.eye(6)) + np.kron(np.eye(6), np.diag(other))
        gap = other - lev; bound = float(np.ptp(gap))
        if MUT.get("offset counts"):
            bound = float(abs(gap).max())
        big = np.linalg.norm(W @ H - H @ W, 2); rows.append("%s %.3f of %.3f" % (name, big, bound))
        ok = ok and abs(big - bound) < 1e-9
    return ok, "most the energy can change, and the spread of the mismatch: " + "; ".join(rows)


# ------------------------------------------------------------------ C7: glow in the middle; C8: 734's kick
def left(events, tries, rng, n=5):
    """the share of a one-bit README's pairing that ends at position n, if `events` quanta leave while a whole exchange
    turns at a steady pace; each stirs the hole it left"""
    d, tot = 2 ** n, 0.0
    turn = lambda p, t: math.cos(t) * p - 1j * math.sin(t) * p.transpose(0, 2, 1)
    for _ in range(tries):
        r0, r1, b = haar(d, rng)[:3]
        psi, last = np.stack([np.outer(r0, b), np.outer(r1, b)]) / math.sqrt(2), 0.0
        for t in np.sort(rng.uniform(0, PI / 2, 0 if MUT.get("no glow") else events)):
            psi, last = turn(psi, t - last), t
            a = haar(d, rng)
            psi = np.einsum("ij,rjk->rik", a, psi) if rng.random() < .5 else np.einsum("ij,rkj->rki", a, psi)
        psi = turn(psi, PI / 2 - last)
        tot += (1 + ent(psi.transpose(2, 0, 1).reshape(d, -1)) - ent(psi.transpose(1, 0, 2).reshape(d, -1))) / 2
    return tot / tries


def c7():
    rng = np.random.default_rng(7)
    th = (np.arange(20000) + .5) / 20000 * PI / 2
    exact = float(np.mean(2 * np.sin(th) ** 2 * np.cos(th) ** 2))
    rows = [(e, left(e, 150, rng)) for e in (0, 1, 2, 4)]
    ok = abs(exact - .25) < 1e-9 and abs(rows[0][1] - 1) < 1e-9 and abs(rows[1][1] - .75) < .05 and rows[3][1] < .65
    return ok, "left behind for one quantum: %.4f; gone over, by quanta: " % exact + ", ".join(
        "%d: %.2f" % r for r in rows)


def c8():
    cut = 240; a = np.diag(np.sqrt(np.arange(1, cut)), 1); x = (a + a.T) / math.sqrt(2); rows, ok = [], True
    ev, V = eigh(x)
    for K in (0.5, 1.0, 2.0):
        v = V @ (np.exp(-0.5j * K * ev ** 2) * V[0]); n = float((abs(v) ** 2 * np.arange(cut)).sum())
        rows.append("%g: %.4f" % (K, n)); ok = ok and abs(n - K * K / 4) < 1e-3
    return ok, "quanta out of empty space for a kick K on the light, K^2/4: " + ", ".join(rows)


# ------------------------------------------------------------------ C9: when
class Stab:
    """a pure state of n quantum bits by the 2n-bit generators that leave it alone; signs don't change entropies"""

    def __init__(self, n, rng):
        self.n, self.rng, self.G = n, rng, np.zeros((n, 2 * n), np.uint8)
        self.G[np.arange(n), n + np.arange(n)] = 1

    def pair(self, a, b):
        self.G[[a, b]] = 0
        self.G[a, [a, b]] = 1; self.G[b, [self.n + a, self.n + b]] = 1

    def swap(self, a, b):
        a, b = np.asarray(a), np.asarray(b)
        for o in (0, self.n):
            t = self.G[:, o + a].copy(); self.G[:, o + a] = self.G[:, o + b]; self.G[:, o + b] = t

    def stir(self, q):
        q = np.asarray(q); m = len(q); cols = np.concatenate([q, self.n + q]); part = self.G[:, cols]
        for _ in range(4 * m + 8):
            v = self.rng.integers(0, 2, 2 * m, dtype=np.uint8)
            part ^= np.outer((part @ np.concatenate([v[m:], v[:m]])) & 1, v).astype(np.uint8)
        self.G[:, cols] = part

    def ent(self, q):
        q, piv = np.asarray(q, int), {}
        if not len(q):
            return 0
        for row in self.G[:, np.concatenate([q, self.n + q])]:
            r = int.from_bytes(np.packbits(row).tobytes(), "big")
            while r:
                h = r.bit_length()
                if h not in piv:
                    piv[h] = r
                    break
                r ^= piv[h]
        return len(piv) - len(q)


def write(n, ours, theirs, g, how, k=0, seed=1):
    """n README bits come in one by one, g bits of glow leave for each; nothing shared beforehand; both holes start
    blank.  Returns the share of the README that is at position n (hole and glow), and here"""
    rng = np.random.default_rng(seed)
    s = Stab(2 * n + ours + theirs + (2 * g - 1) * n, rng); it = iter(range(s.n))
    take = lambda c: [next(it) for _ in range(c)]
    R, Q, A, B, ga, gb = take(n), take(n), take(ours), take(theirs), [], []
    for a, b in zip(R, Q):
        s.pair(a, b)
    for t in range(n):
        if how == "lands":
            s.swap([Q[t]], [B[rng.integers(theirs)]])
        pool = A + [Q[t]] + take(g - 1); s.stir(pool); A, ga = pool[:ours], ga + pool[ours:]
        if how != "once":                                          # their hole stands through the write, and glows
            pool = B + take(g); s.stir(pool); B, gb = pool[:theirs], gb + pool[theirs:]
        if how == "steady":
            s.swap(A[:k], B[:k])
    if how == "once":
        s.swap(A, B[:ours])
    info = lambda q: (s.ent(R) + s.ent(q) - s.ent(R + q)) / 2 / n
    return info(B + gb), info(A + ga)


def c9():
    n, o = 12, {}
    mean = lambda *a: np.mean([write(n, *a, seed=s) for s in range(4)], axis=0)
    for g in (2, 3):
        o["at the end, room N and N", g] = mean(n, n, g, "once")
        o["at the end, room (1+g)N each", g] = mean((1 + g) * n, (1 + g) * n, g, "once")
        o["steadily, N and N", g] = mean(n, n, g, "steady", 6)
        o["steadily, N and 2N", g] = mean(n, n if MUT.get("no room there") else 2 * n, g, "steady", 6)
        o["steadily, N and 3N", g] = mean(n, 3 * n, g, "steady", 6)
        o["as each bit lands, N and N", g] = mean(n, n, g, "lands")
    v = lambda k: [o[k, g][0] for g in (2, 3)]
    ok = max(v("at the end, room N and N")) < .15 and min(v("at the end, room (1+g)N each")) > .9 \
        and all(abs(x - .5) < .06 for x in v("steadily, N and N")) and min(v("steadily, N and 2N")) > .9 \
        and min(v("steadily, N and 3N")) > .98 and min(v("as each bit lands, N and N")) > .999
    return ok, "share of the README at position n (glow 2 and 3 bits a bit in): " + "; ".join(
        "%s %.2f, %.2f" % (k, *v(k)) for k in dict.fromkeys(a for a, _ in o))


# ------------------------------------------------------------------ C10, C11: sizes
def rate(wm, bits, ell):
    """quanta that leave in a clock"""
    h, tot = wm.hole(bits, ell), 0.0
    bulk = [("", "bulk " + k, 1, 0.0) for k in ("tensor", "vector", "scalar")]
    for _, kind, dof, m in list(wm.kinds(h["heat"])) + bulk:
        if m / h["heat"] > 40:
            continue
        w, many, gam = wm.table(kind); low = m / h["unit"]
        if low > 0:
            w0 = np.unique(np.concatenate([[low], np.linspace(low, low + 12 * wm.TH, 400), w[w > low]]))
            gam, w = np.stack([np.interp(w0, w, gam[:, j]) for j in range(gam.shape[1])], 1), w0
        occ = 1 / (np.exp(np.minimum(w / wm.TH, 700)) + (1 if kind == "spinor" else -1))
        tot += dof * wm.area((many * gam).sum(1) * occ, w) / (2 * PI)
    return tot


def alone(wm, bits, ell):
    """a hole full of its README, by itself in empty space.  It is all out when glow less room is N (the count)"""
    grid = np.concatenate([np.linspace(1, .9, 41), np.geomspace(.9, 1e-4, 60)[1:]])        # quarks run free just below 1
    G = [wm.glow(bits * x, ell) for x in grid]
    t, m, out = 0.0, 0.0, None
    for i in range(len(grid) - 1):
        a, b = grid[i], grid[i + 1]
        p = (G[i]["p"] + G[i + 1]["p"]) / 2
        q = 1.0 if MUT.get("own bits only") else (G[i]["s"] / G[i]["p"] + G[i + 1]["s"] / G[i + 1]["p"]) / 2 * wm.TH
        dt, dm = (a - b) * bits * LN2 * wm.TH / p * (a * b) ** (1 / 6), q * (a - b)
        if out is None and m + dm - b >= 1:
            f = (1 - m + a) / (dm + a - b); out = (a - f * (a - b), t + f * dt)
        t, m = t + dt, m + dm
    out = out or (0.0, t)
    lit = 2 * wm.heat("vector", wm.TH)[1] / G[0]["s"]
    return {"life": t, "s": t * wm.hole(bits, ell)["clock"], "sent": m, "left": out[0], "when": out[1] / t,
            "energy": out[0] ** (2 / 3), "light": lit}


def drains(n=40, seed=1):
    """the count behind `alone`, on exact states: a full hole gives 3 bits of glow for each 2 of room.  Then the README
    should be out when a fifth of the room is left.  Its share in the glow, by what is left"""
    s = Stab(2 * n + n // 2, np.random.default_rng(seed))
    A, free, out, rows = list(range(n)), list(range(2 * n, s.n)), [], {}
    for a in A:
        s.pair(a, n + a)
    while len(A) > 2:
        pool = A + [free.pop()]; s.stir(pool); A, out = pool[3:], out + pool[:3]
        R = list(range(n, 2 * n))
        rows[len(A) / n] = (s.ent(R) + s.ent(out) - s.ent(R + out)) / 2 / n
    return rows[.4], rows[.2]


def c10():
    import write_massless as wm
    d = drains()
    note, ok = ["with 3 bits of glow for 2 of room, out at 0.4 left %.2f, at 0.2 left %.2f (exact states)" % d], True
    ok = d[0] < .8 and d[1] > .97
    for name, bits in (("example", wm.EXAMPLE), ("a body", BODY)):
        for tag, ell in (("0.667 nm", wm.LOW), ("10.607 um", wm.TOP)):
            a = alone(wm, bits, ell); r = rate(wm, bits, ell); g = wm.glow(bits, ell)
            a["r"], a["bits"] = r, g["s"] / LN2; SIZES[name, tag] = a
            note.append("%s, %s: life %.2e clocks, %.3g s; glow %.2f N in all, %.2f bits and %.3f quanta a clock; "
                        "README out at %.0f percent of the life, with %.2f of the bits and %.2f of the energy left; "
                        "light's share of the bits %.3f" % (name, tag, a["life"], a["s"], a["sent"], a["bits"], r,
                                                    100 * a["when"], a["left"], a["energy"], a["light"]))
            ok = ok and 1.55 < a["sent"] < 1.72 and .8 < a["when"] < .9 and .35 < a["energy"] < .42 \
                and a["life"] > 1e10 and abs(a["left"] - (a["sent"] - 1) / (a["sent"] + 1)) < .02
    return ok, "; ".join(note)


SIZES = {}


def zone(dims, kinds, cut):
    """energy, seen from far, of the heat within reach of the face from `cut` l5 outwards, over the hole's own"""
    s = BODY * LN2; T = 1 / (2 * PI)
    if dims == 4:                                                  # the bulk's own waves: 4 directions
        dens = 5 / 4 * kinds * 2 * PI ** 2 / (2 * PI) ** 4 * 24 * 1.0369278 * T ** 4 / 1
        nats = 2 * PI ** 2 * dens / 3 * (L5 / cut) ** 3; e = 4 / 5 * T * nats
    else:                                                          # light on our plane: 3 directions
        nats = 4 * PI * 2 * PI ** 2 / 45 * kinds * T ** 3 / 2 * (L5 / cut) ** 2; e = 3 / 4 * T * nats
    return e / (1.5 * T * s), nats / s


def c11():
    E = 1.5 * BODY * LN2 / (2 * PI)                                # in hbar c/r_h
    one = 1 / E
    five, five_n = zone(4, 5, 1); five_ok = zone(4, 5, 1000 / (2 * PI))[0]
    ours, lit_ok = zone(3, 106.75, 1)[0], zone(3, 2, 1000 / (2 * PI))[0]
    pull = (PI / 2) * BODY / E                                     # bit by bit: clocks, if the pulls may be all of E
    turn = 10 / L5
    whole = PI / 2 / turn / E
    flut = 2.7e8 * math.sqrt(BODY / 2.742570311524972e15)          # READ 2.7e8 at the example; as the root of N
    off = [x * flut * LN2 / (2 * PI) for x in (2.4e-16, 6.1e-22)]  # READ (JOIN-729): the clocks' ratio less one
    note = ("a body's hole weighs %.2e hbar c/r_h; one quantum of that is %.1e of it; tearing at the face, once: the "
            "bulk's waves %.0e of the hole's energy and %.1e of its bits (cut at l5), %.0e (cut at a thousandth of "
            "Planck's), our plane's %.0e and light's %.0e; 734's own is 2e-8 a clock.  Bit by bit needs %.1f clocks at "
            "the least; the whole in %.1e clocks needs a pull of %.0e of the hole's energy, and the glow of both holes "
            "spoils it with a chance of %.0e (0.4 quanta a clock each).  Flutter %.1e bits, %.0f binary places; unlike "
            "gravities put it off by %.2f and %.0e hbar c/r_h" % (
                E, one, five, five_n, five_ok, ours, lit_ok, pull, turn, whole, .4 * 2 * turn / 4, flut,
                math.log2(flut), off[0], off[1]))
    ok = 4e27 < E < 4.3e27 and 9.4 < pull < 9.6 and 1e-4 < five < 5e-3 and five_ok < 2e-8 and off[0] < 1 \
        and whole < 1e-15
    return ok, note


def c12():
    ok, note, a = c4(4, (0, 1, 3))
    b = c4(3, (0, 1, 3))[2]
    worst = max(abs(x - y) / x for x, y in zip(a, b))
    return ok and worst < .12, "at most 3 quanta in place of 2 moves C4's figures by %.1f percent at the most; %s" % (
        100 * worst, note)


CHECKS = (("C1", "exact", c1), ("C2", "exact", c2), ("C3", "exact model", c3), ("C4", "exact model", lambda: c4()[:2]),
          ("C5", "exact model", c5), ("C6", "exact", c6), ("C7", "exact; sampled", c7), ("C8", "exact", c8),
          ("C9", "exact states", c9), ("C10", "computed", c10), ("C11", "estimate", c11), ("C12", "computed", c12))
MUTANTS = {"energy goes along": "C1", "one way": "C2", "no pulls": "C3", "no tie": "C4", "holes not at rest": "C5",
           "offset counts": "C6", "no glow": "C7", "no room there": "C9", "own bits only": "C10"}


def selftest():
    good = 0
    for tag, label, fn in CHECKS:
        ok, note = fn(); good += bool(ok)
        print("  [%s] %s (%s) %s" % ("ok" if ok else "FAIL", tag, label, note))
    print("selftest: %d/%d" % (good, len(CHECKS)))
    return good == len(CHECKS)


def mutants():
    caught, by = 0, {t: f for t, _, f in CHECKS}
    for m, tag in MUTANTS.items():
        MUT.clear(); MUT[m] = True
        bad = not by[tag]()[0]; caught += bad
        print("  [%s] %s: %s" % ("caught" if bad else "MISSED", m, tag))
    MUT.clear()
    print("mutants: %d/%d" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    sys.exit(0 if (mutants() if "--mutants" in sys.argv else selftest()) else 1)
