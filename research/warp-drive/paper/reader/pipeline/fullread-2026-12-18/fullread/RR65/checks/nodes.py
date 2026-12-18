"""Recompute the node tables sec:cone-table-n1 / n2 (96-tables.md 4797-4859) from the printed
coefficients and the definitions of 87-ten-l5.md (eq:cone-v, eq:cone-data, eq:cone-w, def:cone-approximant,
eq:cone-g), in arb ball arithmetic (rigorous enclosures).

G(r,x) = (1+x^2) l^-2 d_t^2 S + (4/9) H(r,x) R_app(r,x); R_app = S + a(x) + b(x)(r - r_s) on [r_s, r_e].
T_i'' is evaluated by the three-term recurrence (not by the closed form used in the text).
Usage: python3 nodes.py [c1|c2|both]
"""
import os, sys, re
from fractions import Fraction
from flint import arb, ctx
sys.path.insert(0, os.path.dirname(__file__))
from parse_tables import load, coeffs, dec, DEFAULT

ctx.prec = 256


def v_of(r):
    return 2 * (r - 10) + ((11 * (r - 1)) / (9 * (r + 1))).log()


def root(target):
    lo, hi = Fraction(10), Fraction(13)
    for _ in range(220):
        mid = (lo + hi) / 2
        val = v_of(arb(mid.numerator) / mid.denominator) - arb(target.numerator) / target.denominator
        if val > 0:
            hi = mid
        elif val < 0:
            lo = mid
        else:
            raise RuntimeError
    return (arb(lo.numerator) / lo.denominator).union(arb(hi.numerator) / hi.denominator)


RS = root(Fraction(1, 2))
RE = root(Fraction(7, 2))
CC = (RS + RE) / 2
ELL = (RE - RS) / 2
PI = arb.pi()


def af(q):
    return arb(q.numerator) / q.denominator


def cheb_all(t, N):
    """T_i, T_i', T_i'' at t for i = 0..N by recurrence."""
    T = [arb(1), t]
    D1 = [arb(0), arb(1)]
    D2 = [arb(0), arb(0)]
    for i in range(1, N):
        T.append(2 * t * T[i] - T[i - 1])
        D1.append(2 * T[i] + 2 * t * D1[i] - D1[i - 1])
        D2.append(4 * D1[i] + 2 * t * D2[i] - D2[i - 1])
    return T[:N + 1], D1[:N + 1], D2[:N + 1]


def H_at(r, x, lam):
    """H of eq:cone-w at real r in [r_s, r_e] (ball), x exact."""
    f = 1 - 1 / r ** 2
    v = v_of(r)
    vp = 2 / f
    arg = PI * (v - arb(1) / 2) / 3
    s, c = arg.sin(), arg.cos()
    env = s ** 4
    denv = (4 * PI / 3) * s ** 3 * c
    phi = (lam / 2) * r ** (arb(-3) / 2) * env
    dphi = (lam / 2) * (-(arb(3) / 2) * r ** (arb(-5) / 2) * env + r ** (arb(-3) / 2) * denv * vp)
    th = v / lam
    dth = vp / lam
    A = dphi * th.cos() - phi * dth * th.sin()
    B = dphi * th.sin() + phi * dth * th.cos()
    return (1 + x) ** 2 * A ** 2 - (1 - x ** 2) * A * B + (1 - x) ** 2 * B ** 2


def run(key):
    N = 40 if key == "c1" else 64
    lam = arb(1) if key == "c1" else 1 / arb(10).sqrt()
    T = load()
    C = coeffs(T["raw"], key)
    Ca = {k: af(q) for k, q in C.items()}
    n = N
    xs = [(arb(l) * PI / 30).cos() for l in range(31)]
    # exact x at l=0,15,30
    xs[0], xs[15], xs[30] = arb(1), arb(0), arb(-1)
    Tx = [cheb_all(x, 28)[0] for x in xs]
    # a(x), b(x) coefficients
    Tm1, D1m1, _ = cheb_all(arb(-1), N)
    a = [(RS if j == 0 else arb(0)) - sum((Ca[(i, j)] * Tm1[i] for i in range(N + 1)), arb(0)) for j in range(29)]
    b = [(arb(1) if j == 0 else arb(0)) - sum((Ca[(i, j)] * D1m1[i] for i in range(N + 1)), arb(0)) / ELL for j in range(29)]
    rows = []
    for k in range(n + 1):
        if k == 0:
            t = arb(1)
        elif k == n:
            t = arb(-1)
        elif 2 * k == n:
            t = arb(0)
        else:
            t = (arb(k) * PI / n).cos()
        r = CC + ELL * t
        Tt, _, D2t = cheb_all(t, N)
        s2 = [sum((Ca[(i, j)] * D2t[i] for i in range(N + 1)), arb(0)) for j in range(29)]
        s0 = [sum((Ca[(i, j)] * Tt[i] for i in range(N + 1)), arb(0)) for j in range(29)]
        Gs, G1s, Fs = [], [], []
        for l in range(31):
            x = xs[l]
            Tj = Tx[l]
            d2S = sum((s2[j] * Tj[j] for j in range(29)), arb(0))
            Sv = sum((s0[j] * Tj[j] for j in range(29)), arb(0))
            av = sum((a[j] * Tj[j] for j in range(29)), arb(0))
            bv = sum((b[j] * Tj[j] for j in range(29)), arb(0))
            Rapp = Sv + av + bv * (r - RS)
            G1 = (1 + x ** 2) * d2S / ELL ** 2
            if k in (0, n):
                Fv = arb(0)  # phi = phi' = 0 at r_s, r_e (env and its derivative vanish)
            else:
                Fv = (arb(4) / 9) * H_at(r, x, lam) * Rapp
            G1s.append(G1)
            Fs.append(Fv)
            Gs.append(G1 + Fv)
        rows.append((k, Gs, G1s, Fs))
    return rows


if __name__ == "__main__":
    which = sys.argv[1] if len(sys.argv) > 1 else "both"
    lines = open(DEFAULT, encoding="utf-8").read().split("\n")
    spec = {"c1": (4804, 4817, 40), "c2": (4832, 4853, 64)}
    for key in (("c1", "c2") if which == "both" else (which,)):
        lo, hi, n = spec[key]
        printed = {}
        for L in lines[lo - 1:hi]:
            for m in re.finditer(r"(\d+)\s+(\d+\.\d{10})\s+(\d\.\de\u2212\d\d)", L):
                printed[int(m.group(1))] = dec(m.group(3))
        rows = run(key)
        bad = []
        margins = []
        gmax = (None, arb(0))
        g1max = (None, arb(0))
        fmax = (None, arb(0))
        for k, Gs, G1s, Fs in rows:
            absG = [abs(g) for g in Gs]
            best = max(range(31), key=lambda l: float(absG[l].mid()))
            mk = absG[best]
            # check every other l is certainly <= printed
            eps = af(printed[k])
            ok_upper = all(g < eps for g in absG)
            # rounded up: previous 2-sig number below
            p = printed[k]
            e = 0
            q = p
            while q >= 10:
                q /= 10; e += 1
            while q < 1:
                q *= 10; e -= 1
            qq = int(q * 10)  # two digits
            prev = Fraction(qq - 1, 10) * Fraction(10) ** e if qq > 10 else Fraction(99, 100) * Fraction(10) ** e
            ok_lower = mk > af(prev)
            if not (ok_upper and ok_lower):
                bad.append((k, float(p), mk.str(8), best))
            margins.append((float((eps - mk).mid()), k, best))
            for l in range(31):
                if float(absG[l].mid()) > float(gmax[1].mid()):
                    gmax = ((k, l), absG[l])
                if float(abs(G1s[l]).mid()) > float(g1max[1].mid()):
                    g1max = ((k, l), abs(G1s[l]))
                if float(abs(Fs[l]).mid()) > float(fmax[1].mid()):
                    fmax = ((k, l), abs(Fs[l]))
        print(f"== {key}: n = {n}")
        print(f"  entries failing 'largest |G| over l, rounded up to two significant digits': {bad}")
        margins.sort()
        print("  three smallest margins eps_k - max_l|G| (value, k, argmax l):", margins[:3])
        print(f"  max |G| at nodes: {gmax[1].str(12)} at (k,l) = {gmax[0]}")
        inter = max(((float(abs(g).mid()), k, l) for k, Gs, _, _ in rows if 0 < k < n for l, g in enumerate(Gs)))
        print(f"  max |G| at interior nodes: {inter}")
        endk = [(k, max(float(abs(g).mid()) for g in Gs)) for k, Gs, _, _ in rows if k in (0, n)]
        print(f"  max |G| at end nodes: {endk}")
        print(f"  max |G1| at nodes: {g1max[1].str(12)} at {g1max[0]};  max |F|: {fmax[1].str(12)} at {fmax[0]}")
        for (k, l) in ((0, 3), (17, 30), (n, 30), (32, 30)):
            if k <= n:
                _, Gs, G1s, Fs = rows[k]
                print(f"  checkpoint k={k}, l={l}: G1 = {G1s[l].str(14)}  F = {Fs[l].str(14)}  G = {Gs[l].str(10)}")
        print(f"  printed eps_* = {float(max(printed.values()))}")
