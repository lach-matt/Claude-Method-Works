"""Replicates the edition's own interval evaluation of f_ll at a point of G (lem:tl5-centre, lem:tl5-jet-enclosure with
jets of order 0, the order fixed in sec:tl5-formula), with endpoint interval arithmetic (mpmath.iv, 80 digits, outward
rounding), to test the printed intervals of sec:tab-d-points.

J^F_g(c) = [F~_g(c) - r_g(c), F~_g(c) + r_g(c)],  r_g(c) = (eps0/g!) prod_d sum_l (1^(g_d)_(n_d))_l |T_l(c_d)|.
"""
import pickle, sys
from mpmath import mp, mpf, iv, cos, pi, sqrt, nstr, floor, ceil, log10

mp.dps = 80; iv.dps = 80
C = pickle.load(open(sys.argv[1], "rb"))
E18 = mpf(10) ** -18
EPS0 = mpf(5) * mpf(10) ** -19

def ones_deriv(n, a):
    c = [1] * (n + 1)
    for _ in range(a):
        cp = [0] * (n + 1)
        for i in range(n + 1):
            s = sum(ip * c[ip] for ip in range(i + 1, n + 1) if (ip - i) % 2 == 1)
            cp[i] = (1 if i == 0 else 2) * s
        c = cp
    return c

assert sum(ones_deriv(24, 1)) == 4900 and sum(ones_deriv(24, 2)) == 586040
assert sum(ones_deriv(30, 1)) == 9455 and sum(ones_deriv(30, 2)) == 1754848
assert sum(ones_deriv(15, 1)) == 1240 and sum(ones_deriv(15, 2)) == 59024

def cheb(n, x):
    T = [mpf(1), x]; D = [mpf(0), mpf(1)]; DD = [mpf(0), mpf(0)]
    for k in range(1, n):
        T.append(2 * x * T[k] - T[k - 1]); D.append(2 * T[k] + 2 * x * D[k] - D[k - 1])
        DD.append(4 * D[k] + 2 * x * DD[k] - DD[k - 1])
    return T[: n + 1], D[: n + 1], DD[: n + 1]

def J(kind, F, g2, t, s, x):
    """J^F_(0,g2,0)(c) as an iv interval (g2 = 0, 1, 2)."""
    Tt, _, _ = cheb(24, t); Ts, Ds, DDs = cheb(30, s); Tx, _, _ = cheb(15, x)
    B = [Ts, Ds, DDs][g2]
    co = C[kind][F]
    val = mpf(0)
    for i in range(25):
        for j in range(31):
            acc = mpf(0)
            for k in range(16):
                z = co[i, j, k]
                if z: acc += z * Tx[k]
            val += acc * Tt[i] * B[j]
    fact = [1, 1, 2][g2]
    val = val * E18 / fact
    o24 = ones_deriv(24, 0); o30 = ones_deriv(30, g2); o15 = ones_deriv(15, 0)
    r = EPS0 / fact * sum(o24[l] * abs(Tt[l]) for l in range(25)) * sum(o30[l] * abs(Ts[l]) for l in range(31)) \
        * sum(o15[l] * abs(Tx[l]) for l in range(16))
    return iv.mpf([val - r, val + r]), val, r

def fll_rule(kind, t, s, x):
    k = iv.mpf(40) / 21  # exact rational scaling (40/21 as an interval of width ~1e-80)
    R, _, _ = J(kind, "R", 0, t, s, x)
    R1, _, _ = J(kind, "R", 1, t, s, x); R2, _, _ = J(kind, "R", 2, t, s, x)
    W1, _, _ = J(kind, "W", 1, t, s, x); m1, _, _ = J(kind, "m", 1, t, s, x); n1, _, _ = J(kind, "n", 1, t, s, x)
    m2, _, _ = J(kind, "m", 2, t, s, x); n2, _, _ = J(kind, "n", 2, t, s, x)
    # jets of order 0 of d^delta F: coefficient delta! F_delta
    Rv = k * (1 * R1); Rvv = (k * k) * (2 * R2)
    Wv = k * (1 * W1)
    mv = k * m1; nv = k * n1; mvv = (k * k) * (2 * m2); nvv = (k * k) * (2 * n2)
    X = iv.mpf(x); opx = 1 + X; omx = 1 - X
    invR = 1 / R
    lv = Rv * invR
    lvv = Rvv * invR - lv * lv
    Sv = (opx * mv + omx * nv) / 3; Svv = (opx * mvv + omx * nvv) / 3
    Pv = (2 * opx * mv - omx * nv) / 3; Pvv = (2 * opx * mvv - omx * nvv) / 3
    Qv = (2 * omx * nv - opx * mv) / 3; Qvv = (2 * omx * nvv - opx * mvv) / 3
    zv = lv - Sv; zvv = lvv - Svv
    Av = lv + Pv; Avv = lvv + Pvv
    Bv = lv + Qv; Bvv = lvv + Qvv
    om = Wv; kk = zv; Lk = zvv
    Ric = -Lk + 2 * om * kk - kk * kk
    MA = Avv - 2 * om * Av + Av * Av
    MB = Bvv - 2 * om * Bv + Bv * Bv
    N = Ric - MA - MB
    rho = (R * R) * (R * R) * (1 / iv.sqrt(72))
    return N * rho

def outward6(I):
    def rnd(v, up):
        e = int(floor(log10(abs(v)))) - 5
        q = v / mpf(10) ** e
        q = ceil(q) if up else floor(q)
        return q * mpf(10) ** e
    return rnd(mpf(I.a), False), rnd(mpf(I.b), True)

if __name__ == "__main__":
    def tp(p): return mpf(2 * p - 23) / 24
    d0 = 1 - cos(pi / 32)
    dk = [d0 * (mpf(3) / 2) ** k for k in range(10)] + [mpf(1) / 4]
    xs = [-1 + (dk[k] + dk[k + 1]) / 2 for k in range(10)] + [mpf(-3) / 4 + (2 * r + 1) * mpf(3) / 32 for r in range(8)] \
         + [1 - (dk[k + 1] + dk[k]) / 2 for k in range(9, -1, -1)]
    printed = {("first", 0, 23, 10): ("-2.41424e-3", "-2.41411e-3"), ("first", 0, 23, 9): ("-2.38766e-3", "-2.38753e-3"),
               ("first", 0, 23, 8): ("-2.34786e-3", "-2.34773e-3"), ("first", 6, 17, 17): ("1.09560e-3", "1.09563e-3"),
               ("second", 0, 23, 6): ("-3.72733e-5", "-3.71597e-5")}
    for (kind, p, q, r), (lo, hi) in printed.items():
        I = fll_rule(kind, tp(p), tp(q), xs[r])
        a, b = outward6(I)
        ok = mpf(lo) <= I.a and I.b <= mpf(hi)
        print("%s (%d,%d,%d): rule interval [%s, %s], width %s; outward to 6 s.f. [%s, %s]; printed [%s, %s]; contains: %s"
              % (kind, p, q, r, nstr(mpf(I.a), 10), nstr(mpf(I.b), 10), nstr(mpf(I.b) - mpf(I.a), 4),
                 nstr(a, 6), nstr(b, 6), lo, hi, ok))
