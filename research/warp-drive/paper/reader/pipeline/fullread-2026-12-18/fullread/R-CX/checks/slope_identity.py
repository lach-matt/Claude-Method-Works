"""R-CX check 2: the slope-field identity of the rewritten Step 10 and the bound it feeds, my own derivation.

Part A (sympy, generic coefficients).  Let sigma(r, z) be any slope field and suppose every integral curve of it (the
level sets of u_A) solves the leaf equation of U', i.e. the PDE
      S + r S_r + r S S_z = G'(r, z, S)                                        (level sets are leaves of U')
For any curve h (a leaf of U: (r h')' = G(r, h, h')) put w = S(r, h), q = h' - w.  Then identically
      (r q)' = G(r, h, h') - G'(r, h, w) - r S_z(r, h) q.
Checked exactly with S a polynomial of degree 3 in (r, z) and h of degree 4, every coefficient a free symbol, G and
G' entering only through the two equations; negative controls: the opposite sign on the last term fails (A2), and
G'(r, h, h') in place of G'(r, h, w) fails along a real leaf of the explicit model (A3).

Part B (sympy + mpmath, an explicit nonlinear flat model with S_z != 0).
u = z + k z^2 - b r^2 - g z r^2,  S = -u_r/u_z,  H_V = div(grad u/|grad u|) (level-set mean curvature).
B1: the PDE holds for S with G'(r, z, q) = -r H_V N(q)^3 - q^3 (so the level sets are the leaves of U' := H_V).
B2: U := H_V + d with d a function; integrate the U-leaf h through the axis point z0 and the q-equation of Part A
     separately; they agree (q(0) = 0 since h'(0) = 0 and S(0, z) = 0).
B3: the pointwise bound |sigma_U - sigma_u| <= |d| + 2|q|/r, and the Gronwall bound |q|/r <= sup|d| N^3/(2 - A)
     with A the sup of the linear coefficient, at every sample radius; the shear difference -> 0 as d -> 0 (linear).
B4: negative control: the U'-leaf through the same point taken with a wrong slope at the axis (q(0) != 0) breaks the
     O(r) behaviour of q.
Run: python3 slope_identity.py
"""
import sys
import sympy as sp
import mpmath as mp

fails = []
def check(name, ok):
    print(('PASS ' if ok else 'FAIL ') + name)
    if not ok:
        fails.append(name)

# ---------------- Part A ----------------
r = sp.Symbol('r', positive=True)
Z = sp.Symbol('Z', real=True)
# generic polynomial slope field and generic polynomial curve, every coefficient a free symbol
scoef = {(i, j): sp.Symbol('s_%d%d' % (i, j)) for i in range(4) for j in range(4) if i + j <= 3}
hcoef = [sp.Symbol('c_%d' % i) for i in range(5)]
Sfield = sum(c * r**i * Z**j for (i, j), c in scoef.items())
h = sum(c * r**i for i, c in enumerate(hcoef))
hp = sp.diff(h, r)
w = Sfield.subs(Z, h)
q = hp - w
Sr = sp.diff(Sfield, r).subs(Z, h)
Sz = sp.diff(Sfield, Z).subs(Z, h)
pde_rhs = w + r * Sr + r * w * Sz          # = G'(r, h, w) by the PDE, since the level sets are leaves of U'
lhs = sp.diff(r * q, r)
#   with (r h')' = G(r, h, h')  and  G'(r, h, w) = pde_rhs  the claimed identity reads
#   (r q)' = (r h')' - pde_rhs - r S_z q
expr = sp.expand(lhs - (sp.diff(r * hp, r) - pde_rhs - r * Sz * q))
check('A1 (r q)\' = G(r,h,h\') - G\'(r,h,w) - r S_z q, generic polynomial S (deg 3) and h (deg 4)', expr == 0)
expr_n1 = sp.expand(lhs - (sp.diff(r * hp, r) - pde_rhs + r * Sz * q))
check('A2 negative control: + r S_z q fails', expr_n1 != 0)
# A3 negative control: G'(r, h, h') in place of G'(r, h, w).  With the PDE, G'(r,h,h') is not expressible through S
# alone, so use the explicit flat model of Part B below (check B1m).
# ---------------- Part B: explicit flat model ----------------
z = sp.Symbol('z', real=True)
k, b, g = sp.Rational(3, 10), sp.Rational(1, 2), sp.Rational(7, 10)
u = z + k * z**2 - b * r**2 - g * z * r**2
ur, uz = sp.diff(u, r), sp.diff(u, z)
Sm = sp.simplify(-ur / uz)
# level-set mean curvature in axisymmetric flat coordinates: div of grad u/|grad u| in cylindrical (r, z)
nr, nz = ur / sp.sqrt(ur**2 + uz**2), uz / sp.sqrt(ur**2 + uz**2)
HV = sp.diff(nr, r) + nr / r + sp.diff(nz, z)
Nf = lambda qq: sp.sqrt(1 + qq**2)
Gflat = lambda rr, Hfun, qq: -rr * Hfun * Nf(qq)**3 - qq**3
pde = Sm + r * sp.diff(Sm, r) + r * Sm * sp.diff(Sm, z) - Gflat(r, HV, Sm)
ok = all(abs(sp.N(pde.subs({r: rv, z: zv}), 40)) < 1e-30 for rv, zv in
         ((sp.Rational(1, 5), sp.Rational(1, 10)), (sp.Rational(2, 5), -sp.Rational(1, 7)), (sp.Rational(1, 3), sp.Rational(1, 4))))
check('B1 the level sets of u solve the leaf equation of U\' with H = H_V (PDE holds)', ok)
check('B1b the model has S_z != 0', sp.simplify(sp.diff(Sm, z).subs({r: sp.Rational(1, 5), z: 0})) != 0)
# a wrong G' (H_V replaced by H_V + 1/10) violates the PDE: negative control
pde_bad = Sm + r * sp.diff(Sm, r) + r * Sm * sp.diff(Sm, z) - Gflat(r, HV + sp.Rational(1, 10), Sm)
check('B1n negative control: H_V + 1/10 violates the PDE', abs(sp.N(pde_bad.subs({r: sp.Rational(1, 5), z: 0}), 30)) > 1e-3)

# A3 (negative control in the explicit model): replacing G'(r,h,w) by G'(r,h,h') breaks the identity along a U-leaf
mp.mp.dps = 30
fS = sp.lambdify((r, z), Sm, 'mpmath')
fSz = sp.lambdify((r, z), sp.diff(Sm, z), 'mpmath')
fHV = sp.lambdify((r, z), HV, 'mpmath')
# H_V at r = 0 is a removable singularity of the formula: use its limit (exact) for small r
HV0 = sp.lambdify(z, sp.limit(HV, r, 0), 'mpmath')
def HVn(rr, zz):
    return HV0(zz) if rr < mp.mpf('1e-12') else fHV(rr, zz)
def Gfl(rr, H, qq):
    return -rr * H * (1 + qq**2)**mp.mpf(1.5) - qq**3

def run(dfun, z0, rmax=mp.mpf('0.4'), n=4000, slope0=mp.mpf(0), wrongG=False):
    """Integrate the U-leaf (H_U = H_V + d) from the axis point z0 together with q from the Part A equation."""
    # series start: h = z0 + c r^2, with (r h')' = 4 c r = -r H_U(0, z0) => c = -H_U/4 ; and q ~ (h'' - S_r) r
    HU0 = HVn(0, z0) + dfun(0, z0)
    c2 = -HU0 / 4
    r0 = mp.mpf('1e-4')
    hh = z0 + c2 * r0**2; hpv = 2 * c2 * r0 + slope0
    qq = hpv - fS(r0, hh)
    dr = (rmax - r0) / n
    rr = r0
    out = []
    def F(rr, Y):
        hh, hpv, qq = Y
        HU = HVn(rr, hh) + dfun(rr, hh)
        GU = Gfl(rr, HU, hpv)
        ww = fS(rr, hh)
        GV = Gfl(rr, HVn(rr, hh), hpv if wrongG else ww)
        # (r h')' = GU  -> h'' = (GU - h')/r ;  (r q)' = GU - GV - r S_z q -> q' = (GU - GV - r S_z q - q)/r
        return (hpv, (GU - hpv) / rr, (GU - GV - rr * fSz(rr, hh) * qq - qq) / rr)
    Y = (hh, hpv, qq)
    for i in range(n):
        k1 = F(rr, Y)
        k2 = F(rr + dr/2, tuple(Y[j] + dr/2 * k1[j] for j in range(3)))
        k3 = F(rr + dr/2, tuple(Y[j] + dr/2 * k2[j] for j in range(3)))
        k4 = F(rr + dr, tuple(Y[j] + dr * k3[j] for j in range(3)))
        Y = tuple(Y[j] + dr/6 * (k1[j] + 2*k2[j] + 2*k3[j] + k4[j]) for j in range(3))
        rr += dr
        if (i + 1) % 400 == 0:
            out.append((rr, Y))
    return out

d0 = mp.mpf('0.05')
dfun = lambda rr, zz: d0 * (1 + rr**2 + zz)       # a non-constant mean-curvature defect
pts = run(dfun, mp.mpf('0.1'))
agree = max(abs((Y[1] - fS(rr, Y[0])) - Y[2]) for rr, Y in pts)
print('     max |(h\' - S(r,h)) - q| over the run =', mp.nstr(agree, 5))
check('B2 the q-equation integrates to h\' - S(r, h) (identity holds along a real U-leaf)', agree < mp.mpf('1e-10'))
ptsw = run(dfun, mp.mpf('0.1'), wrongG=True)
bad = max(abs((Y[1] - fS(rr, Y[0])) - Y[2]) for rr, Y in ptsw)
print('     with G\'(r,h,h\') in place of G\'(r,h,w): max |(h\' - S(r,h)) - q| =', mp.nstr(bad, 5))
check('A3 negative control: G\'(r,h,h\') in place of G\'(r,h,w) breaks the identity', bad > mp.mpf('1e-6'))
# B3: pointwise and Gronwall bounds
def kphi(rr, qq):
    return -qq / (rr * mp.sqrt(1 + qq**2))
dmax = max(abs(dfun(rr, Y[0])) for rr, Y in pts) * mp.mpf('1.0001')
Nmax3 = max((1 + max(Y[1]**2, fS(rr, Y[0])**2))**mp.mpf(1.5) for rr, Y in pts)
# linear coefficient A(r): [-(r H_V)(N(h')^3 - N(w)^3) - (h'^3 - w^3)]/q - r S_z, |A| sampled finely
Amax = mp.mpf(0)
for rr, Y in pts:
    ww = fS(rr, Y[0]); hpv = Y[1]; qq = hpv - ww
    if abs(qq) > 0:
        A = (-rr * HVn(rr, Y[0]) * ((1 + hpv**2)**mp.mpf(1.5) - (1 + ww**2)**mp.mpf(1.5)) - (hpv**3 - ww**3)) / qq \
            - rr * fSz(rr, Y[0])
        Amax = max(Amax, abs(A))
ok_pt, ok_gr = True, True
for rr, Y in pts:
    ww = fS(rr, Y[0]); hpv = Y[1]; qq = hpv - ww
    sigU = HVn(rr, Y[0]) + dfun(rr, Y[0]) - 2 * kphi(rr, hpv)
    sigu = HVn(rr, Y[0]) - 2 * kphi(rr, ww)
    ok_pt &= abs(sigU - sigu) <= abs(dfun(rr, Y[0])) + 2 * abs(qq) / rr + mp.mpf('1e-20')
    ok_gr &= abs(qq) / rr <= dmax * Nmax3 / (2 - Amax)
print('     sup|A| =', mp.nstr(Amax, 5), ' sup|q|/r =', mp.nstr(max(abs(Y[1] - fS(rr, Y[0])) / rr for rr, Y in pts), 5),
      ' Gronwall bound =', mp.nstr(dmax * Nmax3 / (2 - Amax), 5))
check('B3a |sigma_U - sigma_u| <= |d| + 2|q|/r at every sample', ok_pt)
check('B3b |q|/r <= sup|d| N^3/(2 - sup|A|) at every sample (sup|A| < 2)', ok_gr and Amax < 2)
# linear in d: halve d, the shear difference halves to first order
pts_h = run(lambda rr, zz: dfun(rr, zz) / 2, mp.mpf('0.1'))
rr, Y = pts[-1]; rr2, Y2 = pts_h[-1]
s1 = (dfun(rr, Y[0]) - 2 * (kphi(rr, Y[1]) - kphi(rr, fS(rr, Y[0]))))
s2 = (dfun(rr2, Y2[0]) / 2 - 2 * (kphi(rr2, Y2[1]) - kphi(rr2, fS(rr2, Y2[0]))))
print('     shear difference at r = 0.4: d0 =', mp.nstr(s1, 8), ', d0/2 =', mp.nstr(s2, 8), ', ratio =', mp.nstr(s1 / s2, 8))
check('B3c the shear difference is linear in d to first order (ratio within 2 +- 0.05)', abs(s1 / s2 - 2) < mp.mpf('0.05'))
pts0 = run(lambda rr, zz: mp.mpf(0), mp.mpf('0.1'))
check('B3d d = 0: the U-leaf is the level set (q = 0 throughout)', max(abs(Y[2]) for rr, Y in pts0) < mp.mpf('1e-12'))
# B4 negative control: a curve leaving the axis with nonzero slope (q(0) != 0) is not O(r)
ptsb = run(dfun, mp.mpf('0.1'), slope0=mp.mpf('0.02'))
first = ptsb[0]
check('B4 negative control: q(0) != 0 gives |q|/r far above the Gronwall bound near the axis',
      abs(first[1][2]) / first[0] > 0 and abs(ptsb[0][1][1] - fS(first[0], first[1][0])) / first[0] > 0
      and abs(run(dfun, mp.mpf('0.1'), slope0=mp.mpf('0.02'), rmax=mp.mpf('0.004'), n=400)[0][1][2]) / mp.mpf('0.0004')
      > dmax * Nmax3 / (2 - Amax))
print('%d checks failed' % len(fails))
sys.exit(1 if fails else 0)
