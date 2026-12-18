"""RR55: lem:tl5-cip-frame (eq:tl5-cip-ricci, eq:tl5-cip-connection) for a general metric in double-null form
with no symmetry, and lem:cone-raychaudhuri, lem:tl5-cip-shift (eq:tl5-cip-shift), lem:tl5-leaf-expansion for the
class metric; all against the Ricci tensor computed directly in coordinates at rational points."""
import random
import sympy as sp
import mpmath as mp
from rr55lib import ricci_at, ev, contract

mp.mp.dps = 40
random.seed(5503)
u, v, y1, y2, y3 = sp.symbols('u v y1 y2 y3', real=True)
Y = [y1, y2, y3]
X5 = [u, v, y1, y2, y3]


def rpoly(scale, const=0):
    mons = [sp.Integer(1), u, v, y1, y2, y3, u * v, u * y1, v * y2, y1 * y3, u ** 2, v ** 2, y2 ** 2, v * y1 * y3]
    return const + sum(sp.Rational(random.randint(-9, 9), 10) * scale * m for m in mons)


Wf = rpoly(sp.Rational(1, 3))
bf = [rpoly(sp.Rational(1, 3)) for _ in range(3)]
gam = sp.zeros(3, 3)
for A in range(3):
    for B in range(A, 3):
        gam[A, B] = gam[B, A] = rpoly(sp.Rational(1, 6), 2 if A == B else 0)
g = sp.zeros(5, 5)
g[0, 1] = g[1, 0] = -2 * sp.exp(2 * Wf)
for A in range(3):
    for B in range(3):
        g[2 + A, 2 + B] = gam[A, B]
        g[0, 2 + A] += -gam[A, B] * bf[B]
        g[2 + A, 0] += -gam[A, B] * bf[B]
        g[0, 0] += gam[A, B] * bf[A] * bf[B]

e3S = lambda e: sp.diff(e, u) + sum(bf[A] * sp.diff(e, Y[A]) for A in range(3))
chiS = [[sp.diff(gam[A, B], v) / 2 for B in range(3)] for A in range(3)]
chibS = [[(e3S(gam[A, B]) + sum(gam[C, B] * sp.diff(bf[C], Y[A]) + gam[A, C] * sp.diff(bf[C], Y[B])
                                for C in range(3))) / 2 for B in range(3)] for A in range(3)]
zetaS = [sp.exp(-2 * Wf) * sum(gam[A, B] * sp.diff(bf[B], v) for B in range(3)) / 4 for A in range(3)]

pts = [{u: sp.Rational(1, 5), v: sp.Rational(-3, 10), y1: sp.Rational(1, 2), y2: sp.Rational(-1, 5), y3: sp.Rational(3, 10)},
       {u: sp.Rational(-2, 5), v: sp.Rational(7, 10), y1: sp.Rational(-1, 10), y2: sp.Rational(3, 5), y3: sp.Rational(-1, 2)}]
for pt in pts:
    E = lambda e: ev(sp.sympify(e), pt)
    G, Gi, Gam, Ric = ricci_at(g, X5, pt)
    Gs, Gsi, Gams, Rics = ricci_at(gam, Y, pt)      # leaf metric: derivatives in y only
    gi = Gsi
    Om2 = E(sp.exp(2 * Wf))
    bn = [E(e) for e in bf]
    e3 = [1, 0] + bn
    e4 = [0, 1, 0, 0, 0]
    dA = [[0, 0] + [1 if B == A else 0 for B in range(3)] for A in range(3)]
    # numeric pieces
    M = lambda S: mp.matrix([[E(S[A][B]) for B in range(3)] for A in range(3)])
    chi, chib = M(chiS), M(chibS)
    zeta = [E(e) for e in zetaS]
    dv = lambda S: [[sp.diff(S[A][B], v) for B in range(3)] for A in range(3)]
    e3m = lambda S: [[e3S(S[A][B]) for B in range(3)] for A in range(3)]
    dgam_v = M(dv([[gam[A, B] for B in range(3)] for A in range(3)]))
    dgam_3 = M(e3m([[gam[A, B] for B in range(3)] for A in range(3)]))
    dgi_v = -gi * dgam_v * gi
    dgi_3 = -gi * dgam_3 * gi
    dgam_y = [M([[sp.diff(gam[A, B], Y[C]) for B in range(3)] for A in range(3)]) for C in range(3)]
    dgi_y = [-gi * dgam_y[C] * gi for C in range(3)]
    tr = lambda Mi, S: sum(Mi[A, B] * S[A, B] for A in range(3) for B in range(3))
    trchi, trchib = tr(gi, chi), tr(gi, chib)
    mixed = lambda S1, S2: sum(S1[A, D] * gi[D, C] * S2[C, B2] * gi[B2, A] for A in range(3) for B2 in range(3)
                               for C in range(3) for D in range(3))
    dW = [E(sp.diff(Wf, Y[A])) for A in range(3)]
    Wv = E(sp.diff(Wf, v))
    # derivatives of traces
    dv_trchi = tr(dgi_v, chi) + tr(gi, M(dv(chiS)))
    e3_trchib = tr(dgi_3, chib) + tr(gi, M(e3m(chibS)))
    e3_trchi = tr(dgi_3, chi) + tr(gi, M(e3m(chiS)))
    dy = lambda S, C: M([[sp.diff(S[A][B], Y[C]) for B in range(3)] for A in range(3)])
    dA_trchi = [tr(dgi_y[C], chi) + tr(gi, dy(chiS, C)) for C in range(3)]
    dA_trchib = [tr(dgi_y[C], chib) + tr(gi, dy(chibS, C)) for C in range(3)]

    def div2(S, Ssym):
        dS = [dy(Ssym, C) for C in range(3)]
        out = []
        for A in range(3):
            val = 0
            for B in range(3):
                for C in range(3):
                    cov = dS[B][C, A] - sum(Gams[D][B][C] * S[D, A] + Gams[D][B][A] * S[C, D] for D in range(3))
                    val += gi[B, C] * cov
            out.append(val)
        return out
    divchi, divchib = div2(chi, chiS), div2(chib, chibS)
    dzeta = [[E(sp.diff(zetaS[B], Y[A])) for B in range(3)] for A in range(3)]
    divzeta = sum(gi[A, B] * (dzeta[A][B] - sum(Gams[C][A][B] * zeta[C] for C in range(3)))
                  for A in range(3) for B in range(3))
    hessW = [[E(sp.diff(Wf, Y[A], Y[B])) - sum(Gams[C][A][B] * dW[C] for C in range(3)) for B in range(3)]
             for A in range(3)]
    lapW = sum(gi[A, B] * hessW[A][B] for A in range(3) for B in range(3))
    ip = lambda a, b2: sum(gi[A, B] * a[A] * b2[B] for A in range(3) for B in range(3))
    db = [[E(sp.diff(bf[B], Y[A])) for B in range(3)] for A in range(3)]   # db[A][B] = d_A b^B
    L3zeta = [E(e3S(zetaS[A])) + sum(db[A][B] * zeta[B] for B in range(3)) for A in range(3)]
    e3chi = M(e3m(chiS))
    L3chi = mp.matrix([[e3chi[A, B] + sum(db[A][C] * chi[C, B] + db[B][C] * chi[A, C] for C in range(3))
                        for B in range(3)] for A in range(3)])
    dvchib = M(dv(chibS))
    rhs = {}
    rhs['44'] = -dv_trchi + 2 * Wv * trchi - mixed(chi, chi)
    rhs['33'] = -e3_trchib + 2 * E(e3S(Wf)) * trchib - mixed(chib, chib)
    for A in range(3):
        rhs['4' + str(A)] = (E(sp.diff(zetaS[A], v)) + trchi * zeta[A] - E(sp.diff(Wf, Y[A], v)) + trchi * dW[A]
                             + divchi[A] - dA_trchi[A])
        rhs['3' + str(A)] = (-L3zeta[A] - trchib * zeta[A] - E(sp.diff(e3S(Wf), Y[A])) + trchib * dW[A]
                             + divchib[A] - dA_trchib[A])
    for A in range(3):
        for B in range(3):
            cc = sum(chi[A, D] * gi[D, C] * chib[C, B] + chib[A, D] * gi[D, C] * chi[C, B] for C in range(3) for D in range(3))
            rhs[str(A) + str(B)] = ((1 / (2 * Om2)) * (dvchib[A, B] + L3chi[A, B] + trchi * chib[A, B] + trchib * chi[A, B]
                                                      - 2 * cc)
                                    - 2 * hessW[A][B] - 2 * dW[A] * dW[B] - 2 * zeta[A] * zeta[B] + Rics[A, B])
    rhs['34'] = (-2 * E(e3S(sp.diff(Wf, v))) - e3_trchi - mixed(chi, chib)
                 + 2 * Om2 * (lapW - divzeta + 2 * ip(dW, dW) - 4 * ip(zeta, dW) - 2 * ip(zeta, zeta)))
    vecs = {'3': e3, '4': e4, '0': dA[0], '1': dA[1], '2': dA[2]}
    worst = 0
    for key, val in rhs.items():
        lhs = contract(Ric, vecs[key[0]], vecs[key[1]])
        d = abs(lhs - val)
        worst = max(worst, d)
        print("  Ric(%s,%s): direct %s  text %s  diff %.1e" % (key[0], key[1], mp.nstr(lhs, 12), mp.nstr(val, 12), float(d)))
    print("eq:tl5-cip-ricci at", pt, " worst diff %.1e" % float(worst))
    # eq:tl5-cip-connection, via the 5D Christoffels
    def nab(Xn, Vsym):
        out = []
        for a in range(5):
            val = sum(Xn[i] * E(sp.diff(Vsym[a], X5[i])) for i in range(5))
            val += sum(Gam[a][i][j] * Xn[i] * E(Vsym[j]) for i in range(5) for j in range(5))
            out.append(val)
        return out
    e3sym = [sp.Integer(1), sp.Integer(0)] + bf
    e4sym = [0, 1, 0, 0, 0]
    dAsym = [[0, 0] + [1 if B == A else 0 for B in range(3)] for A in range(3)]
    a_ = [dW[A] + zeta[A] for A in range(3)]
    ab_ = [dW[A] - zeta[A] for A in range(3)]
    up = lambda w: [sum(gi[A, B] * w[B] for B in range(3)) for A in range(3)]
    vec = lambda c3, c4, cA: [c3, c4 + 0] + [0, 0, 0] if cA is None else None
    def comb(c3, c4, cA):
        return [c3, c4] + [c3 * bn[A] + cA[A] for A in range(3)]
    errs = []
    errs.append(max(abs(p - q) for p, q in zip(nab(e4, e4sym), comb(0, 2 * Wv, [0, 0, 0]))))
    errs.append(max(abs(p - q) for p, q in zip(nab(e3, e3sym), comb(2 * E(e3S(Wf)), 0, [0, 0, 0]))))
    errs.append(max(abs(p - q) for p, q in zip(nab(e4, e3sym), comb(0, 0, [2 * Om2 * c for c in up(a_)]))))
    errs.append(max(abs(p - q) for p, q in zip(nab(e3, e4sym), comb(0, 0, [2 * Om2 * c for c in up(ab_)]))))
    for A in range(3):
        chiup = [sum(chi[A, C] * gi[C, B] for C in range(3)) for B in range(3)]
        chibup = [sum(chib[A, C] * gi[C, B] for C in range(3)) for B in range(3)]
        errs.append(max(abs(p - q) for p, q in zip(nab(dA[A], e4sym), comb(0, a_[A], chiup))))
        errs.append(max(abs(p - q) for p, q in zip(nab(e4, dAsym[A]), comb(0, a_[A], chiup))))
        errs.append(max(abs(p - q) for p, q in zip(nab(dA[A], e3sym), comb(ab_[A], 0, chibup))))
        n3A = nab(e3, dAsym[A])
        tgt = [p - q for p, q in zip(nab(dA[A], e3sym), [0, 0] + db[A])]
        errs.append(max(abs(p - q) for p, q in zip(n3A, tgt)))
        for B in range(3):
            tgt = comb(chi[A, B] / (2 * Om2), chib[A, B] / (2 * Om2), [sum(Gams[C][A][B] * 1 for _ in [0]) for C in range(3)])
            errs.append(max(abs(p - q) for p, q in zip(nab(dA[A], dAsym[B]), tgt)))
    print("eq:tl5-cip-connection worst diff %.1e" % float(max(errs)))

# ---------------- class metric: lem:cone-raychaudhuri, lem:tl5-cip-shift, lem:tl5-leaf-expansion ----------
x, p1, p2 = sp.symbols('x p1 p2', real=True)
XC = [u, v, x, p1, p2]


def cpoly(scale, const=0):
    mons = [sp.Integer(1), u, v, x, u * v, u * x, v * x, u ** 2, v ** 2, x ** 2, u * v * x]
    return const + sum(sp.Rational(random.randint(-9, 9), 10) * scale * m for m in mons)


R, P, Q, W, be = cpoly(sp.Rational(1, 4), 2), cpoly(sp.Rational(1, 3)), cpoly(sp.Rational(1, 3)), cpoly(sp.Rational(1, 3)), cpoly(sp.Rational(1, 3))
Gx = R ** 2 * sp.exp(-2 * (P + Q)) / (4 * (1 - x ** 2))
gc = sp.zeros(5, 5)
gc[0, 1] = gc[1, 0] = -2 * sp.exp(2 * W)
gc[2, 2] = Gx
gc[0, 2] = gc[2, 0] = -be * Gx
gc[0, 0] = be ** 2 * Gx
gc[3, 3] = R ** 2 * (1 + x) / 2 * sp.exp(2 * P)
gc[4, 4] = R ** 2 * (1 - x) / 2 * sp.exp(2 * Q)
D = sp.diff
Pv, Qv = D(P, v), D(Q, v)
ricvv = -(3 / R) * (D(R, v, 2) - 2 * D(W, v) * D(R, v)) - (Pv ** 2 + Qv ** 2 + (Pv + Qv) ** 2)
ff = (D(W, x, v) - 3 * (D(R, v) / R) * D(W, x) + 2 * D(sp.log(R), x, v) + D(P + Q, x, v)
      + (D(R, x) / R + D(P, x) + 1 / (2 * (1 + x))) * D(2 * P + Q, v)
      + (D(R, x) / R + D(Q, x) - 1 / (2 * (1 - x))) * D(P + 2 * Q, v))
ricvx = D(R ** 3 * sp.exp(-2 * W) * Gx * D(be, v), v) / (4 * R ** 3) - ff
for pt in ({u: sp.Rational(1, 5), v: sp.Rational(-3, 10), x: sp.Rational(1, 3), p1: 0, p2: 0},
           {u: sp.Rational(-1, 2), v: sp.Rational(2, 5), x: sp.Rational(-7, 10), p1: 0, p2: 0}):
    G, Gi, Gam, Ric = ricci_at(gc, XC, pt)
    E = lambda e: ev(sp.sympify(e), pt)
    print("class metric at", {k: pt[k] for k in (u, v, x)})
    print("  Ric_vv direct %s  eq:cone-raychaudhuri %s" % (mp.nstr(Ric[1, 1], 15), mp.nstr(E(ricvv), 15)))
    print("  Ric_vx direct %s  eq:tl5-cip-shift %s" % (mp.nstr(Ric[1, 2], 15), mp.nstr(E(ricvx), 15)))
    print("  Ric_v phi1, Ric_v phi2: %.1e %.1e" % (float(Ric[1, 3]), float(Ric[1, 4])))
    # leaf expansion: sum over gamma-orthonormal frame of g(nabla_{e_A} d_v, e_A) = gamma^{AB} g(nabla_A d_v, d_B)
    th = 0
    gl = [[G[2 + A, 2 + B] for B in range(3)] for A in range(3)]
    gli = mp.matrix(gl) ** -1
    for A in range(3):
        for B in range(3):
            nab = [sum(Gam[a][2 + A][1] for _ in [0]) for a in range(5)]   # nabla_{d_A} d_v = Gamma^a_{A v}
            th += gli[A, B] * sum(G[a, 2 + B] * nab[a] for a in range(5))
    print("  theta_leaf direct %s  3 d_vR/R %s" % (mp.nstr(th, 15), mp.nstr(E(3 * D(R, v) / R), 15)))
