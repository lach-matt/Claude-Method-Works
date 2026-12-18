#!/usr/bin/env python3
"""RR06, Chapter 13 (22-s03-spectral-low.md): numerical checks with mpmath (50 digits).

Run: python3 c03_numeric.py   (prints label and True/False per check)
"""
import mpmath as mp
import random

mp.mp.dps = 50
ok_all = True


def report(label, ok):
    global ok_all
    ok_all &= bool(ok)
    print(f"{label}: {bool(ok)}")


H1 = lambda nu, z: mp.hankel1(nu, z)
H2 = lambda nu, z: mp.hankel2(nu, z)

# Lemma 5-4 (b): g_1 = e^{-ir} r^-1 H^(1)_nu(r), g_2 = e^{ir} r^-1 H^(2)_nu(r) ~ c_j r^{-3/2},
# c_j = (2/pi)^(1/2) e^{-+ i(nu pi/2 + pi/4)}; remainder O(r^-5/2)
for nu in (1, 2, 3, 5):
    c1 = mp.sqrt(2/mp.pi)*mp.exp(-1j*(nu*mp.pi/2 + mp.pi/4))
    c2 = mp.sqrt(2/mp.pi)*mp.exp(+1j*(nu*mp.pi/2 + mp.pi/4))
    errs = []
    for r in (mp.mpf(10)**3, mp.mpf(10)**4):
        g1 = mp.exp(-1j*r)*H1(nu, r)/r
        g2 = mp.exp(1j*r)*H2(nu, r)/r
        errs.append((abs(g1 - c1*r**-1.5)*r**2.5, abs(g2 - c2*r**-1.5)*r**2.5))
    # remainder times r^{5/2} should stay bounded (and be about |a_1(nu)| (2/pi)^(1/2))
    a1 = (4*nu**2 - 1)/8
    bound = abs(a1)*mp.sqrt(2/mp.pi)
    report(f"Lemma 5-4 (b): c_j and O(r^-5/2) remainder, nu={nu}",
           all(abs(e - bound) < 1e-2*bound + 1e-2 for pair in errs for e in pair))

# Lemma 5-4 (c): theta in (0, pi): |f_1| <= C e^{-r sin th}, |f_2| >= c r^{-3/2} e^{r sin th}
th = mp.mpf(1)
for nu in (1, 2):
    vals1 = [abs(H1(nu, mp.exp(1j*th)*r)/r)*mp.exp(r*mp.sin(th)) for r in (20, 50, 100, 200)]
    vals2 = [abs(H2(nu, mp.exp(1j*th)*r)/r)*r**1.5*mp.exp(-r*mp.sin(th)) for r in (20, 50, 100, 200)]
    report(f"Lemma 5-4 (c): |f_1| e^(r sin th) -> 0, nu={nu}", vals1[-1] < vals1[0] and vals1[-1] < 1)
    report(f"Lemma 5-4 (c): |f_2| r^(3/2) e^(-r sin th) -> (2/pi)^(1/2), nu={nu}",
           abs(vals2[-1] - mp.sqrt(2/mp.pi)) < 1e-2)

# Lemma 5-4 (d) and (10.7.7): r^{1+nu}|f_j(r)| -> Gamma(nu) 2^nu / pi as r -> 0 (f_j = r^-1 H_nu^(j)(r))
for nu in (1, 2, 3):
    for H in (H1, H2):
        r = mp.mpf(10)**-8
        val = r**(1 + nu)*abs(H(nu, r)/r)
        report(f"Lemma 5-4 (d): small-r size of f_j, nu={nu}", abs(val - mp.gamma(nu)*2**nu/mp.pi) < 1e-6)

# Remark s03-sharp: H_1^(1)(z) ~ -2i/(pi z); r |H_1^(1)(r)| bounded on (0, 2]
report("Remark sharp: z H_1^(1)(z) -> -2i/pi", abs(mp.mpf(10)**-10*H1(1, mp.mpf(10)**-10) - (-2j/mp.pi)) < 1e-15)
report("Remark sharp: sup_(0,2] r|H_1^(1)(r)| finite",
       max(r*abs(H1(1, r)) for r in mp.linspace(mp.mpf(10)**-6, 2, 400)) < 2)

# Lemma 5-4 (a): f_1, f_2 solve -u'' - 3u'/r + l(l+2)u/r^2 - sh^2 u = 0, nu = l+1
for l in (0, 1, 3):
    nu = l + 1
    for thv in (0, mp.mpf('0.7'), mp.mpf('2.5')):
        sh = mp.exp(1j*thv)
        for H in (H1, H2):
            f = lambda r: H(nu, sh*r)/r
            r0 = mp.mpf('1.7')
            res = -mp.diff(f, r0, 2) - 3/r0*mp.diff(f, r0) + l*(l + 2)/r0**2*f(r0) - sh**2*f(r0)
            report(f"Lemma 5-4 (a): radial equation, l={l}, theta={float(thv)}", abs(res) < 1e-20)

# Lemma 5-4 (a) independence remark: on the ray ph z = theta in (0, pi), e^{2iz} -> 0 (a constant)
for thv in (mp.mpf('0.3'), mp.mpf('1.5')):
    z = 50*mp.exp(1j*thv)
    report(f"Lemma 5-4 (a): |e^(2iz)| -> 0 on ph z = {float(thv)} (so 'not tending to a constant' fails)",
           abs(mp.exp(2j*z)) < 1e-5)

# Cor 5-2 (b): theta_1 = 2 arcsin(1/4) < pi/4, |e^{i th_1} - 1| = 1/2
th1 = 2*mp.asin(mp.mpf(1)/4)
report("Cor 5-2: |e^(i theta_1) - 1| = 1/2", abs(abs(mp.exp(1j*th1) - 1) - mp.mpf(1)/2) < 1e-40)
report("Cor 5-2: theta_1 < pi/4 and theta_1/2 > 0", th1 < mp.pi/4 and th1/2 > 0)
print("   theta_1 =", mp.nstr(th1, 12), " pi/4 =", mp.nstr(mp.pi/4, 12))

# Lemma 5-4 (b) proof: disc of radius x/2 about x lies in |ph z| <= pi/6
report("Lemma 5-4 (b): max |ph| on disc |z - x| <= x/2 is pi/6", abs(mp.asin(mp.mpf(1)/2) - mp.pi/6) < 1e-40)

# (K1) (i) Peetre's inequality <z>^s <= 2^{|s|/2} <z - e>^{|s|} <e>^s, (ii) dilation factor (orientation only)
random.seed(1)
br = lambda v: mp.sqrt(1 + sum(t*t for t in v))
good_i = good_ii = True
for _ in range(4000):
    m = random.choice([1, 2, 4])
    zeta = [mp.mpf(random.uniform(-50, 50)) for _ in range(m)]
    et = [mp.mpf(random.uniform(-50, 50)) for _ in range(m)]
    s = mp.mpf(random.uniform(-6, 6))
    lhs = br(zeta)**s
    rhs = 2**(abs(s)/2)*br([a - b for a, b in zip(zeta, et)])**abs(s)*br(et)**s
    good_i &= lhs <= rhs*(1 + mp.mpf(10)**-30)
    kap = mp.mpf(random.uniform(0.01, 100))
    good_ii &= br([kap*t for t in et])**s <= max(kap, 1/kap)**abs(s)*br(et)**s*(1 + mp.mpf(10)**-30)
report("(K1)(i) Peetre inequality on random samples", good_i)
report("(K1)(ii) <kappa eta>^s <= max(kappa,1/kappa)^|s| <eta>^s on random samples", good_ii)

# Lemma 6-2 (d1): Def 2-1 norm with pieces k >= floor(t0), t0 = -log 2 for supp in {rhat <= 2}:
# the k = -1 piece carries e^{2(c-eta)(-1)} = e^{2 eta} e^{-2c} > e^{-2c}: lowering the weight can raise the norm
t0 = -mp.log(2)
report("Lemma 6-2 (d1): floor(-log 2) = -1 (a piece with k < 0 is present)", mp.floor(t0) == -1)
c, etav = mp.mpf('0.3'), mp.mpf('0.5')
report("Lemma 6-2 (d1): e^{2(c-eta)k} > e^{2ck} at k = -1", mp.exp(2*(c - etav)*(-1)) > mp.exp(2*c*(-1)))

print("ALL:", ok_all)
