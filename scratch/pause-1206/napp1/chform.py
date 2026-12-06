"""The chapter's residual formula (eq:tl5-components, eq:tl5-derivatives, eq:tl5-frame-derivatives), built symbolically
from symbols for the 2-jets of the five fields, exactly as written in chapter 87.  q stands for sqrt(w), w = 1 - x^2;
ES = e^S, OM2 = e^{2W}.  Returns the eight components f_ab / rho as sympy expressions."""
import sympy as sp

x, q, ES, OM2 = sp.symbols('x q ES OM2')
FN = ('R', 'm', 'n', 'W', 's')
D2 = ('', 'u', 'v', 'x', 'uu', 'uv', 'vv', 'ux', 'vx', 'xx')
J = {f: {d: sp.Symbol(f + ('_' + d if d else '')) for d in D2} for f in FN}

def build():
    R, m, n, W, s = (J[f] for f in FN)
    w = (1 + x) * (1 - x)
    l = {a: R[a] / R[''] for a in ('u', 'v', 'x')}
    ll = {}
    for ab in ('uu', 'uv', 'vv', 'ux', 'vx', 'xx'):
        ll[ab] = R[ab] / R[''] - l[ab[0]] * l[ab[1]]
    S, P, Q = {}, {}, {}
    for a in ('', 'u', 'v', 'uu', 'uv', 'vv'):
        S[a] = ((1 + x) * m[a] + (1 - x) * n[a]) / 3
        P[a] = (2 * (1 + x) * m[a] - (1 - x) * n[a]) / 3
        Q[a] = (2 * (1 - x) * n[a] - (1 + x) * m[a]) / 3
    def xder(mm, nn, mx, nx):
        return ((mm - nn + (1 + x) * mx + (1 - x) * nx) / 3,
                (2 * mm + nn + 2 * (1 + x) * mx - (1 - x) * nx) / 3,
                (-2 * nn - mm + 2 * (1 - x) * nx - (1 + x) * mx) / 3)
    S['x'], P['x'], Q['x'] = xder(m[''], n[''], m['x'], n['x'])
    S['xx'] = (2 * m['x'] - 2 * n['x'] + (1 + x) * m['xx'] + (1 - x) * n['xx']) / 3
    P['xx'] = (4 * m['x'] + 2 * n['x'] + 2 * (1 + x) * m['xx'] - (1 - x) * n['xx']) / 3
    Q['xx'] = (-4 * n['x'] - 2 * m['x'] + 2 * (1 - x) * n['xx'] - (1 + x) * m['xx']) / 3
    for a in ('u', 'v'):
        S[a + 'x'], P[a + 'x'], Q[a + 'x'] = xder(m[a], n[a], m[a + 'x'], n[a + 'x'])
    ze, A, B = {}, {}, {}
    for a in ('u', 'v', 'uu', 'uv', 'vv', 'ux', 'vx'):
        ze[a] = (l[a] if a in l else ll[a]) - S[a]
        A[a] = (l[a] if a in l else ll[a]) + P[a]
        B[a] = (l[a] if a in l else ll[a]) + Q[a]
    ze['x'] = l['x'] - S['x'] + x / w
    A['x'] = l['x'] + P['x'] + 1 / (2 * (1 + x))
    B['x'] = l['x'] + Q['x'] - 1 / (2 * (1 - x))
    ze['xx'] = ll['xx'] - S['xx'] + (1 + x**2) / w**2
    A['xx'] = ll['xx'] + P['xx'] - 1 / (2 * (1 + x)**2)
    B['xx'] = ll['xx'] + Q['xx'] - 1 / (2 * (1 - x)**2)
    b = {}
    for a in ('', 'u', 'v', 'uv', 'vv'):
        b[a] = w * s[a]
    b['x'] = w * s['x'] - 2 * x * s['']
    for a in ('u', 'v'):
        b[a + 'x'] = w * s[a + 'x'] - 2 * x * s[a]
    b['xx'] = w * s['xx'] - 4 * x * s['x'] - 2 * s['']
    bb = b['']
    mu = 2 * q * ES / R['']                 # e^{-zeta} = 2 sqrt(w) e^S / R
    th = 1 / (4 * mu * OM2)                 # vartheta = e^{zeta - 2W}/4
    tau = th * b['v']
    Yze = ze['u'] + bb * ze['x']
    om, omb = W['v'], W['u'] + bb * W['x']
    k, kb = ze['v'], ze['u'] + bb * ze['x'] + b['x']
    eta = mu * W['x']
    Lk = ze['vv']; Yk = ze['uv'] + bb * ze['vx']
    Lkb = ze['uv'] + b['v'] * ze['x'] + bb * ze['vx'] + b['vx']
    Lomb = W['uv'] + b['v'] * W['x'] + bb * W['vx']
    Ykb = ze['uu'] + b['u'] * ze['x'] + bb * ze['ux'] + b['ux'] + bb * (ze['ux'] + b['x'] * ze['x'] + bb * ze['xx'] + b['xx'])
    Leta = mu * (W['vx'] - ze['v'] * W['x'])
    Yeta = mu * (W['ux'] + bb * W['xx'] - Yze * W['x'])
    Eeta = mu * mu * (W['xx'] - ze['x'] * W['x'])
    Ltau = tau * (ze['v'] - 2 * om) + th * b['vv']
    Ytau = tau * (Yze - 2 * omb) + th * (b['uv'] + bb * b['vx'])
    Etau = mu * (tau * (ze['x'] - 2 * W['x']) + th * b['vx'])
    O2 = OM2
    Ric = {}
    Ric['LL'] = -Lk + 2 * om * k - k * k
    Ric['YY'] = -Ykb + 2 * omb * kb - kb * kb
    Ric['LE'] = -Leta + Ltau + 2 * k * tau
    Ric['YE'] = -Yeta - Ytau - 2 * kb * tau
    Ric['LY'] = -Lkb - 2 * Lomb - k * kb + O2 * (2 * Eeta + 2 * Etau + 4 * eta * eta + 8 * eta * tau - 4 * tau * tau)
    Ric['EE'] = -2 * Eeta - 2 * eta * eta - 2 * tau * tau + (Lkb + Yk + 2 * k * kb) / (2 * O2)
    def psiq(ps):
        d = {}
        d['L'] = ps['v']; d['Y'] = ps['u'] + bb * ps['x']; d['E'] = mu * ps['x']
        d['LL'] = ps['vv']; d['LY'] = ps['uv'] + b['v'] * ps['x'] + bb * ps['vx']
        d['YY'] = ps['uu'] + b['u'] * ps['x'] + bb * ps['ux'] + bb * (ps['ux'] + b['x'] * ps['x'] + bb * ps['xx'])
        d['LE'] = mu * (ps['vx'] - ze['v'] * ps['x'])
        d['YE'] = mu * (ps['ux'] + bb * ps['xx'] - Yze * ps['x'])
        d['EE'] = mu * mu * (ps['xx'] - ze['x'] * ps['x'])
        return d
    dA, dB = psiq(A), psiq(B)
    def M(d):
        hLY = d['LY'] - 2 * O2 * (eta + tau) * d['E']
        hEE = d['EE'] - (kb * d['L'] + k * d['Y']) / (2 * O2)
        return {'LL': d['LL'] - 2 * om * d['L'] + d['L'] * d['L'],
                'YY': d['YY'] - 2 * omb * d['Y'] + d['Y'] * d['Y'],
                'LY': hLY + d['L'] * d['Y'], 'EE': hEE + d['E'] * d['E'],
                'LE': d['LE'] - (eta + tau) * d['L'] + d['L'] * d['E'],
                'YE': d['YE'] - (eta - tau) * d['Y'] + d['Y'] * d['E'],
                'box': -hLY / O2 + hEE}
    MA, MB = M(dA), M(dB)
    def ip(d1, d2):
        return -(d1['L'] * d2['Y'] + d1['Y'] * d2['L']) / (2 * O2) + d1['E'] * d2['E']
    N = {k_: Ric[k_] - MA[k_] - MB[k_] for k_ in ('LL', 'YY', 'LY', 'LE', 'YE', 'EE')}
    f = {'ll': N['LL'], 'ln': N['LY'] / (2 * O2), 'nn': N['YY'] / (4 * O2 * O2), 'lx': N['LE'],
         'nx': N['YE'] / (2 * O2), 'xx': N['EE'],
         '11': -(MA['box'] + ip(dA, dA) + ip(dA, dB)), '22': -(MB['box'] + ip(dB, dB) + ip(dA, dB))}
    return f
