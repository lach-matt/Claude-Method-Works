#!/usr/bin/env python3
"""C-C: exact checks behind the confirmation of RR07-r2-1 and the other RR07 patches (sympy 1.14).
Each check prints its name and True/False; the script ends with ALL OK or exits 1."""
import sys
import sympy as sp

t, s, x, r, T, R = sp.symbols('t sigma x r T R', real=True)
ok = True
def chk(name, val):
    global ok
    val = bool(val)
    ok &= val
    print(f'{name}: {val}')

F = lambda u: sp.integrate(sp.exp(sp.I*s*t)*u, (t, -sp.oo, sp.oo))   # the chapter's transform, e^{+i sigma t}

# 1. Plancherel constant and pairing convention (sesquilinear <a,b> = int a conj(b)): <a,b> = (2pi)^-1 int a^ conj(b^).
a = (1 + t)*sp.exp(-(t + sp.Rational(1, 2))**2)   # neither even nor odd
b = (1 + sp.I*t)*sp.exp(-(t - 1)**2/2)          # complex, not even: detects a missing reflection
ah, bh = sp.simplify(F(a)), sp.simplify(F(b))
lhs = sp.simplify(sp.integrate(a*sp.conjugate(b), (t, -sp.oo, sp.oo)))
rhs = sp.simplify(sp.integrate(ah*sp.conjugate(bh), (s, -sp.oo, sp.oo))/(2*sp.pi))
chk('Parseval, sesquilinear, constant (2pi)^-1, no reflection', sp.simplify(lhs - rhs) == 0)
# bilinear pairing: needs the reflection sigma -> -sigma, and fails without it
lb = sp.simplify(sp.integrate(a*b, (t, -sp.oo, sp.oo)))
rb_refl = sp.simplify(sp.integrate(ah*bh.subs(s, -s), (s, -sp.oo, sp.oo))/(2*sp.pi))
rb_none = sp.simplify(sp.integrate(ah*bh, (s, -sp.oo, sp.oo))/(2*sp.pi))
chk('bilinear pairing: equal with sigma -> -sigma', sp.simplify(lb - rb_refl) == 0)
chk('bilinear pairing: not equal without the reflection', sp.simplify(lb - rb_none) != 0)

# 2. Convolution theorem for the chapter's transform (used in the a.e. step: phi*phi0 in C_c^infty has transform phi^ phi0^).
p0 = sp.exp(-(t - 2)**2)
p1 = t*sp.exp(-t**2)
conv = sp.integrate(p1.subs(t, t - T)*p0.subs(t, T), (T, -sp.oo, sp.oo))
chk('F(phi*phi0) = F(phi) F(phi0)', sp.simplify(F(sp.simplify(conv)) - F(p1)*F(p0)) == 0)

# 3. RR07-n1: t_* d/dt_* in coordinates (t_*, r) equals (1 - rho_K) t d_t near K+ and (1 + rho_K) t d_t near K-,
#    rho_K = r/|t|; and V - t d_t = -r d_t lies in rho_K V_b at both cones.
f = sp.Function('f')
G = f(T + R, R)                                   # a function written in (t_*, r) = (T, R), t = T + R
lhs = sp.simplify((T*sp.diff(G, T)).subs({T: t - r, R: r}))
ft = sp.diff(f(t, r), t)
for sign, name in ((1, 'K+ (t>0)'), (-1, 'K- (t<0)')):
    rhoK = r/(sign*t)                              # r/|t| with |t| = sign*t
    rhs = ((1 - rhoK) if sign == 1 else (1 + rhoK))*t*ft
    chk(f'n1: t_* d_t_* = (1 {"-" if sign == 1 else "+"} rho_K) t d_t near {name}',
        sp.simplify(lhs.doit() - rhs) == 0)
    chk(f'n1: V - t d_t = -r d_t = {"-" if sign == 1 else "+"}rho_K t d_t near {name}',
        sp.simplify(-r - (-rhoK*t if sign == 1 else rhoK*t)) == 0)
chk('n1: (1 - rho_K) t d_t is wrong near K- (differs by 2 rho_K t d_t)',
    sp.simplify((1 - r/(-t))*t - (t - r)) != 0)

# 4. RR07-n2: with rho = 1/<x>, the model defining functions rho_scf = rho/(rho+vs), rho_tf = rho+vs,
#    rho_zf = vs/(rho+vs): rho_tf rho_zf = vs, rho_scf rho_tf = rho, rho_zf = rh/(1+rh) with rh = vs/rho (= vs<x>),
#    the ztf defining function on tf; the old reason fails near ztf.
rho, vs, rh = sp.symbols('rho varsigma rhat', positive=True)
rscf, rtf, rzf = rho/(rho + vs), rho + vs, vs/(rho + vs)
chk('n2: rho_tf rho_zf = varsigma', sp.simplify(rtf*rzf - vs) == 0)
chk('n2: rho_scf rho_tf = rho = <x>^-1', sp.simplify(rscf*rtf - rho) == 0)
chk('n2: rho_zf = rhat/(1+rhat)', sp.simplify(rzf.subs(vs, rh*rho) - rh/(1 + rh)) == 0)
l, q = sp.symbols('l q', real=True)
chk('n2: rho_tf^l rho_zf^q = varsigma^l rho_zf^(q-l)',
    sp.simplify(sp.powsimp((rtf**l*rzf**q)/(vs**l*rzf**(q - l)), force=True)) == 1)
chk('n2 (old reason): rho_tf/varsigma = (1+rhat)/rhat -> oo as rhat -> 0',
    sp.simplify((rtf/vs).subs(vs, rh*rho) - (1 + rh)/rh) == 0
    and sp.limit((1 + rh)/rh, rh, 0, '+') == sp.oo)
chk('n2 (old reason): (rho_zf/rho_tf)/(ztf weight) = 1/(rho+varsigma), unbounded',
    sp.simplify((rzf/rtf)/(rzf.subs(vs, rh*rho).subs(rh, vs/rho)) - 1/(rho + vs)) == 0)

# 5. RR07-M1: H^1(R) reproducing kernel K = e^{-|x|}/2: (u, K)_{H^1} = u(0), ||K||^2 = 1/2; so the distance^2 of
#    e^{-x^2} from {w : w(0) = 0} is |u(0)|^2/||K||^2 = 2, and the trace on a hypersurface is not killed by C_c^infty
#    of the slit domain.
u = sp.exp(-x**2)
Kp, Km = sp.exp(-x)/2, sp.exp(x)/2
ip = sp.integrate(u*Kp + sp.diff(u, x)*sp.diff(Kp, x), (x, 0, sp.oo)) + \
     sp.integrate(u*Km + sp.diff(u, x)*sp.diff(Km, x), (x, -sp.oo, 0))
nK = 2*sp.integrate(Kp**2 + sp.diff(Kp, x)**2, (x, 0, sp.oo))
chk('M1: (u, K)_{H^1} = u(0) = 1', sp.simplify(ip - 1) == 0)
chk('M1: ||K||^2 = 1/2', sp.simplify(nK - sp.Rational(1, 2)) == 0)
chk('M1: distance^2 = |u(0)|^2/||K||^2 = 2', sp.simplify(1/nK - 2) == 0)

# 6. A model of the extendible spaces at one sigma (X = R, Omega = (0, oo), order 1, the sigma-slice norm
#    <sigma>^2 ||w||^2 + ||w'||^2 of H^1(R^2)): the minimal extension of f across 0 is f(0) e^{a x}, a = <sigma>,
#    orthogonal to {w : w = 0 on Omega}; it is continuous in sigma here, so in this model the referee's route
#    would also close. The duality route of RR07-r2-1 does not need this.
a_ = sp.symbols('a', positive=True)
c0 = sp.symbols('c0')
E = c0*sp.exp(a_*x)
w = sp.Function('w')
# for w vanishing on x >= 0 (so w(0) = 0) and decaying at -oo: int_{-oo}^0 (a^2 E w + E' w') = [E' w]_{-oo}^0 - int (E'' - a^2 E) w
chk("model: E'' - a^2 E = 0 (so E is H^1_a-orthogonal to the kernel of restriction)",
    sp.simplify(sp.diff(E, x, 2) - a_**2*E) == 0)
chk('model: ||E||^2 on (-oo,0) = a |c0|^2 (c0 real here)',
    sp.simplify(sp.integrate(a_**2*E**2 + sp.diff(E, x)**2, (x, -sp.oo, 0)) - a_*c0**2) == 0)

print('ALL OK' if ok else 'FAILED')
sys.exit(0 if ok else 1)
