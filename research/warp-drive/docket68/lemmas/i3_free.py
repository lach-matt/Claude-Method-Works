#!/usr/bin/env python3
"""i3_free.py -- item 702, brief 5: which of THM-I3's four claims need the island formula, and the longer write.

Bookkeeping of entropies only.  Nothing here reads anything out, and nothing here finds which partner holds a share.

PREMISES, each named where it is used (none is proved here):
  (C)  the count: at time t the hole has at most exp S(t) states of its own, S(t) its area's entropy (row H1, PROVED;
       I1).  Both sides of the dispute grant it ("drawn from an ensemble of e^S_bh states", 2602.06543, READ).
  (U+) quantum mechanics for the face TOGETHER WITH what it radiates: one state, evolving unitarily.  It is QB's
       hypothesis H3 widened from the interior to the face and its glow.  QB does not prove it.
  (F)  the glow has observables of its own that commute with what stays (the radiation's algebra, without the
       Hamiltonian).  Reading A (islands) takes it; reading B (information always outside) grants it for that
       algebra only, and denies it for the full outside (2002.02448, 2602.06543, 2606.09346, READ).
  (X)  nothing crosses to position 2 after the release (CLOSEs, PROVED; FACE2s, on QB; both on RL too since 722).
  (T)  typicality: the hole stirs what it holds before it radiates (Page's premise).  Used only where marked.
  (P)  the glow that leaves during the write is paired with the hole (I3-PROOF P4, i3_info I4).

COMPUTED (exact unless marked):
  F0 (read) M's words, 542.
  F1 (computed, exact; numerical check) claim 1 from (C), (F) alone: an entropy never exceeds the logarithm of the
     number of states; and with (U+) the envelope S_hole <= min(S(t), S_mix + S_coarse_out(t)) (Araki-Lieb).
  F2 (computed, exact) claim 4 from (C), (F), (U+), (X): at the end the outside's entropy lies within the end's 176
     bits of what the whole started with, S_mix; a pure start is not needed.
  F3 (computed, exact) claim 3, the part without islands: the deadline.  The envelope's two branches cross at
     S = q/(1+q) S0; for the record's q = 4/3 that is 4/7, at 0.5258 (small end) and 0.5680 (large end) of the life;
     with the hole full at the release (P) the deadline is the release.  The gap coarse - fine >= (7/3)(S0 - S).
     One life at fixed size sends out exactly the hole's own entropy: (4/3)(1/2)(3/2) = 1.
  F4 (read from i3_info) claim 2 and the curve's exact shape: island only.  On reading B the full outside's entropy
     is flat.
  F5 (computed) the magnetic charge.  A hole with P charges can't be smaller than 155.3 P^2 bits (pi/(4 alpha) nats,
     the four-dimensional law; mouth_charge Q3's figure).  One charge: 155 bits, under the end's 176.  25,000: 9.7e10.
     The deadline with glow along the lines (ratio 2) and E falling in a straight line: 0.237, as ROWS-676 has it;
     the four corners between no charge and that: 0.526, 0.418, 0.311, 0.237.
  F6 (computed; numerical, exact state vectors of up to 20 qubits) the longer write at fixed size.  A README of N
     bits in a hole of N bits, glow G bits paired with the hole.  THEOREM (Holevo, from (C) and (P)): the inside
     alone tells at most N - G bits.  With (T): inside alone N max(0, 1 - x), glow alone N clip(x - 1, 0, 1), the
     rest held jointly, x the glow in units of the hole's entropy, x = L lives to 2 parts in 1e4.  Three orders
     simulated: README first, README last, README fed steadily.  The simulated figures sit within a bit of the
     large-N ones for 'first'; for the other two orders the last bits in lag by a bit or two, which is not N.
     F6d: with room for twice (the README's N bits beside N bits that pair with the glow), stirred together:
     inside alone N for x <= 1, then N (2 - x), nothing from x = 2.

ASSUMED: the premises above; the record's figures (i3_info: S0, the life, the end's bits).
Imports lemmas/i3_info.py by path (read only).  numpy.
python3 i3_free.py [--selftest | --mutants]
"""
import contextlib
import importlib.util
import io
import math
import os
import sys
from fractions import Fraction

os.environ.setdefault("OMP_NUM_THREADS", "2")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402

D68 = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RULINGS = os.path.join(D68, "M-RULINGS-2026-10-03.md")
WORDS = "add lemmas to close these gaps. nothing gets narrowed, only expanded to complete the statement"
MUT = {}
ALPHA = 1 / 137.035999
LN2 = math.log(2)


def _i3():
    spec = importlib.util.spec_from_file_location("i3_info_ro", os.path.join(D68, "lemmas", "i3_info.py"))
    mod = importlib.util.module_from_spec(spec)
    sys.modules["i3_info_ro"] = mod
    with contextlib.redirect_stdout(io.StringIO()):
        spec.loader.exec_module(mod)
        return mod.compute()


def ent(mat):
    """von Neumann entropy in bits of the state whose amplitudes are mat (rows: the rest, columns: the part)."""
    s = np.linalg.svd(mat, compute_uv=False) ** 2
    s = s[s > 1e-14]
    s = s / s.sum()
    return float(-(s * np.log2(s)).sum())


def rho_ent(rho):
    w = np.linalg.eigvalsh(rho)
    w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


# ---------------------------------------------------------------- F1: claim 1 and the envelope
def bound_checks(rng):
    """Random mixed states on A x B: S(A) <= log dim A, and |S(A) - S(B)| <= S(AB) <= S(A) + S(B)."""
    ok = True
    for _ in range(40):
        da, db, dc = rng.integers(2, 6), rng.integers(2, 6), rng.integers(1, 5)
        v = rng.normal(size=(da, db, dc)) + 1j * rng.normal(size=(da, db, dc))
        v /= np.linalg.norm(v)
        ra = np.einsum("abc,xbc->ax", v, v.conj())
        rb = np.einsum("abc,ayc->by", v, v.conj())
        rab = np.einsum("abc,xyc->abxy", v, v.conj()).reshape(da * db, da * db)
        sa, sb, sab = rho_ent(ra), rho_ent(rb), rho_ent(rab)
        cap = math.log2(da) if not MUT.get("cap") else math.log2(da) - 1.0     # the mutant: one bit fewer
        ok &= sa <= cap + 1e-9 and abs(sa - sb) <= sab + 1e-9 and sab <= sa + sb + 1e-9
    return bool(ok)


# ---------------------------------------------------------------- F3: the deadline
def deadline(q, a):
    """Envelope branches S and q (S0 - S) cross at s = q/(1+q); with S = S0 (1 - t/tau)^a, at t/tau below."""
    s = q / (1 + q)
    return s, 1 - s ** (1 / a)


# ---------------------------------------------------------------- F6: the write at fixed size
class Hole:
    """Exact state of reference R, glow B and hole H.  psi[r, b, h]."""

    def __init__(self, n, rng):
        self.n, self.rng, self.k, self.m = n, rng, 0, 0
        self.psi = np.zeros((1, 1, 2 ** n), dtype=complex)
        self.psi[0, 0, 0] = 1.0                                   # the hole formed from a pure state
        self.nh = n

    def haar(self, d):
        if MUT.get("nostir"):                                     # the mutant: the hole does not stir
            return np.eye(d)
        z = (self.rng.normal(size=(d, d)) + 1j * self.rng.normal(size=(d, d))) / math.sqrt(2)
        qm, r = np.linalg.qr(z)
        return qm * (np.diag(r) / np.abs(np.diag(r)))

    def feed(self, readme):
        dr, db, dh = self.psi.shape
        if readme:                                                # one README bit, tied to its reference bit
            new = np.zeros((2 * dr, db, 2 * dh), dtype=complex)
            for a in (0, 1):
                new[a::2, :, a::2] = self.psi / math.sqrt(2)
            self.k += 1
        else:                                                     # one bit of the feed in a fixed pure state
            new = np.zeros((dr, db, 2 * dh), dtype=complex)
            new[:, :, 0::2] = self.psi
        self.psi = new
        self.nh += 1

    def stir(self):
        d = self.psi.shape[2]
        self.psi = self.psi @ self.haar(d).T

    def emit(self):
        dr, db, dh = self.psi.shape
        p = self.psi.reshape(dr, db, dh // 2, 2).transpose(0, 1, 3, 2)
        self.psi = np.ascontiguousarray(p).reshape(dr, 2 * db, dh // 2)
        self.nh -= 1
        self.m += 1

    def step(self, readme):
        self.feed(readme); self.stir(); self.emit()

    def measures(self):
        dr, db, dh = self.psi.shape
        s_h = ent(self.psi.reshape(dr * db, dh))
        s_b = ent(self.psi.transpose(0, 2, 1).reshape(dr * dh, db))
        g = 0.0
        for r in range(dr):                                       # the hole's pairing with the glow, README given
            p = float(np.linalg.norm(self.psi[r]) ** 2)
            g += p * ent(self.psi[r])
        sign = -1.0 if MUT.get("holevo") else 1.0                 # the mutant: the Holevo difference turned
        return dict(inside=sign * (s_h - g), glow=s_b - g, pair=g, s_h=s_h,
                    q_in=(self.k + s_h - s_b) / 2, q_out=(self.k + s_b - s_h) / 2)


def run(order, n, x, seed):
    """order 'first': the hole forms round the README, then x n bits of glow.  'last': x n bits of glow on a pure
    feed, then the README, bit for bit.  'steady': the README spread evenly over x n bits of glow (x >= 1)."""
    rng = np.random.default_rng(seed)
    h = Hole(n, rng)
    glow = int(round(x * n))
    if order == "first":
        h.psi = np.ones((1, 1, 1), dtype=complex); h.nh = 0
        for _ in range(n):
            h.feed(True)
        h.stir()
        for _ in range(glow):
            h.step(False)
    elif order == "last":
        for _ in range(glow):
            h.step(False)
        for _ in range(n):
            h.step(True)
    else:
        marks = {int(round((i + 1) * glow / n)) - 1 for i in range(n)}
        for i in range(glow):
            h.step(i in marks)
    return h.measures()


def run_room(n, x, seed):
    """A hole with room for twice: the README's n bits and n bits of pure filling, stirred, then x n bits of glow."""
    h = Hole(n, np.random.default_rng(seed))                      # n bits of filling
    for _ in range(n):
        h.feed(True)
    h.stir()
    for _ in range(int(round(x * n))):
        h.step(False)
    return h.measures()


def room_table(n=4, seeds=(21, 22)):
    out = []
    for x in (0.5, 1.0, 1.5, 2.0):
        ms = [run_room(n, x, s) for s in seeds]
        out.append((x, sum(m["inside"] for m in ms) / len(ms), n - max(0.0, x * n - n)))
    return out


def predicted(order, n, x):
    """With (C), (U+), (F), (T).  G = the glow after the README is in, plus what the hole was paired with before."""
    if order == "first":
        g = x * n
    elif order == "last":
        g = min(1.0, x) * n + n
    else:
        g = x * n
    return dict(inside=max(0.0, n - g), glow=min(n, max(0.0, g - n)), q_in=max(0.0, n - g / 2))


NQ = 5                                                            # bits in the simulated README and hole


def write_table(n=NQ, seeds=(11, 12, 13)):
    rows = []
    cases = [("first", x) for x in (0.0, 0.4, 1.0, 1.6, 2.0)] + [("last", x) for x in (0.4, 1.0)] + \
            [("steady", x) for x in (1.0, 2.0)]
    for order, x in cases:
        ms = [run(order, n, x, s) for s in seeds]
        avg = {k: sum(m[k] for m in ms) / len(ms) for k in ms[0]}
        rows.append((order, x, avg, predicted(order, n, x)))
    return rows


def compute():
    rng = np.random.default_rng(702)
    txt = open(RULINGS, encoding="utf-8").read()
    o = _i3()
    S0, S_end = o["S0"], o["S_end"]
    q = 4 / 3 if not MUT.get("ratio1") else 1.0                   # the mutant: glow with no gain of entropy
    s_star, t_small = deadline(q, 0.75)
    _, t_large = deadline(q, 2 / 3)
    corners = {(a, qq): deadline(qq, a)[1] for a in (0.75, 1.5) for qq in (4 / 3, 2.0)}
    # one life at fixed size: energy P0 tau = E0/2 (i3_info I1); E0/T = (3/2) S0 in five dimensions; glow q E/T
    per_life = Fraction(4, 3) * Fraction(1, 2) * Fraction(3, 2)
    gap = [(S0 + q * (S0 - s * S0) - s * S0) / (S0 - s * S0) for s in (0.9, 0.5, 0.1)]
    ext_nats = math.pi / (4 * ALPHA) if not MUT.get("alpha") else math.pi * ALPHA / 4   # the mutant: alpha upside down
    ext_bits = ext_nats / LN2
    return dict(words=WORDS in txt, bounds=bound_checks(rng), S0=S0, S_end=S_end, end_bits=o["end_bits"],
                excess=o["excess"], s_star=s_star, t_small=t_small, t_large=t_large, corners=corners, gap=gap,
                rec_tp=o["tp"], rec_large=float(o["large"]["t_p"]), off_hor=o["off_hor"], scr=o["scr"][1],
                ext_bits=ext_bits, body_bits=ext_bits * 25000 ** 2, table=write_table(), room=room_table(),
                life=o["life"], write_pure=o["write_pure"], per_life=per_life)


def checks(o):
    tol = 1.0     # bits of 5: at a corner the offsets are 0.6 to 0.9 bits and don't grow with N (tried 3, 4, 5)
    tab = o["table"]
    sim = all(abs(a[k] - p[k]) <= tol for od, _, a, p in tab if od == "first" for k in ("inside", "glow", "q_in"))
    holevo = all(a["inside"] <= NQ - a["pair"] + 1e-9 and a["inside"] >= -1e-9 for _, _, a, _ in tab)
    first = [a["inside"] for od, _, a, _ in tab if od == "first"]
    return {"F0": o["words"],
            "F1": o["bounds"],
            "F2": abs(o["end_bits"] - 175.97) < 0.01 and 1.5e13 < o["excess"] < 1.6e13,
            "F3": abs(o["s_star"] - 4 / 7) < 1e-12 and abs(o["t_small"] - o["rec_tp"]) < 1e-9
            and abs(o["t_large"] - o["rec_large"]) < 1e-9 and all(abs(g - 7 / 3) < 1e-9 for g in o["gap"])
            and o["per_life"] == 1,
            "F4": abs(o["off_hor"] - 9.72e-17) < 1e-18 and abs(o["scr"] - 35.18) < 0.01,
            "F5": abs(o["ext_bits"] - 155.3) < 0.1 and abs(o["body_bits"] / 9.7e10 - 1) < 0.01
            and abs(o["corners"][(1.5, 2.0)] - 0.237) < 5e-4 and o["ext_bits"] < o["end_bits"],
            "F6a": holevo,
            "F6b": sim,
            "F6c": first[0] > NQ - 0.01 and first[2] < tol
            and all(a["inside"] < tol for od, x, a, _ in tab if od != "first" and x >= 1)
            and all(a["inside"] < NQ - 1 for od, x, a, _ in tab if x > 0),
            "F6d": all(abs(a - p) <= tol for _, a, p in o["room"]) and o["room"][0][1] > 3.5}


def report(o=None):
    o = o or compute()
    ck = checks(o)
    print("F0 M's words (542): %s" % o["words"])
    print("F1 entropy <= log(states), and Araki-Lieb, on 40 random states: %s" % o["bounds"])
    print("F2 the end: %.2f bits; without any return of information it would owe %.3g times that"
          % (o["end_bits"], o["excess"]))
    print("F3 the deadline: S = %.4f S0; %.4f of the life (small end), %.4f (large end); gap/(S0 - S) = %.4f"
          % (o["s_star"], o["t_small"], o["t_large"], o["gap"][0]))
    print("F4 island only: the surface %.2e r_h inside the event horizon, %.1f r_h back" % (o["off_hor"], o["scr"]))
    print("F5 a hole with P charges holds at least %.1f P^2 bits: one charge %.0f, 25,000 charges %.2e; deadline's "
          "corners %s" % (o["ext_bits"], o["ext_bits"], o["body_bits"],
                          ", ".join("%.3f" % v for v in o["corners"].values())))
    print("F6 the write at fixed size, N = %d bits in a hole of %d (bits; simulated | large N):" % (NQ, NQ))
    print("   order    glow/S0  pairing  inside alone   glow alone    tied to inside (q)")
    for od, x, a, p in o["table"]:
        print("   %-7s  %4.1f     %5.2f    %5.2f | %4.1f   %5.2f | %4.1f  %5.2f | %4.1f"
              % (od, x, a["pair"], a["inside"], p["inside"], a["glow"], p["glow"], a["q_in"], p["q_in"]))
    print("   lives of write -> of N inside alone | in the glow alone:  " + "; ".join(
        "%.4g -> %.3f | %.3f" % (L, max(0, 1 - L), min(1, max(0, L - 1))) for L in (0.25, 0.5, 1.006, 2.4, 3.2, 20)))
    print("   with room for twice (N = 4 in a hole of 8, README first): glow/S0 -> inside alone (sim | large N):  "
          + "; ".join("%.1f -> %.2f | %.1f" % r for r in o["room"]))
    for k, v in ck.items():
        print(k, bool(v))
    return ck


def selftest(quiet=False):
    with contextlib.redirect_stdout(io.StringIO()) if quiet else contextlib.nullcontext():
        ck = report()
    ok = all(ck.values())
    if not quiet:
        print("selftest: %s" % ("PASS" if ok else "FAIL"))
    return ok


MUTANTS = {"cap": "the hole given one bit fewer than its count (F1)",
           "ratio1": "glow carrying only the hole's own entropy, ratio 1 for 4/3 (F3)",
           "alpha": "the fine-structure constant upside down in the charged hole's least entropy (F5)",
           "nostir": "a hole that does not stir what it holds (F6b, F6c, F6d)",
           "holevo": "the Holevo difference with its sign turned (F6a)"}


def mutants():
    caught = 0
    for m, what in MUTANTS.items():
        MUT.clear(); MUT[m] = True
        try:
            ok = selftest(quiet=True)
        except Exception:
            ok = False
        caught += not ok
        print("mutant %-7s %s  (%s)" % (m, "caught" if not ok else "MISSED", what))
    MUT.clear()
    print("%d/%d caught" % (caught, len(MUTANTS)))
    return caught == len(MUTANTS)


if __name__ == "__main__":
    if "--selftest" in sys.argv:
        sys.exit(0 if selftest() else 1)
    if "--mutants" in sys.argv:
        sys.exit(0 if mutants() else 1)
    report()
