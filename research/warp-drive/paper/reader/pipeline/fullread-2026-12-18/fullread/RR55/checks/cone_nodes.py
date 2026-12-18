"""RR55: lem:cone-nodes and the table numbers that sec:cone-residual-proof quotes, recomputed from the printed
coefficients C_ij of 96-tables.md (sec:cone-table-c1, sec:cone-table-c2), in mpmath at 40 digits.

For each seed: G = G1 + F at every node (r_k, x_l) by the formulas of lem:cone-nodes, the row maxima against
the printed eps_k, the checkpoints, the end-node / interior maxima, |G1| and |F| maxima, the sums of
sec:cone-table-constants (R-bar) and sec:cone-table-jumps.
Usage: python3 cone_nodes.py /path/to/96-tables.md
"""
import re
import sys
import mpmath as mp

mp.mp.dps = 40
path = sys.argv[1]
lines = open(path, encoding='utf-8').read().split('\n')


def num(s):
    return mp.mpf(s.replace('−', '-').replace('e+', 'e'))


def parse(start_label, nr):
    i0 = next(i for i, L in enumerate(lines) if '{#' + start_label + '}' in L)
    C = [[None] * 29 for _ in range(nr + 1)]
    pat = re.compile(r'^\s*\(\s*(\d+),\s*(\d+)\)\s+(.*)$')
    for L in lines[i0 + 1:]:
        if L.startswith('####'):
            break
        mt = pat.match(L)
        if not mt:
            continue
        i, j = int(mt.group(1)), int(mt.group(2))
        vals = mt.group(3).split()
        for q, s in enumerate(vals):
            C[i][j + q] = num(s)
    assert all(C[i][j] is not None for i in range(nr + 1) for j in range(29)), start_label
    return C


def v_of(r):
    return 2 * (r - 10) + mp.log(11 * (r - 1) / (9 * (r + 1)))


rs = mp.findroot(lambda r: v_of(r) - mp.mpf(1) / 2, 10.25)
re_ = mp.findroot(lambda r: v_of(r) - mp.mpf(7) / 2, 11.7)
c = (rs + re_) / 2
ell = (re_ - rs) / 2


def H_at(r, x, lam):
    v = v_of(r)
    if v <= mp.mpf(1) / 2 or v >= mp.mpf(7) / 2:
        return mp.mpf(0)
    f = 1 - 1 / r ** 2
    a = mp.pi * (v - mp.mpf(1) / 2) / 3
    sg, kp = mp.sin(a), mp.cos(a)
    phi = lam / 2 * r ** mp.mpf(-1.5) * sg ** 4
    dphi = lam * r ** mp.mpf(-1.5) * sg ** 3 * ((4 * mp.pi / 3) * kp / f - 3 * sg / (4 * r))
    th = v / lam
    dth = (2 / f) / lam
    A = dphi * mp.cos(th) - phi * dth * mp.sin(th)
    B = dphi * mp.sin(th) + phi * dth * mp.cos(th)
    return (1 + x) ** 2 * A ** 2 - (1 - x ** 2) * A * B + (1 - x) ** 2 * B ** 2


def T2(i, k, n):
    if k == 0:
        return mp.mpf(i * i * (i * i - 1)) / 3
    if k == n:
        return (-1) ** i * mp.mpf(i * i * (i * i - 1)) / 3
    psi = k * mp.pi / n
    return (i * mp.cos(psi) * mp.sin(i * psi) - i * i * mp.sin(psi) * mp.cos(i * psi)) / mp.sin(psi) ** 3


def run(name, label, nr, lam, rho, printed_eps):
    C = parse(label, nr)
    n = nr
    xl = [mp.cos(l * mp.pi / 30) for l in range(31)]
    Tj = [[mp.cos(j * l * mp.pi / 30) for j in range(29)] for l in range(31)]
    maxG = []
    maxG1 = maxF = mp.mpf(0)
    cps = {}
    for k in range(n + 1):
        tk = mp.cos(k * mp.pi / n)
        rk = c + ell * tk
        s2 = [sum(C[i][j] * T2(i, k, n) for i in range(nr + 1)) for j in range(29)]
        dk = [sum(C[i][j] * (mp.cos(i * k * mp.pi / n) - (-1) ** i + (-1) ** i * i * i * (1 + tk))
                  for i in range(nr + 1)) for j in range(29)]
        row = mp.mpf(0)
        for l in range(31):
            G1 = (1 + xl[l] ** 2) / ell ** 2 * sum(s2[j] * Tj[l][j] for j in range(29))
            Dk = sum(dk[j] * Tj[l][j] for j in range(29))
            F = mp.mpf(4) / 9 * H_at(rk, xl[l], lam) * (rk + Dk)
            Gv = G1 + F
            row = max(row, abs(Gv))
            maxG1 = max(maxG1, abs(G1))
            maxF = max(maxF, abs(F))
            cps[(k, l)] = (G1, F, Gv)
        maxG.append(row)
    print("==", name)
    bad = []
    margins = []
    for k in range(n + 1):
        ok = maxG[k] <= printed_eps[k]
        margins.append((printed_eps[k] - maxG[k], k))
        # entries are row maxima rounded up to two significant digits
        e = maxG[k]
        ex = mp.floor(mp.log10(e))
        up = mp.ceil(e / 10 ** (ex - 1)) * 10 ** (ex - 1)
        if not ok or abs(up - printed_eps[k]) > printed_eps[k] * mp.mpf('1e-12'):
            bad.append((k, mp.nstr(maxG[k], 8), mp.nstr(printed_eps[k], 3), mp.nstr(up, 3)))
    print("rows whose eps_k is not max|G| rounded up to two digits (k, max, printed, rounded):", bad)
    margins.sort()
    print("smallest margins eps_k - max_l|G|:", [(mp.nstr(m, 4), k) for m, k in margins[:3]])
    print("max |G| at end nodes: k=0 %s, k=n %s" % (mp.nstr(maxG[0], 10), mp.nstr(maxG[n], 10)))
    print("max |G| interior: %s" % mp.nstr(max(maxG[1:n]), 6))
    print("max |G1| %s, max |F| %s" % (mp.nstr(maxG1, 6), mp.nstr(maxF, 6)))
    return C, cps


def read_eps(label, n):
    i0 = next(i for i, L in enumerate(lines) if '{#' + label + '}' in L)
    eps = {}
    for L in lines[i0 + 1:]:
        if L.startswith('####'):
            break
        toks = L.split()
        if len(toks) >= 3 and toks[0].isdigit():
            for q in range(0, len(toks) - 2, 3):
                eps[int(toks[q])] = num(toks[q + 2])
    return [eps[k] for k in range(n + 1)]


for name, lab, labn, nr, lam, rho in (("first seed", "sec:cone-table-c1", "sec:cone-table-n1", 40, mp.mpf(1), mp.mpf(2)),
                                      ("second seed", "sec:cone-table-c2", "sec:cone-table-n2", 64,
                                       1 / mp.sqrt(10), mp.mpf(3) / 2)):
    eps = read_eps(labn, nr)
    C, cps = run(name, lab, nr, lam, rho, eps)
    if nr == 40:
        print("checkpoint k=0,l=3:", [mp.nstr(q, 12) for q in cps[(0, 3)]])
        print("checkpoint k=17,l=30:", [mp.nstr(q, 12) for q in cps[(17, 30)]])
    else:
        print("checkpoint k=64,l=30:", [mp.nstr(q, 12) for q in cps[(64, 30)]])
        print("checkpoint k=32,l=30:", [mp.nstr(q, 12) for q in cps[(32, 30)]])
    # sec:cone-table-constants
    s1 = sum(abs(C[i][j]) * rho ** i for i in range(nr + 1) for j in range(29))
    aj = [(rs if j == 0 else 0) - sum((-1) ** i * C[i][j] for i in range(nr + 1)) for j in range(29)]
    bj = [(1 if j == 0 else 0) - sum((-1) ** (i - 1) * i * i * C[i][j] for i in range(nr + 1)) / ell for j in range(29)]
    sa = sum(abs(q) for q in aj)
    sb = sum(abs(q) for q in bj)
    Rbar = s1 + sa + sb * (ell * (rho + 1 / rho) / 2 + ell)
    print("sum|C| rho^i = %s, sum|a_j| = %s, sum|b_j| = %s, R-bar = %s" % (mp.nstr(s1, 10), mp.nstr(sa, 4),
                                                                            mp.nstr(sb, 4), mp.nstr(Rbar, 10)))
    ds = [sum((-1) ** i * mp.mpf(i * i * (i * i - 1)) / 3 * C[i][j] for i in range(nr + 1)) / ell ** 2 for j in range(29)]
    de = [sum(mp.mpf(i * i * (i * i - 1)) / 3 * C[i][j] for i in range(nr + 1)) / ell ** 2 for j in range(29)]
    print("sum|delta^s| = %s, sum|delta^e| = %s" % (mp.nstr(sum(abs(q) for q in ds), 6), mp.nstr(sum(abs(q) for q in de), 6)))
