#!/usr/bin/env python3
"""Second reader of FORETOLD-1021: own sums on what laws foretell of a body's README and on what two places share by the law of the
bulk's fields. Amounts and counts only.   python3 check_foretold.py --selftest | --mutants | --words     reads only; one thread"""
import os, sys, math
sys.dont_write_bytecode = True
for _v in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS"): os.environ[_v] = "1"
import numpy as np
from scipy.linalg import eigh_tridiagonal
HERE = os.path.dirname(os.path.abspath(__file__)); D68 = os.environ.get("DOCKET68", "/home/user/Claude-Method-Works/research/warp-drive/docket68")
PI, L2, R = math.pi, math.log(2), 8.314462618
JB = R * L2                                          # J/(mol K) for one bit a molecule
WATER, REST, N702, N939, N939X = 1.4e27, 5.8e27 - 3.3 * 1.4e27, 2.5e28, 1.4e28, 1.39e28      # record: BITS-702, CODE-939, TABLE-998
ELL, RH, LP = (.667e-9, 10.607e-6), (8.5e-18, 2.1e-16), 1.616255e-35
PAIRS, ROOM = 2.0e28, .07                            # full pairs asked for (1010); a body's room, m3
KAP = 1.31e-3                                        # READ 0905.2562, table 2, p. 35: nats in common, one kind, four directions of space
GRAV = 5                                             # gravity's weightless kinds in five directions
MUT, OUT = "", {}
m = lambda k: MUT == k
near = lambda a, b, t=.02: abs(a - b) <= t * abs(b)
GAP = [(math.sqrt(2) - 1) * l for l in ELL]          # n at half our gravity on an even bend (BEND), as light counts the way


def k01():
    """where one starts decides how much is 'foretold': from no law at all, from 702's code"""
    n, j = 6.83e27, 7.95e27; ln = math.log
    net = (2 * j * ln(n) - j * ln(2 * j) + j - (n * ln(n) - n if not m("k01") else 0)) / L2; names = 1.42 * n
    top = net + names; OUT["top"] = top; a, b = 1 - N939 / top, 1 - N939 / N702
    return near(top, 1.25e29) and near(a, .888) and near(b, .44), "with no law %.2e bits at least; foretold by 939's code %.0f in 100 of that, %.0f in 100 of 702's 2.5e28; as pairs %.1e, 3.5e28" % (top, 100 * a, 100 * b, 1.41 * top)


def k02():
    """water's disorder over ice: as measured (recalled) and in the figure the page read, which is simulated water"""
    own = .81550 * 4.184; c = 75.3 - 39.0; melt = 6007 / 273.15
    at279 = melt + c * math.log(279 / 273.15); body = (melt + own + c * math.log(310.15 / 273.15)) / JB; sim = (20.5 + own + c * math.log(310.15 / 279)) / JB
    if m("k02"): at279 = 20.5
    lies = [(x + own) / JB for x in (5.0, 7.7)]; OUT["w"] = body, sim, lies
    return near(at279, 22.8) and near(body, 5.2) and near(sim, 4.8), \
        "at 279 K measured %.1f J/(mol K), simulated 20.5; at a body's warmth %.1f against %.1f bits; of the simulated excess the source calls %.0f to %.0f in 100 lying, the rest shaking: %.1f to %.1f bits with ice's own" % (at279, body, sim, 100 * 5 / 20.5, 100 * 7.7 / 20.5, *lies)


def k03():
    """a body's floor by each split, and what a law could foretell at most"""
    w, s, l = OUT.get("w") or (k02() and OUT["w"]); f = lambda x: x * WATER + (REST if not m("k03") else 0)
    rows = [f(l[0]), f(l[1]), f(3.3), f(w), f(5.8)]; OUT["floor"] = rows
    return near(rows[2], 5.8e27) and 3.1e27 < rows[0] < rows[1] < 4e27 and near(rows[3], 8.5e27) and near(rows[4], 9.3e27), \
        "lying alone, that source %.1e to %.1e; settled, 939 %.1e; measured over ice %.1e; as it stands, 939's top %.1e (1.0e28 told); pairs %.1e to %.1e" % (*rows, 1.41 * rows[0], 1.41 * 1e28)


def k04():
    """all of warmth's disorder in a body, and how much of it is motion, which n settles (719)"""
    w = (69.95 + 75.3 * math.log(310.15 / 298.15)) / JB; dry = (14e3 * 1.9 + 11e3 * 1.3 + 3e3 * .6) / (1.380649e-23 * L2)     # fat, protein, bone: J/(g K), recalled
    al = w * WATER + (dry if not m("k04") else 0); mot = al - 1.0e28, al - 5.8e27
    return near(w, 12.65, .005) and near(al, 2.2e28, .03) and 1.1e28 < mot[0] < mot[1] < 1.75e28, "water %.1f bits each; a body %.1e; motion %.1e to %.1e (record 1.7e28)" % (w, al, *mot)


def k05():
    """a code made for other odds: the price at n, by heat capacity; exact on a ring of ties"""
    n = 8; s = np.array([[1 - 2 * (k >> i & 1) for i in range(n)] for k in range(1 << n)]); E = -.6 * np.sum(s * np.roll(s, 1, 1), 1)
    def p(b): w = np.exp(-b * (E - E.min())); return w / w.sum()
    ex = lambda r: float(p(1) @ np.log(p(1) / p(r)))
    bs = np.linspace(1, 1.3, 301); mean = np.array([p(b) @ E for b in bs]); byheat = np.trapezoid(mean[0] - mean, bs)            # the distance is the sum of the heat on the way
    C = 36.3 / R; D = lambda r: C * (r - 1 - math.log(r)) / L2 * WATER if not m("k05") else C * (r - 1) ** 1 / L2 * WATER
    out = [D(r) for r in (1.016, 1.2, 1.3, 2.5)]
    return near(ex(1.3), byheat, 1e-3) and near(out[0], 1.1e24, .05) and near(out[1], 1.56e26, .03) and near(out[3], 5.1e27, .05), \
        "ring: %.5f and %.5f nats; ties stronger against warmth by 1.016, 1.2, 1.3, 2.5: %.1e, %.1e, %.1e, %.1e bits a body; with the book sent: 31,000" % (ex(1.3), byheat, *out)


def nats(X, P):
    L = np.linalg.cholesky(X); v = np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ P @ L), .25)); a, b = v + .5, np.maximum(v - .5, 1e-300); return float(np.sum(a * np.log(a) - b * np.log(b)))


def both(X, P, a):
    """in common, and the sharper mark for full pairs, nats"""
    I = nats(X[:a, :a], P[:a, :a]) + nats(X[a:, a:], P[a:, a:]) - nats(X, P); s = np.r_[np.ones(a), -np.ones(len(X) - a)]; L = np.linalg.cholesky(X)
    v = np.sqrt(np.maximum(np.linalg.eigvalsh(L.T @ (P * s[:, None] * s) @ L), 1e-30)); return I, float(np.sum(np.maximum(0, -np.log(2 * v))))


def strip(x, g, tau=0.):
    """a wave with x = weight x gap, g sites apart; tau = warmth x gap"""
    mu = x / g; q = min(int(4.5 * g / max(x, .35)) + 8, 220); M = 1 << 13; k = 2 * PI * np.arange(M) / M; w = np.sqrt(mu * mu + 4 * np.sin(k / 2) ** 2)
    c = 1 / np.tanh(w * g / (2 * tau)) if tau > 0 else 1.; n = 2 * q + g; cx, cp = np.fft.ifft(c / (2 * w)).real[:n], np.fft.ifft(c * w / 2).real[:n]
    i = np.r_[np.arange(q), np.arange(q + g, n)]; d = abs(i[:, None] - i); return both(cx[d], cp[d], q)


XS = np.r_[np.linspace(.1, 1, 7)[:-1], np.linspace(1, 7, 16)]
def kap(g, tau=0.):
    r = np.array([strip(x, g, tau) for x in XS]); return [np.trapezoid(XS ** (2 if not m("k06") else 1) * r[:, j], XS) / (2 * PI ** 2) for j in (0, 1)]


def k06():
    """two halves of space with a gap, own lattice: print's number, and the sharper mark for pairs"""
    a, b = kap(8), kap(20); ext = [b[j] - (a[j] - b[j]) * 8 / 12 for j in (0, 1)]; q = ext[1] / ext[0]; OUT["q"] = q
    return near(ext[0], KAP, .015) and .42 < q < .48, "%.3e nats in common (print 1.31e-3); pairs at most %.2f of it (record 0.43), not 0.50" % (ext[0], q)


def bits(k=GRAV): return k * KAP / L2


def k07():
    """gravity's five kinds alone: the room that holds 2.0e28 pairs, any ell in gaps; n at half our gravity; near neighbours"""
    c = bits() / 2 if not m("k07") else bits(8) / 2; wide = (PAIRS / c) ** (1 / 3); room = [PAIRS * g ** 3 / c for g in GAP]; sharp = [PAIRS * g ** 3 / (.44 * bits()) for g in GAP]
    d = (c * ROOM / PAIRS) ** (1 / 3); weak = [1 - (1 + d / l) ** -2 for l in ELL]; OUT["room"] = room
    return near(bits(), .00945) and near(wide, 1.62e10) and near(room[0], 89) and near(room[1], 3.6e14) and near(d, 2.55e-11), \
        "%.5f bits for a room of gap cubed; 2.0e28 need a room %.2e gaps wide, whatever ell; half our gravity: %.0f; %.1e m3 (%.0f km wide), by the sharper mark %.0f; %.1e; in a body's room within %.1e m, %.1f in 100; %.1e under ours; the page's eight kinds: %.0f; %.1e" % (
            bits(), wide, *room, room[1] ** (1 / 3) / 1e3, *sharp, d, 100 * weak[0], weak[1], *(r * 5 / 8 for r in room))


def k08():
    """the record's magnetism of the bulk has only heavy waves, 2e-20 m: across such a gap it shares nothing"""
    a, b = strip(3, 30)[0], strip(4, 30)[0]; fall = math.log(a / b); xs = [g / 2e-20 for g in GAP]; OUT["fall"] = fall
    if m("k08"): xs = [1e-3] * 2
    return 1.8 < fall < 2.5 and min(xs) > 1e10 and 1.2 * RH[0] / 2e-20 > 500, "each wave length of gap takes e^-%.2f (rule: 2 and a bit); the gaps are %.0e; %.0e such lengths, even 1.2 r is %.0f: nothing" % (fall, *xs, 1.2 * RH[0] / 2e-20)


def k09():
    """in the width of the README's hole: n's plane right beside ours, and n at half our gravity"""
    V = 4 * PI / 3; top = bits() * V / 1.2 ** 3; half = [bits() * V * (r / g) ** 3 for r, g in zip(RH, GAP)]
    if m("k09"): half = [top, top]
    short = PAIRS / (top / 2); OUT["hole"] = top, half, short
    return near(top, .0229) and near(half[0], 1.15e-24, .05) and near(half[1], 4.3e-33, .05) and near(short, 1.75e30), \
        "1.2 r apart %.3f bits in common, at most %.3f pairs, %.1e times too few; half our gravity %.0e; %.0e bits" % (top, top / 2, short, *half)


def k10():
    """the even bend against a level depth: how much two halves have in common, at 0.41 and at 2.16 ell"""
    out = []
    for d, h, L in ((math.sqrt(2) - 1, .03, 9), (10 ** .5 - 1, .07, 21)):
        n = int(2 * L / h) | 1; z = (np.arange(n) - n // 2) * h; p = (np.abs(z) + 1) ** -1.5; V = np.zeros(n); V[1:-1] = (p[2:] - 2 * p[1:-1] + p[:-2]) / h ** 2 / p[1:-1]; V[0], V[-1] = V[1], V[-2]
        A, B = np.where((z <= 1e-9) & (z > -3 * d - 1))[0], np.where((z >= d - 1e-9) & (z < 4 * d + 1))[0]; W = np.r_[A, B]; ks = np.geomspace(.06, 6, 15) / d; res = []
        for pot in (V if not m("k10") else 0 * V, 0 * V):
            lam, U = eigh_tridiagonal(2 / h ** 2 + pot, -np.ones(n - 1) / h ** 2); u = U[W]; r = []
            for k in ks:
                e = np.sqrt(np.maximum(lam, 0) + k * k); r.append(both((u / (2 * e)) @ u.T, (u * (e / 2)) @ u.T, len(A))[0])
            res.append(np.trapezoid(ks ** 3 * np.array(r), np.log(ks)))
        out.append(res[0] / res[1])
    return 1.2 < out[0] < 1.45 and .7 < out[1] < .9, "%.2f times at half our gravity, %.2f at a tenth (gap 2.2 ell)" % tuple(out)


def k11():
    """a warm bulk: how cold it has to be for the pairs to be there"""
    base = kap(10)[1]; r = {t: kap(10, t)[1] / base for t in (.1, .23, .7)}; C = 2.289885e-3; T = [.23 * C / g for g in GAP] if not m("k11") else [1, 1]
    return r[.1] > .9 and .4 < r[.23] < .6 and r[.7] < 1e-6 and near(T[0], 1.9e6, .03) and near(T[1], 120, .03), "pairs' mark at warmth x gap 0.1, 0.23, 0.7: %.2f, %.2f, %.0e of the cold one; half is left at %.1e K; %.0f K" % (*r.values(), *T)


def k12():
    """the third sense, 718 and 719: the README as odds, position n draws; the amounts if n drew the loose parts too"""
    loose = 4.4e25, 7.6e25; p = [1.41 * x for x in loose]; less = [PAIRS / x for x in p] if not m("k12") else [1, 1]
    r = [(x / N939) ** (1 / 3) for x in loose]
    return near(p[0], 6.2e25) and near(p[1], 1.07e26) and near(less[1], 187, .02) and near(less[0], 322, .02), "%.1e to %.1e pairs in place of 2.0e28, %.0f to %.0f times fewer; the hole %.2f to %.2f as wide" % (*p, less[1], less[0], *r)


def k13():
    """the counter-case to 'no law of motion gets under it': a simple beginning of the whole; and why quanta shut it"""
    r = np.random.default_rng(13); n = 12; part = []
    for a in (2, 4):
        v = r.normal(size=1 << n) + 1j * r.normal(size=1 << n); v /= np.linalg.norm(v); M = v.reshape(1 << a, -1); q = np.linalg.svd(M, compute_uv=False) ** 2; part.append(float(-(q * np.log2(q)).sum()))
    if m("k13"): part = [0, 0]
    start = 0; step = lambda x: (5 * x + 3) % 4096; seen = set(); x = start
    for _ in range(4096): x = step(x); seen.add(x)
    return len(seen) == 4096 and part[0] > 1.99 and part[1] > 3.9, "a law with no chance in it, told its start: each later moment nought bits; by quanta a whole of 12 in one known state leaves a part of 2 open by %.3f, of 4 by %.3f bits" % tuple(part)


def k14():
    """what the page's own split says of the number in PAIRS, and its 'hardly under 1e28'"""
    lo, hi = 1.41 * (1.46 * WATER + REST), 1.41 * 1.0e28; now = 1.41 * N939X
    if m("k14"): lo = 1.1e28
    return near(now, 2.0e28, .03) and lo < .5e28 and 1.3e28 < hi < 1.5e28, "asked now %.2e; were all foretold that can be: %.1e to %.1e; settled lies %.1e; so 'hardly under 1e28' isn't shown" % (now, lo, hi, 1.41 * 5.8e27)


CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14]


def words():
    print("the changes of words have been carried (CHECK-FORETOLD-1021.tsv); --words belongs to the page as first written")
    return True


def words_first():
    """each exact old text of the .tsv stands once in its file (kinds: page, register, record), and the lines of the check page"""
    base = os.path.dirname(HERE); bad = n = 0; rows = [l.split("\t") for l in open(os.path.join(base, "CHECK-FORETOLD-1021.tsv"), encoding="utf-8").read().rstrip("\n").split("\n")][1:]
    author = os.environ.get("AUTHOR", "/tmp/claude-0/s/274122499401/scratchpad/r1013/F")
    for r in rows:
        assert len(r) == 6, r
        f = os.path.join(author if r[1].startswith(("FORETOLD", "lemmas/")) else D68, r[1]); txt = open(f, encoding="utf-8").read(); n += 1; c = txt.count(r[2])
        if c != 1 or (r[3] != "–" and r[3] in txt and r[4] != "drop"): bad += 1; print("  row %s, %s: stands %d times: %s" % (r[0], r[1], c, r[2][:80]))
    t = open(os.path.join(base, "CHECK-FORETOLD-1021.md"), encoding="utf-8").read().rstrip("\n").split("\n"); free = [l for l in t if not l.startswith("|")]; long_ = [i for i, l in enumerate(t, 1) if len(l) > 121 and not l.startswith("|")]
    last = "\n".join(t).split("**For M, in plain words.**")[-1]
    print("%d texts, %d wrong; %d lines outside tables; too long %s; last paragraph %d words, question marks %d" % (n, bad, len(free), long_, len(last.split()), last.count("?")))
    return not bad and not long_ and len(free) <= 110 and len(last.split()) <= 130 and "?" not in last


def main():
    global MUT
    a = sys.argv[1] if len(sys.argv) > 1 else "--selftest"
    if a == "--words": sys.exit(not words())
    if a == "--mutants":
        c = 0
        for f in CHECKS:
            MUT = f.__name__; OUT.clear()
            try: ok = f()[0]
            except Exception: ok = False
            c += not ok; print(f.__name__, "caught" if not ok else "MISSED")
        print("%d of %d broken copies caught" % (c, len(CHECKS))); sys.exit(c != len(CHECKS))
    good = 0
    for f in CHECKS: ok, say = f(); good += bool(ok); print("%s %s  %s\n      %s" % (f.__name__, "ok  " if ok else "FAIL", f.__doc__, say))
    print("%d of %d" % (good, len(CHECKS))); sys.exit(good != len(CHECKS))


if __name__ == "__main__": main()
