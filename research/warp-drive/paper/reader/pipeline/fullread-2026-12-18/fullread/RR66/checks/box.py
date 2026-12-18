"""The box of sec:tab-d-worked redone from the printed coefficients by the rules of Chapter 57:
def:tl5-jets (endpoint interval rules), the order of sec:tl5-formula, lem:tl5-centre's J^F_gamma(c) and Lambda^F_gamma,
lem:tl5-field-box, lem:tl5-jet-enclosure and eq:tl5-certificate. Implemented from the text alone.

Intervals: mpmath.iv at 200 bits (outward rounding), so every interval computed here contains the interval the exact
endpoint rules give and exceeds it by a relative 1e-55 at most.
Run after check_centre.py:  python3 box.py   (writes cache_box.pkl)
"""
import os, pickle, math
from fractions import Fraction as Fr
from mpmath import iv, mpf, mp
import core

iv.prec = 200
mp.prec = 200


def lo(v):
    return mpf(v._mpi_[0])


def hi(v):
    return mpf(v._mpi_[1])
HERE = core.HERE
MI = core.multis(0, 3)          # the 20 multi-indices, in the printed order
IDX = {a: i for i, a in enumerate(MI)}
PAIRS = []
for a in MI:
    pl = []
    for b in MI:
        bp = (a[0] - b[0], a[1] - b[1], a[2] - b[2])
        if min(bp) >= 0:
            pl.append((IDX[b], IDX[bp]))
    PAIRS.append(pl)

EXP_FORM = os.environ.get('EXP_FORM', 'outer')   # 'outer': e^(a0) * (sum); 'inner': sum of e^(a0) nu^j / j!


def I(x):
    """Interval enclosing an exact rational."""
    if isinstance(x, Fr):
        return iv.mpf(x.numerator) / x.denominator
    return iv.mpf(x)


def hull(p, q):
    return iv.mpf([min(lo(p), lo(q)), max(hi(p), hi(q))])


ZERO = iv.mpf(0)


class Jet:
    __slots__ = ('c',)

    def __init__(self, c):
        self.c = list(c)

    @staticmethod
    def const(v):
        return Jet([v] + [ZERO] * 19)

    def __add__(s, o):
        return Jet([p + q for p, q in zip(s.c, o.c)])

    def __sub__(s, o):
        return Jet([p - q for p, q in zip(s.c, o.c)])

    def __neg__(s):
        return Jet([-p for p in s.c])

    def scale(s, q):
        qi = I(q) if not isinstance(q, type(ZERO)) else q
        return Jet([p * qi for p in s.c])

    def __mul__(s, o):
        out = []
        for pl in PAIRS:
            acc = ZERO
            for i, j in pl:
                acc = acc + s.c[i] * o.c[j]
            out.append(acc)
        return Jet(out)


def nu(a):
    return Jet([ZERO] + a.c[1:])


def mono(a0, f):
    """Enclosure of a monotone function f on the interval a0 by its values at the ends."""
    return hull(f(iv.mpf(lo(a0))), f(iv.mpf(hi(a0))))


def recip(a):
    a0 = a.c[0]
    assert lo(a0) > 0, 'reciprocal of a non-positive constant term'
    v = nu(a); v2 = v * v; v3 = v2 * v
    terms = [Jet.const(mono(a0, lambda p: 1 / p))]
    for j, vj in ((1, v), (2, v2), (3, v3)):
        cj = mono(a0, lambda p, j=j: 1 / p ** (j + 1))
        terms.append(vj.scale(cj * (-1) ** j))
    out = terms[0]
    for t in terms[1:]:
        out = out + t
    return out


def sqrtj(a):
    a0 = a.c[0]
    assert lo(a0) > 0
    v = nu(a); v2 = v * v; v3 = v2 * v
    binom = [Fr(1), Fr(1, 2), Fr(-1, 8), Fr(1, 16)]
    out = Jet.const(mono(a0, lambda p: iv.sqrt(p)))
    for j, vj in ((1, v), (2, v2), (3, v3)):
        cj = mono(a0, lambda p, j=j: iv.sqrt(p) / p ** j)
        out = out + vj.scale(cj * I(binom[j]))
    return out


def expj(a):
    a0 = a.c[0]
    e0 = iv.exp(a0)          # monotone: iv.exp encloses by the values at the ends
    v = nu(a); v2 = v * v; v3 = v2 * v
    if EXP_FORM == 'outer':
        s = Jet.const(iv.mpf(1)) + v + v2.scale(Fr(1, 2)) + v3.scale(Fr(1, 6))
        return s.scale(e0)
    out = Jet.const(e0)
    for j, vj in ((1, v), (2, v2), (3, v3)):
        out = out + vj.scale(e0 / math.factorial(j))
    return out


# constants of the chart
A_ = I(Fr(1, 500))
XI_A = -iv.log(1500 + iv.sqrt(iv.mpf(1500) ** 2 + 1))
XI_B = -iv.log(50 + iv.sqrt(iv.mpf(50) ** 2 + 1))
H_XI = (XI_B - XI_A) / 2
K4021 = I(Fr(40, 21))
INV_SQRT72 = 1 / iv.sqrt(iv.mpf(72))


def evaluate(fieldcoef, xconst, tconst):
    """fieldcoef(F, gamma) -> interval enclosing F_gamma (|gamma| <= 5); xconst, tconst intervals of x and t.
    Returns a dict of named jets, every quantity of the formula, in the order of sec:tl5-formula."""
    Q = {}

    def fjet(F, d):
        c = []
        for a in MI:
            g = (a[0] + d[0], a[1] + d[1], a[2] + d[2])
            mult = core.fact(g) // core.fact(a)
            c.append(fieldcoef(F, g) * mult)
        return Jet(c)

    x = Jet([xconst] + [ZERO] * 19); x.c[IDX[(0, 0, 1)]] = iv.mpf(1)
    xi = Jet([XI_A + (tconst + 1) * H_XI] + [ZERO] * 19); xi.c[IDX[(1, 0, 0)]] = H_XI
    Q['x'] = x
    one = Jet.const(iv.mpf(1))
    # chart
    exi = expj(xi); emxi = expj(-xi)
    cosh = (exi + emxi).scale(Fr(1, 2)); sinh = (exi - emxi).scale(Fr(1, 2))
    tanh = sinh * recip(cosh)
    phi1 = recip(cosh.scale(H_XI * A_))
    phi2 = -((phi1 * phi1) * tanh).scale(H_XI)
    Q.update(coshxi=cosh, sinhxi=sinh, tanhxi=tanh, phi1=phi1, phi2=phi2)
    # field derivatives in (u, v, x)
    for F in core.FIELDS:
        Ft, Fs, Fx = fjet(F, (1, 0, 0)), fjet(F, (0, 1, 0)), fjet(F, (0, 0, 1))
        Ftt, Fts, Ftx = fjet(F, (2, 0, 0)), fjet(F, (1, 1, 0)), fjet(F, (1, 0, 1))
        Fss, Fsx, Fxx = fjet(F, (0, 2, 0)), fjet(F, (0, 1, 1)), fjet(F, (0, 0, 2))
        Q[F] = fjet(F, (0, 0, 0))
        Q[F + '_u'] = phi1 * Ft
        Q[F + '_uu'] = (phi1 * phi1) * Ftt + phi2 * Ft
        Q[F + '_uv'] = (phi1 * Fts).scale(K4021)
        Q[F + '_ux'] = phi1 * Ftx
        Q[F + '_v'] = Fs.scale(K4021)
        Q[F + '_vv'] = Fss.scale(K4021 * K4021)
        Q[F + '_vx'] = Fsx.scale(K4021)
        Q[F + '_x'] = Fx
        Q[F + '_xx'] = Fxx
    opx = one + x; omx = one - x
    w = opx * omx
    b = w * Q['s']
    S = (opx * Q['m'] + omx * Q['n']).scale(Fr(1, 3))
    invR = recip(Q['R'])
    mu = ((sqrtj(w) * expj(S)) * invR).scale(2)
    Om2 = expj(Q['W'].scale(2))
    invOm2 = recip(Om2)
    theta = (recip(mu) * invOm2).scale(Fr(1, 4))
    RR = Q['R'] * Q['R']
    rho = (RR * RR).scale(INV_SQRT72)
    Q.update({'1+x': opx, '1-x': omx, 'w': w, 'b': b, 'S': S, '1/R': invR, 'mu': mu, 'Om2': Om2, '1/Om2': invOm2,
              'theta': theta, 'rho': rho})
    m, n = Q['m'], Q['n']
    # derivatives of log R
    for a in ('u', 'v', 'x'):
        Q['l_' + a] = Q['R_' + a] * invR
    for ab, (a, bb) in (('uu', 'uu'), ('uv', 'uv'), ('vv', 'vv'), ('ux', 'ux'), ('vx', 'vx'), ('xx', 'xx')):
        Q['l_' + ab] = Q['R_' + ab] * invR - Q['l_' + a] * Q['l_' + bb]
    # S, P, Q for a in u, v, uu, uv, vv
    for a in ('u', 'v', 'uu', 'uv', 'vv'):
        ma, na = Q['m_' + a], Q['n_' + a]
        Q['S_' + a] = (opx * ma + omx * na).scale(Fr(1, 3))
        Q['P_' + a] = ((opx * ma).scale(2) - omx * na).scale(Fr(1, 3))
        Q['Q_' + a] = ((omx * na).scale(2) - opx * ma).scale(Fr(1, 3))

    def SPQx(m0, n0, mx, nx):
        Sx = (m0 - n0 + opx * mx + omx * nx).scale(Fr(1, 3))
        Px = (m0.scale(2) + n0 + (opx * mx).scale(2) - omx * nx).scale(Fr(1, 3))
        Qx = (-n0.scale(2) - m0 + (omx * nx).scale(2) - opx * mx).scale(Fr(1, 3))
        return Sx, Px, Qx

    Q['S_x'], Q['P_x'], Q['Q_x'] = SPQx(m, n, Q['m_x'], Q['n_x'])
    for a in ('u', 'v'):
        Q['S_' + a + 'x'], Q['P_' + a + 'x'], Q['Q_' + a + 'x'] = SPQx(Q['m_' + a], Q['n_' + a], Q['m_' + a + 'x'],
                                                                     Q['n_' + a + 'x'])
    mx, nx, mxx, nxx = Q['m_x'], Q['n_x'], Q['m_xx'], Q['n_xx']
    Q['S_xx'] = (mx.scale(2) - nx.scale(2) + opx * mxx + omx * nxx).scale(Fr(1, 3))
    Q['P_xx'] = (mx.scale(4) + nx.scale(2) + (opx * mxx).scale(2) - omx * nxx).scale(Fr(1, 3))
    Q['Q_xx'] = (-nx.scale(4) - mx.scale(2) + (omx * nxx).scale(2) - opx * mxx).scale(Fr(1, 3))
    for a in ('u', 'v', 'uu', 'uv', 'vv', 'ux', 'vx'):
        Q['zeta_' + a] = Q['l_' + a] - Q['S_' + a]
        Q['A_' + a] = Q['l_' + a] + Q['P_' + a]
        Q['B_' + a] = Q['l_' + a] + Q['Q_' + a]
    invw = recip(w)
    inv1p = recip(opx); inv1m = recip(omx)
    Q['zeta_x'] = Q['l_x'] - Q['S_x'] + x * invw
    Q['A_x'] = Q['l_x'] + Q['P_x'] + inv1p.scale(Fr(1, 2))
    Q['B_x'] = Q['l_x'] + Q['Q_x'] - inv1m.scale(Fr(1, 2))
    Q['zeta_xx'] = Q['l_xx'] - Q['S_xx'] + ((one + x * x) * invw) * invw
    Q['A_xx'] = Q['l_xx'] + Q['P_xx'] - (inv1p * inv1p).scale(Fr(1, 2))
    Q['B_xx'] = Q['l_xx'] + Q['Q_xx'] - (inv1m * inv1m).scale(Fr(1, 2))
    s = Q['s']
    for a in ('u', 'v', 'uv', 'vv'):
        Q['b_' + a] = w * Q['s_' + a]
    Q['b_x'] = w * Q['s_x'] - (x * s).scale(2)
    for a in ('u', 'v'):
        Q['b_' + a + 'x'] = w * Q['s_' + a + 'x'] - (x * Q['s_' + a]).scale(2)
    Q['b_xx'] = w * Q['s_xx'] - (x * Q['s_x']).scale(4) - s.scale(2)
    # frame quantities
    W = lambda a: Q['W_' + a]
    z = lambda a: Q['zeta_' + a]
    bq = lambda a: Q['b_' + a]
    omega = W('v')
    omegab = W('u') + b * W('x')
    k = z('v')
    Yz = z('u') + b * z('x')
    kb = z('u') + b * z('x') + bq('x')
    eta = mu * W('x')
    tau = theta * bq('v')
    Lk = z('vv')
    Yk = z('uv') + b * z('vx')
    Lkb = z('uv') + bq('v') * z('x') + b * z('vx') + bq('vx')
    Lomb = W('uv') + bq('v') * W('x') + b * W('vx')
    Ykb = z('uu') + bq('u') * z('x') + b * z('ux') + bq('ux') + b * (z('ux') + bq('x') * z('x') + b * z('xx') + bq('xx'))
    Leta = mu * (W('vx') - z('v') * W('x'))
    Yeta = mu * (W('ux') + b * W('xx') - Yz * W('x'))
    Eeta = (mu * mu) * (W('xx') - z('x') * W('x'))
    Ltau = tau * (z('v') - omega.scale(2)) + theta * bq('vv')
    Ytau = tau * (Yz - omegab.scale(2)) + theta * (bq('uv') + b * bq('vx'))
    Etau = mu * (tau * (z('x') - W('x').scale(2)) + theta * bq('vx'))
    Q.update(omega=omega, omegab=omegab, k=k, Yzeta=Yz, kb=kb, eta=eta, tau=tau, Lk=Lk, Yk=Yk, Lkb=Lkb, Lomb=Lomb,
             Ykb=Ykb, Leta=Leta, Yeta=Yeta, Eeta=Eeta, Ltau=Ltau, Ytau=Ytau, Etau=Etau)
    # Ricci of g3
    RLL = -Lk + (omega * k).scale(2) - k * k
    RYY = -Ykb + (omegab * kb).scale(2) - kb * kb
    RLE = -Leta + Ltau + (k * tau).scale(2)
    RYE = -Yeta - Ytau - (kb * tau).scale(2)
    RLY = -Lkb - Lomb.scale(2) - k * kb + Om2 * (Eeta.scale(2) + Etau.scale(2) + (eta * eta).scale(4)
                                                + (eta * tau).scale(8) - (tau * tau).scale(4))
    REE = -Eeta.scale(2) - (eta * eta).scale(2) - (tau * tau).scale(2) + ((Lkb + Yk + (k * kb).scale(2)) * invOm2).scale(
        Fr(1, 2))
    Q.update(RLL=RLL, RYY=RYY, RLE=RLE, RYE=RYE, RLY=RLY, REE=REE)
    psi = {}
    for p in ('A', 'B'):
        P = lambda a, p=p: Q[p + '_' + a]
        pL = P('v')
        pY = P('u') + b * P('x')
        pE = mu * P('x')
        LpL = P('vv')
        LpY = P('uv') + bq('v') * P('x') + b * P('vx')
        YpY = P('uu') + bq('u') * P('x') + b * P('ux') + b * (P('ux') + bq('x') * P('x') + b * P('xx'))
        LpE = mu * (P('vx') - z('v') * P('x'))
        YpE = mu * (P('ux') + b * P('xx') - Yz * P('x'))
        EpE = (mu * mu) * (P('xx') - z('x') * P('x'))
        hLY = LpY - ((Om2 * (eta + tau)) * pE).scale(2)
        hEE = EpE - ((kb * pL + k * pY) * invOm2).scale(Fr(1, 2))
        box_ = -(hLY * invOm2) + hEE
        M = {
            'LL': LpL - (omega * pL).scale(2) + pL * pL,
            'YY': YpY - (omegab * pY).scale(2) + pY * pY,
            'LY': hLY + pL * pY,
            'EE': hEE + pE * pE,
            'LE': LpE - (eta + tau) * pL + pL * pE,
            'YE': YpE - (eta - tau) * pY + pY * pE,
        }
        psi[p] = dict(L=pL, Y=pY, E=pE, box=box_, hLY=hLY, hEE=hEE, M=M)
        for kk, vv in M.items():
            Q['M_%s(%s)' % (p, kk)] = vv
    def dd(p, q):
        a, c = psi[p], psi[q]
        return -((a['L'] * c['Y'] + a['Y'] * c['L']) * invOm2).scale(Fr(1, 2)) + a['E'] * c['E']
    N = {}
    for kk, R_ in (('LL', RLL), ('YY', RYY), ('LE', RLE), ('YE', RYE), ('LY', RLY), ('EE', REE)):
        N[kk] = R_ - psi['A']['M'][kk] - psi['B']['M'][kk]
        Q['N(' + kk + ')'] = N[kk]
    f = {}
    f['ll'] = N['LL'] * rho
    f['ln'] = (N['LY'] * invOm2).scale(Fr(1, 2)) * rho
    f['nn'] = ((N['YY'] * invOm2) * invOm2).scale(Fr(1, 4)) * rho
    f['lx'] = N['LE'] * rho
    f['nx'] = (N['YE'] * invOm2).scale(Fr(1, 2)) * rho
    f['xx'] = N['EE'] * rho
    f['11'] = -(psi['A']['box'] + dd('A', 'A') + dd('A', 'B')) * rho
    f['22'] = -(psi['B']['box'] + dd('B', 'B') + dd('A', 'B')) * rho
    for kk, vv in f.items():
        Q['f_' + kk] = vv
    return Q


C = (Fr(-63, 128), Fr(-1, 128), Fr(1, 256))
H = (Fr(1, 128), Fr(1, 128), Fr(1, 256))


def run():
    cc = pickle.load(open(os.path.join(HERE, 'cache_centre.pkl'), 'rb'))
    Fc, rad, enl = cc['Fc'], cc['rad'], cc['enl']

    def at_c(F, g):
        return iv.mpf([lo(I(Fc[(F, g)] - rad[g])), hi(I(Fc[(F, g)] + rad[g]))])

    def on_box(F, g):
        e = enl[(F, g)]
        return iv.mpf([lo(I(Fc[(F, g)] - rad[g] - e)), hi(I(Fc[(F, g)] + rad[g] + e))])

    Qc = evaluate(at_c, I(C[2]), I(C[0]))
    xb = iv.mpf([lo(I(C[2] - H[2])), hi(I(C[2] + H[2]))])
    tb = iv.mpf([lo(I(C[0] - H[0])), hi(I(C[0] + H[0]))])
    Qb = evaluate(on_box, xb, tb)
    kappa = {}
    for ab in ('ll', 'ln', 'nn', 'lx', 'nx', 'xx', '11', '22'):
        s1 = iv.mpf(0); s2 = iv.mpf(0)
        mc, mb = [], []
        for a in MI:
            ha = I(H[0] ** a[0] * H[1] ** a[1] * H[2] ** a[2])
            if sum(a) <= 2:
                v = Qc['f_' + ab].c[IDX[a]]
                mx = max(abs(lo(v)), abs(hi(v)))
                mc.append(mx)
                s1 = s1 + iv.mpf(mx) * ha
            else:
                v = Qb['f_' + ab].c[IDX[a]]
                mx = max(abs(lo(v)), abs(hi(v)))
                mb.append(mx)
                s2 = s2 + iv.mpf(mx) * ha
        kappa[ab] = dict(maxc=mc, maxb=mb, s1=s1, s2=s2, k=s1 + s2)
    return Qc, Qb, kappa


if __name__ == '__main__':
    Qc, Qb, kappa = run()
    for ab, d in kappa.items():
        print('f_%s: sum1 %.6e  sum2 %.6e  kappa %.6e' % (ab, float(hi(d['s1'])), float(hi(d['s2'])), float(hi(d['k']))))
    ser = lambda Q: {k: [(str(lo(c)), str(hi(c))) for c in v.c] for k, v in Q.items()}
    pickle.dump({'Qc': ser(Qc), 'Qb': ser(Qb),
                 'kappa': {k: {'maxc': [str(x) for x in v['maxc']], 'maxb': [str(x) for x in v['maxb']],
                               's1': str(hi(v['s1'])), 's2': str(hi(v['s2'])), 'k': str(hi(v['k']))}
                           for k, v in kappa.items()}},
                open(os.path.join(HERE, 'cache_box_%s.pkl' % EXP_FORM), 'wb'))
