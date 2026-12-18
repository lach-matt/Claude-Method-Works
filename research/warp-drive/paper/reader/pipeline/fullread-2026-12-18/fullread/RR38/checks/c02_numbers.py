"""RR38 check c02: the numbers of Ch 48 (70-resolvent-bounds.md), recomputed with mpmath at 50 digits
(and exact rationals where the text is exact). Prints each claim with the recomputed value; FAIL marks a claim
the recomputation contradicts."""
from mpmath import mp, mpf, sqrt, log, exp, pi, findroot, ceil
from fractions import Fraction as Fr
mp.dps = 50

def ok(cond, msg):
    print(('OK   ' if cond else 'FAIL ') + msg)

def up2(x):  # round up to 2 decimals
    return ceil(x*100)/100

Lam = mpf(14)/5 + log(mpf(33)/5)/2
ok(Lam < mpf('3.7436'), f"l.294 Lambda={Lam}")

# ---------- closed form (cor:rb-closed-form)
ok(mpf('0.21')/mpf('1.4641') > mpf('0.1434'), f"l.192 0.21/1.4641={mpf('0.21')/mpf('1.4641')}")
ok(abs(mpf('0.21')/mpf('1.21')/mpf('1.44') - mpf('0.120523')) < 5e-7 and mpf('0.21')/mpf('1.21')/mpf('1.44') >= mpf('0.120523'),
   f"l.210 af(1.1)/1.44 coefficient {mpf('0.21')/mpf('1.21')/mpf('1.44')}")
ok(1/(1 - 1/mpf('1.44')) >= mpf('3.2727'), f"l.210 1/f(1.2)={1/(1 - 1/mpf('1.44'))}")
ok((6 - 4*mpf('1.21'))/mpf('1.331') >= mpf('0.87152'), f"l.211 {(6 - 4*mpf('1.21'))/mpf('1.331')}")
ok(log(2)/mpf('0.87152') < mpf('0.79534'), f"l.212 {log(2)/mpf('0.87152')}")
ok(sqrt(2)*mpf('0.79534') <= mpf('1.1248'), f"l.212 sqrt2*0.79534={sqrt(2)*mpf('0.79534')}")
ok(2*log(2)/mpf('1.75') <= mpf('0.79217'), f"l.216 {2*log(2)/mpf('1.75')}")

def closed_conditions(l, s):
    kap = l*(l + 2); a = kap + mpf(3)/4; c = mpf(15)/16*a
    i = (mpf(15)/256*a > s**2) and (mpf('0.21')/mpf('1.4641')*a > s**2)
    ii = mpf('0.32727')*sqrt(mpf('0.120523')*a - s**2) > (2 + mpf('1.1248')*s)/sqrt(2) if mpf('0.120523')*a > s**2 else False
    iii = sqrt(c) > 8*s and (sqrt(3)/2*sqrt(c)*log(sqrt(c)/(8*s)) > (2 + mpf('0.79217')*sqrt(kap + 1))/sqrt(2))
    return i, ii, iii
for s, l0 in [(mpf('0.3'), 14), (mpf(1), 19), (mpf(3), 50)]:
    good = [l for l in range(0, 80) if all(closed_conditions(l, s))]
    ok(good[0] == l0 and all(l in good for l in range(l0, 80)), f"l.229 least l for (i)-(iii) at sigma={s}: {good[0]}")
kap = 2600; a = mpf(kap) + mpf(3)/4; c = mpf(15)/16*a
print("   l.854 numbers:", mpf(15)/256*a, mpf('0.21')/mpf('1.4641')*a, mpf('0.120523')*a,
      mpf('0.32727')*sqrt(mpf('0.120523')*a - 9), (2 + mpf('1.1248')*3)/sqrt(2), c, sqrt(c),
      sqrt(3)/2*sqrt(c)*log(sqrt(c)/24), (2 + mpf('0.79217')*51)/sqrt(2))
ok(mpf(15)/256*a > mpf('152.38') and mpf('0.21')/mpf('1.4641')*a > 373 and mpf('0.120523')*a > mpf('313.45')
   and mpf('0.32727')*sqrt(mpf('0.120523')*a - 9) > mpf('5.71') > (2 + mpf('3.3744'))/sqrt(2)
   and c > mpf('2438.2') and sqrt(c) > mpf('49.37') and sqrt(3)/2*mpf('49.37')*log(mpf('49.37')/24) > mpf('30.8')
   and mpf('29.99') > (2 + mpf('0.79217')*51)/sqrt(2), "l.853-855 values at l=50, sigma=3")
Bt = 1/(mpf(15)/256*a - 9)
ok(Bt <= mpf('0.006975'), f"l.857 Btilde_50={Bt}")
mprime = mpf(15)/256; Mp = mpf('0.74362')
X = lambda B, s, m=mprime, M=Mp: (1 + sqrt(1 + 2*m*(M + 2*s)*B))/(2*m)
ok(X(Bt, 3)**2 < mpf('292.1') and kap*Bt**2 < mpf('0.127') and X(Bt, 3)**2 + kap*Bt**2 < mpf('17.1')**2,
   f"l.857-858 X^2={X(Bt,3)**2}, kB^2={kap*Bt**2}")

# ---------- weight on I (lem:morawetz-weight-interval) evaluations l.475-480
def eta(y): return (1 - y)*y**mpf(1.5)
Pbar = lambda z: 2 - mpf(39)/8*z + mpf(53)/8*z**3
z0 = sqrt(mpf(39)/159)
ok(z0 < mpf('0.4953') and Pbar(z0) > mpf('0.3902') and abs(Pbar(z0) - (2 - mpf(13)/4*z0)) < 1e-40, f"l.441 z0={z0}, Pbar(z0)={Pbar(z0)}")
def bounds(l):
    kap = l*(l + 2); c = 2*kap - mpf(9)/4
    b_i = 2**mpf(-1.5)
    e0 = mpf(1677)/2048; d = e0*c - mpf(9)/16
    b_ii = 2**mpf(-2.5)*(2 - mpf(2209)/(256*d)) if d >= mpf(94)/7 else 2**mpf(-2.5)*(2 - mpf(329)/256 + 49*d/1024)
    b_iii = min(mpf(25)/1944 + mpf(392)/19683*c, mpf('0.03658') + mpf('0.012624')*c, mpf('0.09213') + mpf('0.0071190')*c)
    b_iv = mpf(15)/1024*(mpf(8899)/4096 + mpf(49)/64*c)
    return b_i, b_ii, b_iii, b_iv, d
for l in [1, 2, 3, 4, 5, 6, 20]:
    print("   l.475 l=", l, [round(float(v), 6) for v in bounds(l)])
ok(bounds(1)[3] == mpf(309885)/4194304 and mpf(309885)/4194304 > mpf('0.07388'), "l.475 l=1 (iv)")
ok(mpf(780285)/4194304 > mpf('0.1860') and abs(bounds(2)[3] - mpf(780285)/4194304) < 1e-40, "l.475 l=2 (iv)")
ok(bounds(1)[1] > mpf('0.147') and bounds(2)[1] > mpf('0.216') and bounds(1)[2] > mpf('0.0839') and bounds(2)[2] > mpf('0.190'),
   "l.476 l=1,2 (ii),(iii)")
vals = {3: (mpf('0.2847'), mpf('0.2896'), mpf('0.3430')), 4: (mpf('0.3122'), mpf('0.4178'), mpf('0.5449')),
        5: (mpf('0.3257'), mpf('0.5744'), mpf('0.7916')), 6: (mpf('0.3335'), mpf('0.7595'), mpf('1.083')),
        20: (mpf('0.3514'), mpf('6.33'), mpf('9.87'))}
for l, (v2, v3, v4) in vals.items():
    bi, bii, biii, biv, d = bounds(l)
    ok(d >= mpf(94)/7 and bii > v2 and biii >= v3 and biv >= v4, f"l.477-479 l={l}: d>=94/7, (ii)>{v2}, (iii)>={v3}, (iv)>={v4}")
omega = {1: mpf('0.07388'), 2: mpf('0.1860'), 3: mpf('0.2847'), 4: mpf('0.3122'), 5: mpf('0.3257'), 6: mpf('0.3335'),
         20: mpf('0.3514')}
for l in [1, 2, 3, 4, 5, 6, 20]:
    bi, bii, biii, biv, d = bounds(l)
    ok(min(bi, bii, biii, biv) >= omega[l], f"l.437 omega_{l}={omega[l]} <= min={min(bi,bii,biii,biv)}")

# ---------- prop morawetz-resolvent-l-ge-1 table
def Bmor(s, m, M, w, pI=1, pinf=1):
    return sqrt((2*pI**2/m + (M + 2*pinf*s)**2/w)/w)
ok(24*sqrt(15)/125 < mpf('0.74362') and mpf('3.873')**2 > 15, "l.504 M'")
tab = {1: (23.74, 42.91, 93.78, 281.60), 2: (14.13, 20.03, 38.71, 112.35), 3: (11.26, 14.59, 26.10, 73.68),
       4: (10.73, 13.66, 24.00, 67.27), 5: (10.49, 13.26, 23.10, 64.51), 6: (10.36, 13.04, 22.62, 63.02),
       20: (10.09, 12.58, 21.58, 59.85)}
for l, row in tab.items():
    comp = [Bmor(s, mprime, Mp, omega[l]) for s in (0, 1, 3, 10)]
    ok(all(mpf(str(p)) >= cv and mpf(str(p)) - cv < mpf('0.01') for p, cv in zip(row, comp)),
       f"l.489-497 B_{l}: printed {row} computed {[float(v) for v in comp]}")

# ---------- l = 0
m0 = mpf(3315)/65536; M0 = mpf('0.3999'); w0 = mpf(5899185)/536870912
ok(w0 > mpf('0.010988'), f"l.515 w_I={w0}")
ys = (15 - sqrt(57))/14
ok(mpf('0.5321') < ys < mpf('0.5322') and mpf(3)/2*eta(ys)*(2 - ys) < mpf('0.3999'), f"l.531 y*={ys}, max={mpf(3)/2*eta(ys)*(2-ys)}")
row0 = (70.17, 226.50, 585.53, 1857.54)
comp = [Bmor(s, m0, M0, w0) for s in (0, 1, 3, 10)]
ok(all(mpf(str(p)) >= cv and mpf(str(p)) - cv < mpf('0.03') for p, cv in zip(row0, comp)), f"l.516 B_0 {row0} vs {[float(v) for v in comp]} (w_I exact)")
comp2 = [Bmor(s, m0, M0, mpf('0.010988')) for s in (0, 1, 3, 10)]
ok(all(mpf(str(p)) >= cv for p, cv in zip(row0, comp2)), f"l.516 B_0 with w_I=0.010988: {[float(v) for v in comp2]}")
ok(2*sqrt(6)/27 < mpf('0.18145'), "l.518 max q")
ok((mpf(3)/32)*(14 - mpf(25)/12)/4 > mpf('0.27'), "l.529 >0.27")
Q4 = lambda y: 149*y**4 - 280*y**3 + 177*y**2 - 42*y + 4
dQ4 = lambda y: 596*y**3 - 840*y**2 + 354*y - 42
ok(abs(dQ4(mpf(1)/5) + mpf('0.032')) < 1e-30 and abs(1788*mpf(1)/25 - 1680*mpf(1)/5 + 354 - mpf('89.52')) < 1e-30,
   "l.539 Q4'(1/5)=-0.032, Q4''(1/5)=89.52")
ok(mpf(424)/625 - mpf('0.032')*mpf(1)/20 >= mpf('0.6768') and mpf(424)/625 - mpf('0.032')*(mpf(25)/36 - mpf(1)/5) >= mpf('0.6625'),
   "l.538 0.6768, 0.6625")
ok(mpf('19.2') == mpf(3)/(2*mpf(5)/64) and abs(-dQ4(mpf(1)/16) - mpf('23.011')) < 1e-3 and -dQ4(mpf(1)/16) <= mpf('23.011')
   and Q4(mpf(5)/64) >= mpf('1.6711') and 64/mpf(59) <= mpf('1.085'), f"l.542 {-dQ4(mpf(1)/16)}, {Q4(mpf(5)/64)}")
ok(mpf('19.2') - mpf('1.085') - mpf('23.011')/mpf('1.6711') > 0, f"l.543 {mpf('19.2') - mpf('1.085') - mpf('23.011')/mpf('1.6711')}")
ok(-dQ4(mpf(5)/64) <= mpf('19.187') and Q4(mpf(3)/32) >= mpf('1.3989') and 16 - mpf(32)/29 - mpf('19.187')/mpf('1.3989') > 0,
   f"l.543 second piece {-dQ4(mpf(5)/64)}, {Q4(mpf(3)/32)}, {16 - mpf(32)/29 - mpf('19.187')/mpf('1.3989')}")
for (yl, yr, el, qr) in [(mpf(3)/32, mpf(7)/64, '0.026013', '1.1786'), (mpf(7)/64, mpf(1)/8, '0.032216', '1.0051'),
                        (mpf(1)/8, mpf(3)/20, '0.038669', '0.81293')]:
    ok(eta(yl) >= mpf(el) and Q4(yr) >= mpf(qr) and mpf(3)/8*mpf(el)*mpf(qr) > mpf('0.0114'),
       f"l.545-546 piece [{float(yl)},{float(yr)}]: eta={eta(yl)}, Q4={Q4(yr)}, W>={mpf(3)/8*mpf(el)*mpf(qr)}")
ok(eta(mpf(3)/20) >= mpf('0.049380') and mpf(3)/8*mpf('0.049380')*mpf('0.6768') > mpf('0.0125')
   and mpf(3)/8*mpf(3)/32*mpf('0.6625') > mpf('0.023'), f"l.547 eta(3/20)={eta(mpf(3)/20)}")
ok(Q4(mpf(7)/64) >= Q4(mpf(1)/8) and w0 < mpf('0.0114'), "l.545 pieces above W(4)")
# check eq: is W(4)=min over I numerically
ygrid = [mpf(1)/16 + (mpf(25)/36 - mpf(1)/16)*k/4000 for k in range(4001)]
Wmin = min(mpf(3)/8*eta(y)*Q4(y) for y in ygrid)
ok(abs(Wmin - w0) < 1e-12, f"   orientation: min_I W on grid={Wmin}")

# ---------- prop morawetz-polynomial rows
Th = {
 'A': (lambda z: z + mpf(3)/16*z**2 - mpf(7)/40*z**3),
 'B': (lambda z: z + mpf(9)/20*z**2 - mpf(17)/120*z**3 - mpf(1)/12*z**4),
 'E': (lambda z: z - z**3/3),
 'C': (lambda z: z + mpf(11)/24*z**2 - mpf(9)/40*z**3 - mpf(17)/60*z**4),
 'T': (lambda z: z + mpf(7)/20*z**2 - mpf(3)/40*z**4)}
dTh = {
 'A': (lambda z: 1 + mpf(3)/8*z - mpf(21)/40*z**2),
 'B': (lambda z: 1 + mpf(9)/10*z - mpf(17)/40*z**2 - mpf(1)/3*z**3),
 'E': (lambda z: 1 - z**2),
 'C': (lambda z: 1 + mpf(11)/12*z - mpf(27)/40*z**2 - mpf(17)/15*z**3),
 'T': (lambda z: 1 + mpf(7)/10*z - mpf(3)/10*z**3)}
gfun = {'A': lambda y: 0, 'B': lambda y: 0, 'E': lambda y: 0, 'C': lambda y: 0, 'T': lambda y: y/2}
cons = {'A': (mpf('0.0537'), mpf('0.72'), Fr(18459, 20480), Fr(81, 80)),
        'B': (mpf('0.0718'), mpf('0.735'), Fr(264383, 245760), Fr(49, 40)),
        'E': (mpf('0.0135'), mpf('0.735'), Fr(1001, 1536), Fr(2, 3)),
        'C': (mpf('0.0305'), mpf('0.735'), Fr(74473, 81920), Fr(19, 20)),
        'T': (mpf('0.0814'), mpf('0.65'), Fr(180061, 163840), Fr(51, 40))}
F = lambda q: mpf(q.numerator)/q.denominator
for k in Th:
    z78 = Fr(7, 8); zm = Fr(-7, 18)
    # exact rational evaluation of Theta at 7/8 and at +-1
    coeffs = {'A': [0, 1, Fr(3, 16), Fr(-7, 40)], 'B': [0, 1, Fr(9, 20), Fr(-17, 120), Fr(-1, 12)], 'E': [0, 1, 0, Fr(-1, 3)],
              'C': [0, 1, Fr(11, 24), Fr(-9, 40), Fr(-17, 60)], 'T': [0, 1, Fr(7, 20), 0, Fr(-3, 40)]}[k]
    ev = lambda zz: sum(cc*zz**i for i, cc in enumerate(coeffs))
    pI = max(ev(z78), -ev(zm)); pinf = max(ev(Fr(1)), -ev(Fr(-1)))
    ok(pI == cons[k][2] and pinf == cons[k][3], f"l.645-649 Theta_{k}: p_I={pI}, p_inf={pinf}")
    # orientation: m', M' on a fine grid of I
    yg = [mpf(1)/16 + (mpf(25)/36 - mpf(1)/16)*j/3000 for j in range(3001)]
    mm = min(eta(y)*(4*dTh[k](1 - 2*y) - gfun[k](y)) for y in yg)
    MM = max(abs(eta(y)*(4*dTh[k](1 - 2*y) - 2*gfun[k](y))) for y in yg)
    ok(mm >= cons[k][0] and MM <= cons[k][1], f"   orientation Theta_{k}: grid min phi'-q={float(mm):.5f} (m'={cons[k][0]}), max|phi'-2q|={float(MM):.5f} (M'={cons[k][1]})")
ok((mpf(1)/7)*(mpf(5)/7)**mpf(2.5) < mpf('0.06161'), "l.649 max q Theta_T")
rows = {'A': ('A', '0.0728', (22.66, 42.87, 95.54, 288.77)), "A'": ('A', '0.0756', (22.16, 41.46, 92.09, 278.11)),
        'B': ('B', '0.211', (12.85, 19.51, 40.27, 120.24)), "B'": ('B', '0.224', (12.44, 18.61, 38.04, 113.30)),
        'E': ('E', '0.139', (21.93, 25.97, 40.17, 103.43)), 'C': ('C', '0.325', (13.11, 15.25, 23.64, 62.09)),
        'C3': ('C', '0.352', (12.59, 14.50, 22.10, 57.43)), 'C4': ('C', '0.559', (9.94, 10.92, 15.15, 36.66)),
        'C5': ('C', '0.80', (8.29, 8.87, 11.51, 26.01)), 'C6': ('C', '0.815', (8.21, 8.78, 11.36, 25.56)),
        'S3': ('C', '0.302', (13.62, 15.99, 25.17, 66.71)), 'S4': ('C', '0.515', (10.36, 11.47, 16.17, 39.67)),
        'T2': ('T', '0.19', (12.96, 20.98, 45.44, 138.20))}
Brow = {}
for name, (mult, w, pr) in rows.items():
    m, M, pI, pinf = cons[mult]
    f = lambda s, m=m, M=M, w=w, pI=pI, pinf=pinf: Bmor(s, m, M, mpf(w), F(pI), F(pinf))
    Brow[name] = f
    comp = [f(s) for s in (0, 1, 3, 10)]
    ok(all(mpf(str(p)) >= cv and mpf(str(p)) - cv < mpf('0.01') for p, cv in zip(pr, comp)),
       f"l.657-669 row {name}: printed {pr} computed {[round(float(v), 4) for v in comp]}")

# ---------- prop morawetz-harmonics (B*_l), table l.730-738
Bl = lambda l, s: Bmor(s, mprime, Mp, omega[l])
def Bstar(l, s):
    cand = [Bl(min(l, 6) if l < 20 else 20, s)]
    if l >= 1: cand.append(Brow["A'"](s))
    if l >= 2: cand += [Brow["B'"](s), Brow['E'](s)]
    if l >= 3: cand.append(Brow['C3'](s))
    if l >= 4: cand.append(Brow['C4'](s))
    if l >= 5: cand.append(Brow['C5'](s))
    if l >= 6: cand.append(Brow['C6'](s))
    return min(cand)
def Bstar0(s):
    b0 = Bmor(s, m0, M0, w0)
    return b0 if s < 1 else min(b0, mpf('3.7436')*s/(s**2 - mpf(25)/48))
harm = {0: (70.17, 140.82, 7.82, 2.16, 1.33, 0.38), 1: (22.16, 30.43, 41.46, 66.20, 92.09, 278.11),
        2: (12.44, 14.85, 18.61, 27.88, 38.04, 103.43), 3: (11.26, 12.55, 14.50, 17.89, 22.10, 57.43),
        4: (9.94, 10.30, 10.92, 12.76, 15.15, 36.66), 5: (8.29, 8.50, 8.87, 10.00, 11.51, 26.01),
        6: (8.21, 8.42, 8.78, 9.88, 11.36, 25.56)}
sig = [mpf(0), mpf(1)/2, mpf(1), mpf(2), mpf(3), mpf(10)]
for l, pr in harm.items():
    comp = [Bstar0(s) if l == 0 else Bstar(l, s) for s in sig]
    ok(all(mpf(str(p)) >= cv and mpf(str(p)) - cv < mpf('0.01') for p, cv in zip(pr, comp)),
       f"l.732-738 B*_{l}: printed {pr} computed {[round(float(v), 4) for v in comp]}")
ok(mpf('3.7436')*48/23 < mpf('7.8128'), "l.750 7.8128")

# ---------- cor:morawetz-one-derivative (a) table at sigma=3 (rounded entries used, as the text says)
Bs3 = {1: '92.081', 2: '38.036', 3: '22.095', 4: '15.149', 5: '11.509', 6: '11.351'}
for l in Bs3:
    ok(Bstar(l, 3) <= mpf(Bs3[l]) and mpf(Bs3[l]) - Bstar(l, 3) < mpf('0.001'), f"l.768 B*_{l}(3)={Bstar(l,3)}")
Xt = {1: '81.826', 2: '56.090', 3: '45.198', 4: '39.268', 5: '35.647', 6: '35.479'}
Jt = {2: '368.69', 3: '239.40', 4: '180.70', 5: '148.91', 6: '147.51'}
At = {1: '25436.8', 2: '590.0', 3: '299.3', 4: '206.6', 5: '162.9', 6: '157.4'}
Ct = {1: '179.26', 2: '61.13', 3: '48.40', 4: '41.82', 5: '37.87', 6: '37.64'}
for l in Bs3:
    B = mpf(Bs3[l]); kap = l*(l + 2) if l < 6 else 48
    Xv = X(B, 3)
    ok(Xv <= mpf(Xt[l]), f"l.769 X_{l}: {Xv} <= {Xt[l]}")
    if l >= 2:
        Jv = 2*mpf(Xt[l]) + (Mp + 6)*B
        ok(Jv <= mpf(Jt[l]), f"l.770 J_{l}: {Jv} <= {Jt[l]}")
        Av = mpf(kap)*mpf(Jt[l])/(kap - 3)
    else:
        Av = 3*B**2
    ok(Av <= mpf(At[l]), f"l.771 A_{l}: {Av} <= {At[l]}")
    Cv = sqrt(mpf(Xt[l])**2 + mpf(At[l]))
    ok(Cv <= mpf(Ct[l]), f"l.772 C_{l}: {Cv} <= {Ct[l]}")
X0 = lambda B, s: (1 + sqrt(1 + 2*m0*(M0 + 2*s)*B))/(2*m0)
ok(X0(mpf('226.50'), 1) < mpf('83.85') and X0(mpf('7.8128'), 3) < mpf('34.22') and X0(mpf('1.3246'), 3) < mpf('23.36'),
   f"l.797-800 X_0: {X0(mpf('226.50'),1)}, {X0(mpf('7.8128'),3)}, {X0(mpf('1.3246'),3)}")
ok(Bstar0(3) < mpf('1.3246'), f"l.799 B*_0(3)={Bstar0(3)}")
# (c) values at 1/2, 1, 2
for s, B1, B2, B0, Cp, C2p, X0p in [(mpf(1)/2, '30.4202', '14.85', '140.82', '61.37', '27.98', '55.13'),
                                     (mpf(1), '41.46', '18.61', '7.8128', '82.61', '33.88', '26.71'),
                                     (mpf(2), '66.1908', '27.88', '2.1521', '129.87', '47.07', '23.72')]:
    ok(Bstar(1, s) < mpf(B1) and Bstar(2, s) < mpf(B2) and Bstar0(s) < mpf(B0),
       f"l.840-841 B*_1({s})={Bstar(1,s)}, B*_2={Bstar(2,s)}, B*_0={Bstar0(s)}")
    C1 = sqrt(X(mpf(B1), s)**2 + 3*mpf(B1)**2)
    J2 = 2*X(mpf(B2), s) + (Mp + 2*s)*mpf(B2)
    C2 = sqrt(X(mpf(B2), s)**2 + mpf(8)/5*J2)
    ok(C1 <= mpf(Cp) and C2 <= mpf(C2p) and X0(mpf(B0), s) <= mpf(X0p),
       f"l.786-787 sigma={s}: C_1={C1} ({Cp}), C_2={C2} ({C2p}), X_0={X0(mpf(B0), s)} ({X0p})")
# (d)
lst = []
for l in range(1, 6):
    lst.append(sqrt(mpf(Xt[l])**2 + l*(l + 2)*mpf(Bs3[l])**2))
print("   l.863 (X^2+k B^2)^(1/2) for l=1..5:", [float(v) for v in lst])
ok(all(v <= mpf(p) for v, p in zip(lst, ['179.26', '121.33', '96.78', '83.97', '76.86'])), "l.863 values")
ok(sqrt(mpf('35.479')**2 + 2499*mpf('11.351')**2) < mpf('568.55'), f"l.864 {sqrt(mpf('35.479')**2 + 2499*mpf('11.351')**2)}")

# ---------- master potentials
m1, M1, w1 = mpf(935)/16384, mpf('0.4157'), mpf('0.0455')
m3, M3, w3 = mpf('0.1384'), mpf('0.563'), mpf('0.0413')
for nm, (m, M, w, pr) in {'T1': (m1, M1, w1, (29.22, 59.91, 143.71, 449.56)), 'T3': (m3, M3, w3, (23.15, 64.82, 160.01, 498.25))}.items():
    comp = [Bmor(s, m, M, w) for s in (0, 1, 3, 10)]
    ok(all(mpf(str(p)) >= cv and mpf(str(p)) - cv < mpf('0.01') for p, cv in zip(pr, comp)), f"l.1093-1095 {nm}: {pr} vs {[round(float(v),4) for v in comp]}")
for nm, pr, rowpr in [('A', (21.25, 40.20, 89.57, 270.73), (22.66, 42.87, 95.54, 288.77)),
                      ('B', (12.05, 18.30, 37.76, 112.73), (12.85, 19.51, 40.27, 120.24))]:
    comp = [mpf(15)/16*Brow[nm](s) for s in (0, 1, 3, 10)]
    comp2 = [mpf(15)/16*mpf(str(v)) for v in rowpr]
    ok(all(mpf(str(p)) >= cv and mpf(str(p)) >= c2 and mpf(str(p)) - c2 < mpf('0.01') for p, cv, c2 in zip(pr, comp, comp2)),
       f"l.1101-1102 transfer {nm}: {pr} = 15/16 x printed row, rounded up {[round(float(v),4) for v in comp2]}; exact {[round(float(v),4) for v in comp]}")
ys1 = (55 - sqrt(505))/70
ok(mpf(2)/3*eta(ys1)*(6 - 5*ys1) < mpf('0.4157'), f"l.1121 T1 M'={mpf(2)/3*eta(ys1)*(6-5*ys1)}")
ok(mpf(10)/21*(mpf(5)/7)**mpf(2.5) < mpf('0.20534'), f"l.1122 {mpf(10)/21*(mpf(5)/7)**mpf(2.5)}")
ok(mpf(15)/1024*mpf(187)/48 == mpf(935)/16384, "l.1120 m' T1")
ok(eta(mpf(1)/2)*(12 - 5*mpf(25)/36)/3 > mpf('0.5'), "l.1120 >0.5")
y3 = (sqrt(73) - 7)/4
ok(12*eta(y3)/(1 + 2*y3)**2 < mpf('0.563'), f"l.1140 T3 M'={12*eta(y3)/(1+2*y3)**2}")
ok(mpf(2)/9*(mpf(5)/9)**mpf(1.25) < mpf('0.10659'), f"l.1140 T3 max q={mpf(2)/9*(mpf(5)/9)**mpf(1.25)}")
qrt = lambda y: 24 - y - 5*y**2 - 8*y**3 - 4*y**4
mT3 = eta(mpf(1)/16)*qrt(mpf(1)/16)/(2*(1 + mpf(2)/16)**2)
ok(mT3 > mpf('0.1384'), f"l.1137 T3 m'={mT3}")
ok(min(eta(y)*qrt(y)/(2*(1 + 2*y)**2) for y in [mpf(1)/4 + (mpf(25)/36 - mpf(1)/4)*j/2000 for j in range(2001)]) > mpf('0.14'), "l.1137 >0.14 on [1/4,25/36] (grid)")
ok(qrt(mpf(25)/36) - 12 + 12 > 0 and (12 - mpf(25)/36 - 5*(mpf(25)/36)**2 - 8*(mpf(25)/36)**3 - 4*(mpf(25)/36)**4) > mpf('5.28'), "l.1139 quartic >5.28")
ok(6 - mpf(4)/3 - mpf('0.23') - mpf('3.56') > 0, "l.1137 log-derivative")

# ---------- large frequency
ok((mpf(24) + mpf(3)/4)/4 + mpf(1)/3 <= mpf('6.521') and (mpf(35) + mpf(3)/4)/4 + mpf(1)/3 <= mpf('9.271'), "l.1166 6.521, 9.271")
ok(mpf('3.7436')*3/(9 - mpf('6.521')) < mpf('4.54') and mpf('3.7436')*6/(36 - mpf('9.271')) < mpf('0.85'), "l.1170-1171")
lf = [Brow['C5'](3)] + [Brow['C6'](s) for s in (6, 12, 24, 48, 96)]
pr = (11.51, 16.98, 30.01, 57.44, 113.10, 224.86)
ok(all(mpf(str(p)) >= cv and mpf(str(p)) - cv < mpf('0.01') for p, cv in zip(pr, lf)), f"l.1164 {pr} vs {[round(float(v),4) for v in lf]}")

# ---------- band
def Bsharp(s, w, m, M, pI, pinf):
    rho = sqrt(M**2 + 4*s**2*pinf**2)
    return (rho + sqrt(rho**2 + 2*pI**2*w/m))/(2*w)
poly = {'a': (mpf(15)/4, '0.87', '0.0455', '0.75', Fr(163303, 163840), Fr(43, 40), '10.51'),
        'b': (mpf(6), '1.30', '0.031', '0.74', Fr(1367107, 1638400), Fr(9, 10), '9.261'),
        'c': (mpf(14), '1.80', '0.0210', '0.72', Fr(1663809, 3276800), Fr(59, 100), '9.544')}
for nm, (sb, w, m, M, pI, pinf, pr) in poly.items():
    v = Bsharp(sb, mpf(w), mpf(m), mpf(M), F(pI), F(pinf))
    ok(v < mpf(pr), f"l.1412-1418 ({nm}) B#({sb})={v} < {pr}")
ok(mpf('3.7436')*3/(9 - mpf(313)/48) < mpf('4.531') and mpf('3.7436')*mpf(15)/4/(mpf(225)/16 - mpf(601)/48) < mpf('9.107')
   and mpf('3.7436')*6/(36 - mpf(1465)/48) < mpf('4.100'),
   f"l.1413-1419 barrier {mpf('3.7436')*3/(9 - mpf(313)/48)}, {mpf('3.7436')*mpf(15)/4/(mpf(225)/16 - mpf(601)/48)}, {mpf('3.7436')*6/(36 - mpf(1465)/48)}")
ok(2*mpf('3.7436') <= mpf('7.4872'), "l.1233 2Lambda")
def etaz(z): return 2**mpf(-2.5)*(1 + z)*(1 - z)**mpf(1.5)
def hnu(z, nu): return etaz(z)*z**2/sqrt(1 + nu**2*z**2)
Phi = lambda x: x/sqrt(1 + x**2)
alg = {'d': (mpf(11)/4, 14, 28, Fr(9, 50), '85.361', '6.4425', '5.5568', '0.009107', '2.045', '0.92344', '0.9398', '10.297'),
       'e': (mpf(4), 28, 108, Fr(27, 200), '249.66', '20.661', '20.68', '0.0048594', '2.9745', '0.96153', '0.97015', '10.579'),
       'f': (mpf(6), 108, 384, Fr(7, 200), '6137.7', '74.927', '91.889', '0.002303', '4.4618', '0.98234', '0.9864', '10.381')}
for nm, (nu, sa, sb, tau, al, core, flank, mpr, Mpr, pIpr, pinfpr, Bpr) in alg.items():
    astar = 4*mpf(sa)**2 - 2*sa - mpf(4)/3
    Anu = 6*nu**4 + mpf(17)/2*nu**3
    alpha = (astar - Anu)/nu
    t = F(tau)
    corev = 2*nu**3*min(etaz(t), mpf(1375)/7776)
    flankv = 2*alpha*nu**2*min(hnu(t, nu), hnu(mpf(7)/8, nu))
    mv = 15*nu/256*(1 + 49*nu**2/64)**mpf(-1.5)
    ok(astar >= Anu + mpf(7)/2*nu**4, f"l.1425 ({nm}) a*={astar} >= A+3.5nu^4={Anu + mpf(7)/2*nu**4}")
    ok(alpha >= mpf(al) and corev >= mpf(core) and flankv >= mpf(flank) and mv >= mpf(mpr) and mpf('0.74362')*nu <= mpf(Mpr)
       and Phi(7*nu/8) <= mpf(pIpr) and Phi(nu) <= mpf(pinfpr),
       f"   ({nm}) alpha={alpha}, core={corev}, flank={flankv}, m'={mv}, M'={mpf('0.74362')*nu}, pI={Phi(7*nu/8)}, pinf={Phi(nu)}")
    v = Bsharp(mpf(sb), min(mpf(core), mpf(flank)), mpf(mpr), mpf(Mpr), mpf(pIpr), mpf(pinfpr))
    ok(v <= mpf(Bpr), f"l.1427 ({nm}) B#({sb})={v} <= {Bpr}")
# points
ok(Bsharp(mpf(3), mpf('0.87'), mpf('0.0455'), mpf('0.75'), F(Fr(163303, 163840)), mpf(43)/40) < mpf('8.878'), "l.1451 B#(3)")
ok(Bsharp(mpf(6), mpf('1.80'), mpf('0.0210'), mpf('0.72'), F(Fr(1663809, 3276800)), mpf(59)/100) < mpf('4.683'), "l.1452 B#(6)")
pts = [(12, 12, 23, Fr(5, 2), Fr(73, 400), '83.424', '4.8284', '0.010527', '1.8591', '0.90948', '0.92848', '3.914', '5.990'),
       (24, 24, 47, Fr(37, 10), Fr(29, 200), '202.35', '16.211', '0.0055726', '2.7514', '0.95546', '0.96537', '3.827', '4.097'),
       (48, 48, 94, Fr(53, 10), Fr(21, 200), '570.75', '49.246', '0.0029084', '3.9412', '0.97754', '0.98267', '1.897', '3.022'),
       (96, 96, 190, Fr(153, 20), Fr(3, 40), '1585.1', '151.37', '0.0014458', '5.6887', '0.98903', '0.99157', '1.885', '2.252'),
       (128, 128, 253, Fr(177, 20), Fr(13, 200), '2465.2', '235.96', '0.0010893', '6.5811', '0.99177', '0.99368', '1.257', '2.024'),
       (160, 160, 316, Fr(99, 10), Fr(23, 400), '3495.4', '331.94', '0.00087484', '7.3619', '0.99341', '0.99494', '0.9422', '1.869'),
       (192, 192, 381, Fr(109, 10), Fr(21, 400), '4607.4', '444.45', '0.00072418', '8.1055', '0.99455', '0.99582', '1.254', '1.743'),
       (Fr(5119, 20), 256, 503, Fr(12), Fr(3, 80), '9575.9', '598.53', '0.00059921', '8.9235', '0.9955', '0.99655', '0.4244', '1.677'),
       (Fr(6399, 20), 320, 631, Fr(12), Fr(1, 40), '21693', '602.87', '0.00059921', '8.9235', '0.9955', '0.99655', '0.4237', '1.815'),
       (Fr(7679, 20), 384, 759, Fr(12), Fr(1, 50), '36541', '604.55', '0.00059921', '8.9235', '0.9955', '0.99655', '0.4232', '1.963')]
for (sm, sp, l1, nuF, tauF, al, w, mpr, Mpr, pIpr, pinfpr, barr, Bpr) in pts:
    nu = F(Fr(nuF)); t = F(tauF); smf = F(Fr(sm)); spf = mpf(sp)
    kap1 = l1*(l1 + 2); a = kap1 + mpf(3)/4
    Anu = 6*nu**4 + mpf(17)/2*nu**3
    alpha = (a - Anu)/nu
    corev = 2*nu**3*min(etaz(t), mpf(1375)/7776)
    flankv = 2*alpha*nu**2*min(hnu(t, nu), hnu(mpf(7)/8, nu))
    wv = min(corev, flankv)
    mv = 15*nu/256*(1 + 49*nu**2/64)**mpf(-1.5)
    kapb = (l1 - 1)*(l1 + 1)
    barv = mpf('3.7436')*smf/(smf**2 - mpf(kapb)/4 - mpf(25)/48)
    Bv = Bsharp(spf, mpf(w), mpf(mpr), mpf(Mpr), mpf(pIpr), mpf(pinfpr))
    good = (a >= Anu + mpf(7)/2*nu**4 and alpha >= mpf(al) and wv >= mpf(w) and mv >= mpf(mpr) and mpf('0.74362')*nu <= mpf(Mpr)
            and Phi(7*nu/8) <= mpf(pIpr) and Phi(nu) <= mpf(pinfpr) and barv <= mpf(barr) and Bv <= mpf(Bpr)
            and smf**2 > mpf(kapb)/4 + mpf(25)/48 and 2 <= nu <= 12)
    ok(good, f"l.1447-1455 point [{float(smf)},{sp}] l1={l1}: alpha={float(alpha):.4f} w={float(wv):.4f} m'={float(mv):.7f} barrier={float(barv):.4f} B#={float(Bv):.4f}")

# ---------- cor:band-one-derivative
Bb = mpf('11.477')
v1 = mpf(15)/128*(mpf('0.74362') + 768)*Bb
ok(v1 < mpf('1033.94') and sqrt(v1 + 1) < mpf('32.171') and (1 + mpf('32.171'))/(mpf(15)/128) < mpf('283.06'), f"l.1488 {v1}, {sqrt(v1+1)}")
v0 = mpf(3315)/32768*(mpf('0.3999') + 768)*Bb
ok(v0 < mpf('892.18') and sqrt(v0 + 1) < mpf('29.8862') and (1 + mpf('29.8862'))*32768/3315 < mpf('305.31'), f"l.1489 {v0}, {sqrt(v0+1)}, {(1 + mpf('29.8862'))*32768/3315}")
J = 2*mpf('283.06') + (mpf('0.74362') + 768)*Bb
ok(2*mpf('283.06') <= mpf('566.12') and (mpf('0.74362') + 768)*Bb < mpf('8822.88') and J < mpf('9389.0'), f"l.1493 J={J}")
ok(sqrt(mpf('283.06')**2 + mpf(8)/5*mpf('9389.0')) < mpf('308.46') and sqrt(mpf('283.06')**2 + 3*Bb**2) < mpf('283.76'), "l.1494-1495")

# ---------- rb-interpolation
cc = sqrt(2)*pi
ok(cc > mpf('4.44288') and 1/cc > mpf('0.22507') and mpf('1.205')*log(mpf('1.205')) < mpf('0.22471'), f"l.1603-1606 c={cc}, 1/c={1/cc}, {mpf('1.205')*log(mpf('1.205'))}")
ok(mpf('4.44288')*mpf('1.205') > mpf('5.35367'), f"l.1607 {mpf('4.44288')*mpf('1.205')}")
val = exp(-mpf('5.35367'))/mpf('5.35367')
ok(val < mpf('8.8365e-4'), f"l.1607 e^-5.35367/5.35367 = {val}")
ss = findroot(lambda s: s*log(s) - 1/cc, 1.2)
gmax = log(ss)*exp(-cc*ss)
ok(exp(3*gmax) < mpf('1.002659'), f"   true s*={ss}, g(s*)={gmax}, exp(3g)={exp(3*gmax)}")
ok(exp(mpf('0.0026510')) < mpf('1.002659') and 3*mpf('8.8365e-4') <= mpf('0.0026510'), f"l.1608 exp(0.002651)={exp(mpf('0.0026510'))}")

# ---------- 19,991
ok(abs(mpf(1)/2*abs(-(5000*mpf(1)/2 - 1)/(mpf(1)/2)**3) - 9996) < 1e-30, "l.2104 (1/2)|M33(1/2)| = 9996")
def holds(l):
    k = l*(l + 2)
    return (k + 1)**2 < 4*9996**2*(k + 2)
ok(holds(19991) and not holds(19992) and holds(19990) and all(holds(l) for l in range(1, 2000)), "l.2105-2107 threshold 19,991")
k = 19990*19992
ok(k == 399640080 and (k + 1)**2 < 1.59713e17 < 1.59728e17 < 4*9996**2*(k + 2), f"l.2106 {(k+1)**2:.6e} {4*9996**2*(k+2):.6e}")
print("done")
