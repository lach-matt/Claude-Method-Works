"""f_ll at the named points of G, from the edition's definitions (def:tl5-approximants, def:tl5-residual,
eq:tl5-chart, eq:tl5-chain), at 60 digits with mpmath, for the printed approximant C = C~ of each kind.

f_ll = rho * Ric(d_v, d_v), rho = R^4/sqrt(72), and in the gauge (eq:cone-raychaudhuri, also equal to N(L,L) of
eq:tl5-components after the cancellations)
   Ric_vv = -(3/R)(R_vv - 2 W_v R_v) - (P_v^2 + Q_v^2 + (P_v+Q_v)^2),
with d_v = (40/21) d_sigma.
"""
import pickle, sys
from mpmath import mp, mpf, cos, pi, sqrt

mp.dps = 60
C = pickle.load(open(sys.argv[1], "rb"))
E18 = mpf(10) ** -18

def cheb(n, x):
    """T_0..T_n, T', T'' at x via recurrences (exact in mp)."""
    T = [mpf(1), x]; D = [mpf(0), mpf(1)]; DD = [mpf(0), mpf(0)]
    for k in range(1, n):
        T.append(2 * x * T[k] - T[k - 1])
        D.append(2 * T[k] + 2 * x * D[k] - D[k - 1])
        DD.append(4 * D[k] + 2 * x * DD[k] - DD[k - 1])
    return T[: n + 1], D[: n + 1], DD[: n + 1]

def field_derivs(coef, t, s, x):
    """value, d_sigma, d_sigma^2 of a field at (t, s, x) for the printed coefficients."""
    Tt, _, _ = cheb(24, t); Ts, Ds, DDs = cheb(30, s); Tx, _, _ = cheb(15, x)
    v0 = v1 = v2 = mpf(0)
    for i in range(25):
        for j in range(31):
            acc = mpf(0)
            for k in range(16):
                z = coef[i, j, k]
                if z:
                    acc += z * Tx[k]
            acc *= Tt[i]
            v0 += acc * Ts[j]; v1 += acc * Ds[j]; v2 += acc * DDs[j]
    return v0 * E18, v1 * E18, v2 * E18

def fll(kind, t, s, x):
    d = C[kind]
    R, Rs, Rss = field_derivs(d["R"], t, s, x)
    _, Ws, _ = field_derivs(d["W"], t, s, x)
    _, ms, _ = field_derivs(d["m"], t, s, x)
    _, ns, _ = field_derivs(d["n"], t, s, x)
    k = mpf(40) / 21
    Rv, Rvv, Wv, mv, nv = k * Rs, k * k * Rss, k * Ws, k * ms, k * ns
    Pv = (2 * (1 + x) * mv - (1 - x) * nv) / 3
    Qv = (2 * (1 - x) * nv - (1 + x) * mv) / 3
    ric = -(3 / R) * (Rvv - 2 * Wv * Rv) - (Pv ** 2 + Qv ** 2 + (Pv + Qv) ** 2)
    rho = R ** 4 / sqrt(72)
    return rho * ric, dict(R=R, Rv=Rv, Rvv=Rvv, Wv=Wv, mv=mv, nv=nv, rho=rho)

def tp(p):
    return mpf(2 * p - 23) / 24

d0 = 1 - cos(pi / 32)
dk = [d0 * mpf(3) / 2 ** 0 * (mpf(3) / 2) ** k / 1 for k in range(10)] + [mpf(1) / 4]
dk = [d0 * (mpf(3) / 2) ** k for k in range(10)] + [mpf(1) / 4]
xs = [-1 + (dk[k] + dk[k + 1]) / 2 for k in range(10)] + [mpf(-3) / 4 + (2 * r + 1) * mpf(3) / 32 for r in range(8)] \
     + [1 - (dk[k + 1] + dk[k]) / 2 for k in range(9, -1, -1)]
assert all(xs[i] < xs[i + 1] for i in range(27))
assert xs[10] == mpf(-21) / 32

if __name__ == "__main__":
    pts = [("first", 0, 23, 10), ("first", 0, 23, 9), ("first", 0, 23, 8), ("first", 6, 17, 17), ("second", 0, 23, 6),
           ("second", 0, 23, 10), ("first", 0, 23, 6)]
    for kind, p, q, r in pts:
        val, aux = fll(kind, tp(p), tp(q), xs[r])
        print(kind, (p, q, r), "t=%s s=%s x=%s" % (mp.nstr(tp(p), 8), mp.nstr(tp(q), 8), mp.nstr(xs[r], 20)))
        print("   f_ll =", mp.nstr(val, 30))
        print("   R = %s  R_v = %s  R_vv = %s  W_v = %s" % tuple(mp.nstr(aux[k], 15) for k in ("R", "Rv", "Rvv", "Wv")))
