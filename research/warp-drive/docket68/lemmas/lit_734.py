#!/usr/bin/env python3
"""lit_734.py: the sums behind LITERATURE-734.md.

COMPUTED (exact, sympy): A1 the uncertainty rule for G from its pair; A2 what feeds G's clock inside an empty hole;
  B1 how a round orbit's pace depends on G; C1 the two mouths' ledger; E0 to E3 a hole held at one size.
COMPUTED (exact, sympy): F1 how heavy the quanta made at a bounce are, by size only, in any number of dimensions.
COMPUTED (numbers): F2, F3 the white hole that carries them (JETP 39, 933, Appendix I, solved here step by step);
  C2 what comes out through a crossing shell; D1 the size of a bag.
ESTIMATE: B2, how fine a spread of G sunlight on the Earth gives away.
READ (the papers are named at each check): 2011.07055 eq. 62 and 64; 2409.03787 p. 50; 1905.07251 eq. 28 to 35;
  0810.4886 p. 4; hep-th/9403137 eq. 77 and p. 68; JETP 39, 933 (1974), eq. 3, 10 and I.1 (the copy on the net has lost
  some powers: F1 and F2 put them back); the record's CLOCK-732 for the two spreads and for r_h = 1.52e9 l5, 1.4565 l5.
ASSUMED: that a bounce at the time t0 makes quanta of energy density hbar/t0^4 (t0^5 in five dimensions), with no
  number in front; that they fly along the line; that our G carries the bulk's spread (CLOCK-732 has it so); a slow,
  steady, round hole that glows as a black body; that light comes out at position n with the energy it went in with.
  Nothing here is a statement about nature.
Run: lit_734.py | --selftest | --mutants.   Standard library, sympy, scipy. A few seconds.
"""
import math
import sys
import sympy as sp
from scipy.integrate import solve_ivp

MUT = None                      # name of the fault put in by --mutants
HBAR, C, GN, YEAR = 1.054571817e-34, 299792458.0, 6.67430e-11, 3.15576e7
U_G = 2.2e-5                    # READ: 2409.03787 p. 50
SPREAD_WRITE, SPREAD_PATCH = 1e-48, 2.5e-6      # the record's CLOCK-732, section 4 (order for the write)


def a1():
    """alpha = 1/(8 pi G) and P = (1/2) Int R are partners: d(alpha) d(P) >= hbar/2.
    So (dG/G) d(Int R) >= 8 pi G hbar, in any number of dimensions."""
    G, h, dG, dR = sp.symbols('G hbar dG dR', positive=True)
    alpha = 1/(8*sp.pi*G)
    dalpha = sp.Abs(sp.diff(alpha, G))*dG
    low = sp.solve(sp.Eq(dalpha*dR/2, h/2), dG)[0]*dR/G        # (dG/G) dR at the limit
    return sp.simplify(low/(G*h))                              # wanted: 8 pi, eq. 64


def a2(D):
    """Inside an empty hole in D dimensions, one bend ell.
    ds2 = -dr2/f + f dz2 + r2 dOmega, f = mu/r^(D-3) - 1 - r2/ell2.
    Returns (all of space-time's bend R, that at ell = infinity, the edge law's miss at ell = infinity)."""
    r, mu, L = sp.symbols('r mu L', positive=True)
    f = mu/r**(D-3) - 1 - r**2/L**2
    F, n = -f, D-2
    R = -(sp.diff(F, r, 2) + 2*n*sp.diff(F, r)/r + n*(n-1)*F/r**2) + n*(n-1)/r**2
    f0 = mu/r**(D-3) - 1
    edge = r**n*(sp.diff(f0, r)/2 + n*f0/r)                    # sqrt(h) K
    feed = r**n*n*(n-1)/r**2                                   # N sqrt(h) x the slice's own bend
    if MUT == 'edge':
        feed = 2*feed
    return sp.simplify(R*L**2), sp.simplify(sp.limit(R, L, sp.oo)), sp.simplify(sp.diff(edge, r) + feed)


def b1():
    """Round orbit, spin J kept: r = J2/(G M m2), w = J/(m r2). Returns d ln w / d ln G."""
    G, M, m, J = sp.symbols('G M m J', positive=True)
    w = J/(m*(J**2/(G*M*m**2))**2)
    if MUT == 'orbit':
        r = sp.Symbol('r', positive=True)
        w = sp.sqrt(G*M/r**3)
    return sp.simplify(G*sp.diff(w, G)/w)


def b2(eps=None, years=4.5e9):
    """Estimate. Sunlight thrown back by the Earth: n flashes a second, wave number k. Two values of G that differ by
    eps put the Earth 2 eps v t apart. Coherence is lost when Int n (k dx)^2 dt reaches 1.
    With eps: the years until then. Without: the eps that is given away in the time."""
    power, lam, v = 0.3*1361.0*math.pi*6.371e6**2, 5.0e-7, 2.98e4
    n, k = power/(2*math.pi*HBAR*C/lam), 2*math.pi/lam
    g = float(b1())*v
    if eps is None:
        t = years*YEAR
        return math.sqrt(3/(n*(k*g)**2*t**3))
    return (3/(n*(k*g*eps)**2))**(1/3)/YEAR


def c1():
    """Light of energy e goes in here and comes out there; the glow q leaves our side. Change of the sum of masses."""
    e, q = sp.symbols('e q', positive=True)
    ours, theirs = e - q, -e
    if MUT == 'nopay':
        theirs = 0
    return sp.simplify(ours + theirs + q)                      # wanted 0: only the glow lowers the sum


def c2(steps=4000, m=10.0, m1=1.0):
    """1905.07251 eq. 30: the mass mu carried through, box by box. Returns the last mu, and if 0 < mu < m1 all along."""
    mu, prev, ok = 0.0, m, True
    for j in range(1, steps+1):
        x = j/(steps+1)
        N, r = m + (m1 - m)*x, 2*m1*x
        dN = N - prev
        mu = (dN*r + mu*(r - 2*N))/(r - 2*prev)
        ok = ok and 0 < mu < m1
        prev = N
    return mu, ok


def d1(bits):
    """0810.4886 p. 4: a closed world of size a holds S ~ (a/l_P)^(3/2). The size for so many bits, in metres."""
    lp = math.sqrt(HBAR*GN/C**3)
    return (bits*math.log(2))**(2/3)*lp


def smarr(D):
    """T S / M for an empty round hole: (D-3)/(D-2)."""
    M, k = sp.symbols('M k', positive=True)
    S = k*M**sp.Rational(D-2, D-3)
    ts = sp.simplify(S/sp.diff(S, M)/M)
    return sp.Integer(1) if MUT == 'smarr' else ts


def beta(d):
    """Warm light in d directions of space, energy ~ T^(d+1): entropy per E/T is (d+1)/d. In one direction, 2."""
    T, x = sp.symbols('T x', positive=True)
    u = x**(d+1)
    return sp.simplify(sp.integrate(sp.diff(u, x)/x, (x, 0, T))*T/T**(d+1))


def e1(D, d=3):
    """Glow P = c/r2, r ~ M^(1/(D-3)). Time for the hole's own count S to go by at fixed size, over the hole's life.
    The light is black-body light as hot as the hole, in d directions (3: light that keeps to our plane)."""
    M, c, x = sp.symbols('M c x', positive=True)
    P = c*M**sp.Rational(-2, D-3)
    life = sp.integrate(1/P.subs(M, x), (x, 0, M))
    return sp.simplify(smarr(D)*M/beta(d)/P/life)


def e2(D, d=3):
    """Most of the hole's own counts that can go through a held hole when position n's hole weighs the same.
    More than warm light's entropy can't be got in by the same ways at the same power: beta M/(T S)."""
    return beta(d)/smarr(D)


def e3():
    """hep-th/9403137: eq. 77 gives dS/dt = N lam/12 at the steady flux; p. 68 gives E = N pi T2/12, T = lam/2pi.
    Ratio of dS/dt to E/T; the paper says a factor of two (p. 7)."""
    N, lam = sp.symbols('N lam', positive=True)
    T = lam/(2*sp.pi)
    rate = N*lam/12 if MUT != 'flux' else N*lam/6
    return sp.simplify(rate/((N*sp.pi*T**2/12)/T))


def f1(D):
    """The weight number gamma: 8 pi G rho a^2 r^(D-2), at the bounce, in units of the hole's size r_h.
    rho = hbar/t^D, t = 2/(D-1) r^((D-1)/2)/r_h^((D-3)/2), a^2 = (r_h/r)^(D-3). Returns gamma's powers of (l_P, r_b)."""
    r, l = sp.symbols('r l', positive=True)
    t = r**sp.Rational(D-1, 2)
    if MUT == 'round':
        t = r
    g = l**(D-2)/t**D*r**(-(D-3))*r**(D-2)
    return tuple(sp.simplify(sp.diff(sp.log(g), v)*v) for v in (l, r))


def f2(gam, n=2):
    """A white hole full of quanta flying both ways along the line. n = 2 (four dimensions) or 3 (five). r_h = 1.
    n (a'/a)(r'/r) + n(n-1)/2 ((r'/r)^2 + 1/r^2) = gam/(a^2 r^n);  n r''/r + n(n-1)/2 (...) = -gam/(a^2 r^n).
    Starts as the empty hole near r = 0, stops where the sphere is largest.
    Returns (largest sphere, its mass over the mass put in, the length of line a light ray can cross till then)."""
    r0 = min(1e-3, 0.03*(1/max(gam, 1.0))**(1/(n-1)))
    a0 = math.sqrt(r0**(1-n) - 1)
    c = n*(n-1)/2

    def rhs(t, y):
        la, r, v, z = y
        src = gam*math.exp(-2*la)*r**(-n)
        rest = c*(v*v + 1)/(r*r)
        return [(src - rest)*r/(n*v), v, (-src - rest)*r/n, math.exp(-la)]

    def top(t, y):
        return y[2] - 1e-6
    top.terminal = True
    v0 = math.sqrt(r0**(1-n) - 1)
    sol = solve_ivp(rhs, (0, 10), [math.log(a0), r0, v0, 0.0], events=top, rtol=1e-9, atol=1e-13, method='LSODA')
    r = sol.y[1, -1]
    return r, r**(n-1), sol.y[3, -1]


def f3():
    """QB's bounce: r_h = 1.52e9 l5 and 1.4565 l5 of time left, t = r^2/(2 r_h). Returns r_b/r_h, gamma, and the r_b/r_h
    where gamma is 1. No number in front is known."""
    x = 1/1.52e9
    rb = math.sqrt(2*1.4565*x)
    return rb, x**3/rb**9, x**(1/3)


def checks():
    out = []
    out.append(('F1  the weight number goes as l^2 / r_b^5 in four dimensions and l^3 / r_b^9 in five',
                f1(4) == (2, -5) and f1(5) == (3, -9)))
    r0, m0, _ = f2(1e-9)
    out.append(('F2a with no quanta the white hole opens to its full size', abs(r0 - 1) < 1e-3))
    big = [f2(g) for g in (1e4, 1e8)]
    out.append(('F2b with many it stays small: r_max near (ln g/g)^(1/2) within a factor of 3, g = 1e4 and 1e8',
                all(1/3 < b[0]/math.sqrt(math.log(g)/g) < 3 for b, g in zip(big, (1e4, 1e8)))))
    five = f2(1e6, 3)
    out.append(('F2c in five dimensions a weight number of 1e6 leaves less than 1/100 of the mass', five[1] < 0.01))
    rb, gam, need = f3()
    at_turn = gam*rb**3
    out.append(('F4  at the turn itself the quanta are the lesser part: 1/(2 x 1.4565)^3, some 4 in 100',
                abs(at_turn - (2*1.4565)**-3) < 1e-9))
    out.append(('F3  QB\'s place gives a weight number of 1e11 to 1e12; it is 1 at a sphere some 20 times wider',
                1e11 < gam < 1e12 and 15 < need/rb < 25))
    out.append(('A1  (dG/G) x d(Int R) >= 8 pi l_P^2, eq. 64 of 2011.07055', a1() == 8*sp.pi))
    r4, r5 = a2(4), a2(5)
    out.append(('A2a no Lambda: the bend R is nought inside an empty hole, D = 4 and 5', r4[1] == 0 and r5[1] == 0))
    out.append(('A2b with the bulk bent: R = -20/ell^2 in five dimensions', r5[0] == -20))
    out.append(('A2c the edge term alone runs: d(sqrt h K)/dr = -N sqrt h x slice bend, D = 4 and 5',
                r4[2] == 0 and r5[2] == 0))
    out.append(('B1  round orbit at fixed spin: pace goes as G^2', b1() == 2))
    lim, yrs = b2(), b2(SPREAD_WRITE)
    out.append(('B2a sunlight over the Earth\'s age gives away less than the write\'s spread', 1e-57 < lim < 1e-52))
    out.append(('B2b the write\'s spread is given away in 1e4 to 1e6 years', 1e4 < yrs < 1e6))
    out.append(('B3  one patch\'s spread is about a tenth of what is known of G', 0.05 < SPREAD_PATCH/U_G < 0.2))
    out.append(('C1  only the glow lowers the sum of the two masses', c1() == 0))
    mu, ok = c2()
    out.append(('C2  what comes out is less than the white hole\'s mass, at each step', ok and mu < 1))
    out.append(('D1  a bag for 2.5e28 bits is some 1e-16 m wide', 3e-17 < d1(2.5e28) < 3e-16))
    out.append(('E0  warm light carries 4/3 of E/T in three directions, 2 in one', beta(3) == sp.Rational(4, 3)
                and beta(1) == 2))
    out.append(('E1  time for one count: (3/4)(D-1)/(D-2) lives, D = 4 to 8; one life in five dimensions',
                all(e1(D) == sp.Rational(3*(D-1), 4*(D-2)) for D in range(4, 9)) and e1(5) == 1))
    out.append(('E2  the most through with equal masses: 8/3 counts in four dimensions, 2 in five',
                e2(4) == sp.Rational(8, 3) and e2(5) == 2))
    out.append(('E3  the two-dimensional model has the same factor, 2', e3() == beta(1)))
    return out


def selftest(show=False):
    res = checks()
    if show:
        for name, ok in res:
            print(('ok   ' if ok else 'FAIL ') + name)
    return all(ok for _, ok in res)


def mutants():
    global MUT
    good = True
    for MUT in ('round', 'edge', 'orbit', 'nopay', 'smarr', 'flux'):
        bad = [n.split()[0] for n, ok in checks() if not ok]
        print('mutant %-6s %s' % (MUT, 'caught by ' + ', '.join(bad) if bad else 'NOT CAUGHT'))
        good = good and bool(bad)
    MUT = None
    return good


def report():
    for n, gs in ((2, (1.0, 1e2, 1e4, 1e8)), (3, (1.0, 1e2, 1e4, 1e6, 1e8))):
        for g in gs + ((f3()[1],) if n == 3 else ()):
            print('F2 D=%d, weight number %.1e: largest sphere %.2e, mass left %.2e, line %.2e' % ((n+2, g) + f2(g, n)))
    print('F3 QB: r_b/r_h %.2e, weight number %.1e; it is 1 at r_b/r_h %.1e' % f3())
    print('B2 spread given away over the Earth\'s age: %.1e; the write\'s spread is given away in %.1e years'
          % (b2(), b2(SPREAD_WRITE)))
    print('B2 spread given away in a day: %.1e, in a second: %.1e' % (b2(years=1/365.25), b2(years=1/YEAR)))
    print('B3 patch spread / what is known of G: %.2f' % (SPREAD_PATCH/U_G))
    print('C2 a hole of 10 that has glowed down to 1 gives out %.3f at the first box' % c2()[0])
    print('D1 bag for 2.5e28 bits: %.1e m' % d1(2.5e28))
    for D in (4, 5, 8):
        print('E  D=%d: energy per count %s of the hole\'s; one count in %s lives; at most %s counts at equal mass'
              % (D, smarr(D)/beta(3), e1(D), e2(D)))


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        sys.exit(0 if mutants() else 1)
    if '--selftest' in sys.argv:
        sys.exit(0 if selftest(True) else 1)
    selftest(True)
    report()
