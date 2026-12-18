#!/usr/bin/env python3
"""RR20 check 5: the location constants of sec:tab-a-pieces (every column recomputed from its defining inequality,
exact rationals), the crossings table sec:tab-a-crossings (every row), the arithmetic of lem:s14-sextic-large (b),
lem:s14-crossings and prop:s14-damping-distance."""
import os, pickle, re, math
from fractions import Fraction as F
from sympy import symbols, Rational as Q, expand, Poly, sqrt, diff, nsimplify
import mpmath as mp
mp.mp.dps = 40
io, x, s, S, T, eps0 = symbols('iota x s S T epsilon0')
d = pickle.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sextic.pkl'), 'rb'))
E0 = Q(625, 64); h = Q(1, 10**6)
R1 = expand(d['R1'].subs(eps0, E0)); R2 = expand(d['R2'].subs(eps0, E0)); R3 = expand(d['R3'].subs(eps0, E0))

def maj(p, vars_):
    P = Poly(p, *vars_)
    def f(*vals):
        tot = 0
        for m, c in zip(P.monoms(), P.coeffs()):
            t = abs(c)
            for vv, k in zip(vals, m):
                t *= vv**k
            tot += t
        return tot
    return f
R2b = maj(R2, (io, x)); R3b = maj(R3, (io,))
R2pb = maj(diff(R2, io), (io, x)); R3pb = maj(diff(R3, io), (io,))
Nb = lambda Sv, Tv: R2b(Sv, Tv) + h*R3b(Sv)
Npb = lambda Sv, Tv: R2pb(Sv, Tv) + h*R3pb(Sv)
RB = expand(R1.subs(io, 2 + x + s)); Ra = expand(R1.subs(io, (3*x + 10)/4 + s))
MB = maj(RB, (s, x)); MBp = maj(diff(RB, s), (s, x)); Ma = maj(Ra, (s, x)); Map = maj(diff(Ra, s), (s, x))
c0 = lambda X: X*X + Q(5866, 1683)*X + Q(5000, 561)
r = lambda t: Q(nsimplify(t)) if not isinstance(t, F) else Q(t.numerator, t.denominator)

print('Table B (root near 2+x):')
rowsB = [('0.018', '0.5', '0.001', '0.40', 144, 157, '0.3184', '2.004', '4.6e-4', '3.34e-3', 11, '0.04'),
         ('0.5', '4', '0.001', '2.56', 4090, 532, '13.09', '2.004', '3.2e-4', '8.9e-5', 39, '0.004'),
         ('4', '16', '0.002', '7.25', 135000, 12200, '105.0', '14.008', '1.3e-3', '2.9e-4', 321, '0.1'),
         ('16', '70', '0.03', '14.5', 9530000, 762000, '418.7', '68.12', '0.0228', '5.53e-3', 5155, '29')]
for xa, xb, rho, ds, M0, M1, Qm, Qpm, hMQ, LX, mc, eB in rowsB:
    xa, xb, rho, ds, Qm, Qpm, hMQ, LX, eB = [Q(t) for t in (xa, xb, rho, ds, Qm, Qpm, hMQ, LX, eB)]
    M0c = MB(rho, xb) + h*Nb(2 + xb + rho, xb)
    M1c = MBp(rho, xb) + h*Npb(2 + xb + rho, xb)
    Qmc = 2*(ds - rho)**2
    Qpc = 4*rho + max(2, xb - 2)
    LXc = h*(M1/Qm + M0*Qpm/Qm**2)
    eBc = LX*mc/(1 - LX)
    dsc = sqrt(Q(1683, 128)*xa) if xa >= Q(1, 2) else None
    maxc = c0(xb) + (Q(1030, 100000) if xb <= 16 else Q(143, 100))
    print(' [%s,%s] M0 %.4g<=%d %s | M1 %.4g<=%d %s | Qmin<=%.5f %s | Qpmax>=%.4f %s | hM0/Qmin=%.3g<=%s %s, <=rho %s |'
          ' L>=%.4g<=%s %s | eB/h>=%.4g<=%s %s | maxc>=%.2f %s | d*<=%s %s' % (
          xa, xb, float(M0c), M0, M0c <= M0, float(M1c), M1, M1c <= M1, float(Qmc), Qm <= Qmc, float(Qpc), Qpm >= Qpc,
          float(h*M0/Qm), float(hMQ), h*M0/Qm <= hMQ, h*M0/Qm <= rho, float(LXc), float(LX), LXc <= LX,
          float(eBc), float(eB), eBc*h <= eB*h, float(maxc), mc >= maxc, dsc and float(dsc), (ds <= dsc) if dsc else 'from (iv)'))

print('Table P (complex root):')
rowsP = [('0.03', '0.5', '0.003', '0.628', '2.57', '0.389', '2.54', '3.84', 2150, 1900, 2141, '0.968', '15.32',
          '0.00223', '0.0372', '0.002192', 85),
         ('0.5', '4', '0.003', '2.56', '7.26', '2.53', '7.24', '9.09', 58200, 21200, 58100, '25.86', '43.50',
          '0.00226', '0.00461', '0.00225', 11),
         ('4', '16', '0.006', '7.25', '14.6', '7.23', '14.1', '20.3', 1060000, 178000, 1060000, '209.4', '85.63',
          '0.00507', '0.002921', '0.00506', 15),
         ('16', '35', '0.01', '14.5', '21.5', '14.0', '19.9', '35.0', 6610000, 670000, 6610000, '811.1', '122.7',
          '0.00815', '0.00206', '0.00815', 17),
         ('35', '70', '0.03', '21.4', '30.4', '19.8', '25.2', '60.5', 36000000, 2200000, 36000000, '1691', '161.8',
          '0.0213', '0.00334', '0.0213', 72)]
d2 = lambda X: Q(1683, 128)*X
b2 = lambda X: (Q(1715, 8)*X - X*X - 4)/16
z2 = lambda X: (8*X*X + Q(2195, 8)*X + 96)/16
for row in rowsP:
    xa, xb, rho, dm, dp, bm, bp, rp = [Q(t) for t in row[:8]]
    M0, M1, Mz = row[8:11]
    Vm, Vpm, hMV, LX, Xz = [Q(t) for t in row[11:16]]
    eP = row[16]
    ok_geom = (dm**2 <= d2(xa), dp**2 >= d2(xb), bm**2 <= b2(xa), bp**2 >= b2(xb), rp**2 >= z2(xb))
    M0c = Ma(bp + rho, xb) + h*Nb(rp + rho, xb)
    M1c = Map(bp + rho, xb) + h*Npb(rp + rho, xb)
    Mzc = Ma(bp, xb) + h*Nb(rp, xb)
    Vmc = 2*(dm - rho)*(2*bm - rho)
    Vpc = 2*(dp + rho) + 2*(2*bp + rho)
    LXc = h*(M1/Vm + M0*Vpm/Vm**2)
    Xzc = h*Mz/(4*dm*bm)
    ePc = LX*Xz/(1 - LX)
    print(' [%s,%s] geom %s | M0 %.4g<=%d %s | M1 %.4g<=%d %s | Mz %.4g<=%d %s | Vmin<=%.4f %s | Vpmax>=%.4f %s |'
          ' hM0/Vmin=%.4g<=%s %s <=rho %s | L>=%.4g<=%s %s | Xz>=%.5g<=%s %s | eP/h>=%.3f<=%d %s' % (
          xa, xb, all(ok_geom), float(M0c), M0, M0c <= M0, float(M1c), M1, M1c <= M1, float(Mzc), Mz, Mzc <= Mz,
          float(Vmc), Vm <= Vmc, float(Vpc), Vpm >= Vpc, float(h*M0/Vm), float(hMV), h*M0/Vm <= hMV, h*M0/Vm <= rho,
          float(LXc), float(LX), LXc <= LX, float(Xzc), float(Xz), Xzc <= Xz, float(ePc/h), eP, ePc <= eP*h))
    if not all(ok_geom):
        print('    geometry detail:', ok_geom, float(sqrt(d2(xa))), float(sqrt(d2(xb))), float(sqrt(b2(xa))), float(sqrt(b2(xb))), float(sqrt(z2(xb))))
print(' first row Xz/(1-L) =', float(Q('0.002192')/(1 - Q('0.0372'))), '< 0.0023')

# ---- lem:s14-sextic-large (b)
DQ = lambda X: X*X - Q(1715, 8)*X + 4
print('(b): Delta(0.018)=%.5f  -Delta(0.03)=%.5f  sqrt/4=%.5f' % (float(DQ(Q('0.018'))), float(-DQ(Q('0.03'))),
      float(sqrt(Q('2.4304'))/4)))
print('     0.0425*2*0.0602^2 =', float(Q('0.0425')*2*Q('0.0602')**2), '  M_a(0.45,0.03)+hN(2.98,0.03) =',
      float(Ma(Q('0.45'), Q('0.03')) + h*Nb(Q('2.98'), Q('0.03'))), '(< 94)')

# ---- crossings table
Pi0 = lambda X: Q(9, 8)*X*X - Q(10598081, 215424)*X - Q(5719855, 71808)
TAB = '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/chapters/96-tables.md'
txt = open(TAB, encoding='utf-8').read().split('\n')
rows = [ln for ln in txt[180:232] if re.match(r'^\| \d', ln)]
fails = []
mins = {}
nmin = lambda a, b: a if abs(a) <= abs(b) else b
for ln in rows:
    p = [c.strip().replace('−', '-') for c in ln.strip('|').split('|')]
    n = int(p[0])
    gam = n*n - Q(866*n - 10000, 1683)
    assert gam == c0(Q(n - 2))
    Kn = (n - 2)*10**6 + gam
    sig = Q(4*n*n, 3) - Q(12213761*n, 242352) + Q(62580515, 969408)
    assert sig == Q(2, 3)*Pi0(Q(4*n - 10, 3)), n
    Kp = Q((4*n - 10)*10**6, 3) + sig
    def nearest(Kv):
        L = math.isqrt(int(Kv) + 1) - 1
        best = min((abs(LL*(LL + 2) - Kv), LL) for LL in (L - 1, L, L + 1, L + 2) if LL >= 1)
        return best[1]
    l1 = nearest(Kn); l2 = nearest(Kp)
    df1 = l1*(l1 + 2) - Kn; df2 = l2*(l2 + 2) - Kp
    ok = (abs(float(gam) - float(p[1])) <= 0.005 and l1 == int(p[2]) and abs(float(df1) - float(p[3])) <= 0.005
          and abs(float(sig) - float(p[4])) <= 0.005 and abs(float(Kp) - float(p[5])) <= 0.005 and l2 == int(p[6])
          and abs(float(df2) - float(p[7])) <= 0.005 and abs(df1) <= l1 and abs(df2) <= l2)
    if not ok:
        fails.append((n, float(gam), l1, float(df1), float(sig), float(Kp), l2, float(df2), p))
    g1 = 'a' if n <= 17 else 'b'; g2 = 'c' if n <= 28 else 'd'
    mins[g1] = df1 if g1 not in mins else nmin(mins[g1], df1)
    mins[g2] = df2 if g2 not in mins else nmin(mins[g2], df2)
print('crossings rows:', len(rows), ' failures:', fails)
print('least moduli: n<=17 %.6f, n>=18 %.6f, (prime) n<=28 %.6f, n>=29 %.6f' % tuple(float(mins[k]) for k in 'abcd'))
print('vs lemma bounds 3.1, 33, 27, 103')

# ---- lem:s14-crossings arithmetic
print('crossings (a):', 2.94 + 0.1 + 0.011 + 35.5*325e-6, 2.94 + 29 + 0.43 + 103.5*2716e-6)
print('   c0prime(16)=%.4f c0prime(50)=%.4f  c0(15.01)+0.0103=%.3f  c0(49.01)+0.43=%.3f' % (
      32 + 5866/1683, 100 + 5866/1683, float(c0(Q('15.01'))) + 0.0103, float(c0(Q('49.01'))) + 0.43))
print('   hc+dC+eB <= ', 5155e-6 + 2.94e-6 + 29e-6, '; 321+2.94+0.1 =', 321 + 2.94 + 0.1, '; 2684+2.94+29 =', 2684 + 2.94 + 29)
print('crossings (b):', (4/3)*19.94 + (2/3)*(0.57 + 49.2*440e-6), (4/3)*74.94 + (2/3)*(4.17 + 108.4*1430e-6))
print('   |x-x_n| <= (2/3)1995e-6 + (4/3)(2.94+85)e-6 =', (2/3)*1995e-6 + (4/3)*(2.94 + 85)*1e-6,
      '; 2*619/3+4*(19.94)/3 =', 2*619/3 + 4*19.94/3, '; 2*1995/3+4*74.94/3 =', 2*1995/3 + 4*74.94/3)
print('   max|Pi0| on [0,35] =', max(abs(float(Pi0(Q(i, 100)))) for i in range(0, 3501)),
      ' on [35,70] =', max(abs(float(Pi0(Q(i, 100)))) for i in range(3500, 7001)))
# prop:s14-damping-distance numbers
a = lambda X: (3*X + 10)/4
print('damping-distance: 2.018 - 11e-6 - 0.04e-6 =', 2.018 - 11e-6 - 0.04e-6, '; a(0.018)-0.45 =', float(a(Q('0.018')) - Q('0.45')),
      '; a(0.03)+0.45 =', float(a(Q('0.03')) + Q('0.45')), '; a(0.03)-0.0023 =', float(a(Q('0.03')) - Q('0.0023')),
      '; a(0.5)+0.0023 =', float(a(Q('0.5')) + Q('0.0023')))
print('   x>=0.5: iota_B >= 2.5 - 5155e-6 - 29e-6 =', 2.5 - 5155e-6 - 29e-6, '; Re iota_P >= a(0.5) - 1995e-6/2 - 85e-6 =',
      2.875 - 1995e-6/2 - 85e-6)
