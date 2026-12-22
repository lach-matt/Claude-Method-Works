# RR51 check 7: prop:margins-seed (a), (b) and lem:margins-profile-monotone, recomputed independently with
# python-flint (arb ball arithmetic) on a fine subdivision of [0.70, 1.861]; also the printed end values of the
# cell table against the quintic. Rigorous lower bounds (ball arithmetic is an enclosure).
import flint
from flint import arb, ctx
ctx.prec = 120
c = [arb('-0.25734075580969945'), arb('0.11720807953605501'), arb('-0.032306921548756716'),
     arb('0.005975740440748802'), arb('-0.0006828865263100425'), arb('0.000036266230280898565')]
mus = arb('0.8221111759474543')
tau0 = arb('-0.68')
def ps(v):  return sum(c[k]*v**k for k in range(6))
def ps1(v): return sum(k*c[k]*v**(k - 1) for k in range(1, 6))
def ps2(v): return sum(k*(k - 1)*c[k]*v**(k - 2) for k in range(2, 6))
def ps3(v): return sum(k*(k - 1)*(k - 2)*c[k]*v**(k - 3) for k in range(3, 6))
# lem:margins-profile-monotone
disc = (24*c[4])**2 - 4*(60*c[5])*(6*c[3])
print('discriminant of psi_s\'\'\' :', (24*c[4])**2, 4*(60*c[5])*(6*c[3]), disc)
print("psi_s''(1.181) =", ps2(arb('1.181')), "  psi_s'(1.181) =", ps1(arb('1.181')))
def hull(a, b):
    lo = min(a.lower(), b.lower()); hi = max(a.upper(), b.upper())
    return arb((lo + hi)/2, (hi - lo)/2)
def gamma_over_E2(R, psi, p1, p2, mu):
    q = psi.exp(); u = 1 - q; m = mu/R**2; W = q*(1 - m)
    n0 = m**3 - 2*m*(2*m**2 - m + 1)*u + (2*m + 1)*(3*m**2 - 5*m + 4)*u**2 - 4*m*(m - 1)**2*u**3 + (m - 1)**3*u**4
    D1 = (2 - W); D2 = (1 - W)
    A0 = 4*R**3*n0/(q*D1*D2**2)
    A1 = 2*R**4*(m*(5 - m) - (1 - m)*(7 + m)*u)/(D1*D2**2)
    A2 = 2*R**5*(1 - m)*(1 + 2*W)/(D1*D2**2)
    A3 = 2*R**5*(1 - m)/(D1*D2)
    return A0 + A1*p1 + A2*p1**2 + A3*p2, W
# fine subdivision: on each sub-interval [Ra, Rb], psi_s, psi_s', psi_s'' by interval evaluation (no monotonicity used)
N = 4000
lo, hi = arb('0.70'), arb('1.861')
mina = None; minb = None; maxW = None
for i in range(N):
    Ra = lo + (hi - lo)*i/N; Rb = lo + (hi - lo)*(i + 1)/N
    Ri = hull(Ra, Rb)
    v = Ri + tau0
    P0, P1, P2 = ps(v), ps1(v), ps2(v)
    ga, W = gamma_over_E2(Ri, P0, P1, P2, mus)
    gb, Wb = gamma_over_E2(Ri, P0 + arb(0, '1e-3'), P1 + arb(0, '1e-3'), P2 + arb(0, '3e-2'), mus + arb(0, '1e-4'))
    la = ga.lower(); lb = gb.lower()
    mina = la if mina is None or la < mina else mina
    minb = lb if minb is None or lb < minb else minb
    wu = Wb.upper(); maxW = wu if maxW is None or wu > maxW else maxW
print('N =', N, ' min lower bound (a) =', mina, '  (b) =', minb, '  max W over tube =', maxW)
# point values of Gamma/E^2 for the reference profile at a few radii (orientation only)
for Rv in ('0.70', '0.78', '0.9067', '1.0', '1.17', '1.5', '1.861'):
    Ri = arb(Rv); v = Ri + tau0
    g, W = gamma_over_E2(Ri, ps(v), ps1(v), ps2(v), mus)
    print('  R =', Rv, ' Gamma/E^2 =', g.mid(), '  W =', W.mid())
# the printed end values of the cells table
cells = [0.70, 0.7091, 0.7182, 0.7272, 0.7363, 0.7454, 0.7544, 0.7635, 0.7726, 0.7907, 0.8088, 0.8270, 0.8451, 0.8632,
         0.8814, 0.8995, 0.9176, 0.9539, 0.9902, 1.0265, 1.0628, 1.0991, 1.1354, 1.2080, 1.2805, 1.3530, 1.4256, 1.4982,
         1.5708, 1.6434, 1.7159, 1.7884, 1.861]
for Rv in (0.70, 0.7726, 1.1354, 1.2080, 1.861):
    v = arb(repr(Rv)) + tau0
    print('  end R=%s: psi_s=%s psi_s\'=%s psi_s\'\'=%s' % (Rv, ps(v).mid(), ps1(v).mid(), ps2(v).mid()))
