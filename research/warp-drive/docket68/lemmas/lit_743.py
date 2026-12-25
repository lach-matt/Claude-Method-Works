"""lit_743.py -- item 743: the sums behind LITERATURE-743.md, and no others.
READ inputs: 2611.06460 eqs 12, 15; 2612.00277 eq 127; 2608.02908 eq 21; 2111.09857 eqs 3.7-3.9; hep-th/0512116 tables
II-III; 2609.26875 eq 1; hep-th/0603224 abstract; hep-ph/0309054 table 6; 1811.05179 eq 46; 2309.01638 eq 3.29.
ASSUMED: BRIEF's sizes.
Units: one clock = r_h/c, k = 1 for an empty hole. Run: python3 lit_743.py [--selftest | --mutants]"""
import sys
from math import log, pi, sqrt
import sympy as sp
x, r, M, z, y = sp.symbols('x r M z y', positive=True)

def shape_identity(n, mut=None):
    """A still law F R + A1 phi_mn phi^mn + (terms that only see the volume), on -A dt2 + dx2/B + J2 dOmega_n. Vary with
    the volume held (dA/A = 2n e, dJ/J = -e). Claim: [J^(n+2) K sqrt(B/A) (A/J^2)']' = -2(n-1) sqrt(A/B) F J^(n-2),
    K = F - B phi'^2 A1. Returns the residue at three points, on arbitrary test functions (30 digits)."""
    A, B, J, F, A1, P = [sp.Function(k)(x) for k in ('A', 'B', 'J', 'F', 'A1', 'P')]
    N, D = sp.sqrt(A), (lambda q: sp.sqrt(B)*sp.diff(q, x))
    R = -2*D(D(N))/N - 2*n*D(N)*D(J)/(N*J) - 2*n*D(D(J))/J + n*(n-1)*(1-D(J)**2)/J**2
    psi = sp.sqrt(B)*P
    L = sp.sqrt(A/B)*J**n*(F*R + A1*((psi*D(N)/N)**2 + n*(psi*D(J)/J)**2 + D(psi)**2))
    a, b, c = sp.symbols('a b c')
    def EL(f):
        f1, f2 = sp.diff(f, x), sp.diff(f, x, 2)
        l = L.doit().subs(f2, c).subs(f1, b).subs(f, a)
        back = lambda q: q.subs(c, f2).subs(b, f1).subs(a, f)
        return back(sp.diff(l, a)) - sp.diff(back(sp.diff(l, b)), x) + sp.diff(back(sp.diff(l, c)), x, 2)
    E = EL(A)*2*n*A - EL(J)*J
    K = F - B*P**2*A1*(0 if mut == 'K' else 1)
    lhs = sp.diff(J**(n+2)*K*sp.sqrt(B/A)*sp.diff(A/J**2, x), x)
    rhs = -2*(n-1)*sp.sqrt(A/B)*F*J**(n-2)
    t = {A: 1+x+x**2/3, B: 2+x/3+x**2, J: 1+x/2+x**2/5, F: 1+x/7+x**2, A1: x/3+sp.Rational(1, 4), P: 1+x+x**2/2}
    v = lambda q, p: sp.N(q.subs(t).doit().subs(x, p), 30)
    return max(abs(v(E, p) - n*(v(lhs, p) - v(rhs, p))) for p in (sp.Rational(1, 3), sp.Rational(2, 3), 1))

def cone(A, J, at, D):
    """F/K at a double zero of A: -J^2 A''/(2(D-3)). Below nought: the gravity waves there have no light cone."""
    return sp.simplify((-J**2*sp.diff(A, x, 2)/(2*(D-3))).subs(x, at))

def cones(D5=5):
    R2 = x**2 + 1; w = sp.Rational(1, 20000); Y = x**2 + w**2 - 1; e = sp.sqrt(1-w**2)
    face = sp.simplify((-(R2)*sp.diff(1-1/R2, x, 2)/(2*(D5-3))).subs(x, 0))
    law5 = cone((x**2-1)**2/(x**4+1), x, 1, D5)
    law4 = cone(1-2*x**2/(x**3+sp.Rational(32, 27)), x, sp.Rational(4, 3), 4)
    room = cone(Y**2/(1+Y+Y**2), sp.sqrt(Y+1), e, D5)
    b = Y**3/((1+Y)*(1+Y**2))
    bounce = cone(b, sp.sqrt(Y+1), e, D5); slope = sp.N(sp.diff(-(Y+1)*sp.diff(b, x, 2)/(2*(D5-3)), x).subs(x, e))
    return face, law5, law4, room, bounce, slope

def infinite_coupling():
    """2608.02908: Omega(r,f) = 2M, beta = dOmega/df = 2/(df/dM). Cold at every M: f = f_r = 0 on r*(M), so f_M = 0
    there and beta is infinite. Checked on its eq 21. A law cold at one M only (fixed length) keeps f_M < 0."""
    f = 1 - 2*M*r**2/(r**3 + sp.Rational(32, 27)*M**3); g = 1 - 2*M*r**2/(r**3 + 2*M*z**2)
    rs = sp.Rational(4, 3)*M
    one = {M: 3*sp.sqrt(3)/4, z: 1, r: sp.sqrt(3)}
    return (sp.simplify(sp.diff(f, M).subs(r, rs)), sp.simplify(g.subs(one)), sp.simplify(sp.diff(g, r).subs(one)),
            sp.simplify(sp.diff(g, M).subs(one)))

def disformal(lam):
    """2111.09857, alpha -> 0: h = 1-2M/r, throat h(r0) = (1-lam)^2, theory length b1 = r0/lam. In units of 2M."""
    r0 = 1/(lam*(2-lam)); return r0, r0/lam

def null_member(mut=False):
    """lam = 1 (2M = b1): h ~ z, f = h W ~ z^(3/2). Pull ~ h' sqrt(f/h); along light ds = sqrt(h/f) dz; R = 2M(1+z)."""
    p = sp.Rational(3, 2) if not mut else sp.Integer(1)
    q = 1 + (1-p)/2                                  # s ~ z^q
    return (p-1)/2, sp.simplify(1/q)                 # power of z in the pull; R-R0 ~ s^(1/q)

S = 1.73e28; Nbits = 2.5e28; E_hbar = 4.14e27; r_l5 = 1.5e9
def times():
    return dict(gup=log(r_l5), planck=2*log(r_l5), lnS=log(S), lnN=log(Nbits), quantum=log(E_hbar))

def shares(nf, nv, ns=0, power=True):
    """Bulk gravity's part, for nf, nv, ns fermion, vector, scalar kinds on the plane (tables II and III, D = 5)"""
    s, f, g = (.87, .69, .61) if power else (.70, .45, .2)
    return g/(nf*s + nv*f + ns + g)

def T_GeV(rh): return 1.97327e-16/(2*pi*rh)

def main(mut=None):
    out = []; add = lambda n, ok, v: out.append((n, bool(ok), v))
    m = lambda k: mut == k
    for n in (2, 3):
        res = shape_identity(n, 'K' if m('K') else None)
        add(f'H1 shape rule in {n+2} dimensions', res < 1e-20, f'{float(res):.1e}')
    c = cones(4 if m('dim') else 5)
    add('H2 cones: face -1/2, law -1 (5D) and -1 (4D, as 2611.06460 says), room -2, cold bounce 0 then below',
        c[:3] == (sp.Rational(-1, 2), -1, -1) and abs(float(c[3])+2) < 1e-6 and c[4] == 0 and c[5] < -5,
        str([str(c[0]), str(c[1]), str(c[2]), round(float(c[3]), 6), str(c[4]), round(float(c[5]), 3)]))
    i = infinite_coupling()
    add('H3 cold at every weight: coupling infinite at the face; at one weight only: finite', i[0] == 0 and i[1] == 0
        and i[2] == 0 and i[3] < 0, str(i))
    a, b, small = disformal(1.0), disformal(0.5), disformal(1e-3)
    if m('lam'): a = (2*a[0], a[1])
    add('H4 disformal hole: null throat only at 2M = b1; light ones have r0 = sqrt(M b1)', a == (1.0, 1.0)
        and b[0] < b[1] and abs(small[0]/sqrt(small[1]/2) - 1) < 1e-3, f'{a} {b} {small[0]/sqrt(small[1]/2):.4f}')
    q = null_member(m('null'))
    add('H5 its null throat: pull goes to nought, but R ~ s^(4/3): bend along light infinite', q[0] > 0 and
        1 < q[1] < 2, str(q))
    t = times()
    if m('t'): t['lnS'] = log(S)/2
    add('H6 clocks', abs(t['gup']-21.1) < .1 and abs(t['planck']-42.3) < .1 and 65 < t['lnS'] < 65.1 and
        abs(t['lnN']-65.4) < .1 and abs(t['quantum']-63.6) < .1, str({k: round(v, 1) for k, v in t.items()}))
    lo, hi = 1e-29*t['gup'], 4e-25*t['lnN']
    add('H7 share of E off before the glow would stop', hi < 1e-22 and lo > 1e-29, f'{lo:.0e} to {hi:.0e}')
    full, small_l, lar_lo, lar_hi = (shares(90, 24, 4), shares(78, 18), shares(50, 18), shares(10, 2))
    if m('kinds'): lar_hi = full
    add('H8 bulk gravity waves: 0.6 % for all kinds; 0.75 % at 3.7 GeV; 1.1 to 5.7 % at 0.15 GeV', abs(full-.0061) < 2e-4
        and abs(small_l-.0075) < 2e-4 and abs(lar_lo-.0108) < 2e-4 and abs(lar_hi-.057) < 1e-3,
        f'{full:.4f} {small_l:.4f} {lar_lo:.4f} {lar_hi:.4f}; by number {shares(10, 2, 0, False):.3f}; '
        f'T {T_GeV(8.5e-18):.2f}, {T_GeV(2.1e-16):.3f} GeV')
    add('H9 two sources agree: 1.477 x 0.40 against 0.61', abs(1.477*.40*(2 if m('park') else 1)/.61-1) < .05,
        f'{1.477*.40:.3f}')
    f = 1e6 if m('floor') else 1
    k1, k2 = f*log(S/pi)/(2*S), f*2*pi*4*pi**2/S         # 2609.26875 eq 1 with a shell one clock long; T of order E_b
    add('H10 coldest pull if the charged-hole rule carries (order only)', 1e-27 < k1 < k2 < 2e-26,
        f'k about {k1:.0e} to {k2:.0e}')
    add('H11 stopped collapse glows for (2/k) ln(1/eps): 39 microseconds a sun and e-fold', abs(8*4.9255-39.4) < .1,
        f'{8*4.9255:.1f}')
    return out

if __name__ == '__main__':
    if '--mutants' in sys.argv:
        names = ('K', 'dim', 'lam', 'null', 't', 'kinds', 'park', 'floor')
        caught = [(k, not all(o[1] for o in main(k))) for k in names]
        print(caught); sys.exit(0 if all(c for _, c in caught) else 1)
    o = main()
    for n, ok, v in o: print('PASS' if ok else 'FAIL', n, '|', v)
    sys.exit(0 if all(k[1] for k in o) else 1)
