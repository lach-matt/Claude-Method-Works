"""The residual f_ab of def:tl5-residual evaluated with jets, by eq:tl5-chain, eq:tl5-derivatives,
eq:tl5-frame-derivatives and eq:tl5-components, in the order fixed in sec:tl5-formula (Chapter 57).
Every product is formed left to right as displayed; a quotient p/q is p * (1/q); squares are products.
"""
from fractions import Fraction as Fr
import numpy as np
import flint
from flint import arb
from jets import Jet, recip, sqrt, exp, dn, up

flint.ctx.prec = 200
_a = arb(1) / 500
_xia = -arb(1500).asinh()
_xib = -arb(50).asinh()
_hxi = (_xib - _xia) / 2
_r72 = 1 / arb(72).sqrt()

def _iv(x):
    return float(dn(np.float64(float(x.lower())), 2)), float(up(np.float64(float(x.upper())), 2))

A_IV = _iv(_a); HXI_IV = _iv(_hxi); R72_IV = _iv(_r72); XIA_IV = _iv(_xia)
C4021 = Fr(40, 21)

def xi_bounds(tlo_arb, thi_arb):
    """Enclosure of xi = xi_a + (t + 1) h_xi for t in [tlo, thi] (arb inputs), outward floats."""
    lo = _xia + (tlo_arb + 1) * _hxi
    hi = _xia + (thi_arb + 1) * _hxi
    return float(dn(np.float64(float(lo.lower())), 2)), float(up(np.float64(float(hi.upper())), 2))

def sc(j, ivt):
    return j.scale_iv(ivt[0], ivt[1])

def residual(fj, xj, xij):
    """fj[(F, delta)] = jet of d^delta F, delta in (t, sigma, x); xj, xij the jets of x and xi.
    Returns dict ab -> jet of f_ab."""
    # ---- eq:tl5-chain, with the conventions of sec:tl5-formula
    exi = exp(xij); emxi = exp(-xij)
    cosh = (exi + emxi).scale(Fr(1, 2))
    sinh = (exi - emxi).scale(Fr(1, 2))
    tanh = sinh * recip(cosh)
    phi1 = recip(sc(sc(cosh, HXI_IV), A_IV))                  # 1/(cosh xi . h_xi a)
    phi2 = -sc((phi1 * phi1) * tanh, HXI_IV)                  # -(phi1 phi1) tanh xi . h_xi
    D = {}
    for F in 'RmnWs':
        Ft = fj[(F, (1, 0, 0))]; Fs = fj[(F, (0, 1, 0))]; Fx = fj[(F, (0, 0, 1))]
        Ftt = fj[(F, (2, 0, 0))]; Fts = fj[(F, (1, 1, 0))]; Ftx = fj[(F, (1, 0, 1))]
        Fss = fj[(F, (0, 2, 0))]; Fsx = fj[(F, (0, 1, 1))]; Fxx = fj[(F, (0, 0, 2))]
        D[F] = fj[(F, (0, 0, 0))]
        D[F + 'u'] = phi1 * Ft
        D[F + 'uu'] = (phi1 * phi1) * Ftt + phi2 * Ft
        D[F + 'uv'] = (phi1 * Fts).scale(C4021)
        D[F + 'ux'] = phi1 * Ftx
        D[F + 'v'] = Fs.scale(C4021)
        D[F + 'vv'] = Fss.scale(C4021 * C4021)
        D[F + 'vx'] = Fsx.scale(C4021)
        D[F + 'x'] = Fx
        D[F + 'xx'] = Fxx
    x = xj
    opx = 1 + x; omx = 1 - x
    w = opx * omx                                             # w := (1 + x)(1 - x)
    s = D['s']
    b = w * s                                                 # b := w s
    R = D['R']; iR = recip(R)
    # ---- eq:tl5-derivatives
    ell = {}
    for a in ('u', 'v', 'x'):
        ell[a] = D['R' + a] * iR                              # l_a := R_a (1/R)
    for ab in ('uu', 'uv', 'vv', 'ux', 'vx', 'xx'):
        ell[ab] = D['R' + ab] * iR - ell[ab[0]] * ell[ab[1]]  # l_ab := R_ab (1/R) - l_a l_b
    m = D['m']; n = D['n']
    S = (opx * m + omx * n).scale(Fr(1, 3))                  # S := ((1 + x)m + (1 - x)n)/3
    Sd, Pd, Qd = {}, {}, {}
    for a in ('u', 'v', 'uu', 'uv', 'vv'):
        ma, na = D['m' + a], D['n' + a]
        Sd[a] = (opx * ma + omx * na).scale(Fr(1, 3))
        Pd[a] = ((opx * ma).scale(2) - omx * na).scale(Fr(1, 3))   # (2(1 + x)m_a - (1 - x)n_a)/3
        Qd[a] = ((omx * na).scale(2) - opx * ma).scale(Fr(1, 3))   # (2(1 - x)n_a - (1 + x)m_a)/3
    def xpart(m, n, mx, nx):
        Sx = (m - n + opx * mx + omx * nx).scale(Fr(1, 3))
        Px = (m.scale(2) + n + (opx * mx).scale(2) - omx * nx).scale(Fr(1, 3))
        Qx = (n.scale(-2) - m + (omx * nx).scale(2) - opx * mx).scale(Fr(1, 3))
        return Sx, Px, Qx
    Sd['x'], Pd['x'], Qd['x'] = xpart(m, n, D['mx'], D['nx'])
    mx, nx, mxx, nxx = D['mx'], D['nx'], D['mxx'], D['nxx']
    Sd['xx'] = (mx.scale(2) - nx.scale(2) + opx * mxx + omx * nxx).scale(Fr(1, 3))
    Pd['xx'] = (mx.scale(4) + nx.scale(2) + (opx * mxx).scale(2) - omx * nxx).scale(Fr(1, 3))
    Qd['xx'] = (nx.scale(-4) - mx.scale(2) + (omx * nxx).scale(2) - opx * mxx).scale(Fr(1, 3))
    for a in ('u', 'v'):
        Sd[a + 'x'], Pd[a + 'x'], Qd[a + 'x'] = xpart(D['m' + a], D['n' + a], D['m' + a + 'x'], D['n' + a + 'x'])
    zeta, Ad, Bd = {}, {}, {}
    for a in ('u', 'v', 'uu', 'uv', 'vv', 'ux', 'vx'):
        zeta[a] = ell[a] - Sd[a]; Ad[a] = ell[a] + Pd[a]; Bd[a] = ell[a] + Qd[a]
    iw = recip(w); iopx = recip(opx); iomx = recip(omx)
    x_w = x * iw                                              # x/w := x (1/w)
    zeta['x'] = ell['x'] - Sd['x'] + x_w
    Ad['x'] = ell['x'] + Pd['x'] + iopx.scale(Fr(1, 2))      # 1/(2(1 + x)) := (1/(1 + x))/2
    Bd['x'] = ell['x'] + Qd['x'] - iomx.scale(Fr(1, 2))
    zeta['xx'] = ell['xx'] - Sd['xx'] + ((1 + x * x) * iw) * iw   # (1 + x^2)/w^2 := (1 + xx)(1/w)(1/w)
    Ad['xx'] = ell['xx'] + Pd['xx'] - (iopx * iopx).scale(Fr(1, 2))
    Bd['xx'] = ell['xx'] + Qd['xx'] - (iomx * iomx).scale(Fr(1, 2))
    bd = {}
    for a in ('u', 'v', 'uv', 'vv'):
        bd[a] = w * D['s' + a]
    bd['x'] = w * D['sx'] - (x * s).scale(2)
    for a in ('u', 'v'):
        bd[a + 'x'] = w * D['s' + a + 'x'] - (x * D['s' + a]).scale(2)
    bd['xx'] = w * D['sxx'] - (x * D['sx']).scale(4) - s.scale(2)
    # mu, Omega^2, theta, rho
    mu = (sqrt(w).scale(2) * exp(S)) * iR                    # mu := 2 sqrt(w) . e^S . (1/R)
    W = D['W']
    Om2 = exp(W.scale(2))                                     # Omega^2 := e^(2W)
    iOm2 = recip(Om2)
    vt = (recip(mu) * iOm2).scale(Fr(1, 4))                  # theta := (1/mu)(1/Omega^2)/4
    rho = sc((R * R) * (R * R), R72_IV)                       # rho := (RR)(RR)/sqrt 72
    # ---- eq:tl5-frame-derivatives
    Wu, Wv, Wx = D['Wu'], D['Wv'], D['Wx']
    om = Wv
    omb = Wu + b * Wx
    k = zeta['v']
    Yz = zeta['u'] + b * zeta['x']
    kb = zeta['u'] + b * zeta['x'] + bd['x']
    eta = mu * Wx
    tau = vt * bd['v']
    Lk = zeta['vv']
    Yk = zeta['uv'] + b * zeta['vx']
    Lkb = zeta['uv'] + bd['v'] * zeta['x'] + b * zeta['vx'] + bd['vx']
    Lomb = D['Wuv'] + bd['v'] * Wx + b * D['Wvx']
    Ykb = zeta['uu'] + bd['u'] * zeta['x'] + b * zeta['ux'] + bd['ux'] + \
          b * (zeta['ux'] + bd['x'] * zeta['x'] + b * zeta['xx'] + bd['xx'])
    Leta = mu * (D['Wvx'] - zeta['v'] * Wx)
    Yeta = mu * (D['Wux'] + b * D['Wxx'] - Yz * Wx)
    Eeta = (mu * mu) * (D['Wxx'] - zeta['x'] * Wx)
    Ltau = tau * (zeta['v'] - om.scale(2)) + vt * bd['vv']
    Ytau = tau * (Yz - omb.scale(2)) + vt * (bd['uv'] + b * bd['vx'])
    Etau = mu * (tau * (zeta['x'] - Wx.scale(2)) + vt * bd['vx'])
    # ---- eq:tl5-ricci3
    Ric = {}
    Ric['LL'] = -Lk + (om * k).scale(2) - k * k
    Ric['YY'] = -Ykb + (omb * kb).scale(2) - kb * kb
    Ric['LE'] = -Leta + Ltau + (k * tau).scale(2)
    Ric['YE'] = -Yeta - Ytau - (kb * tau).scale(2)
    Ric['LY'] = -Lkb - Lomb.scale(2) - k * kb + Om2 * (Eeta.scale(2) + Etau.scale(2) + (eta * eta).scale(4)
                                                       + (eta * tau).scale(8) - (tau * tau).scale(4))
    Ric['EE'] = -Eeta.scale(2) - (eta * eta).scale(2) - (tau * tau).scale(2) + \
                ((Lkb + Yk + (k * kb).scale(2)) * iOm2).scale(Fr(1, 2))
    # ---- prop:tl5-components
    M = {}; G = {}
    for name, P in (('A', Ad), ('B', Bd)):
        pL = P['v']; pY = P['u'] + b * P['x']; pE = mu * P['x']
        LpL = P['vv']
        LpY = P['uv'] + bd['v'] * P['x'] + b * P['vx']
        YpY = P['uu'] + bd['u'] * P['x'] + b * P['ux'] + b * (P['ux'] + bd['x'] * P['x'] + b * P['xx'])
        LpE = mu * (P['vx'] - zeta['v'] * P['x'])
        YpE = mu * (P['ux'] + b * P['xx'] - Yz * P['x'])
        EpE = (mu * mu) * (P['xx'] - zeta['x'] * P['x'])
        hLY = LpY - ((Om2 * (eta + tau)) * pE).scale(2)       # L(psi_Y) - 2 Omega^2 (eta + tau) psi_E
        hEE = EpE - ((kb * pL + k * pY) * iOm2).scale(Fr(1, 2))
        box = -(hLY * iOm2) + hEE
        M[name] = {
            'LL': LpL - (om * pL).scale(2) + pL * pL,
            'YY': YpY - (omb * pY).scale(2) + pY * pY,
            'LY': hLY + pL * pY,
            'EE': hEE + pE * pE,
            'LE': LpE - (eta + tau) * pL + pL * pE,
            'YE': YpE - (eta - tau) * pY + pY * pE,
        }
        G[name] = dict(L=pL, Y=pY, E=pE, box=box)
    def dd(p, q):
        return -((G[p]['L'] * G[q]['Y'] + G[p]['Y'] * G[q]['L']) * iOm2).scale(Fr(1, 2)) + G[p]['E'] * G[q]['E']
    Nn = {XZ: Ric[XZ] - M['A'][XZ] - M['B'][XZ] for XZ in Ric}
    f = {}
    f['ll'] = Nn['LL'] * rho
    f['ln'] = ((Nn['LY'] * iOm2).scale(Fr(1, 2))) * rho
    f['nn'] = (((Nn['YY'] * iOm2) * iOm2).scale(Fr(1, 4))) * rho
    f['lx'] = Nn['LE'] * rho
    f['nx'] = ((Nn['YE'] * iOm2).scale(Fr(1, 2))) * rho
    EpE_A = (mu * mu) * (Ad['xx'] - zeta['x'] * Ad['x']); EpE_B = (mu * mu) * (Bd['xx'] - zeta['x'] * Bd['x'])
    coll = Lkb + Yk + (k * kb).scale(2) + kb * (G['A']['L'] + G['B']['L']) + k * (G['A']['Y'] + G['B']['Y'])
    NEE = -Eeta.scale(2) - (eta * eta).scale(2) - (tau * tau).scale(2) + (coll * iOm2).scale(Fr(1, 2)) \
          - EpE_A - G['A']['E'] * G['A']['E'] - EpE_B - G['B']['E'] * G['B']['E']
    f['xx'] = NEE * rho
    dAB = dd('A', 'B')
    f['11'] = -(G['A']['box'] + dd('A', 'A') + dAB) * rho
    f['22'] = -(G['B']['box'] + dd('B', 'B') + dAB) * rho
    return f, dict(R=R, mu=mu, Om2=Om2, opx=opx, omx=omx, w=w, cosh=cosh)
