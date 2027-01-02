#!/usr/bin/env python3
"""onedevice_1097.py: one machine on the bulk's fields, and the values it would be set to (item 1097).
Own code, standard library only. Amounts and conditions, no design. Two bulks: l = 0.667 nm (an example), 10.607 um.
  python3.11 -B onedevice_1097.py            checks k01 to k14
  python3.11 -B onedevice_1097.py mutants    each check again with one thing broken; every one has to fail
  python3.11 -B onedevice_1097.py numbers    the numbers of the page
Each check takes bad=False; bad=True is its broken copy.
[Second reader, check_onedevice_1097.py: 2.36 (E/E5)^3 counts all known kinds and holds from some 350 GeV on; at 1/l it
is 5e-53 to 8e-53; 2e-61 to 3e-61. The bulk beyond n's plane isn't n's (1100). Rates are no part of the page (1103).]"""
import math, random, sys, cmath
pi = math.pi
c, h, e = 299792458.0, 6.62607015e-34, 1.602176634e-19      # exact
hb = h/2/pi
G, dG = 6.67430e-11, 2.2e-5                                  # NIST page, READ
GeV = 1e9*e
LL = (0.667e-9, 10.607e-6)
N, N2 = 1.4e28, 5.8e27
KINDS = (4*1 + 45*3 + 12*12)/120        # widths in G m^3: scalars 1/120, one-handed fermions 1/40, light-like 1/10
lP = math.sqrt(hb*G/c**3)

def near(a, b, tol=0.02): return abs(a - b) <= tol*abs(b)
def bulk(l):
    l5 = (lP**2*l)**(1/3)
    r = (4*N*math.log(2)*l5**3/(2*pi**2))**(1/3)
    return dict(l=l, l5=l5, G5=G*l, E5=hb*c/l5/GeV, r=r, E=3*pi*r*r*c**4/(8*G*l), share=l5/l,
                push=3*c**4/(4*pi*G*l*l))
def quad(f, a, b, n=4000):
    s = (b - a)/n
    return s/3*sum(f(a + i*s)*(1 if i in (0, n) else 4 if i % 2 else 2) for i in range(n + 1))
def catch(E_GeV, l):                     # chance that a thin plane with our kinds takes one quantum, while small
    return KINDS*(E_GeV/bulk(l)['E5'])**3

# ---------------------------------------------------------------- the bulk's own scale
def k01(bad=False):
    """the bulk's least length 5.6e-27; 1.4e-25 m and scale 3.5e10; 1.4e9 GeV; the hole 7.0e-18; 1.8e-16 m"""
    ok = True
    for l, a, b, rr, EE in zip(LL, (5.6e-27, 1.4e-25), (3.5e10, 1.4e9), (7.0e-18, 1.76e-16), (1.05e19, 4.16e17)):
        x = bulk(l)
        l5 = x['l5'] if not bad else math.sqrt(lP*l)
        ok &= near(l5, a) and near(hb*c/l5/GeV, b) and near(x['r'], rr) and near(x['E'], EE)
    return ok
# ---------------------------------------------------------------- the wait
def wait(x, l): return l/c*(1/x - 1)                          # our clocks; an even bend
def k02(bad=False):
    """light's way down an even slope, stepped, against l/c (1/x - 1)"""
    ok = True
    for g in (0.9, 0.5, 0.1, 0.01):
        x = math.sqrt(g); depth = -math.log(x)
        t = quad(lambda y: 1.0 if bad else math.exp(y), 0, depth)
        ok &= near(t, 1/x - 1, 1e-9)
    return ok
# ---------------------------------------------------------------- acts on one side alone
def mat(n, m, f): return [[f(i, j) for j in range(m)] for i in range(n)]
def mul(A, B): return [[sum(A[i][k]*B[k][j] for k in range(len(B))) for j in range(len(B[0]))] for i in range(len(A))]
def dag(A): return [[A[i][j].conjugate() for i in range(len(A))] for j in range(len(A[0]))]
def kron(A, B):
    return [[A[i][j]*B[k][l] for j in range(len(A[0])) for l in range(len(B[0]))]
            for i in range(len(A)) for k in range(len(B))]
def unitary(n, rng):
    M = mat(n, n, lambda i, j: complex(rng.gauss(0, 1), rng.gauss(0, 1))); Q = []
    for v in M:
        for q in Q:
            s = sum(a.conjugate()*b for a, b in zip(q, v)); v = [b - s*a for a, b in zip(q, v)]
        m = math.sqrt(sum(abs(a)**2 for a in v)); Q.append([a/m for a in v])
    return Q
def eigh(H):                                                  # Jacobi on the real double of a hermitian matrix
    n = len(H); R = [[0.0]*(2*n) for _ in range(2*n)]
    for i in range(n):
        for j in range(n):
            R[i][j] = R[i+n][j+n] = H[i][j].real; R[i+n][j] = H[i][j].imag; R[i][j+n] = -H[i][j].imag
    m = 2*n
    for _ in range(60):
        off = sum(R[i][j]**2 for i in range(m) for j in range(m) if i != j)
        if off < 1e-22: break
        for p in range(m):
            for q in range(p + 1, m):
                if abs(R[p][q]) < 1e-15: continue
                th = (R[q][q] - R[p][p])/(2*R[p][q]); t = math.copysign(1, th)/(abs(th) + math.sqrt(th*th + 1))
                co = 1/math.sqrt(t*t + 1); si = t*co
                for k in range(m):
                    a, b = R[k][p], R[k][q]; R[k][p], R[k][q] = co*a - si*b, si*a + co*b
                for k in range(m):
                    a, b = R[p][k], R[q][k]; R[p][k], R[q][k] = co*a - si*b, si*a + co*b
    return sorted(R[i][i] for i in range(m))[::2]
def negativity(rho, da, db):                                  # rho not normed: gives weight times negativity
    T = [[rho[(i//db)*db + j % db][(j//db)*db + i % db] for j in range(da*db)] for i in range(da*db)]
    return sum(-x for x in eigh(T) if x < 0)
def k03(bad=False):
    """acts on our side alone (asked or not, with helpers) never raise what is shared with n; 60 states, 2 x 2 x 2"""
    rng = random.Random(1097); worst = -9
    for trial in range(60):
        psi = [complex(rng.gauss(0, 1), rng.gauss(0, 1)) for _ in range(8)]   # n, ours, a third that is lost
        w = math.sqrt(sum(abs(a)**2 for a in psi)); psi = [a/w for a in psi]
        rho = mat(4, 4, lambda i, j: sum(psi[2*i + k]*psi[2*j + k].conjugate() for k in range(2)))
        before = negativity(rho, 2, 2)
        U = unitary(4, rng)                                   # ours with a helper of ours, the helper asked after
        after = 0
        if not bad:
            for k in range(2):
                K = kron([[1, 0], [0, 1]], [[U[2*i + k][2*j] for j in range(2)] for i in range(2)])
                after += negativity(mul(mul(K, rho), dag(K)), 2, 2)
        else:
            after = negativity(mul(mul(U, rho), dag(U)), 2, 2)  # broken: the act reaches both
        worst = max(worst, after - before)
    return worst < 1e-9
# ---------------------------------------------------------------- what a loss on the way leaves
def ent(n): return 0.0 if n <= 1e-300 else (math.log1p(n)*(1 + n) - n*math.log(n))/math.log(2)
# pairs of one wave of which a share eta arrives: word from here only, or word back from n
def one_way(n, eta): return ent(eta*n) - ent((1 - eta)*n)
def both_ways(n, eta): return ent(n) - ent((1 - eta)*n)
def k04(bad=False):
    """under a half arriving: nothing with word from here only, at any power; over it log2(eta/(1-eta)); with word back
    -log2(1-eta)"""
    f = both_ways if bad else one_way
    for eta in (1e-6, 0.1, 0.3, 0.5):
        for n in (1e-3, 0.1, 1, 10, 1e4, 1e8):
            if f(n, eta) > 1e-12: return False
    return near(f(1e9, 0.8), 2.0, 1e-3) and near(both_ways(1e9, 0.3), -math.log2(0.7), 1e-3)
# ---------------------------------------------------------------- what a plane can take of a wave that runs through it
def slab(kd, loss, behind=None, steps=1):
    """share taken by a layer of width kd (in 1/k) whose index squared is 1 + i loss/kd; behind: a mirror so far on"""
    nn = cmath.sqrt(1 + 1j*loss/kd)
    co, si = cmath.cos(nn*kd), cmath.sin(nn*kd)
    Y = 1 if behind is None else 1j/cmath.tan(behind)        # slope over value behind, for a wave e^{ikz}
    a = co - 1j*Y*si/nn; b = Y*co - 1j*nn*si                 # value and slope/(ik) at the front
    ref = (a - b)/(a + b); tra = 0 if behind is not None else 2/(a + b)
    return 1 - abs(ref)**2 - abs(tra)**2
def k05(bad=False):
    """a plane far thinner than the wave takes at most a half, whatever it's made of; a thick one, or one with something
    behind that turns the wave back, can take more"""
    back = pi/2 if bad else None
    top = max(slab(1e-4, 10**(x/50), back) for x in range(-150, 151))
    at = slab(1e-4, 2.0)
    return near(top, 0.5, 1e-3) and near(at, 0.5, 1e-3) and slab(3.0, 3.0) > 0.7 and slab(1e-4, 1.0, pi/2) > 0.99
# ---------------------------------------------------------------- how strongly our plane takes hold of gravity's waves
def k06(bad=False):
    """the chance 2.36 (E l5)^3, from the widths, gives back print's rate at which a hot plane gives off such waves,
    315/(512 pi^3) g kappa^2 T^8 (their quantum factors left out on both sides), by another road"""
    ways = 3 if bad else 5
    # waves with weight m across: L dm/pi of them, each taken at KINDS G5 m^3/L; heat gives them off at the same rate
    def inner(m): return quad(lambda k: k*k/(2*pi**2)*math.exp(-math.sqrt(k*k + m*m)), 0, 60, 600)
    mine = ways*KINDS/pi*quad(lambda m: m**4*inner(m), 0, 45, 300)
    g = 2/3*4 + 4*24 + 90
    return near(mine, 315/(512*pi**3)*g*8*pi, 1e-3)
# ---------------------------------------------------------------- one lane, all colours
def lane(R): return 1.5*h*(R*math.log(2)/pi)**2              # least watts one way for R pairs a second
def k07(bad=False):
    """heat's split of one lane, summed by numbers, gives the watts of the closed law (print: pi P/3 hbar)"""
    def s(x): n = 1/math.expm1(x); return ent(n)
    R = quad(lambda u: 2*u*s(u*u), 1e-6, 8, 20000)*(2 if bad else 1)   # pairs a second in units kT/h
    P = quad(lambda x: x/math.expm1(x), 1e-9, 60, 20000)     # watts in units (kT)^2/h
    return near(R/math.sqrt(P), pi/math.log(2)*math.sqrt(2/3), 2e-3) and \
        near(pi/math.log(2)*math.sqrt(2/3), math.sqrt(pi*2*pi/3)/math.log(2), 1e-12)
# ---------------------------------------------------------------- a wide plane, all lanes
def heat(Np, room_s, wide=4, g=5):
    """least energy one way through room_s (m^3 s) of our sky into a bulk of `wide` widths; also the heat in GeV"""
    z = sum(k**-(wide + 1.0) for k in range(1, 4000))
    ball = pi**((wide - 1)/2)/math.gamma((wide + 1)/2)       # of wide-1 widths
    F = g*hb*c*c*ball/(2*pi)**wide*math.gamma(wide + 1)*z     # watts over (T/hbar c)^(wide+1)
    q = (Np*math.log(2)*wide/(wide + 1)*hb*c/(F*room_s))**(1/wide)
    return F*q**(wide + 1)*room_s, q*hb*c/GeV
def k08(bad=False):
    """the record's 2.3e7 J for 1.4e28 pairs through a m^3 s, and its powers 5/4 and -1/4"""
    w = 3 if bad else 4
    a = heat(N, 1, w)[0]
    return near(a, 2.3e7, 0.03) and near(heat(16*N, 1, w)[0]/a, 32, 1e-6) and near(heat(N, 16, w)[0]/a, 0.5, 1e-6)
# ---------------------------------------------------------------- the bills
def grown(p, q=1.0):
    """a hole that grows from next to nothing on its README, p pairs to the bit: stream over hole, room, weight, bill"""
    w = (1 - p) + math.sqrt((1 - p)**2 + 3/q); room = 1 - p + 1/(q*w)
    wt = room**(2/3); return w, room, wt, wt*q*w*w/(q*w*w - 1)
def throw(x=math.sqrt(0.5), q=1.0): return 2*q*(1 - x)
def k09(bad=False):
    """the record's 1.36, 1.21, 1.04 E and 0.59 E; by steps in place of the closed form"""
    ok = near(throw(), 0.586, 1e-3)
    for p, want in ((0, 1.36), (0.41421, 1.21), (1, 1.04)):
        w, room, wt, bill = grown(p)
        M, inn, n = 1e-6, 0.0, 40000                         # grow bit by bit
        dm = (room - 1e-6)/n
        for i in range(n):
            Mm = M + dm/2; dE = 2/3*Mm**(-1/3)*dm            # weight the hole gains
            glow = dE/(w*w - 1); inn += dE + (0 if bad else glow); M += dm
        ok &= near(inn, want, 0.005) and near(inn, bill, 0.002)
    return ok
# ---------------------------------------------------------------- how many values are left
def rank(rows):
    M = [list(map(float, r)) for r in rows]; rk = 0
    for col in range(len(M[0])):
        p = next((i for i in range(rk, len(M)) if abs(M[i][col]) > 1e-9), None)
        if p is None: continue
        M[rk], M[p] = M[p], M[rk]
        for i in range(len(M)):
            if i != rk and abs(M[i][col]) > 1e-12:
                f = M[i][col]/M[rk][col]; M[i] = [a - f*b for a, b in zip(M[i], M[rk])]
        rk += 1
    return rk
#            c  hb G  lP G5 l5 l  push l8 a  G8
LAWS = [[-3, 1, 1, -2, 0, 0, 0, 0, 0, 0, 0],      # lP^2 = hb G/c^3
        [-3, 1, 0, 0, 1, -3, 0, 0, 0, 0, 0],      # l5^3 = hb G5/c^3
        [0, 0, 1, 0, -1, 0, 1, 0, 0, 0, 0],       # G5 = G l       (at a top of an even way: reach and bend one)
        [4, 0, -1, 0, 0, 0, -2, -1, 0, 0, 0],     # push = 3c^4/(4 pi G l^2)
        [-3, 1, 0, 0, 0, 0, 0, 0, -6, 0, 1],      # l8^6 = hb G8/c^3
        [0, 0, 1, 0, 0, 0, 1, 0, 0, 3, -1]]       # G = G8 x 15/(2 l a^3)
def left(known, upto=11):
    rows = [r[:upto] for r in LAWS if not any(r[upto:])]
    fix = [[1 if j == i else 0 for j in range(upto)] for i in known]
    return upto - rank(rows + fix)
def k10(bad=False):
    """with c, hbar and G measured: one value left in five directions (any of l, l5, G5, push), two in eight"""
    k = (0, 1) if bad else (0, 1, 2)
    return left(k, 8) == 1 and left(k) == 2 and all(left(k + (i,), 8) == 0 for i in (4, 5, 6, 7)) and \
        left(k + (3,), 8) == 1                                # our own Planck length adds nothing to G
# ---------------------------------------------------------------- how sharply l has to be known
def slope_of(key, l, d=1e-5): return (math.log(bulk(l*(1 + d))[key]) - math.log(bulk(l)[key]))/math.log(1 + d)
def k11(bad=False):
    """the hole's weight goes as l^(-1/3), its radius as l^(1/3): 1 in 100 of energy asks l to 3 in 100"""
    w = (1, -1) if bad else (-1, 1)
    return all(near(slope_of('E', l), w[0]/3, 1e-3) and near(slope_of('r', l), w[1]/3, 1e-3) for l in LL)
# ---------------------------------------------------------------- the stock, and what things of ours take of it
def gap(l, g=0.5): return -0.5*math.log(g)*l
def stock_catch(l): return KINDS*(bulk(l)['l5']/gap(l))**3, 8*pi*G*l/c**4*1000*c*c*gap(l)
def k12(bad=False):
    """at the stock's own notes our empty plane takes 3e-50; 1e-58, water at most 3e-42; 7e-34: lP^2 l over gap^3"""
    ok = True
    for l, a, b in zip(LL, (3.3e-50, 1.3e-58), (2.9e-42, 7.3e-34)):
        v, w = stock_catch(l)
        if bad: v = KINDS*(bulk(l)['l5']/gap(l))**2
        ok &= near(v, a, 0.03) and near(w, b, 0.03) and near(v, KINDS*lP**2/(l*l*(0.5*math.log(2))**3), 1e-9)
    return ok
# ---------------------------------------------------------------- two universes: what is one, what is two
def k13(bad=False):
    """n at pace x in one still bulk: the bulk's G5 and l5 come out alike from both, G and lP don't"""
    for l in LL:
        for x in (0.95, math.sqrt(0.5), 0.1):
            Gn, ln = G*x*x, l if bad else l/(x*x)             # own gravity; own reach = G5/G there
            if not near(Gn*ln, G*l, 1e-12): return False
            if not near((hb*Gn/c**3*ln)**(1/3), bulk(l)['l5'], 1e-12): return False
            if near(math.sqrt(hb*Gn/c**3), lP, 1e-3): return False
    return True
# ---------------------------------------------------------------- eight directions against five
def k14(bad=False):
    """three narrow ways of width a beside one wide one: for waves longer than a they bring no wave of their own; for
    shorter ones they do, and the chance goes as the sixth power and not the third"""
    def waves(ka):                       # waves across with weight under k, over those of the wide way alone
        m = int(ka/(2*pi)) + 1; s = 0
        for i in range(-m, m + 1):
            for j in range(-m, m + 1):
                for q in range(-m, m + 1):
                    z = 1 - (2*pi/ka)**2*(i*i + j*j + q*q)
                    if z > 0: s += math.sqrt(z)
        return s
    long = waves(100.0) if bad else waves(1.0)
    grow = math.log(waves(160.0)/waves(80.0))/math.log(2)
    return long == 1.0 and near(grow, 3, 0.03)

CHECKS = [k01, k02, k03, k04, k05, k06, k07, k08, k09, k10, k11, k12, k13, k14]

def numbers():
    print('catch law 2.36:', KINDS, ' half is reached at E/E5 =', (2/KINDS)**(1/3))
    for l in LL:
        x = bulk(l); print('\nl =', l, {k: float('%.3g' % v) for k, v in x.items()})
        print(' scale over 13.6 TeV: %.2g ; 1/l in eV %.3g ; 1/r in GeV %.3g' %
              (x['E5']/1.36e4, hb*c/l/e, hb*c/x['r']/GeV))
        for g in (0.9, 0.5, 0.1, 0.01):
            s = math.sqrt(g); print('  gravity %.2f: depth %.2f l, wait %.2g s ours, %.2g s theirs' %
                                    (g, -math.log(s), wait(s, l), s*wait(s, l)))
        for d in (16.9, 40): print('  depth %.1f l: wait %.2g s' % (d, wait(math.exp(-d), l)))
        for E in (hb*c/l/GeV, 1e-3, 1, 1e3, 1.36e4, 6.2e5, 7.4e7, x['E5']):
            print('  a quantum of %.3g GeV across: chance %.2g' % (E, catch(E, l)))
        sg = pi/2*x['l5']**3*(1.36e4*GeV/(hb*c))
        print('  two electrons at 13.6 TeV: %.2g m^2; at 1e38 a m^2 s one in %.2g years' % (sg, 1/(sg*1e38)/3.156e7))
        for n in (N, N2):
            print('  %.2g quanta of one over l: %.2g J, tries a pair %.2g' % (n, n*hb*c/l, 1/catch(hb*c/l/GeV, l)))
            print('  %.2g quanta of the bulk scale: %.2g J, %.2g E' % (n, n*x['E5']*GeV, n*x['E5']*GeV/x['E']))
        v, w = stock_catch(l); need = {LL[0]: 4e6, LL[1]: 2e19}[l]/w      # m^3 of sky: TIES-1079, 1.4e28 pairs
        print('  stock: gap %.2g m, empty plane %.2g, water %.2g; water for 1.4e28: %.2g m^3, a cube %.2g light years' %
              (gap(l), v, w, need, need**(1/3)/9.46e15))
        for nm, all_, wt in (('own size, pairs', 1.34, 1.0), ('grown, no pairs', *grown(0)[:1:-1]),
                             ('grown, 0.414 N pairs', *grown(0.41421)[:1:-1]), ('grown, N pairs', *grown(1)[:1:-1])):
            t = all_ + throw()*wt
            print('  %-22s %.3f + %.3f = %.2f E = %.2g J; threads %.2g N, keep %.2f E' %
                  (nm, all_, throw()*wt, t, t*x['E'], 3*wt*x['E']/l, 3*(1 - math.sqrt(0.5))*wt))
    print()
    for n in (N, N2):
        print('pairs %.2g: one lane watts x s^2 = %.2g ; 10 ms %.2g W ; 1 s %.2g W ; a year %.2g W' %
              (n, lane(n), lane(n/0.01)*1, lane(n), lane(n/3.156e7)))
        print('   heat of the colours: 1 s %.2g GeV, a year %.2g GeV' %
              tuple(3*h*n/t*math.log(2)/pi**2/GeV for t in (1, 3.156e7)))
        for room in (1e-3, 1, 1e6):
            print('   through %g m^3 s of our sky: %.2g J, colours round %.2g GeV' % ((room,) + heat(n, room)))
        for eta in (0.9, 0.6):
            print('   share %.1f arrives: %.2g waves, at the least' % (eta, n/math.log2(eta/(1 - eta))))

if __name__ == '__main__':
    what = sys.argv[1] if len(sys.argv) > 1 else 'checks'
    if what == 'numbers': numbers(); sys.exit()
    bad = what == 'mutants'; miss = 0
    for f in CHECKS:
        r = f(bad); fine = (not r) if bad else r; miss += not fine
        word = ('caught' if fine else 'NOT CAUGHT') if bad else ('ok' if fine else 'FAILS')
        print(f.__name__, word, '-', ' '.join(f.__doc__.split())[:110])
    print(('%d of %d broken copies caught' if bad else '%d of %d checks hold') % (len(CHECKS) - miss, len(CHECKS)))
    sys.exit(miss > 0)
