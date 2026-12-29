#!/usr/bin/env python3
"""ELLPRINT-912: the sums behind the page. Own code, standard library only.
   python3 ellprint_912.py            prints the numbers
   python3 ellprint_912.py --selftest every check must hold
   python3 ellprint_912.py --mutants  every check has a broken copy; each must fail"""
import csv, math, os, sys
from fractions import Fraction as F

G, hbar, c, eV = 6.67430e-11, 1.054571817e-34, 2.99792458e8, 1.602176634e-19
lP = math.sqrt(hbar*G/c**3)
FOOT, TOP = 0.667e-9, 10.607e-6              # the record's window
PUSH = (6.5e61, 2.6e53)                      # our plane's push, J/m^3 (ELL-INDEX-890)
DARK = 5.25e-10                              # dark energy, J/m^3 (record)
SWING = (8e-27, 5e-31)                       # least motion of l (MOTION-908, row 'depth's reach')
HERE = os.path.dirname(os.path.abspath(__file__))
M = None                                     # name of the broken copy in use


def mut(name, good, bad):
    return bad if M == name else good


# ---- p01 reach = whole number times Planck length, simplest full law (bulk of five, ball of five)
def reach_sq_over_GN2(sides):
    """returns r with L^2 = r * G N^2 / pi.  N^2 = pi L^3/(2 G5); G = G5/L (two sides), 2 G5/L (one)."""
    k = F(1) if sides == 2 else F(2)         # G = k G5/L
    k = mut('p01', k, F(1, 2)*k)
    return F(2)/k                            # L^2 = 2 N^2 G5/(pi L) = (2/k) G N^2/pi


def duff_liu_one_side():
    """their eq. 20 (alpha = 2N^2/3pi) and 24 (G alpha = 2L^2/3): L^2 = G N^2/pi, G = 2G5/L"""
    return F(2, 3)/F(2, 3)


def lines(L, sides):
    return L/(math.sqrt(float(reach_sq_over_GN2(sides))/math.pi)*lP)


# ---- p03 powers: L^(D-2)/G_D as a power of the number of lines
def power(D):
    a, total = {4: (F(1, 6), 11), 5: (F(1, 4), 10), 7: (F(1, 3), 11)}[D]
    a = mut('p03', a, a/2)
    return a*(total-2)                       # L^(D-2) * L^(total-D) = L^(total-2)


# ---- p05 a smooth bulk with dust: L = d n hbar/(M c), G drops out
def lam_n(d, n, m, kap2=F(1), hb=F(1)):
    """-Lambda of the n-th state, from p^2 = A (Lambda/kap2 + m/v), A = 2(d-1)/(d kap2); 1/v law: k = A m/(2 n hb^2)"""
    A = F(2*(d-1), d)/kap2
    A = mut('p05', A, A*2)
    k = A*m/(2*n*hb*hb)                      # decay rate of the state
    return k*k*hb*hb*kap2/A                  # Lambda magnitude


def reach_from_lam(d, lam):                  # Lambda = d(d-1)/(2 L^2)
    return math.sqrt(d*(d-1)/(2*float(lam)))


def shoot(A, n_nodes, hb=1.0):
    """lowest-but-n k for -x'' - (A/v) x = -k^2 x, x(0)=0, by bisection on node count and end sign"""
    def nodes(k):
        N, vmax = 8000, 60.0*(n_nodes+1)/A
        h = vmax/N
        x0, x1, cnt = 0.0, h, 0
        for i in range(1, N):
            v = i*h
            x2 = 2*x1 - x0 + h*h*(k*k - A/v)*x1
            if x2*x1 < 0:
                cnt += 1
            x0, x1 = x1, x2
            if abs(x1) > 1e200:
                x0, x1 = x0/1e200, x1/1e200
        return cnt
    lo, hi = 1e-3*A, 2*A
    for _ in range(50):
        mid = (lo+hi)/2
        if nodes(mid) > n_nodes:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def breathing(d):
    """plain law: v'^2 = (d/(d-1)) * ... gives v'' = -(d/L)^2 (v - v0): frequency times L/c"""
    # H/N = -(d/(2(d-1))) v p^2 + ... ; v' = -(d/(d-1)) v p ; p^2 = (2(d-1)/d)(m/v - |Lam|)
    # v'^2 = (d/(d-1))^2 v^2 p^2 = (2d/(d-1)) (m v - |Lam| v^2) ; so omega^2 = (2d/(d-1))|Lam| = d^2/L^2
    lam = F(d*(d-1), 2)                      # L = 1
    return F(2*d, d-1)*lam


# ---- p07 the only bent bulk of eight from a full law: its sliding number
def weights():
    """weights of the terms under ds^2 -> e^{2s} ds^2, e^phi -> e^{-s} e^phi (eq. 2.11 of 1811.06987)"""
    phi = mut('p07', -1, +1)
    bend = -2*phi + 10 - 2                   # e^{-2phi} sqrt(g10) R
    lines_ = 10                              # sqrt(g10) F0^2
    sheet = -phi + 9                         # e^{-phi} sqrt(g9)
    return bend, lines_, sheet


def slope_of_V():
    b = weights()[0]
    # L^6/G8 ~ e^{b s}; L/l8 ~ e^{b s/6}; V ~ (l8/L)^2
    return -F(2*b, 6)


# ---- p08 a resting place can't be slid
def valley(t):                               # V(x,y) with a curved valley y = x^2 of level spots
    x, y = t, t*t
    tilt = mut('p08', 0.0, 0.1)
    V = -1.0 + (y-x*x)**2*(1+x*x) + tilt*x
    e = 1e-5
    f = lambda a, b: -1.0 + (b-a*a)**2*(1+a*a) + tilt*a
    gx, gy = (f(x+e, y)-f(x-e, y))/(2*e), (f(x, y+e)-f(x, y-e))/(2*e)
    return V, math.hypot(gx, gy)


# ---- p09 one line fewer: push of the sheet and step of the bend
def step_match():
    """T of the shell over T of one sheet of three directions; dL/L = (2/3) dN/N at fixed G5"""
    r = mut('p09', F(2, 3), F(1, 2))         # from L^3/N^2 fixed
    # 3/(8 pi G5) * r/(N L), 1/G5 = 2N^2/(pi L^3)  ->  r * 3N/(4 pi^2 L^4); one sheet: N/(2 pi^2 L^4)
    return r*F(3, 4)/F(1, 2)


def our_plane_in_sheets():                   # 3/(4 pi G5 L) over N/(2 pi^2 L^4), two sides, per N
    s = mut('p10', F(3, 4), F(3, 8))
    return s*2/F(1, 2)


def table():
    with open(os.path.join(HERE, '..', 'ELLPRINT-912.tsv'), encoding='utf-8') as fh:
        rows = list(csv.DictReader(fh, delimiter='\t'))
    return rows


def checks():
    out = []
    def ck(n, ok, say):
        out.append((n, bool(ok), say))
    ck('p01', reach_sq_over_GN2(1) == duff_liu_one_side() and reach_sq_over_GN2(2) == 2,
       'one side L = N l_P/sqrt(pi); two sides sqrt(2/pi)')
    st = math.sqrt(2/math.pi)*lP*mut('p02', 1, 10)
    ck('p02', abs(st/1.29e-35-1) < 0.01 and abs(lines(FOOT, 2)*st/FOOT-1) < 1e-9
       and 2 < SWING[0]**-1/lines(FOOT, 2) < 3 and 2 < SWING[1]**-1/lines(TOP, 2) < 3,
       'step 1.29e-35 m; step is 2 to 3 times the least motion at both ends')
    ck('p03', [power(4), power(5), power(7)] == [F(3, 2), 2, 3], 'freedoms go as N^3/2, N^2, N^3')
    a = [DARK/p for p in PUSH]
    b = [2/lines(x, 2) for x in (FOOT, TOP)]
    gap = [math.log10(q/p)*mut('p04', 1, 0.5) for p, q in zip(a, b)]
    ck('p04', 45 < gap[0] < 46 and 32.5 < gap[1] < 34, 'one step breaks the match by 45; 33 powers of ten')
    ok = lam_n(3, 5, F(7)) == F(49, 3*25)
    for d in (3, 7):
        for n in (1, 4):
            ok &= abs(reach_from_lam(d, lam_n(d, n, F(9, 2), kap2=F(13, 7)))/(d*n/4.5)-1) < 1e-12
    ck('p05', ok, 'Lambda_n = -rho^2/3n^2 (d = 3); L = d n hbar/(M c), G drops out')
    A = 4.0/3
    ks = [shoot(A, j) for j in (0, 1, 2)]
    ck('p06', all(abs(k*2*(j+1)/A*mut('p06', 1, 1.1)-1) < 2e-2 for j, k in enumerate(ks))
       and breathing(3) == 9 and breathing(7) == 49, 'states by direct solving; plain breathing at d c/L')
    ck('p07', len(set(weights())) == 1 and weights()[0] == 10 and slope_of_V() == F(-10, 3),
       'all three terms weigh 10: a sliding; V ~ e^(-10 s/3)')
    vs = [valley(t/10) for t in range(-10, 11)]
    ck('p08', max(abs(v[0]+1) for v in vs) < 1e-9 and max(v[1] for v in vs) < 1e-6,
       'height is one along a path of level spots')
    ck('p09', step_match() == 1, 'one line fewer: push is just one sheet, sky flat')
    ck('p10', our_plane_in_sheets() == 3, 'our plane pushes 3N times one sheet')
    E = [7*hbar*c/x/eV*mut('p11', 1, 2) for x in (FOOT, TOP)]
    ck('p11', abs(E[0]/2071-1) < 0.01 and abs(E[1]/0.1302-1) < 0.01, 'dust in a bulk of eight steps by 2.1 keV; 0.13 eV')
    k = 6*math.pi/(lP**2*1.1e-52)*mut('p12', 1, 3)
    ck('p12', 6e122 < k < 7e122, 'level for our sky 6.6e122')
    rows = table()
    n = len(rows); rd = sum(r['how'].startswith('READ') for r in rows)
    want = mut('p13', (n, rd), (n+1, rd))
    page = open(os.path.join(HERE, '..', 'ELLPRINT-912.md'), encoding='utf-8').read()
    ck('p13', f'({want[0]} works, {want[1]} opened)' in page, 'count of works on the page is the table\'s')
    ck('p14', abs(sum((3+mut('p14', 1, 0)*s)**2 for s in (-1, 1))/2-(9+1)) < 1e-12, 'mean of l^2 is mean squared plus '
        'swing squared')
    return out


def show():
    print(f'l_P = {lP:.4e} m')
    for s in (1, 2):
        print(f'sides {s}: step {math.sqrt(float(reach_sq_over_GN2(s))/math.pi):.3f} l_P;',
              'N =', ' ; '.join(f'{lines(x, s):.2e}' for x in (FOOT, TOP)),
              '; 1/N =', ' ; '.join(f'{1/lines(x, s):.1e}' for x in (FOOT, TOP)))
    print('step / least motion:', [round(1/lines(x, 2)/w, 2) for x, w in zip((FOOT, TOP), SWING)])
    print('match needed (dark/push):', [f'{DARK/p:.1e}' for p in PUSH], ' one step '
        '2/N:', [f'{2/lines(x,2):.1e}' for x in (FOOT, TOP)],
          ' powers of ten:', [round(math.log10(2/lines(x, 2)/(DARK/p)), 1) for x, p in zip((FOOT, TOP), PUSH)])
    print('values in the window:', f'{(TOP-FOOT)/(math.sqrt(2/math.pi)*lP):.1e}')
    print('dust step 7 hbar c/l:', [f'{7*hbar*c/x/eV:.3g} eV' for x in (FOOT, TOP)])
    print('level k of our sky:', f'{6*math.pi/(lP**2*1.1e-52):.2e}')
    print('direct solving, k*2n/A:', [round(shoot(4/3, j)*2*(j+1)/(4/3), 4) for j in (0, 1, 2)])


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        bad = 0
        for i in range(1, 15):
            M = f'p{i:02d}'
            r = {n: ok for n, ok, _ in checks()}
            caught = not r[M]
            bad += not caught
            print(M, 'caught' if caught else 'MISSED')
        sys.exit(bad > 0)
    if '--selftest' in sys.argv:
        r = checks()
        for n, ok, say in r:
            print(n, 'ok  ' if ok else 'FAIL', say)
        sys.exit(not all(x[1] for x in r))
    show()
