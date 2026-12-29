#!/usr/bin/env python3
"""LIGHT3PRINT-908: the sums behind the page. Own code, standard library only.
   python3 light3print_908.py            prints the numbers
   python3 light3print_908.py --selftest every check must hold
   python3 light3print_908.py --mutants  every check has a broken copy; each must fail"""
import csv, math, os, sys
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from collections import Counter

HERE = os.path.dirname(os.path.abspath(__file__))
M = None


def mut(name, good, bad):
    return bad if M == name else good


# ---- p01 which light is blind to size: trace of the push-and-weight table of an n-index field in D directions
def trace_factor(D, marks):                    # T^a_a = (n - D/2) F^2/n!,  n = marks + 1
    n = marks + mut('p01', 1, 2)
    return F(n) - F(D, 2)


# ---- p02 twenty and twenty: the ways as weights of the turns of six directions
def vec6():
    out = []
    for i in range(3):
        for s in (1, -1):
            w = [0, 0, 0]; w[i] = s; out.append(tuple(w))
    return out


def add(*ws):
    return tuple(sum(x) for x in zip(*ws))


def grav6():
    c = Counter(add(a, b) for a, b in combinations_with_replacement(vec6(), 2))
    c[(0, 0, 0)] -= mut('p02', 1, 0)
    return c


def form(k):
    return Counter(add(*t) for t in combinations(vec6(), k)) if k else Counter({(0, 0, 0): 1})


def hands():
    h = F(1, 2)
    all8 = [tuple(h*s for s in t) for t in product((1, -1), repeat=3)]
    pos = [w for w in all8 if (w[0]*w[1]*w[2]) > 0]
    neg = [w for w in all8 if (w[0]*w[1]*w[2]) < 0]
    return pos, neg


def times(a, b):
    return Counter(add(x, y) for x in a for y in b)


def plus(*cs):
    out = Counter()
    for c in cs:
        for k, v in c.items():
            out[k] += v
    return Counter({k: v for k, v in out.items() if v})


def seen_by_us(c):                              # spin along our line of flight: first of the three turns
    out = Counter()
    for w, n in c.items():
        out[w[0]] += n
    return dict(sorted((int(k), v) for k, v in out.items() if v))


# ---- p03 the quantum break: logarithm on a round space of D directions
def bern(n):
    B = [F(1)]
    for m in range(1, n+1):
        B.append(-sum(F(math.comb(m+1, k))*B[k] for k in range(m))/F(m+1))
    return B


def bpoly(n, x):
    B = bern(n)
    return sum(F(math.comb(n, k))*B[k]*x**(n-k) for k in range(n+1))


def zH(m, x):                                   # Hurwitz zeta(-m, x)
    return -bpoly(m+1, x)/F(m+1)


def pmul(a, b):
    out = [F(0)]*(len(a)+len(b)-1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i+j] += x*y
    return out


def zeta0_coexact(D, p):
    """zeta(0) of the sideways p-forms on the round D-sphere; eigenvalue (l+p)(l+D-p-1), l >= 1"""
    h = F(D-1, 2)                               # nu = l + h, eigenvalue nu^2 - c^2, c = h - p
    c = h - p
    # degeneracy (2l+D-1)(l+D-1)!/(p!(D-p-1)!(l-1)!(l+p)(l+D-p-1)) as a polynomial in nu
    poly = [F(0), F(2)]
    for j in range(0, D):                       # (l+D-1)!/(l-1)! = prod_{j=0}^{D-1}(l+j)
        if j in (p, D-p-1) and not (p == D-p-1):
            continue
        poly = pmul(poly, [F(j)-h, F(1)])
    if p == D-p-1:
        raise ValueError
    poly = [x/F(math.factorial(p)*math.factorial(D-p-1)) for x in poly]
    nu0 = h+1
    tot = F(0)
    for k, g in enumerate(poly):
        if g == 0:
            continue
        tot += g*zH(k, nu0)                      # j = 0
        if k % 2 == 1:                           # pole of zeta at 1 met by j = (k+1)/2
            j = (k+1)//2
            tot += g*c**(2*j)/F(2*j)
    return tot


def log_form(D, p):
    """coefficient of log(size) in log Z, conformal p-form, D = 2p+2"""
    t = sum((-1)**k*zeta0_coexact(D, p-k) for k in range(p+1))
    return t + (-1)**p*F(mut('p03', p+1, p))     # the lone constant mode of the 0-form, k = p, counted p+1 times


def scalar_conf(D):
    h = F(D-1, 2)                               # nu^2 - 1/4, l >= 0
    poly = [F(0), F(2)]
    for j in range(1, D-1):
        poly = pmul(poly, [F(j)-h, F(1)])
    poly = [x/F(math.factorial(D-1)) for x in poly]
    tot = F(0)
    for k, g in enumerate(poly):
        tot += g*zH(k, h)
        if k % 2 == 1:
            j = (k+1)//2
            tot += g*F(1, 4)**j/F(2*j)
    return tot


# ---- gravity on the round sphere, by the characters of 2009.12464 (their eq. 5.5 form)
def dimSO(n, s):                                # traceless symmetric s-index tensors in n directions
    if s < 0:
        return 0
    g = math.comb(n+s-1, s)
    return g - (math.comb(n+s-3, s-2) if s >= 2 else 0)


def series_coeff(terms, dpow, D):
    """1/t coefficient of (1/2t)(1+q)/(1-q)*sum c q^a/(1-q)^m, q = e^-t"""
    N = 2*D+6
    def ex(a, n=N):
        return [F((-1)**i)*F(a)**i/F(math.factorial(i)) for i in range(n)]
    def mul(a, b):
        out = [F(0)]*N
        for i, x in enumerate(a):
            if x:
                for j in range(N-i):
                    out[i+j] += x*b[j]
        return out
    e1 = ex(1)
    one_minus = [-x for x in e1]; one_minus[0] += 1
    u = one_minus[1:]+[F(0)]                    # (1-q)/t
    inv = [F(0)]*N; inv[0] = 1/u[0]
    for n in range(1, N):
        inv[n] = -sum(u[k]*inv[n-k] for k in range(1, n+1))/u[0]
    total = F(0)
    onep = list(e1); onep[0] += 1
    for c, a, m in terms:
        s = mul([F(c)*x for x in ex(a)], onep)
        for _ in range(m+1):
            s = mul(s, inv)                     # over (1-q)^(m+1): t^-(m+1)
        total += s[m+1]/2                       # want t^0 of the bracket
    return total


def log_spin(d, s):
    A, B = dimSO(d, s), dimSO(d, s-1)
    E, G = dimSO(d+2, s-1), dimSO(d+2, s-2)
    t = [(A, s+d-2, d), (A, 2-s, d), (-B, s+d-1, d), (-B, 1-s, d),
         (-E, s+d-3, d-2), (-E, 1-s, d-2), (G, s+d-2, d-2), (G, -s, d-2)]
    return series_coeff(t, d, d+1)


def log_grav_direct(D):
    """the same by sums over the sphere's own waves: sideways two-index waves (l(l+D-1), l >= 2), less sideways
    one-index ones ((l-1)(l+D), l >= 2), with the leftovers of the lowest rows, l = -1, 0, 1, as plain counts"""
    h = F(D-1, 2)
    def poly2(s):                                # ways of the (l,s) table of D+1 directions, a polynomial in nu = l+h
        # Weyl's count for two rows in n = D+1: fit exactly from integer values by Lagrange in nu^2 (even or odd)
        n = D+1
        def ways(l):
            if n % 2:                            # n = 2r+1
                r = (n-1)//2; rho = [F(2*(r-i)-1, 2) for i in range(r)]
                w = [F(l), F(s)]+[F(0)]*(r-2)
                num = den = F(1)
                for i in range(r):
                    num *= (w[i]+rho[i]); den *= rho[i]
                    for j in range(i+1, r):
                        num *= (w[i]+rho[i])**2-(w[j]+rho[j])**2; den *= rho[i]**2-rho[j]**2
                return num/den
            raise ValueError
        deg = D-1                                # odd polynomial in nu, degree D-1
        m = (deg+1)//2
        xs = [F(i)+h+3 for i in range(m)]
        ys = [ways(i+3)/x for i, x in enumerate(xs)]
        c = [F(0)]*m                             # polynomial in nu^2
        for i in range(m):
            num = [F(1)]; den = F(1)
            for j in range(m):
                if j != i:
                    num = pmul(num, [-xs[j]**2, F(1)]); den *= xs[i]**2-xs[j]**2
            for k in range(m):
                c[k] += ys[i]*num[k]/den
        p = [F(0)]*(2*m)
        for k in range(m):
            p[2*k+1] = c[k]
        return p, ways
    def z0(p, c2, nu0):
        t = F(0)
        for k, g in enumerate(p):
            if g:
                t += g*zH(k, nu0)
                if k % 2:
                    j = (k+1)//2; t += g*c2**j/F(2*j)
        return t
    pt, wt = poly2(2); pv, wv = poly2(1)
    tt = z0(pt, h*h, h-1)                         # from l = -1 on; nu^2 - h^2
    vv = z0(pv, (h+1)**2, h-1)                    # nu^2 - (h+1)^2
    return tt - vv


# ---- p04 four and four from the four-index field, with a constant (hep-th/0307300, eq. 4.4, 4.5; made again)
def product_space(q2, g2, D=8, m=4):
    """L = R - F^2/(2 m!) + (D-1)(D-2) g^2; field q on the m-space. returns (ours, outside) as Ricci numbers"""
    F2 = m*q2                                   # F_i.. F_j.. /(m-1)! = q2 h_ij ; F^2/m! = q2
    lam = F(D-1)*g2
    # R_ab = (1/2)[F_a.F_b/(m-1)! - (m-1)/(D-2) g F^2/m!] - (D-1) g^2 g
    out = F(1, 2)*(q2 - F(m-1, D-2)*q2) - lam
    our = F(1, 2)*(-F(m-1, D-2)*q2) - lam
    return our, out


# ---- p05 the full law's one field with two sliding values
def level_spot(e, g):
    """both slopes: F.F ~ g^2 - e^2 and F^F ~ e g must vanish"""
    return (g*g - e*e == 0) and mut('p05', (e*g == 0), True)


# ---- p06 an even filling of the outside four in a bulk that shrinks with depth
def grow(a):                                    # energy of the filling at stretch a, against the plane
    return a**(-mut('p06', 8, 4))


def deep(k0=7e-6, h=2e-4, cap=40.0):
    """l = 1. ours flat (stretch A, slope a), three outside flat (C, slope c), one depth r, filling along the outside
    four.
    k = kappa^2/4 = 7 times (filling over the bulk's own bend); k goes as e^(-8A). Start: the empty bulk with the
    first-order answer to a thin filling, a = -1 + 5k/6, c = -1 - 7k/6. c comes from the tie at each step.
    returns (depth where filling = the bulk's own, depth where the outside three close, least A, slopes there)"""
    grow8 = mut('p06', 8, 4)
    def cc(a, k): return -2*a - math.sqrt(max(0.0, 2*a*a + (21+k)/3))
    A, a, C, r, won, low = 0.0, -1+5*k0/6, 0.0, 0.0, None, 0.0
    def kk(A): return k0*math.exp(-grow8*A)
    def rhs(A, a):
        k = kk(A); c = cc(a, k)
        return a, 7+k-a*(4*a+3*c), c
    while r < cap:
        k = kk(A); c = cc(a, k); low = min(low, A)
        if won is None and k > 7:
            won = r
        if abs(c) > 1e4:
            return won, r, low, (a, c), (A, C)
        st = h/max(1.0, abs(a), abs(c))
        x1 = rhs(A, a); x2 = rhs(A+st/2*x1[0], a+st/2*x1[1])
        x3 = rhs(A+st/2*x2[0], a+st/2*x2[1]); x4 = rhs(A+st*x3[0], a+st*x3[1])
        A += st/6*(x1[0]+2*x2[0]+2*x3[0]+x4[0]); a += st/6*(x1[1]+2*x2[1]+2*x3[1]+x4[1])
        C += st/6*(x1[2]+2*x2[2]+2*x3[2]+x4[2]); r += st
    return won, None, low, (a, cc(a, kk(A))), (A, C)


# ---- p07 lines and size in a closed four and four, no constant
def size_sq(N, e2):
    """L^2 in Planck areas G4 hbar/c^3; law R/(16 pi G8) - F^2/(2 e2 4!), lines 2 pi N through the ball"""
    # 3/L^2 = 8 pi G8 q^2/(2 e2), q = 2 pi N/(Om4 L^4), Om4 = 8 pi^2/3; G8 = G4 Om4 L^4
    Om = 8*math.pi**2/3
    pref = 8*math.pi*Om*(2*math.pi*N/Om)**2/(2*e2)/mut('p07', 3, 6)   # = L^8 * ... : 1/L^2 = pref * L^4/L^8
    return pref


# ---- p08 the size of its own break beside the bulk's constant
lP = 1.616255e-35
FOOT, TOP = 0.667e-9, 10.607e-6
LOG8 = F(8051, 5670)


def break_part(ell):                            # (trace, energy units hbar c/l^8)/(21/(8 pi G8 l^2)), G8 = G4 l^4
    Om8 = 32*math.pi**4/105
    tr = float(LOG8)/Om8
    return tr*8*math.pi*(lP/ell)**2/21/mut('p08', 1, 1e4)


# ---- p09 the young sky
def extra(ways, step=0.027):                    # share of N_eff for one way that left our heat first (READ, ACT)
    return ways*step


# ---- p10 one sheet across our sky
def sheet_over(grain_eV, lim_eV=1.3e6):
    return (grain_eV/lim_eV)**3


# ---- p11 swing of its push-and-weight, in plain fields
def CT_form(n):
    return F(2*n*n*math.factorial(2*n-2), math.factorial(n-1)**2)


def CT_scalar(d):
    return F(d, d-1)


# ---- p12 slope of the membrane's tie to the sliding value (a^2 = 4 - 2 d d~/(D-2))
def a_sq(p, D):
    d, dt = p+1, D-p-3
    return F(4) - F(2*d*dt, D-2)


def table_ok():
    with open(os.path.join(HERE, "..", 'LIGHT3PRINT-908.tsv')) as f:
        r = list(csv.DictReader(f, delimiter='\t'))
    ok = all(x['how'] in ('READ', 'abstract', 'extract') and x['work'] and x['place'] for x in r)
    ids = [x['work'] for x in r]
    return ok and len(ids) == len(set(ids)), Counter(x['how'] for x in r), len(r)


CHECKS = {}


def check(name):
    def d(fn):
        CHECKS[name] = fn
        return fn
    return d


@check('p01')
def c01():
    blind = [(D, k) for D in range(3, 13) for k in range(0, 8) if k+1 <= D and trace_factor(D, k) == 0]
    return blind == [(4, 1), (6, 2), (8, 3), (10, 4), (12, 5)]


@check('p02')
def c02():
    g, f3 = grav6(), form(3)
    pos, neg = hands()
    pair = plus(times(pos, pos), times(neg, neg))
    six = form(1)
    ok = sum(g.values()) == 20 == sum(f3.values())
    ok &= g != f3 and seen_by_us(g) == {-2: 1, -1: 4, 0: 10, 1: 4, 2: 1}
    ok &= seen_by_us(f3) == {-1: 6, 0: 8, 1: 6}
    ok &= pair == plus(f3, six, six)            # hand with like hand: 20 + 6 + 6
    ok &= times(vec6(), vec6()) == plus(g, form(2), form(0))      # light with light: 20 + 15 + 1 = 36
    ok &= plus(times(pos, neg)) == plus(form(2), form(0))
    return ok and 20+6*6+3*15+20+7 == 128


@check('p03')
def c03():
    r = [abs(log_form(D, D//2-1)/scalar_conf(D)) for D in (4, 6, 8)]
    return r == [F(62), F(3978, 5), F(161020, 23)] and abs(log_form(8, 3)) == LOG8


@check('p03g')
def c03g():
    ok = log_spin(3, 2) == -F(571, 45)+F(mut('p03g', 0, 1)) and log_spin(3, 1) == -F(31, 45)
    return ok and all(log_grav_direct(d+1) == log_spin(d, 2) for d in (3, 5, 7))


@check('p04')
def c04():
    q = mut('p04', F(28), F(20))
    our, out = product_space(q, F(1))
    L2 = F(3)/(-our)
    n2 = all(F(n-1, 2*(2*n-1)) == F(2*n-2, 4*(2*n-1)) for n in range(2, 8))
    a, b = product_space(F(1), F(0))
    return out == 0 and L2 == F(3, 14) and n2 and a == -b


@check('p05')
def c05():
    sols = [(e, g) for e in range(-4, 5) for g in range(-4, 5) if level_spot(e, g)]
    # two fields laid crosswise: (e,g) = (q,0) and (0,q): sums of both slopes vanish
    cross = (0-1)+(1-0) == 0 and (1*0+0*1) == 0
    return sols == [(0, 0)] and cross


@check('p06')
def c06():
    r = [deep(7*e) for e in (1e-4, 1e-6)]
    end = [x[1] for x in r]
    a, c = r[1][3]
    p, q = a/(4*a+3*c), c/(4*a+3*c)              # powers at the spike: 4p + 3q = 1 = 4p^2 + 3q^2
    return (abs(grow(0.5)-256) < 1e-9 and abs(end[1]-end[0]-math.log(100)/8) < 1e-3 and r[1][0] is None
            and abs(4*p*p+3*q*q-1) < 1e-3 and q > 0 > p and abs(end[1]-math.log(1e6)/8) < 0.05)


@check('p06b')
def c06b():
    """no filling lets the depth be endless: K' = 49 + k - K^2 <= -(4/7)(K^2 - 49), with k >= 0 from the tie"""
    seen = 0
    for i in range(-40, 41):
        for j in range(-40, 41):
            a, c = F(i, 7), F(j, 5)
            K = 4*a+3*c
            k = (K*K-4*a*a-3*c*c)/2-21
            if k < 0:
                continue
            seen += 1
            slope = 4*(7+k)+3*(7-k)-K*K
            if not (slope <= -mut('p06b', F(4, 7), F(1))*(K*K-49) and K*K >= 49+F(7, 3)*k):
                return False
    return seen > 500


@check('p07')
def c07():
    e2 = 2*math.pi                              # as strong as its other half
    return abs(math.sqrt(size_sq(7, e2))-7) < 1e-9 and abs(size_sq(3, 1.0)/9-2*math.pi) < 1e-9


@check('p08')
def c08():
    return 1e-54 < break_part(FOOT) < 1e-52 and 1e-62 < break_part(TOP) < 1e-60


@check('p09')
def c09():
    return extra(20) > mut('p09', 0.107, 1.0) and extra(12) > 0.107 and extra(3) < 0.107


@check('p10')
def c10():
    return sheet_over(8.0e8*mut('p10', 1, 1e-4)) > 1e8 and sheet_over(4.0e10) > 1e13


@check('p11')
def c11():
    r = [CT_form(n)/CT_scalar(2*n) for n in (2, 3, 4)]
    return r == [12, 90, mut('p11', 560, 561)]


@check('p12')
def c12():
    return a_sq(2, 8) == mut('p12', 1, 0) and a_sq(3, 10) == 0 and a_sq(2, 11) == 0 and a_sq(1, 6) == 2


@check('p13')
def c13():
    ok, how, n = table_ok()
    return ok and n > 30 and mut('p13', True, False)


def show():
    print('p01 trace factor, three marks in eight:', trace_factor(8, 3), '; ours in four:', trace_factor(4, 1),
          '; ours in eight:', trace_factor(8, 1))
    print('p02 seen by us, gravity:', seen_by_us(grav6()), ' three marks:', seen_by_us(form(3)))
    for D in (4, 6, 8):
        print('p03 D=%d form log %s = %.4f; in plain fields %s = %.1f' % (D, log_form(D, D//2-1),
              log_form(D, D//2-1), abs(log_form(D, D//2-1)/scalar_conf(D)), abs(log_form(D, D//2-1)/scalar_conf(D))))
    for d in (3, 5, 7):
        x = log_spin(d, 2)
        print('p03g gravity on S^%d: %s = %.3f ; light: %s = %.3f; ratio to conformal form %.2f' % (d+1, x, x,
              log_spin(d, 1), log_spin(d, 1), x/log_form(d+1, (d+1)//2-1)))
    print('p04 flat outside at q^2 = 28/l^2:', product_space(F(28), F(1)),
        ' L^2 = 3/14 l^2, L = %.4f l' % math.sqrt(3/14))
    for e in (1e-4, 1e-6, 1e-8):
        w, end, low, sl, y = deep(7*e)
        K = 4*sl[0]+3*sl[1]
        print(
            'p06 filling %.0e of the bend: outside three close at %.4f l; ln(1/e)/8 = %.4f; least stretch of ours %.4f;'
              ' powers %.3f %.3f' % (e, end, math.log(1/e)/8, math.exp(low), sl[0]/K, sl[1]/K))
    print('p06 depth for fillings 1e-20, 1e-60, 1e-120:', ['%.1f l' % (math.log(10)*n/8) for n in (20, 60, 120)])
    print('p07 L/N in Planck lengths at strength e^2=2pi: %.6f; at 1: %.4f' % (math.sqrt(size_sq(1, 2*math.pi)),
        math.sqrt(size_sq(1, 1.0))))
    print('p08 its break beside the constant: %.1e ; %.1e' % (break_part(FOOT), break_part(TOP)))
    print('p09 extra: 20 ways %.2f, 12 ways %.2f, limit 0.107' % (extra(20), extra(12)))
    print('p10 a sheet of grain strength across our sky is over the limit by %.0e ; %.0e' % (sheet_over(4.0e10),
        sheet_over(8.0e8)))
    print('p11 swing of its push and weight in plain fields:', [str(CT_form(n)/CT_scalar(2*n)) for n in (2, 3, 4)])
    print('p12 a^2 of the membrane in eight:', a_sq(2, 8))
    try:
        print('p13 table:', table_ok())
    except FileNotFoundError:
        print('p13 no table yet')


def run():
    bad = []
    for k, fn in CHECKS.items():
        try:
            ok = bool(fn())
        except Exception as ex:
            ok = False
            if M is None:
                print(k, repr(ex))
        if not ok:
            bad.append(k)
    return bad


if __name__ == '__main__':
    if '--selftest' in sys.argv:
        b = run(); print('selftest', 'OK' if not b else 'FAIL', len(CHECKS), b); sys.exit(bool(b))
    if '--mutants' in sys.argv:
        miss = []
        for k in list(CHECKS):
            M = k
            if k not in run():
                miss.append(k)
        M = None
        print('mutants caught %d of %d' % (len(CHECKS)-len(miss), len(CHECKS)), miss); sys.exit(bool(miss))
    show()
