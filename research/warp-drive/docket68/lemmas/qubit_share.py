#!/usr/bin/env python3
"""qubit_share.py -- item 730: how two things that never touch come to share, by the two experiments' ways.

M, 730: "I also want to look at how a quantum computer recently entangled two quibits. I think the answers is there in
whatever that quantum computer did".

WHAT IS COMPUTED (small matrices, exact algebra, and a few one-dimensional integrals)
  Q1  (computed) Acting on one at a time, with word sent between, never makes two unshared things share (16 rounds, the
      partial-transpose test); one gate that touches both does.
  Q2a (exact; computed) Two pairs Aa and Bb.  Any act on a and b whose answer nobody learns (a unitary, or any channel)
      leaves the state of A and B exactly as it was: nothing shared.
  Q2b (exact; computed) If the answer is learned, each of the four answers comes with chance 1/4 and leaves A and B
      fully shared.  For pairs shared only in part the mean concurrence is C1 C2 exactly (sympy), and the mean shared
      bits are at most the smaller pair's.
  Q2c (computed; READ numbers, 2607.12002) Photons alike to V give F = (1 + V)/2 and concurrence V = 2F - 1.  The
      paper's figures: 0.86 -> 0.93; 0.730 -> at least 0.46; one success in 289,855 tries; 12.4 an hour.
  Q2d (computed) N pairs need 2N bits of plain word; without the word the two outsides share nothing.
  Q3  (exact; computed) A middle that carries: A and what was carried share, at most log2(d) bits for a carrier of d
      states.  A map used once on halves of pairs made here gives its state (J7).  The state used as a map gives
      nothing without the word: 2 bits a qubit, or one chance in 4.
  Q4a (exact; computed) Two two-level things, each fed one half of a broad paired source (ASSUMED: the usual law for
      this; the paper's own equation was not read here).  One settled state, pure, cosh r |gg> - sinh r |ee>;
      concurrence tanh 2r; each thing by itself is at one heat, e^-x = tanh^2 r: the doubled heat state for one bit.
      Slowest rate of settling, in units of each line's rate, c = cosh 2r: the lesser of c/2 and (3c - sqrt(9c^2 - 8))/2
      (a closed form fitted to the computed rates and checked at three r).  It falls as 2/(3c): more sharing is slower.
  Q4b (exact; computed) Unlike things: 6.761 + 10.044 = 16.805 (READ).  The state is still under H1/w1 - H2/w2 (J2 of
      687) and under H1 + H2 less the pump; the two heats differ as the two notes do, 0.673.
  Q4c (exact; computed) The quiet bulk across a horizon.  For a massless field and two things held still, one in each
      wedge, both clocks forward: W = a^2/(16 pi^2 cosh^2(a(t1+t2)/2)); to the power (D-2)/2 in D dimensions.  It is the
      same-side function moved by half the heat's period.  Pair rate over noise rate is e^(pi W/a) = 1/tanh r.  Two
      damped oscillators (a MODEL: weak, rotating-wave) settle to NO sharing; they share for a while about 1/g after the
      meeting, by at most 0.56 bits (logarithmic negativity), and it dies.  Fed both halves at one moment they settle
      into the pure pair.  Two qubits switched on once: 2(|M| - L), which falls as both windows move forward.
      Unlike rates a1, a2: W depends on a1 t1 + a2 t2 alone (exact).  One line at a horizon's heat hands out
      kappa/(12 ln 2) shared bits a unit of time (exact for one massless line; the README's time is an estimate).
  Q5  (computed, estimate) The README's numbers for each way.

WHAT IS READ: the experiments' figures, from 2607.12002 and 2510.07139 (READ).
WHAT IS ASSUMED: Q4a's law; Q4c's model of a thing that forgets (an oscillator damped at rate g).

python3 qubit_share.py [--selftest | --mutants]      stdlib, numpy, sympy, mpmath; one process; under a minute
"""
import math
import sys

import mpmath as mp
import numpy as np
import sympy as sp

MUT = {}
N_README = 2.5e28
I2 = np.eye(2)
SX = np.array([[0, 1], [1, 0]], dtype=complex)
SY = np.array([[0, -1j], [1j, 0]])
SZ = np.diag([1.0, -1.0]).astype(complex)
SM = np.array([[0, 1], [0, 0]], dtype=complex)      # lowers: |g><e|, with g = 0 and e = 1
PAULI = [I2.astype(complex), SX, SZ, SX @ SZ]


def kron(*ms):
    out = np.eye(1)
    for m in ms:
        out = np.kron(out, m)
    return out


def ket(*bits):
    v = np.zeros(2 ** len(bits), dtype=complex)
    v[int("".join(str(b) for b in bits), 2)] = 1
    return v


def dm(v):
    return np.outer(v, v.conj())


def ptrace(rho, keep, n):
    """state of the qubits in `keep` (a list), out of n qubits"""
    t = rho.reshape([2] * (2 * n))
    cur = n
    for q in sorted(set(range(n)) - set(keep), reverse=True):
        t = np.trace(t, axis1=q, axis2=q + cur)
        cur -= 1
    return t.reshape(2 ** len(keep), 2 ** len(keep))


def ent(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def negativity(rho, da, db):
    t = rho.reshape(da, db, da, db).transpose(0, 3, 2, 1).reshape(da * db, da * db)
    w = np.linalg.eigvalsh((t + t.conj().T) / 2)
    return float(-w[w < 0].sum())


def concurrence(rho):
    yy = np.kron(SY, SY)
    w = np.linalg.eigvals(rho @ yy @ rho.conj() @ yy)
    w = np.sort(np.sqrt(np.abs(w.real)))[::-1]
    return float(max(0.0, w[0] - w[1] - w[2] - w[3]))


def haar(d, rng):
    z = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    q, r = np.linalg.qr(z)
    return q * (np.diag(r) / abs(np.diag(r)))


def kraus(d, k, rng):
    """a chance channel on d states with k answers"""
    v = haar(d * k, rng)[:, :d]
    return [v[i * d:(i + 1) * d, :] for i in range(k)]


BELL = [(np.kron(I2, p) @ (ket(0, 0) + ket(1, 1)) / math.sqrt(2)) for p in PAULI]


# ---------------------------------------------------------------- Q1: one at a time, with word
def q1_locc(rounds=16):
    """returns (largest negativity met along the way, negativity after one gate on both)"""
    rng = np.random.default_rng(730)
    a = kraus(2, 2, rng)
    ra = sum(k @ dm(ket(0)) @ k.conj().T for k in a)
    b = kraus(2, 2, rng)
    rb = sum(k @ dm(ket(1)) @ k.conj().T for k in b)
    branches, worst = [(1.0, np.kron(ra, rb))], 0.0
    for step in range(rounds):
        here = step % 2 == 0
        ks = kraus(2, 2, rng)
        us = [haar(2, rng) for _ in ks]
        new = []
        for p, rho in branches:
            for k, u in zip(ks, us):
                op = np.kron(k, u) if here else np.kron(u, k)       # one side asks, the other acts on the word
                if MUT.get("touch_both") and step == 3:
                    op = op @ np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]])
                r = op @ rho @ op.conj().T
                q = r.trace().real
                if q > 1e-12:
                    new.append((p * q, r / q))
        new.sort(key=lambda x: -x[0])
        branches = new[:64]
        worst = max(worst, max(negativity(r, 2, 2) for _, r in branches))
        tot = sum(p for p, _ in branches)
        worst = max(worst, negativity(sum(p * r for p, r in branches) / tot, 2, 2))
    cnot = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0]], dtype=complex)
    plus = np.kron((ket(0) + ket(1)) / math.sqrt(2), ket(0))
    return worst, negativity(dm(cnot @ plus), 2, 2)


def q1_monotone(tries=200):
    """a pure shared state; one side asks a question: the mean shared bits never rise.  Largest rise met."""
    rng, worst = np.random.default_rng(731), -9.0
    for _ in range(tries):
        v = rng.normal(size=4) + 1j * rng.normal(size=4)
        v /= np.linalg.norm(v)
        before = ent(ptrace(dm(v), [0], 2))
        after = 0.0
        for k in kraus(2, 3, rng):
            w = np.kron(k, I2) @ v
            p = np.vdot(w, w).real
            if p > 1e-13:
                after += p * ent(ptrace(dm(w / math.sqrt(p)), [0], 2))
        worst = max(worst, after - before)
    return worst


# ---------------------------------------------------------------- Q2: the middle
def two_pairs(t1=math.pi / 4, t2=math.pi / 4):
    """qubits A a b B: A with a, and b with B, each cos|00> + sin|11>"""
    p1 = math.cos(t1) * ket(0, 0) + math.sin(t1) * ket(1, 1)
    p2 = math.cos(t2) * ket(0, 0) + math.sin(t2) * ket(1, 1)
    return np.kron(p1, p2)


def on_middle(op):
    return kron(I2, op, I2)


def q2a_unlearned():
    """largest change of the state of A and B under a chance unitary and a chance channel on a and b"""
    rng = np.random.default_rng(732)
    rho = dm(two_pairs())
    base = ptrace(rho, [0, 3], 4)
    worst = 0.0
    for _ in range(6):
        u = on_middle(haar(4, rng))
        worst = max(worst, abs(ptrace(u @ rho @ u.conj().T, [0, 3], 4) - base).max())
        ks = [on_middle(k) for k in kraus(4, 3, rng)]
        if MUT.get("learned"):
            ks = ks[:1]                                              # keep one answer only: that is learning it
        out = sum(k @ rho @ k.conj().T for k in ks)
        out = out / out.trace().real
        worst = max(worst, abs(ptrace(out, [0, 3], 4) - base).max())
    return worst, abs(base - np.eye(4) / 4).max()


def q2b_learned(t1=math.pi / 4, t2=math.pi / 4):
    """the four answers: chance, and the concurrence and shared bits of A and B after each"""
    v = two_pairs(t1, t2)
    out = []
    for b in BELL:
        proj = on_middle(np.outer(b, b.conj()))
        w = proj @ v
        p = np.vdot(w, w).real
        rab = ptrace(dm(w) / p, [0, 3], 4)
        out.append((p, concurrence(rab), ent(ptrace(rab, [0], 2))))
    return out


def q2b_exact():
    """sympy: the mean concurrence after the four answers, less C1 C2"""
    a, b = sp.symbols("a b", positive=True)
    c1, s1, c2, s2 = sp.cos(a), sp.sin(a), sp.cos(b), sp.sin(b)
    mean = 0
    for x, y in ((c1 * c2, s1 * s2), (c1 * c2, -s1 * s2), (c1 * s2, s1 * c2), (c1 * s2, -s1 * c2)):
        p = (x ** 2 + y ** 2) / 2                                    # the answer's chance
        mean += p * 2 * sp.Abs(x * y) / (x ** 2 + y ** 2)
    mean = mean.subs({sp.Abs(c1 * c2 * s1 * s2): c1 * c2 * s1 * s2})
    val = sp.simplify(mean - sp.sin(2 * a) * sp.sin(2 * b))
    num = max(abs(float((mean - sp.sin(2 * a) * sp.sin(2 * b)).subs({a: u, b: w}).evalf()))
              for u, w in ((0.3, 0.7), (0.2, 1.1), (0.75, 0.4)))
    return val, num


def q2b_bound(tries=60):
    """mean shared bits after the swap, less the smaller pair's bits: the largest value met (must not be above 0)"""
    rng, worst = np.random.default_rng(733), -9.0
    for _ in range(tries):
        t1, t2 = rng.uniform(0.05, math.pi / 4, size=2)
        e1 = ent(np.diag([math.cos(t1) ** 2, math.sin(t1) ** 2]))
        e2 = ent(np.diag([math.cos(t2) ** 2, math.sin(t2) ** 2]))
        worst = max(worst, sum(p * e for p, _, e in q2b_learned(t1, t2)) - min(e1, e2))
    return worst


def q2c_alike(vis, sign=+1):
    """two spins after one click early and one late, the photons alike to `vis`: fidelity and concurrence"""
    fa = np.array([1.0, 0.0], dtype=complex)
    fb = np.array([math.sqrt(vis), math.sqrt(1 - vis)], dtype=complex)      # |<fa|fb>|^2 = vis
    # spins 01 with the early photon from B and the late from A; spins 10 the other way round
    psi = (np.kron(ket(0, 1), np.kron(fb, fa)) * sign + np.kron(ket(1, 0), np.kron(fa, fb))) / math.sqrt(2)
    rho = dm(psi).reshape(4, 4, 4, 4)
    rs = np.trace(rho, axis1=1, axis2=3)                                    # nobody reads the photons' own make
    target = (ket(0, 1) + sign * ket(1, 0)) / math.sqrt(2)
    return float((target.conj() @ rs @ target).real), concurrence(rs)


def q2c_bound(tries=300):
    """any two-qubit state: concurrence less (2F - 1), F to a Bell state: the least value met (must not be below 0)"""
    rng, worst = np.random.default_rng(734), 9.0
    for _ in range(tries):
        g = rng.normal(size=(4, 4)) + 1j * rng.normal(size=(4, 4))
        rho = g @ g.conj().T + rng.uniform(0, 3) * dm(BELL[0]) * 4
        rho /= rho.trace().real
        f = max((b.conj() @ rho @ b).real for b in BELL)
        worst = min(worst, concurrence(rho) - (2 * f - 1))
    return worst


def q2c_numbers():
    pa, pb, rate = 0.0023, 0.0030, 1000.0
    p = pa * pb / 2
    return {"bound_086": (1 + 0.86) / 2, "bound_raw": (1 + 0.795) / 2, "bound_1ns": (1 + 0.948) / 2,
            "conc_min": 2 * 0.730 - 1, "conc_err": 2 * 0.011, "p": p, "tries": 1 / p, "seconds": 1 / p / rate,
            "per_hour": 3600 * rate * p, "readme_years": N_README / (3600 * rate * p) / 8766}


def q2d_word():
    """two pairs each side (8 qubits A1 a1 b1 B1 A2 a2 b2 B2): with no word, the state of A1 A2 B1 B2"""
    v = np.kron(two_pairs(), two_pairs())
    rho = ptrace(dm(v), [0, 3, 4, 7], 8)
    return abs(rho - np.eye(16) / 16).max(), 2 * 2, 2 * N_README


# ---------------------------------------------------------------- Q3: the middle that carries
def q3_carry():
    rng = np.random.default_rng(735)
    out = {}
    # (i) A with a here; b' there, empty.  The middle swaps a and b'.
    v = np.kron((ket(0, 0) + ket(1, 1)) / math.sqrt(2), ket(0))
    swap = np.array([[1, 0, 0, 0], [0, 0, 1, 0], [0, 1, 0, 0], [0, 0, 0, 1]], dtype=complex)
    w = np.kron(I2, swap) @ v
    out["before"] = concurrence(ptrace(dm(v), [0, 2], 3))
    out["after"] = concurrence(ptrace(dm(w), [0, 2], 3))
    # (ii) here = h (4 states) and a carrier q (2 states); there = t (4 states).  Carrying q raises the shared bits
    #      by at most log2 of the carrier's states: largest (rise - 1) met
    worst = -9.0
    for _ in range(200):
        x = rng.normal(size=32) + 1j * rng.normal(size=32)
        x /= np.linalg.norm(x)
        t = x.reshape(4, 2, 4)
        rt = np.einsum("hqt,hqs->ts", t, t.conj())                   # there, before
        rh = np.einsum("hqt,gqt->hg", t, t.conj())                   # here, after the carrier has gone
        worst = max(worst, ent(rh) - ent(rt) - 1.0)
    out["rise_less_1"] = worst
    # (iii) J7: the map used once on halves of pairs made here gives the map's state
    u = haar(4, rng)
    phi = np.eye(4).reshape(16) / 2                                  # two pairs made here, |k>|k>
    wu = np.kron(np.eye(4), u) @ phi
    read = (wu.reshape(4, 4) * 2).T                                  # the map read back from the state
    out["choi"] = abs(read - u).max()
    out["choi_bits"] = ent(np.einsum("ab,cb->ac", wu.reshape(4, 4), wu.reshape(4, 4).conj()))
    # (iv) the state used as a map, one qubit: psi and a meet; the answer k leaves b in U s_k psi
    u1 = haar(2, rng)
    psi = rng.normal(size=2) + 1j * rng.normal(size=2)
    psi /= np.linalg.norm(psi)
    w1 = np.kron(I2, u1) @ (ket(0, 0) + ket(1, 1)) / math.sqrt(2)
    full = np.kron(psi, w1)
    mix, worst_p, worst_f, f0 = np.zeros((2, 2), dtype=complex), 0.0, 0.0, 0.0
    for k, b in enumerate(BELL):
        proj = np.kron(np.outer(b, b.conj()), I2)
        y = proj @ full
        p = np.vdot(y, y).real
        rb = ptrace(dm(y) / p, [2], 3)
        mix += p * rb
        fix = u1 @ PAULI[k].conj().T @ u1.conj().T                   # the turn that the word asks for
        f = (psi.conj() @ u1.conj().T @ fix @ rb @ fix.conj().T @ u1 @ psi).real
        worst_p, worst_f = max(worst_p, abs(p - 0.25)), max(worst_f, abs(f - 1))
        if k == 0:
            f0 = (psi.conj() @ u1.conj().T @ rb @ u1 @ psi).real
    out["no_word"] = abs(mix - I2 / 2).max()
    out["chance"], out["with_word"], out["lucky"] = worst_p, worst_f, f0
    # (v) nothing done to one half of a shared state moves the other half (J9 again)
    rw = dm(wu)
    base = np.einsum("abcb->ac", rw.reshape(4, 4, 4, 4))
    ks = kraus(4, 3, rng)
    moved = sum(np.kron(np.eye(4), k) @ rw @ np.kron(np.eye(4), k).conj().T for k in ks)
    out["no_signal"] = abs(np.einsum("abcb->ac", moved.reshape(4, 4, 4, 4)) - base).max()
    return out


# ---------------------------------------------------------------- Q4a: the common source
def jumps(r, phase=0.0):
    ch, sh = math.cosh(r), math.sinh(r) * np.exp(1j * phase)
    s1, s2 = np.kron(SM, I2), np.kron(I2, SM)
    return [ch * s1 + sh * s2.conj().T, ch * s2 + sh * s1.conj().T]


def liouville(ls, ham=None):
    d = ls[0].shape[0]
    eye = np.eye(d)
    sup = np.zeros((d * d, d * d), dtype=complex)
    if ham is not None:
        sup += -1j * (np.kron(ham, eye) - np.kron(eye, ham.T))
    for l in ls:
        n = l.conj().T @ l
        sup += np.kron(l, l.conj()) - 0.5 * np.kron(n, eye) - 0.5 * np.kron(eye, n.T)
    return sup


def settled(ls, ham=None):
    """(number of settled states, the settled state, the slowest rate of settling)"""
    w, v = np.linalg.eig(liouville(ls, ham))
    order = np.argsort(abs(w))
    d = ls[0].shape[0]
    rho = v[:, order[0]].reshape(d, d)
    rho = rho / rho.trace()
    return int((abs(w) < 1e-9).sum()), (rho + rho.conj().T) / 2, float(-w[order[1]].real)


def q4a_source(r, phase=0.0):
    if MUT.get("wrong_heat"):
        x = -math.log(math.tanh(r))                                  # e^-x = tanh r, and not tanh^2 r
    else:
        x = -2 * math.log(math.tanh(r))
    count, rho, gap = settled(jumps(r, phase))
    dark = math.cosh(r) * ket(0, 0) - np.exp(1j * phase) * math.sinh(r) * ket(1, 1)
    dark /= np.linalg.norm(dark)
    double = ket(0, 0) - np.exp(1j * phase) * math.exp(-x / 2) * ket(1, 1)   # the doubled heat state
    double /= np.linalg.norm(double)
    one = ptrace(rho, [0], 2)
    return {"count": count, "fid_dark": float((dark.conj() @ rho @ dark).real),
            "fid_double": float(abs(np.vdot(double, dark)) ** 2), "conc": concurrence(rho),
            "tanh2r": math.tanh(2 * r), "heat": float(abs(one[1, 1] / one[0, 0] - math.exp(-x))), "gap": gap,
            "gap_closed": min(math.cosh(2 * r) / 2,
                              (3 * math.cosh(2 * r) - math.sqrt(9 * math.cosh(2 * r) ** 2 - 8)) / 2),
            "bits": ent(one), "x": x}


def q4a_exact():
    """sympy: both jumps kill the state for every r and phase; and at tanh r = 1/2 the settled state is the only one"""
    r, f = sp.symbols("r phi", real=True)
    sm = sp.Matrix([[0, 1], [0, 0]])
    e2 = sp.eye(2)
    s1, s2 = sp.kronecker_product(sm, e2), sp.kronecker_product(e2, sm)
    l1 = sp.cosh(r) * s1 + sp.exp(sp.I * f) * sp.sinh(r) * s2.T
    l2 = sp.cosh(r) * s2 + sp.exp(sp.I * f) * sp.sinh(r) * s1.T
    state = sp.Matrix([sp.cosh(r), 0, 0, -sp.exp(sp.I * f) * sp.sinh(r)])
    killed = sp.simplify(l1 * state).norm() + sp.simplify(l2 * state).norm()
    conc = sp.simplify(2 * sp.cosh(r) * sp.sinh(r) / (sp.cosh(r) ** 2 + sp.sinh(r) ** 2) - sp.tanh(2 * r))
    # tanh r = 1/2: jumps 2 s1 + s2^T and 2 s2 + s1^T, up to one common factor
    ls = [2 * s1 + s2.T, 2 * s2 + s1.T]
    e4 = sp.eye(4)
    sup = sp.zeros(16, 16)
    for l in ls:
        n = l.T * l
        sup += sp.kronecker_product(l, l) - sp.kronecker_product(n, e4) / 2 - sp.kronecker_product(e4, n.T) / 2
    null = sup.nullspace()
    rho = (null[0] / (null[0][0] + null[0][5] + null[0][10] + null[0][15])).reshape(4, 4)
    want = sp.Matrix([2, 0, 0, -1]) * sp.Matrix([[2, 0, 0, -1]]) / 5
    return sp.simplify(killed), conc, len(null), sp.simplify(rho - want).norm()


def q4a_loss(r, eta):
    """each thing also loses to a line of its own: a share eta of its coupling goes to the paired source"""
    ls = [math.sqrt(eta) * l for l in jumps(r)]
    ls += [math.sqrt(1 - eta) * np.kron(SM, I2), math.sqrt(1 - eta) * np.kron(I2, SM)]
    return concurrence(settled(ls)[1])


# ---------------------------------------------------------------- Q4b: unlike things
def q4b_unlike(r=0.6):
    w1, w2 = 6.761, 10.044
    pump = 16.0 if MUT.get("off_sum") else w1 + w2
    n1, n2 = np.kron(np.diag([0.0, 1.0]), I2), np.kron(I2, np.diag([0.0, 1.0]))
    dark = math.cosh(r) * ket(0, 0) - math.sinh(r) * ket(1, 1)
    dark /= np.linalg.norm(dark)
    still = np.linalg.norm((n1 - n2) @ dark)                         # H1/w1 - H2/w2, each in its own beat
    # the frame turning with the pump: H1 + H2 - (pump/2)(n1 + n2); the settled state with that law
    ham = w1 * n1 + w2 * n2 - (pump / 2) * (n1 + n2)
    rho = settled(jumps(r), ham)[1]
    x = -2 * math.log(math.tanh(r))
    return {"sum": w1 + w2, "still": float(still), "fid": float((dark.conj() @ rho @ dark).real),
            "heat_ratio": w1 / w2, "x": x}


# ---------------------------------------------------------------- Q4c: the quiet bulk across a horizon
def q4c_interval(dim=4, tries=6):
    """largest relative miss of W = c_D (a/2)^(D-2) / cosh^(D-2)(a(t1+t2)/2) against the flat-space function"""
    rng, worst = np.random.default_rng(736), mp.mpf(0)
    with mp.workdps(30):
        for _ in range(tries):
            a, t1, t2 = (mp.mpf(float(v)) for v in rng.uniform(0.3, 2.0, size=3))
            t2 = t2 - 1
            if MUT.get("back_clock"):
                xl, tl = -mp.cosh(-a * t2) / a, mp.sinh(-a * t2) / a   # the left clock run backwards
            else:
                xl, tl = -mp.cosh(a * t2) / a, mp.sinh(a * t2) / a
            xr, tr = mp.cosh(a * t1) / a, mp.sinh(a * t1) / a
            s2 = (xr - xl) ** 2 - (tr - tl) ** 2                      # spacelike: no i-epsilon needed
            cd = mp.gamma(mp.mpf(dim) / 2 - 1) / (4 * mp.pi ** (mp.mpf(dim) / 2))
            flat = cd / s2 ** (mp.mpf(dim - 2) / 2)
            ours = cd * (a / 2) ** (dim - 2) / mp.cosh(a * (t1 + t2) / 2) ** (dim - 2)
            worst = max(worst, abs(flat / ours - 1))
    return float(worst)


def q4c_unlike(dim=5, tries=6):
    """two unlike rates a1, a2: W depends on a1 t1 + a2 t2 alone, each clock in its own beat.  Largest relative miss."""
    rng, worst = np.random.default_rng(737), mp.mpf(0)
    with mp.workdps(30):
        for _ in range(tries):
            a1, a2, t1, t2 = (mp.mpf(float(v)) for v in rng.uniform(0.3, 2.0, size=4))
            t2 = t2 - 1
            s2 = (mp.cosh(a1 * t1) / a1 + mp.cosh(a2 * t2) / a2) ** 2 - (mp.sinh(a1 * t1) / a1
                                                                         - mp.sinh(a2 * t2) / a2) ** 2
            ours = 1 / a1 ** 2 + 1 / a2 ** 2 + 2 * mp.cosh(a1 * t1 + a2 * t2) / (a1 * a2)
            worst = max(worst, abs(s2 / ours - 1))
    return float(worst)


def glow_rate():
    """estimate: shared bits handed out by one massless line at a horizon's heat, T = kappa/2 pi: kappa/(12 ln 2) a
    unit of time; and the time for the README from a hole of radius 1.52e9 l5 (five dimensions: kappa = c/r_h)"""
    lp2, c = 2.612e-70, 2.998e8
    per = 1 / (12 * math.log(2))
    out = []
    for ell in (0.667e-9, 10.607e-6):
        rh = 1.52e9 * (lp2 * ell) ** (1 / 3)
        out.append((rh, N_README * rh / (per * c)))
    return per, out


def q4c_rates(omega=0.7, a=1.3):
    """the transform of the cross function, against its closed form; pair rate over noise rate against e^(pi W/a)"""
    with mp.workdps(25):
        w, aa = mp.mpf(omega), mp.mpf(a)
        f = lambda u: mp.cos(w * u) * aa ** 2 / (16 * mp.pi ** 2 * mp.cosh(aa * u / 2) ** 2)
        num = 2 * mp.quad(f, mp.linspace(0, 60, 31))
        pair = w / (4 * mp.pi * mp.sinh(mp.pi * w / aa))
        noise = w / (2 * mp.pi * (mp.exp(2 * mp.pi * w / aa) - 1))
        return float(abs(num / pair - 1)), float(abs(pair / noise / mp.exp(mp.pi * w / aa) - 1))


def q4c_oscillators(nbar=0.239, g=0.01, a=1.0, times=None):
    """two oscillators of note W damped at rate g, one in each wedge, both clocks forward (weak, rotating-wave).
    Returns the noise n, the pair weight M(W), and for each time t after the meeting the shared weight |c(t, t)|."""
    big = a / (2 * math.pi) * math.log(1 + 1 / nbar)                 # the note with n(W) = nbar
    top = big + 12 * a
    w = np.linspace(1e-9, top, int(top / (g / 40)) + 1)
    dw = w[1] - w[0]
    pair = 1 / (2 * np.sinh(math.pi * w / a))
    heat = 1 / np.expm1(2 * math.pi * w / a)
    lor = 1 / (g / 2 - 1j * (w - big))
    n = float((g / (2 * math.pi)) * np.sum((w / big) * heat * abs(lor) ** 2) * dw)
    m_w = 1 / (2 * math.sinh(math.pi * big / a))
    times = np.linspace(0, 12 / g, 241) if times is None else times
    sign = -1.0 if MUT.get("back_clock") else +1.0                   # -1: the far clock run backwards (not physical)
    cs = []
    for t in times:
        if sign > 0:
            c = (g / (2 * math.pi)) * np.sum((w / big) * pair * np.exp(-2j * w * t) * lor ** 2) * dw
        else:
            c = (g / (2 * math.pi)) * np.sum((w / big) * pair * abs(lor) ** 2) * dw
        cs.append(abs(c))
    return n, m_w, np.array(times), np.array(cs), big


def logneg(n, c):
    nu = n + 0.5 - c
    return max(0.0, -math.log2(2 * nu))


def q4c_both_at_once(nbar=0.239, g=0.01, a=1.0):
    """the same two oscillators fed both halves at one moment (sum of notes fixed): settled c, n and the purity"""
    big = a / (2 * math.pi) * math.log(1 + 1 / nbar)
    d = np.linspace(-4000 * g, 4000 * g, 800001)
    lor2 = 1 / ((g / 2) ** 2 + d ** 2)
    one = float((g / (2 * math.pi)) * np.sum(lor2) * (d[1] - d[0]))  # the line's whole weight: 1
    m_w = 1 / (2 * math.sinh(math.pi * big / a))
    n, c = nbar * one, m_w * one
    return n, c, (n + 0.5) ** 2 - c ** 2, logneg(n, c)


def q4c_qubits(omega=1.2, sigma=2.0, a=1.0, shifts=(0.0, 1.0, 2.0, 4.0, 8.0)):
    """two qubits switched on once each, in a bell-shaped window of width sigma, lowest order in the coupling.
    shift U = sum of the two windows' middles (0: mirrored about the meeting).  Returns L and the list of |M|."""
    with mp.workdps(20):
        s, w, aa = mp.mpf(sigma), mp.mpf(omega), mp.mpf(a)
        fl = lambda e: mp.exp(-s ** 2 * (e - w) ** 2) * (e / (2 * mp.pi * mp.expm1(2 * mp.pi * e / aa))
                                                         if e != 0 else aa / (4 * mp.pi ** 2))
        noise = s ** 2 * mp.quad(fl, mp.linspace(w - 8 / s, w + 8 / s, 17))
        out = []
        for sh in shifts:
            u0 = mp.mpf(sh)
            fm = lambda u: (mp.exp(-(u - u0) ** 2 / (4 * s ** 2)) * mp.exp(1j * w * u) * aa ** 2
                            / (16 * mp.pi ** 2 * mp.cosh(aa * u / 2) ** 2))
            out.append(float(abs(s * mp.sqrt(mp.pi) * mp.quad(fm, mp.linspace(-50, 50, 41)))))
        return float(noise), out


# ---------------------------------------------------------------- the checks
def run():
    rows = []

    def add(tag, label, text, ok):
        rows.append((tag, label, text, bool(ok)))

    worst, cnot = q1_locc()
    rise = q1_monotone()
    add("Q1", "computed", "one at a time with word, 16 rounds: negativity never above %.0e; one gate on both: %.2f; "
        "a pure shared state's mean bits rise by at most %.0e" % (worst, cnot, max(rise, 0)),
        worst < 1e-10 and abs(cnot - 0.5) < 1e-12 and rise < 1e-10)

    ch, base = q2a_unlearned()
    add("Q2a", "exact; computed", "answer not learned: A and B change by %.0e and stay unshared (off I/4 by %.0e)"
        % (ch, base), ch < 1e-12 and base < 1e-12)

    four = q2b_learned()
    ex, exnum = q2b_exact()
    bd = q2b_bound()
    add("Q2b", "exact; computed", "answer learned: chances %s, concurrence %s; in part: mean concurrence - C1 C2 = %s "
        "(sympy; %.0e at three points); mean bits - smaller pair's <= %.1e"
        % ([round(float(p), 3) for p, _, _ in four], [round(c, 6) for _, c, _ in four], ex, exnum, bd),
        all(abs(p - 0.25) < 1e-12 and abs(c - 1) < 1e-7 for p, c, _ in four) and exnum < 1e-12 and bd < 1e-10)

    f86, c86 = q2c_alike(0.86)
    fm, cm = q2c_alike(0.86, -1)
    nb = q2c_numbers()
    low = q2c_bound()
    add("Q2c", "computed; READ", "V = 0.86: F = %.4f (other sign %.4f), concurrence %.4f; bounds %.4f raw, %.4f at "
        "1 ns; 0.730 gives at least %.2f(%.0f); p = %.3e, %.0f tries, %.0f s, %.2f an hour; C - (2F-1) >= %.1e"
        % (f86, fm, c86, nb["bound_raw"], nb["bound_1ns"], nb["conc_min"], 100 * nb["conc_err"], nb["p"], nb["tries"],
           nb["seconds"], nb["per_hour"], low),
        abs(f86 - 0.93) < 1e-12 and abs(fm - 0.93) < 1e-12 and abs(c86 - 0.86) < 1e-7 and low > -1e-9
        and abs(nb["per_hour"] - 12.42) < 0.01 and abs(nb["tries"] - 289855) < 1)

    off, per, word = q2d_word()
    add("Q2d", "computed", "two pairs, no word: the outsides are off the blank state by %.0e; %d bits of word for 2 "
        "pairs; for the README %.1e bits; at the paper's rate %.1e years" % (off, per, word, nb["readme_years"]),
        off < 1e-12 and per == 4 and abs(word - 5e28) < 1e15)

    c3 = q3_carry()
    add("Q3", "exact; computed", "carried: A and the far side share %.4f (before %.4f); rise less log2 d <= %.1e; map "
        "used once gives its state (read back to %.0e, %.4f bits); state used as a map: no word %.0e off blank, each "
        "answer 1/4 (%.0e), with word exact (%.0e), by luck only (%.3f); one half moved, the other by %.0e"
        % (c3["after"], c3["before"], c3["rise_less_1"], c3["choi"], c3["choi_bits"], c3["no_word"], c3["chance"],
           c3["with_word"], c3["lucky"], c3["no_signal"]),
        abs(c3["after"] - 1) < 1e-7 and c3["before"] < 1e-7 and c3["rise_less_1"] < 1e-10 and c3["choi"] < 1e-12
        and abs(c3["choi_bits"] - 2) < 1e-9 and c3["no_word"] < 1e-12 and c3["chance"] < 1e-12
        and c3["with_word"] < 1e-12 and c3["no_signal"] < 1e-12)

    ok, txt = True, []
    for r in (0.2, 0.6, 1.1):
        s = q4a_source(r, 0.4)
        ok &= (s["count"] == 1 and abs(s["fid_dark"] - 1) < 1e-9 and abs(s["fid_double"] - 1) < 1e-12
               and abs(s["conc"] - s["tanh2r"]) < 1e-7 and s["heat"] < 1e-9 and abs(s["gap"] - s["gap_closed"]) < 1e-8)
        txt.append("r=%.1f: C=%.4f, x=%.3f, %.3f bits, slowest rate %.3f" % (r, s["conc"], s["x"], s["bits"],
                                                                              s["gap"]))
    killed, conc, nnull, diff = q4a_exact()
    add("Q4a", "exact; computed", "one settled state, pure, = the doubled heat state; " + "; ".join(txt)
        + "; sympy: jumps kill it (%s), C - tanh 2r = %s, %d settled state at tanh r = 1/2 (off by %s)"
        % (killed, conc, nnull, diff), ok and killed == 0 and conc == 0 and nnull == 1 and diff == 0)

    loss = [(eta, q4a_loss(0.6, eta)) for eta in (1.0, 0.9, 0.7, 0.5)]
    best = max((q4a_loss(r, 0.7), r) for r in (0.05, 0.1, 0.2, 0.3, 0.5, 0.8))
    add("Q4a'", "computed", "a line that loses: at r = 0.6 the concurrence is %s; at a share 0.7 the best is %.3f, "
        "at r = %.2f" % (", ".join("%.3f at %.1f" % (c, e) for e, c in loss), best[0], best[1]),
        abs(loss[0][1] - math.tanh(1.2)) < 1e-7 and all(loss[i][1] > loss[i + 1][1] for i in range(3)))

    u = q4b_unlike()
    add("Q4b", "exact; computed", "sum %.3f; still under H1/w1 - H2/w2 to %.0e; settled with the pump's frame to "
        "1 - %.0e; the two heats as %.3f to 1, one x = %.3f" % (u["sum"], u["still"], 1 - u["fid"], u["heat_ratio"],
                                                              u["x"]),
        abs(u["sum"] - 16.805) < 1e-9 and u["still"] < 1e-12 and abs(u["fid"] - 1) < 1e-8)

    i4, i5, i8 = q4c_interval(4), q4c_interval(5), q4c_interval(8)
    ft, ratio = q4c_rates()
    add("Q4c1", "exact; computed", "W = c (a/2)^(D-2)/cosh^(D-2)(a(t1+t2)/2) against flat space: off by %.0e (D=4), "
        "%.0e (D=5), %.0e (D=8); its transform is W/(4 pi sinh(pi W/a)) to %.0e; pair over noise = e^(pi W/a) to %.0e"
        % (i4, i5, i8, ft, ratio), max(i4, i5, i8) < 1e-20 and ft < 1e-12 and ratio < 1e-20)

    n, m_w, ts, cs, big = q4c_oscillators()
    g = 0.01
    k = int(np.argmax(cs))
    en = [logneg(n, c) for c in cs]
    dead = next((ts[i] for i in range(k, len(ts)) if en[i] == 0.0), float("nan"))
    n2, c2, pure, en2 = q4c_both_at_once()
    add("Q4c2", "computed, in a model", "note %.3f a, noise n = %.3f, pair weight %.3f.  Both clocks forward: shared "
        "weight %.3f at the meeting, most %.3f (= %.3f of the pair weight; 2/e = %.3f) at t = %.2f/g, then %.1e at "
        "12/g: settled, nothing.  Shared at most %.3f bits, none after t = %.1f/g.  Both halves at one moment: "
        "settled, pure (%.0e off), %.3f bits"
        % (big, n, m_w, cs[0], cs[k], cs[k] / m_w, 2 / math.e, ts[k] * g, cs[-1], max(en), dead * g, abs(pure - 0.25),
           en2),
        cs[-1] < 1e-3 and abs(cs[k] / m_w - 2 / math.e) < 0.03 and abs(ts[k] * g - 1) < 0.1 and max(en) < 0.6
        and max(en) > 0.5 and en[-1] == 0.0 and abs(pure - 0.25) < 1e-3 and en2 > 1.3 and dead * g < 6)

    best = 0.0
    for nb_ in (0.05, 0.1, 0.239, 0.5, 1.0, 1.2):
        best = max(best, -math.log2(1 + 2 * nb_ - (4 / math.e) * math.sqrt(nb_ * (nb_ + 1))))
    add("Q4c3", "exact, in the model's narrow limit", "the most two such things ever share: -log2(1 + 2n - (4/e) "
        "sqrt(n(n+1))), largest %.3f bits at n = 0.239; nothing at all above n = %.2f"
        % (best, 1 / (math.e ** 2 / 4 - 1)), abs(best - 0.562) < 2e-3)

    un = q4c_unlike()
    per, hole = glow_rate()
    add("Q4c5", "exact; estimate", "unlike rates: the interval is 1/a1^2 + 1/a2^2 + 2 cosh(a1 t1 + a2 t2)/(a1 a2) to "
        "%.0e.  One line at a horizon's heat hands out %.3f bits each 1/kappa; the README from a hole of %.1e to %.1e "
        "m by one line: %.1e to %.1e s" % (un, per, hole[0][0], hole[1][0], hole[0][1], hole[1][1]),
        un < 1e-25 and abs(per - 0.1202) < 1e-3)

    noise, pairs = q4c_qubits()
    gets = [2 * max(0.0, p - noise) for p in pairs]
    add("Q4c4", "computed, lowest order", "two qubits switched on once (note 1.2 a, width 2/a): noise %.2e; pair term "
        "%s for windows moved forward by 0, 1, 2, 4, 8; concurrence over coupling squared %s"
        % (noise, ", ".join("%.2e" % p for p in pairs), ", ".join("%.1e" % v for v in gets)),
        gets[0] > 0 and gets[-1] == 0.0 and all(pairs[i] > pairs[i + 1] for i in range(4)))

    c01 = 0.10
    ef = ent(np.diag([(1 + math.sqrt(1 - c01 ** 2)) / 2, (1 - math.sqrt(1 - c01 ** 2)) / 2]))
    add("Q5", "computed, estimate", "README %.1e bits: the middle's way needs %.1e bits of word; a concurrence of 0.10 "
        "is at most %.4f bits a pair, so at least %.0f pairs a bit; a pair at its best gives 1 bit as r grows"
        % (N_README, 2 * N_README, ef, 1 / ef), 0.02 < ef < 0.03)
    return rows


def show(rows):
    for tag, label, text, ok in rows:
        print("%-5s %-4s [%s] %s" % (tag, "ok" if ok else "FAIL", label, text))
    bad = [t for t, _, _, ok in rows if not ok]
    print("%d checks, %d failed" % (len(rows), len(bad)))
    return bad


def mutants():
    """each wrong version has to fail the named check"""
    plan = (("touch_both", "Q1", "a gate that touches both, counted as acting on one"),
            ("learned", "Q2a", "an answer that is learned, counted as not learned"),
            ("wrong_heat", "Q4a", "e^-x = tanh r in place of tanh^2 r"),
            ("off_sum", "Q4b", "a pump off the sum of the two notes"),
            ("back_clock", "Q4c1", "the far clock run backwards"),
            ("back_clock", "Q4c2", "the far clock run backwards"))
    good = True
    for name, tag, what in plan:
        MUT.clear()
        MUT[name] = True
        failed = [t for t, _, _, ok in run() if not ok]
        MUT.clear()
        hit = tag in failed
        good &= hit
        print("mutant %-10s (%s): %s %s" % (name, what, "fails" if hit else "PASSES", tag))
    return good


if __name__ == "__main__":
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    sys.exit(1 if show(run()) else 0)
