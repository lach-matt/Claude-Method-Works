"""RR42 check 3: the table of lem:tr-large (c) (columns N, D, varpi-bar), its case b >= 56 (68.77, the values
of e*Phi), and the column dev with the four values for b >= 56 of lem:tr-slopes (b); exact rationals.
Each box is evaluated with the most unfavourable end of every variable (a conservative evaluation), so a
value below the printed one confirms it."""
import sympy as sp
from fractions import Fraction as Fr
src = open(__file__.replace('c03_large_c.py', 'c02_majorants.py')).read()
exec(src.split("out = []")[0])   # polynomials, maj, M, E, H, W0

rows = [  # xa, xb, ba, bb, rho, wbar(printed), N, D, dev
    (0, Fr(2048, 100000), Fr(156, 1000), Fr(6, 10), Fr(1, 20), 0.1024, 1.555e-4, 2.777e-3, None),
    (0, Fr(2048, 100000), Fr(6, 10), Fr(5, 2), Fr(1, 20), 0.0854, 2.488e-3, 0.06325, None),
    (0, Fr(2048, 100000), Fr(5, 2), 10, Fr(1, 20), 4.92e-3, 0.0704, 1.212, None),
    (0, Fr(2048, 100000), 10, 40, Fr(1, 20), 3.08e-4, 3.455, 19.85, None),
    (0, Fr(2048, 100000), 40, 56, Fr(1, 20), 1.92e-5, 9.151, 319.4, None),
    (Fr(2048, 100000), Fr(1, 2), Fr(156, 1000), Fr(6, 10), Fr(1, 20), 0.1024, 3.242e-4, 2.777e-3, None),
    (Fr(2048, 100000), Fr(1, 2), Fr(6, 10), Fr(5, 2), Fr(1, 20), 0.1024, 2.965e-3, 0.06325, None),
    (Fr(2048, 100000), Fr(1, 2), Fr(5, 2), 10, Fr(1, 20), 0.1024, 0.1422, 1.212, None),
    (Fr(2048, 100000), Fr(1, 2), 10, 40, Fr(1, 20), 7.5e-3, 4.472, 19.85, None),
    (Fr(2048, 100000), Fr(1, 2), 40, 56, Fr(1, 20), 4.69e-4, 9.419, 319.4, None),
    (Fr(1, 2), 5, Fr(253, 100), Fr(32, 10), Fr(1, 20), 0.1024, 0.01972, 1.242, 0.2153),
    (Fr(1, 2), 5, Fr(32, 10), 5, Fr(1, 20), 0.1024, 0.04029, 2.0, 0.2146),
    (Fr(1, 2), 5, 5, 10, Fr(1, 20), 0.1024, 0.2139, 4.925, 0.1888),
    (Fr(1, 2), 5, 10, 20, Fr(1, 20), 0.075, 1.472, 19.85, 0.1005),
    (Fr(1, 2), 5, 20, 40, Fr(1, 20), 0.01875, 6.644, 79.7, 0.0795),
    (Fr(1, 2), 5, 40, 56, Fr(1, 20), 4.69e-3, 12.26, 319.4, 0.0413),
    (5, 20, Fr(807, 100), 16, Fr(1, 20), 0.1024, 2.212, 12.9, 0.1374),
    (5, 20, 16, 32, Fr(1, 20), 0.1024, 14.67, 50.96, 0.0704),
    (5, 20, 32, 56, Fr(1, 20), 0.0293, 34.69, 204.3, 0.0358),
    (20, 45, Fr(1557, 100), 31, Fr(1, 5), 0.1024, 28.84, 190.2, 0.2923),
    (20, 45, 31, 56, Fr(1, 5), 0.0703, 105.9, 761.3, 0.1148),
    (45, 70, Fr(2181, 100), 43, Fr(1, 5), 0.1024, 112.9, 375.3, 0.2363),
    (45, 70, 43, 56, Fr(1, 5), 0.0568, 136.6, 1468, 0.0568),
]


def Fbound(xv, bv, rv, wv, hv):
    """the displayed bound for |F| on |iota - zeta| = r: sum Abar_j(x, wbar)(b+r)^j + h F2bar + h^2 F3bar."""
    av = (3*xv + 10)/4
    s = Fr(0)
    for j in range(5):
        s += maj(A[j], {x: xv, w: wv})*(bv + rv)**j
    R_ = av + bv + rv
    s += hv*maj(F2, {i: R_, x: xv, w: wv}) + hv*hv*maj(F3, {i: R_, w: wv})
    return s


def dev(xa, xb, ba, bb, r, wv, hv):
    """conservative bound for |d_h iota_P/kappa - 3/4 + i(10+x)/(16b)| on the box (lem:tr-slopes (b))."""
    mx2 = max(abs(Fr(xa) - 2), abs(Fr(xb) - 2))
    dmax = bb + mx2/4
    c0max = (10 + Fr(xb))/4 + 3*bb
    R_ = (3*Fr(xb) + 10)/4 + bb + r
    Fxb = maj(Fx, {i: R_, x: xb, w: wv, h: hv})
    Fwb = maj(Fw, {i: R_, x: xb, w: wv, h: hv, e: E})
    Fib = maj(Fi, {i: R_, x: xb, w: wv, h: hv})
    dN = 2*r*(r + 2*bb) + 3*dmax*r + r*c0max + 3*r*r + E*Fxb + H*Fwb/Fr(xa)
    dD = 2*r*(r + 2*bb) + 4*dmax*r + 4*bb*r + 4*r*r + E*Fib
    c0_over_4b = ((10 + Fr(xb))/4)/(4*ba) + Fr(3, 4)
    num = dN + c0_over_4b*dD
    # 4bd - |dD| >= 4b(b - r) - (|dD| - 4dr), with d >= b
    dD_wo = 2*r*(r + 2*bb) + 4*bb*r + 4*r*r + E*Fib
    den = 4*ba*(ba - r) - dD_wo
    return num/den


bad = 0
for xa, xb, ba, bb, r, wpr, Ncl, Dcl, devcl in rows:
    xa, xb, ba, bb = Fr(xa), Fr(xb), Fr(ba), Fr(bb)
    wbar = min(Fr(1024, 10000), 5*xb, 3*xb/(2*ba*ba))
    N1 = E*Fbound(xb, bb, r, wbar, H)
    D = 2*r*(ba - r)*(2*ba - r)
    ok = N1 <= Fr(str(Ncl)) and D >= Fr(str(Dcl)) and N1 < D and wbar <= Fr(str(wpr))
    line = f"[{float(xa):.5g},{float(xb):.5g}]x[{float(ba):.4g},{float(bb):.4g}] wbar={float(wbar):.4g} (pr {wpr}) " \
           f"N={float(N1):.5g} (pr {Ncl}) D={float(D):.5g} (pr {Dcl})"
    if devcl is not None:
        dv = dev(xa, xb, ba, bb, r, wbar, H)
        ok = ok and dv <= Fr(str(devcl))
        line += f" dev={float(dv):.5g} (pr {devcl})"
    print(('OK  ' if ok else 'BAD ') + line)
    bad += not ok

print('--- b >= 56 with r = b/10, varpi <= 105/b^2, h <= 105e/b^2 (x <= 70)')
b = Fr(56)
G56 = Fbound(Fr(70), b, b/10, Fr(105)/b**2, 105*E/b**2)
# a <= 55 is used for a+b+r <= 2.1b: recompute with |iota| <= 2.1 b in place of a+b+r
s = Fr(0)
for j in range(5):
    s += maj(A[j], {x: 70, w: Fr(105)/b**2})*(Fr(11, 10)*b)**j
s += 105*E/b**2*maj(F2, {i: Fr(21, 10)*b, x: 70, w: Fr(105)/b**2}) + (105*E/b**2)**2*maj(F3, {i: Fr(21, 10)*b, w: Fr(105)/b**2})
print('  |F| <= c b^3 with c =', float(s/b**3), ' (printed 68.77)', 'OK' if s/b**3 <= Fr(6877, 100) else 'BAD')
print('  e c =', float(E*s/b**3), '< 6.8e-4 ?', E*s/b**3 < Fr(68, 100000))

print('--- b >= 56 and h >= h_m: e Phi at the ends')
for xbar, rho, bmax, c56, cmax in [(20, Fr(1, 20), 2481, 0.0062, 0.1233), (70, Fr(1, 5), 4642, 0.0300, 0.2337)]:
    for bv, cl in [(Fr(56), c56), (Fr(bmax), cmax)]:
        wv = 3*Fr(xbar)/(2*bv*bv)
        hv = 3*E*Fr(xbar)/(2*bv*bv)
        val = E*Fbound(Fr(xbar), bv, rho, wv, hv)/bv**2
        print(f"  xbar={xbar} b={float(bv)}: e*Phi = {float(val):.6g} (printed below {cl})", 'OK' if val < Fr(cl) else 'BAD')
    lo = 2*rho*(1 - rho/56)*(2 - rho/56)
    print('   2rho(1-rho/56)(2-rho/56) =', float(lo))
hm = Fr(476, 10**13)
print('  sqrt(105e/h_m) =', float(105*E/hm)**0.5, '; sqrt(30e/h_m) =', float(30*E/hm)**0.5,
      '; sqrt(3e/(2h_m)) =', float(3*E/(2*hm))**0.5)

print('--- lem:tr-slopes (b), 1/2 <= x <= 1, b >= 56, h >= h_m')
for ba, bb, cl in [(56, 112, 0.0138), (112, 224, 0.0073), (224, 448, 0.0041), (448, 555, 0.0010)]:
    ba, bb = Fr(ba), Fr(bb)
    wv = 3*Fr(1)/(2*ba*ba)
    hv = 3*E*Fr(1)/(2*ba*ba)
    r = Fr(1, 20)
    mx2 = Fr(3, 2)
    dmax = bb + mx2/4
    c0max = (10 + 1)/Fr(4) + 3*bb
    R_ = Fr(13, 4) + bb + r
    Fxb = maj(Fx, {i: R_, x: 1, w: wv, h: hv})
    Fwb = maj(Fw, {i: R_, x: 1, w: wv, h: hv, e: E})
    Fib = maj(Fi, {i: R_, x: 1, w: wv, h: hv})
    dN = 2*r*(r + 2*bb) + 3*dmax*r + r*c0max + 3*r*r + E*Fxb + hv*Fwb/Fr(1, 2)
    dD_wo = 2*r*(r + 2*bb) + 4*bb*r + 4*r*r + E*Fib
    dD = dD_wo + 4*dmax*r
    num = dN + (Fr(11, 4)/(4*ba) + Fr(3, 4))*dD
    den = 4*ba*(ba - r) - dD_wo
    v = num/den
    print(f"  b in [{float(ba)},{float(bb)}]: dev <= {float(v):.5g} (printed {cl})", 'OK' if v <= Fr(cl) else 'CHECK')
print('BAD rows in table:', bad)
