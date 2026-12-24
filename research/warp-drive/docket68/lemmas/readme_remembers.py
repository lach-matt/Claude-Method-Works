#!/usr/bin/env python3
"""readme_remembers.py -- item 715: which of the three READMEs a body's is, by a criterion nobody picks a number for.
A helper's own calculation, made without seeing which_readme.py (WHICH-715.md).

The three: (1) settled, how all lies at one instant; (2) every moment at once, or the state moved over; (3) only what
is remembered is stated and the loose parts are left open for position n to draw.

COMPUTED here (small exact models, numpy):
  M1  a slow part S and a loose part L (4 states, continuous time). No exact forgetting: det exp(tQ) = exp(t tr Q) > 0,
      so no two arrangements ever have the same future. What a holder of the loose bit can tell falls as exp(-s/tau).
      Whoever holds only the README can tell nothing, exactly. H(X0) = I(X0;XT) + H(X0|XT): settled = open + forgotten.
  M2  a clock (360 places, steps forward at random): it has surely moved, and is still remembered.
  M3  three cells that beat in step (216 states): the loose part has to be drawn once for all, not cell by cell.
  M4  a qubit that loses its phase; the state moved over with two bits; a README in superposition of the open kind.
  BODY the record's own table of parts (stays_put.PARTS, imported, not copied), with the line set by "less than one
      bit in all shows", for the delays the record gives.
READ from the record: stays_put.py's table (its bits and times are a helper's estimates and guesses), 2.45e27 water
  bonds changing every 1.6 to 3.3e-12 s, 1e-13 s for a superposition in warm water to settle, write times 0.03 s to
  18 h (OPENREADME-711.md, STATE-706.md, WRITE-702.md).
ASSUMED: each loose bit forgets as exp(-t/tau) by itself (a Markov bit); the copy is tested no sooner than written.
Run: python3 readme_remembers.py   |   python3 readme_remembers.py --selftest
"""
import importlib.util, math, sys
import numpy as np

REPO = __file__.replace("readme_remembers.py", "stays_put.py")
LN2 = math.log(2.0)


def expm(A):
    """exp(A) by scaling and squaring (Taylor, 20 terms)."""
    A = np.array(A, dtype=float)
    k = max(0, int(math.ceil(math.log2(max(np.abs(A).sum(axis=1).max(), 1e-300) / 0.25))))
    B = A / 2.0 ** k
    E = np.eye(len(A)); term = np.eye(len(A))
    for j in range(1, 21):
        term = term @ B / j; E = E + term
    for _ in range(k):
        E = E @ E
    return E


def stationary(Q):
    w, v = np.linalg.eig(Q.T)
    p = np.real(v[:, np.argmin(np.abs(w))]); return p / p.sum()


def H(p):
    p = np.asarray(p, dtype=float).ravel(); p = p[p > 1e-300]
    return float(-(p * np.log2(p)).sum())


def tv(p, q):
    return 0.5 * float(np.abs(np.asarray(p) - np.asarray(q)).sum())


# ---------------------------------------------------------------- M1: a slow part and a loose part
def m1_Q(a=1e-3, b=1e3, p=(0.3, 0.7)):
    """State x = 2 s + l. S flips at rate a. L goes to 1 at rate b p[s], to 0 at rate b (1 - p[s])."""
    Q = np.zeros((4, 4))
    for s in (0, 1):
        for l in (0, 1):
            x = 2 * s + l
            Q[x, 2 * (1 - s) + l] += a
            Q[x, 2 * s + (1 - l)] += b * (p[s] if l == 0 else 1 - p[s])
    Q -= np.diag(Q.sum(axis=1)); return Q


def m1_renewal(a=1e-3, p=(0.3, 0.7)):
    """MUTANT A: one step of a chain in which L is drawn afresh at every step. Here forgetting IS exact."""
    K = np.zeros((4, 4))
    for s in (0, 1):
        for l in (0, 1):
            for s2 in (0, 1):
                for l2 in (0, 1):
                    K[2 * s + l, 2 * s2 + l2] = (a if s2 != s else 1 - a) * (p[s2] if l2 else 1 - p[s2])
    return K


def classes(P, tol=1e-13):
    """How many different futures the rows of P give (rows nearer than tol in total variation are one)."""
    reps = []
    for r in P:
        if not any(tv(r, q) < tol for q in reps): reps.append(r)
    return len(reps)


def m1_open_copy(pi, g):
    """The kernel K(x0, y): the README states g(x0), position n draws y from the true law given g."""
    K = np.zeros((4, 4))
    for x in range(4):
        m = np.array([pi[y] if g(y) == g(x) else 0.0 for y in range(4)]); K[x] = m / m.sum()
    return K


def m1_report(Q=None):
    Q = m1_Q() if Q is None else Q
    pi = stationary(Q); a = Q[0, 2]; b = Q[0, 1] + Q[1, 0]
    out = {"pi": pi, "a": a, "b": b}
    t = 0.004
    out["det"] = float(np.linalg.det(expm(t * Q))); out["det_formula"] = math.exp(t * np.trace(Q))
    out["classes"] = [classes(expm(tt * Q)) for tt in (1e-4, 1e-3, 0.01, 0.02)]
    gS = lambda x: x // 2
    K = m1_open_copy(pi, gS)
    # a referee who HOLDS x0: joint law of (x0, copy at s) for the settled and for the open README
    d = []
    for s in (0.0, 0.004, 0.008):
        Ps = expm(s * Q)
        d.append(tv(pi[:, None] * Ps, pi[:, None] * (K @ Ps)))
    out["tv_holder"] = d; out["rate_holder"] = math.log(d[1] / d[2]) / 0.004
    # anyone who holds only the README g: joint law of (g, copy at s), settled against open
    worst = 0.0
    for g in (gS, lambda x: 0):
        Kg = m1_open_copy(pi, g)
        for s in (0.0, 0.003, 0.5, 40.0):
            Ps = expm(s * Q)
            J1 = np.zeros((2, 4)); J3 = np.zeros((2, 4))
            for x in range(4):
                J1[g(x)] += pi[x] * Ps[x]; J3[g(x)] += pi[x] * (Kg[x] @ Ps)
            worst = max(worst, float(np.abs(J1 - J3).max()))
    out["tv_readme_only"] = worst
    # settled = open + forgotten, at a delay T between the two rates
    T = 1.0; J = pi[:, None] * expm(T * Q)
    out["H0"] = H(pi); out["I"] = H(pi) + H(J.sum(axis=0)) - H(J)
    out["forgot"] = H(J) - H(J.sum(axis=0)); out["HS"] = H([pi[0] + pi[1], pi[2] + pi[3]])
    return out


# ---------------------------------------------------------------- M2: a clock moves and is remembered
def clock(K=360, T=90.0):
    """A hand on K places that steps forward at rate 1. Returns P(same place), bits remembered, bits in all."""
    pm = np.zeros(K); logp = -T
    for n in range(0, int(T + 40 * math.sqrt(T) + 60)):
        if n > 0: logp += math.log(T) - math.log(n)
        pm[n % K] += math.exp(logp)
    return pm[0], math.log2(K) - H(pm), math.log2(K)


# ---------------------------------------------------------------- M3: cells that beat in step
def heart_Q(n=3, K=6, r=1.0, kappa=1.6):
    """n cells, each a hand on K places. A cell steps forward faster when the others are ahead of it."""
    N = K ** n; Q = np.zeros((N, N))
    for x in range(N):
        ph = [(x // K ** i) % K for i in range(n)]
        for i in range(n):
            pull = sum(math.sin(2 * math.pi * (ph[j] - ph[i]) / K) for j in range(n) if j != i)
            Q[x, x + (((ph[i] + 1) % K) - ph[i]) * K ** i] += r * math.exp(kappa * pull)
    Q -= np.diag(Q.sum(axis=1)); return Q


def heart_report(kappa=1.6, n=3, K=6):
    Q = heart_Q(n, K, 1.0, kappa); pi = stationary(Q); N = K ** n
    ph = lambda x: [(x // K ** i) % K for i in range(n)]
    step = np.array([1.0 if len(set(ph(x))) == 1 else 0.0 for x in range(N)])
    marg = np.zeros(K)
    for x in range(N): marg[ph(x)[0]] += pi[x]
    prod = np.array([np.prod([marg[q] for q in ph(x)]) for x in range(N)])
    J = np.zeros((K, K))
    for x in range(N): J[ph(x)[0], ph(x)[1]] += pi[x]
    out = {"in_step_joint": float(pi @ step), "in_step_apart": float(prod @ step), "tv": tv(pi, prod),
           "I12": H(J.sum(axis=0)) + H(J.sum(axis=1)) - H(J), "marg_flat": float(np.abs(marg - 1 / K).max())}
    P1 = expm(1.0 * Q); law = prod.copy(); t = 0
    while abs(law @ step - pi @ step) > 0.01 * (pi @ step) and t < 400:
        law = law @ P1; t += 1
    out["steps_to_recover"] = t
    return out


# ---------------------------------------------------------------- M4: what a quantum treatment adds
def qubit(gamma=1.0, s=30.0, bloch=(0.6, 0.0, 0.8)):
    """Phase lost at rate gamma. The state moved over against the settled copy (measured along z, made again)."""
    x, y, z = bloch; f = math.exp(-gamma * s)
    return {"det_map": math.exp(-2 * gamma * s), "dist0": 0.5 * math.hypot(x, y), "dist_s": 0.5 * math.hypot(x, y) * f}


def teleport(psi=(0.6, 0.8j)):
    """One qubit moved over by a shared pair and two bits. Returns the fidelity with 2, 1 and 0 of the bits."""
    psi = np.array(psi, dtype=complex); psi /= np.linalg.norm(psi)
    I2 = np.eye(2); X = np.array([[0, 1], [1, 0]]); Z = np.diag([1, -1])
    bell = np.array([1, 0, 0, 1]) / math.sqrt(2)
    full = np.kron(psi, bell).reshape(2, 2, 2)                  # qubits: body, pair half here, pair half at n
    rho = {}
    for zb in (0, 1):
        for xb in (0, 1):
            b = np.array([[1, 0], [0, 1]]) if xb == 0 else np.array([[0, 1], [1, 0]])
            b = (b * np.array([[1, 1], [(-1) ** zb, (-1) ** zb]]).T) / math.sqrt(2)   # (|0,x> + (-1)^z |1,1-x>)/sqrt 2
            out = np.einsum("ab,abc->c", b.conj(), full)        # n's half, not normalised: chance = |out|^2
            rho[(zb, xb)] = out
    def fid(use_z, use_x):
        tot = np.zeros((2, 2), dtype=complex)
        for (zb, xb), v in rho.items():
            U = np.linalg.matrix_power(Z, zb if use_z else 0) @ np.linalg.matrix_power(X, xb if use_x else 0)
            w = U @ v; tot += np.outer(w, w.conj())
        return float(np.real(psi.conj() @ tot @ psi))
    return fid(True, True), fid(True, False), fid(False, False)


def quantum_readme(Q, pi, T):
    """A README in superposition for delay T: |x> -> sum_y sqrt(P_T(x,y)) |y>. Its entropy, and its rank."""
    A = np.sqrt(np.clip(expm(T * Q), 0, None)); G = np.sqrt(np.outer(pi, pi)) * (A @ A.T)
    w = np.linalg.eigvalsh(G); return H(w[w > 0]), int((w > 1e-12).sum())


# ---------------------------------------------------------------- BODY: the record's table
def load_parts(mutant=False):
    spec = importlib.util.spec_from_file_location("stays_put", REPO); m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return (m.mutant_parts() if mutant else m.PARTS), m


def spread(parts, n=120):
    """Each part's bits spread evenly in log over its span of times. Returns sorted (tau, bits)."""
    pts = []
    for p in parts:
        lo, hi = math.log(p[3]), math.log(p[4])
        pts += [(math.exp(lo + (i + 0.5) / n * (hi - lo)), p[2] / n) for i in range(n)]
    return sorted(pts)


def line_one_bit(pts, delay, budget=1.0):
    """Leave open, from the quickest up, all whose trace after `delay` adds up to under `budget` bits.
    Works in logs, so a trace of 10^(-10^9) is still a number. Returns (the line in s, bits stated, bits open)."""
    logb = math.log(budget); acc = -math.inf; line = 0.0; opened = 0.0
    for tau, bits in pts:
        term = math.log(bits) - delay / tau
        new = max(acc, term) + math.log1p(math.exp(-abs(acc - term))) if acc > -math.inf else term
        if new > logb: break
        acc = new; line = tau; opened += bits
    return line, sum(b for _, b in pts) - opened, opened


def remembered(pts, T):
    """Bits of the body at the read that the body itself still holds after T (each bit a Markov bit)."""
    tot = 0.0
    for tau, bits in pts:
        u = T / tau
        if u > 40: continue
        q = 0.5 * (1 - math.exp(-u)); tot += bits * (1 - (H([q, 1 - q]) if q > 0 else 0.0))
    return tot


DELAYS = [("write 0.03 s (711, largest l, charges)", 0.03), ("write 0.15 s (711, smallest l)", 0.15),
          ("write 4 s (711, light alone)", 4.0), ("write 3.5 min (706, settled, charges)", 210.0),
          ("write 14 min (706, settled, smallest l)", 840.0), ("write 18 h (706, light alone)", 64800.0)]


def body_report(parts=None):
    if parts is None: parts, _ = load_parts()
    pts = spread(parts); out = {"total": sum(b for _, b in pts), "rows": []}
    for lab, d in DELAYS:
        line, stated, opened = line_one_bit(pts, d)
        lo = line_one_bit(pts, d, 1e-9)[1]; hi = line_one_bit(pts, d, 1e9)[1]
        out["rows"].append((lab, d, line, stated, lo, hi, remembered(pts, d)))
    out["flash"] = [(d, line_one_bit(pts, d)[1]) for d in (1e-17, 1e-14, 1e-12, 1e-9, 1e-6, 1e-3)]
    return out


def body_numbers():
    bonds = 2.45e27; hbar = 1.0546e-34; N1 = 2.5e28
    return {"first_change_s": (1.6e-12 / bonds, 3.3e-12 / bonds),
            "log10_trace_water_0.03s": math.log10(1.955e28) - 0.03 / 5e-12 / math.log(10),
            "log10_trace_water_1ns": math.log10(1.955e28) - 1e-9 / 5e-12 / math.log(10),
            "tell_water_within_s": 5e-12 * math.log(1.955e28),
            "tell_superposition_within_s": 1e-13 * math.log(N1),
            "live_share_serial_0.03s": 5e-12 * math.log(1.955e28) / 0.03,
            "flash_energy_J": math.pi * hbar * N1 / (2 * 1e-12)}


# ---------------------------------------------------------------- selftest
def checks(m1=None, gamma=1.0, parts=None):
    c = []; r = m1_report() if m1 is None else m1
    c.append(("M1 det exp(tQ) = exp(t tr Q), not 0", abs(r["det"] / r["det_formula"] - 1) < 1e-6 and r["det"] > 0))
    c.append(("M1 four arrangements keep four different futures at every time tried", r["classes"] == [4] * 4))
    c.append(("M1 a holder of the loose bit tells the two copies apart less as exp(-s/tau), tau = 1/b",
              r["tv_holder"][0] > 0.2 and abs(r["rate_holder"] / r["b"] - 1) < 0.02))
    c.append(("M1 a holder of the README alone tells nothing, at any time (under 1e-12)", r["tv_readme_only"] < 1e-12))
    c.append(("M1 settled = open + forgotten, and open is the slow part's bits (within 0.02)",
              abs(r["H0"] - r["I"] - r["forgot"]) < 1e-9 and abs(r["I"] - r["HS"]) < 0.02 and r["forgot"] > 0.8))
    p_same, rem, allb = clock()
    c.append(("M2 the clock has moved for certain (chance of the same place under 1e-30) ...", p_same < 1e-30))
    c.append(("M2 ... and over 3 of its 8.5 bits are still remembered", rem > 3.0 and abs(allb - 8.49) < 0.01))
    h = heart_report()
    c.append(("M3 each cell by itself may be at any place alike", h["marg_flat"] < 1e-9))
    c.append(("M3 drawn together the cells are in step far more often than drawn apart (over 10 times)",
              h["in_step_joint"] > 10 * h["in_step_apart"] and abs(h["in_step_apart"] - 1 / 36) < 1e-9))
    c.append(("M3 the cells are not independent given the README (over 1 bit shared; apart is off by TV > 0.5)",
              h["I12"] > 1.0 and h["tv"] > 0.5))
    q = qubit(gamma)
    c.append(("M4 a state's phase never goes out exactly (det not 0), and is under 1e-9 after 30 lifetimes",
              q["det_map"] > 0 and q["dist0"] > 0.2 and q["dist_s"] < 1e-9))
    f2, f1, f0 = teleport()
    c.append(("M4 moved over with a pair and 2 bits: exact; with 1 bit or none: not",
              abs(f2 - 1) < 1e-12 and f1 < 0.99 and f0 < 0.99))
    Q = m1_Q(); pi = stationary(Q)
    cq, rank = quantum_readme(Q, pi, 0.004); cq1, _ = quantum_readme(Q, pi, 1.0)
    c.append(("M4 a README in superposition still spans all 4 arrangements (no exact saving) ...", rank == 4))
    c.append(("M4 ... though its entropy lies from the remembered bits up to the settled ones",
              r["I"] - 1e-9 <= cq1 <= r["H0"] + 1e-9 and cq1 < r["I"] + 0.05))
    b = body_report(parts)
    c.append(("BODY the table adds up to the record's 2.5e28 within 10 in 100", abs(b["total"] / 2.5e28 - 1) < 0.1))
    st = [row[3] for row in b["rows"]]
    c.append(("BODY for every delay of the record the open README is 4e25 to 1.6e26 bits",
              all(4e25 < s < 1.6e26 for s in st)))
    c.append(("BODY a budget 1e18 times larger or smaller moves it by under 1.2 times",
              all(1.0 <= row[4] / row[5] < 1.2 for row in b["rows"])))
    c.append(("BODY what the body itself still remembers after the delay is that count, to 2.5 times, and never more",
              all(row[6] <= row[3] < 2.5 * row[6] for row in b["rows"])))
    c.append(("BODY from 3.5 minutes to 18 hours the count moves by under 1.05 times", st[3] / st[5] < 1.05))
    fl = dict(b["flash"])
    c.append(("BODY read and write within 1e-12 s leave nothing open; within 1e-6 s, 98 bits in 100 are open",
              fl[1e-12] > 0.999 * b["total"] and fl[1e-6] < 0.02 * b["total"]))
    return c


def selftest():
    ok = True; base = checks()
    for name, v in base:
        print(("PASS  " if v else "FAIL  ") + name); ok &= v
    K = m1_renewal(); mA = {"det": float(np.linalg.det(K)), "det_formula": 1.0, "classes": [classes(K)] * 4}
    r = m1_report(); r.update(mA)
    for lab, cs in (("A (the loose part drawn afresh each step: exact forgetting)", checks(m1=r)),
                    ("B (a qubit that never loses its phase)", checks(gamma=0.0)),
                    ("C (water given a solid's times)", checks(parts=load_parts(mutant=True)[0]))):
        caught = [n for (n, v), (_, v0) in zip(cs, base) if v0 and not v]
        print(("PASS  " if caught else "FAIL  ") + f"mutant {lab} caught by {len(caught)}: "
              + "; ".join(x[:50] for x in caught))
        ok &= bool(caught)
    print(f"selftest {'OK' if ok else 'FAILED'}: {len(base)} checks, 3 mutants"); return 0 if ok else 1


def main():
    if "--selftest" in sys.argv: sys.exit(selftest())
    r = m1_report()
    print("M1  rates a, b =", r["a"], r["b"], " det exp(tQ) =", f"{r['det']:.6e}", "formula", f"{r['det_formula']:.6e}")
    print("    futures told apart at t = 1e-4, 1e-3, 0.01, 0.02:", r["classes"])
    print("    holder of the loose bit, TV at s = 0, 0.004, 0.008:", ["%.3e" % v for v in r["tv_holder"]],
          " rate %.1f" % r["rate_holder"])
    print("    holder of the README alone, largest difference: %.1e" % r["tv_readme_only"])
    print("    settled %.4f = open %.4f + forgotten %.4f bits (slow part alone %.4f)"
          % (r["H0"], r["I"], r["forgot"], r["HS"]))
    print("M2  clock: chance of the same place %.1e, remembered %.2f of %.2f bits" % clock())
    for kap in (0.0, 0.8, 1.6):
        h = heart_report(kap)
        print("M3  pull %.1f: in step, drawn together %.3f, apart %.3f; TV %.3f; shared %.2f bits; back in step after %d"
              % (kap, h["in_step_joint"], h["in_step_apart"], h["tv"], h["I12"], h["steps_to_recover"]))
    print("M4  qubit:", qubit(), " teleport fidelity with 2, 1, 0 bits: %.6f %.4f %.4f" % teleport())
    Q = m1_Q(); pi = stationary(Q)
    for T in (0.001, 0.004, 1.0):
        print("    README in superposition, delay %g: entropy %.4f qubits, rank %d" % ((T,) + quantum_readme(Q, pi, T)))
    b = body_report()
    print("BODY total %.3e bits" % b["total"])
    print("    delay                                      line s    stated     (budget 1e-9 .. 1e9)   remembered")
    for lab, d, line, st, lo, hi, rem in b["rows"]:
        print("    %-42s %8.1e  %9.2e  (%8.2e .. %8.2e)  %9.2e" % (lab, line, st, lo, hi, rem))
    print("    if read and write were flashes of d s, bits still stated:", ", ".join("%g: %.2e" % x for x in b["flash"]))
    for k, v in body_numbers().items():
        print("    %-28s %s" % (k, v if isinstance(v, tuple) else "%.3g" % v))
    pts = spread([("x", "scale-free", 2.5e28, 1e-12, 1e9, "", "")])
    print("    a thing that changes at every speed (same bits, even in log from 1e-12 to 1e9 s):")
    print("    stated at 0.03 s, 4 s, 3.5 min, 18 h:",
          ", ".join("%.2e" % line_one_bit(pts, d)[1] for d in (0.03, 4.0, 210.0, 64800.0)))
    cu = [("copper", "foreign atoms and faults, cold", 1e20, 1e12, 1e15, "", "")]
    print("    a cold lump (all its labels hold 1e12 s and more): stated at 1e-17 s, 0.03 s, 18 h:",
          ", ".join("%.2e" % line_one_bit(spread(cu), d)[1] for d in (1e-17, 0.03, 64800.0)))


if __name__ == "__main__":
    main()
