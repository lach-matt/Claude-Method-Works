"""RR63: the location constants of sec:tab-a-pieces (96-tables.md lines 116-170), exact rational arithmetic.

Majorants are built from the printed re-expansions and majorants (lines 43-58), parsed by parse.py.
Square roots are compared by squaring (all quantities positive).
"""
import sys
sys.path.insert(0, '/tmp/claude-0/s/973586964190/scratchpad/fullread/RR63/checks')
from fractions import Fraction as F
import sympy as sp
from parse import to_expr, lines, s, x, S, T

L = lines()
h = F(1, 10**6)
ok = True


def rep(name, cond, extra=''):
    global ok
    print(('OK   ' if cond else 'FAIL ') + name + ('  ' + extra if extra else ''))
    ok = ok and bool(cond)


def majorant(poly):
    P = sp.Poly(sp.expand(poly), s, x)
    return sp.expand(sum(abs(c) * S**m[0] * T**m[1] for m, c in P.terms()))


RB = to_expr(L[42].split('=', 1)[1] + ' ' + L[43].strip().rstrip(','))
Ra = to_expr(L[44].split('=', 1)[1] + ' ' + L[45].strip() + ' ' + L[46].strip().rstrip('.'))
MB = majorant(RB)
MBd = majorant(sp.diff(RB, s))
Ma = majorant(Ra)
Mad = majorant(sp.diff(Ra, s))
Rb2 = to_expr(L[53].split('=', 1)[1] + ' ' + L[54].strip().rstrip(','))
Rb3 = to_expr(L[55].split('=', 1)[1].strip().rstrip(','))
Rb2d = to_expr(L[56].split('=', 1)[1].strip().rstrip(','))
Rb3d = to_expr(L[57].split('=', 1)[1].strip().rstrip(','))


def ev(expr, SS, TT):
    return m(expr, SS, TT)


def toF(v):
    return F(str(sp.Rational(v.p, v.q))) if isinstance(v, sp.Rational) else F(v)


def Nbar(SS, TT):
    return ev(Rb2, SS, TT) + h * ev(Rb3, SS, TT)


def Nbard(SS, TT):
    return ev(Rb2d, SS, TT) + h * ev(Rb3d, SS, TT)


def m(f, SS, TT):
    v = sp.Rational(f.subs({S: sp.Rational(SS.numerator, SS.denominator), T: sp.Rational(TT.numerator, TT.denominator)}))
    return F(int(v.p), int(v.q))


def num(t):
    t = t.strip().replace('−', '-')
    if '·10' in t:
        a, b = t.split('·10')
        sup = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9', '⁻': '-'}
        ex = ''.join(sup[c] for c in b)
        return F(a) * F(10)**int(ex)
    return F(t)


def table(start):
    rows = []
    j = start
    while L[j - 1].startswith('|'):
        cells = [c.strip() for c in L[j - 1].strip().strip('|').split('|')]
        if not cells[0].startswith('---') and cells[0] not in ('x_a',):
            rows.append([num(c) for c in cells])
        j += 1
    return rows


def sqrt_ge(a, b2):   # a >= sqrt(b2)
    return a >= 0 and a * a >= b2


def sqrt_le(a, b2):   # a <= sqrt(b2)
    return a <= 0 or a * a <= b2


maxc = {F(1, 2): 11, F(4): 39, F(16): 321, F(70): 5155}
# --- the root near 2 + x
lnB = [j for j in range(1, len(L) + 1) if L[j - 1].startswith('| x_a | x_b | ϱ | d_* |')][0]
for r in table(lnB):
    xa, xb, rho, ds, M0, M1, Qmin, Qdmax, hMQ, LX, mc, eBh = r
    tag = f'B row [{float(xa)},{float(xb)}]'
    S1 = 2 + xb + rho
    need0 = m(MB, rho, xb) + h * Nbar(S1, xb)
    need1 = m(MBd, rho, xb) + h * Nbard(S1, xb)
    rep(tag + ' M0', M0 >= need0, f'{float(need0):.6g} <= {float(M0)}')
    rep(tag + ' M1', M1 >= need1, f'{float(need1):.6g} <= {float(M1)}')
    if xa != F(18, 1000):
        rep(tag + ' d_* <= sqrt(1683 x_a/128)', sqrt_le(ds, F(1683) * xa / 128), f'{float((F(1683)*xa/128))**0.5:.6f}')
    rep(tag + ' Qmin <= 2(d*-rho)^2', Qmin <= 2 * (ds - rho)**2, f'{float(2*(ds-rho)**2):.6g}')
    rep(tag + " Q'max", Qdmax >= 4 * rho + max(F(2), xb - 2), f'{float(4*rho+max(F(2),xb-2))}')
    q = h * M0 / Qmin
    rep(tag + ' hM0/Qmin column >= value and <= rho', hMQ >= q and hMQ <= rho, f'{float(q):.6g}')
    lx = h * (M1 / Qmin + M0 * Qdmax / Qmin**2)
    rep(tag + ' L_Xi', LX >= lx and LX < 1, f'{float(lx):.6g} <= {float(LX)}')
    rep(tag + ' max c', mc == maxc[xb])
    eb = LX * mc / (1 - LX)
    rep(tag + ' e_B/h', eBh >= eb, f'{float(eb):.6g} <= {float(eBh)}')

# --- the complex root
lnP = [j for j in range(1, len(L) + 1) if L[j - 1].startswith('| x_a | x_b | ϱ | d⁻ |')][0]
lnP2 = [j for j in range(1, len(L) + 1) if L[j - 1].startswith('| x_a | x_b | hM₀/V_min |')][0]
T1 = table(lnP)
T2 = table(lnP2)
for r, r2 in zip(T1, T2):
    xa, xb, rho, dm, dp, bm, bp, rp, M0, M1, Mz, Vmin, Vdmax = r
    xa2, xb2, hMV, LX, Xz, ePh = r2
    tag = f'P row [{float(xa)},{float(xb)}]'
    assert (xa, xb) == (xa2, xb2)
    d2 = lambda X: F(1683) * X / 128
    b2 = lambda X: (F(1715) * X / 8 - X * X - 4) / 16
    r2f = lambda X: (8 * X * X + F(2195) * X / 8 + 96) / 16
    rep(tag + ' d-', sqrt_le(dm, d2(xa)), f'{float(d2(xa))**0.5:.6f}')
    rep(tag + ' d+', sqrt_ge(dp, d2(xb)), f'{float(d2(xb))**0.5:.6f}')
    rep(tag + ' b-', sqrt_le(bm, b2(xa)), f'{float(b2(xa))**0.5:.6f}')
    rep(tag + ' b+', sqrt_ge(bp, b2(xb)), f'{float(b2(xb))**0.5:.6f}')
    rep(tag + ' r+', sqrt_ge(rp, r2f(xb)), f'{float(r2f(xb))**0.5:.6f}')
    need0 = m(Ma, bp + rho, xb) + h * Nbar(rp + rho, xb)
    need1 = m(Mad, bp + rho, xb) + h * Nbard(rp + rho, xb)
    needz = m(Ma, bp, xb) + h * Nbar(rp, xb)
    rep(tag + ' M0', M0 >= need0, f'{float(need0):.6g} <= {float(M0)}')
    rep(tag + ' M1', M1 >= need1, f'{float(need1):.6g} <= {float(M1)}')
    rep(tag + ' Mzeta', Mz >= needz, f'{float(needz):.6g} <= {float(Mz)}')
    rep(tag + ' Vmin', Vmin <= 2 * (dm - rho) * (2 * bm - rho), f'{float(2*(dm-rho)*(2*bm-rho)):.6g}')
    rep(tag + " V'max", Vdmax >= 2 * (dp + rho) + 2 * (2 * bp + rho), f'{float(2*(dp+rho)+2*(2*bp+rho)):.6g}')
    q = h * M0 / Vmin
    rep(tag + ' hM0/Vmin column >= value and <= rho', hMV >= q and hMV <= rho, f'{float(q):.6g}')
    lx = h * (M1 / Vmin + M0 * Vdmax / Vmin**2)
    rep(tag + ' L_Xi', LX >= lx and LX < 1, f'{float(lx):.6g} <= {float(LX)}')
    xz = h * Mz / (4 * dm * bm)
    rep(tag + ' Xi_zeta', Xz >= xz, f'{float(xz):.6g} <= {float(Xz)}')
    ep = LX * Xz / (1 - LX) / h
    rep(tag + ' e_P/h', ePh >= ep, f'{float(ep):.6g} <= {float(ePh)}')
    if xa == F(3, 100):
        rep(tag + ' Xi_zeta/(1-L) < 0.0023', Xz / (1 - LX) < F(23, 10000), f'{float(Xz/(1-LX)):.6g}')
# disjointness claims of lem:s14-sextic-large (c)
rhoB = [r[2] for r in table(lnB)]
rep('rho_P < b- in every row', all(r[2] < r[5] for r in T1))
rep('rho_B + rho_P < d- for every pair', max(rhoB) + max(r[2] for r in T1) < min(r[3] for r in T1))
print('ALL OK' if ok else 'SOME FAIL')
