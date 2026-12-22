"""Rigorous enclosure (Arb ball arithmetic, python-flint) of f_ll at the named points of G, for EVERY approximant of
the kind: coefficients C with |C - C~| <= eps0 = 5e-19 (def:tl5-approximants).

For a field F and a derivative d_sigma^a, the value at c of d^a F for coefficients C lies in
   d^a F~(c) +- eps0 * (sum_i |T_i(t)|)(sum_j |T_j^(a)(s)|)(sum_k |T_k(x)|),
which is the exact range of the linear functional.  f_ll is then evaluated from these balls by the closed form
   f_ll = (R^4/sqrt72) * ( -(3/R)(R_vv - 2 W_v R_v) - (P_v^2 + Q_v^2 + (P_v+Q_v)^2) ),  d_v = (40/21) d_sigma.
Also prints the first-order (linearised) exact range of f_ll over the coefficient box, eps0 * sum |df/dC|.
"""
import pickle, sys
from flint import arb, ctx

ctx.prec = 200
C = pickle.load(open(sys.argv[1], "rb"))
E18 = arb(10) ** -18
EPS0 = arb(5) * arb(10) ** -19

def cheb(n, x):
    T = [arb(1), x]; D = [arb(0), arb(1)]; DD = [arb(0), arb(0)]
    for k in range(1, n):
        T.append(2 * x * T[k] - T[k - 1])
        D.append(2 * T[k] + 2 * x * D[k] - D[k - 1])
        DD.append(4 * D[k] + 2 * x * DD[k] - DD[k - 1])
    return T[: n + 1], D[: n + 1], DD[: n + 1]

def sabs(v):
    s = arb(0)
    for a in v:
        s += abs(a)
    return s

def point(kind, t, s, x):
    Tt, _, _ = cheb(24, t); Ts, Ds, DDs = cheb(30, s); Tx, _, _ = cheb(15, x)
    out = {}
    for F in "RmnW":
        co = C[kind][F]
        v = [arb(0), arb(0), arb(0)]
        for i in range(25):
            for j in range(31):
                acc = arb(0)
                for k in range(16):
                    z = co[i, j, k]
                    if z:
                        acc += arb(int(z)) * Tx[k]
                acc *= Tt[i]
                v[0] += acc * Ts[j]; v[1] += acc * Ds[j]; v[2] += acc * DDs[j]
        v = [w * E18 for w in v]
        base = sabs(Tt) * sabs(Tx)
        rad = [EPS0 * base * sabs(Ts), EPS0 * base * sabs(Ds), EPS0 * base * sabs(DDs)]
        out[F] = (v, rad)
    return out, (Tt, Ts, Ds, DDs, Tx)

def widen(c, r):
    # ball containing [c - r, c + r] for arb c, r >= 0
    return c + arb(0, r.upper().mid() if False else 0) if False else c + arb(0, 1) * r

def fll_from(R, Rs, Rss, Ws, ms, ns, x):
    k = arb(40) / 21
    Rv, Rvv, Wv, mv, nv = k * Rs, k * k * Rss, k * Ws, k * ms, k * ns
    Pv = (2 * (1 + x) * mv - (1 - x) * nv) / 3
    Qv = (2 * (1 - x) * nv - (1 + x) * mv) / 3
    ric = -(3 / R) * (Rvv - 2 * Wv * Rv) - (Pv ** 2 + Qv ** 2 + (Pv + Qv) ** 2)
    return (R ** 4 / arb(72).sqrt()) * ric

def run(kind, t, s, x, label):
    out, (Tt, Ts, Ds, DDs, Tx) = point(kind, t, s, x)
    (R, _, _), (rR, _, _) = (out["R"][0], out["R"][1])
    Rv0, Rv1, Rv2 = out["R"][0]; rr = out["R"][1]
    W0, W1, W2 = out["W"][0]; rw = out["W"][1]
    m0, m1, m2 = out["m"][0]; rm = out["m"][1]
    n0, n1, n2 = out["n"][0]; rn = out["n"][1]
    U = arb(0, 1)  # the ball [-1, 1]
    # printed approximant (C = C~): the balls are only rounding
    f_pr = fll_from(Rv0, Rv1, Rv2, W1, m1, n1, x)
    # every approximant of the kind
    f_all = fll_from(Rv0 + U * rr[0], Rv1 + U * rr[1], Rv2 + U * rr[2], W1 + U * rw[1], m1 + U * rm[1], n1 + U * rn[1], x)
    # linearised exact half-range: eps0 * sum_ijk |df/dC_ijk|, via partial derivatives (numeric, from midpoints)
    k = arb(40) / 21
    R_, Rv_, Rvv_, Wv_, mv_, nv_ = Rv0, k * Rv1, k * k * Rv2, k * W1, k * m1, k * n1
    rho = R_ ** 4 / arb(72).sqrt()
    Pv = (2 * (1 + x) * mv_ - (1 - x) * nv_) / 3
    Qv = (2 * (1 - x) * nv_ - (1 + x) * mv_) / 3
    ric = -(3 / R_) * (Rvv_ - 2 * Wv_ * Rv_) - (Pv ** 2 + Qv ** 2 + (Pv + Qv) ** 2)
    # partials of f = rho*ric
    dR = 4 * R_ ** 3 / arb(72).sqrt() * ric + rho * (3 / R_ ** 2) * (Rvv_ - 2 * Wv_ * Rv_)
    dRv = rho * (6 / R_) * Wv_
    dRvv = rho * (-3 / R_)
    dWv = rho * (6 / R_) * Rv_
    # d/dPv of -(Pv^2+Qv^2+(Pv+Qv)^2) = -(4Pv + 2Qv); d/dQv = -(4Qv + 2Pv)
    dPv = -rho * (4 * Pv + 2 * Qv); dQv = -rho * (4 * Qv + 2 * Pv)
    dmv = dPv * 2 * (1 + x) / 3 - dQv * (1 + x) / 3
    dnv = -dPv * (1 - x) / 3 + dQv * 2 * (1 - x) / 3
    base = sabs(Tt) * sabs(Tx)
    jR = sum((abs(dR * Ts[j] + dRv * k * Ds[j] + dRvv * k * k * DDs[j]) for j in range(31)), arb(0))
    jW = sum((abs(dWv * k * Ds[j]) for j in range(31)), arb(0))
    jm = sum((abs(dmv * k * Ds[j]) for j in range(31)), arb(0))
    jn = sum((abs(dnv * k * Ds[j]) for j in range(31)), arb(0))
    lin = EPS0 * base * (jR + jW + jm + jn)
    print(label)
    print("   printed approximant f_ll  =", f_pr.str(25))
    print("   every approximant, enclosure: [%s, %s]" % (f_all.lower().str(12), f_all.upper().str(12)))
    print("   linearised half-range eps0*sum|df/dC| = %s" % lin.str(5))
    print("   radii of R, R_s, R_ss, W_s, m_s, n_s: %s %s %s %s %s %s" % tuple(a.str(3) for a in (rr[0], rr[1], rr[2], rw[1], rm[1], rn[1])))
    return f_pr, f_all

if __name__ == "__main__":
    from flint import arb as A
    def tp(p): return A(2 * p - 23) / 24
    d0 = 1 - (A.pi() / 32).cos()
    dk = [d0 * (A(3) / 2) ** k for k in range(10)] + [A(1) / 4]
    xs = [-1 + (dk[k] + dk[k + 1]) / 2 for k in range(10)] + [A(-3) / 4 + (2 * r + 1) * A(3) / 32 for r in range(8)] \
         + [1 - (dk[k + 1] + dk[k]) / 2 for k in range(9, -1, -1)]
    for kind, p, q, r in [("first", 0, 23, 10), ("first", 0, 23, 9), ("first", 0, 23, 8), ("first", 6, 17, 17),
                          ("second", 0, 23, 6)]:
        run(kind, tp(p), tp(q), xs[r], "%s kind (p,q,r)=(%d,%d,%d)" % (kind, p, q, r))
