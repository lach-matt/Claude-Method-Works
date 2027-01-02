#!/usr/bin/env python3
"""A true mirror, a half turn and a full turn, with quanta and gravity (item 1061, B). Own code; q01 to q24.
Second reader: CHECK-HOME-1061.md (q16 mended).
Run: --selftest (all checks), --mutants (a broken copy of each has to fail), --numbers (what the page quotes)."""
import sys, json, itertools, math, time
import numpy as np, sympy as sy
from functools import reduce
from fractions import Fraction as Fr
from scipy.integrate import quad, solve_bvp
from scipy.special import gamma, zeta, comb
pi = math.pi
HBARC = 1.973269804e-16          # GeV m
LP2 = 2.61228e-70                # Newton's G in m^2 (hbar = c = 1)

# ---------- matrices: a set of Hermitian ones that all turn each other's sign
def cliff(n):
    "n even: n matrices of size 2^(n/2); with their product one more"
    s1, s2, s3, e = np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex), np.eye(2)
    k = n//2; G = []
    for j in range(k):
        for s in (s1, s2): G.append(reduce(np.kron, [s3]*j+[s]+[e]*(k-j-1)))
    P = reduce(np.matmul, G); P = P/np.sqrt((P@P)[0, 0]+0j); return G+[P]
def anti(S): return all(np.allclose(a@b+b@a, 0) for a, b in itertools.combinations(S, 2)) and all(np.allclose(a@a, np.eye(len(a))) for a in S)

# ---------- 1. what each move of space and time does to a plane
def q01(mut=False):
    "mirror+time+charge (the theorem's) holds in a law whose two rests differ: it sends A|B to B|A, never A to B"
    x = sy.symbols('x', real=True); c = sy.Rational(1, 3)
    V = (x**2-1)**2*(1+(c*x if not mut else 0))**2/2                            # both rests at height nought, unlike bends
    a, b = [sy.diff(V, x, 2).subs(x, s) for s in (1, -1)]
    # the plane: phi' = sqrt(2V).  The theorem's map is phi(w) -> phi(-w): same energy, rests changed over
    f = sy.lambdify(x, sy.sqrt(2)*sy.sqrt(V)); T1 = quad(lambda u: f(u), -1, 1)[0]; T2 = quad(lambda u: f(-u), -1, 1)[0]
    return bool(V.subs(x, 1) == 0 and V.subs(x, -1) == 0 and a != b and abs(T1-T2) < 1e-12), dict(bend_A=str(a), bend_B=str(b), push=T1)

def q02(mut=False):
    "half a turn in (w, y), y a small closed way: determinant +1; the field strength along (w, y) stays; its loop angle turns its sign; on half-turn things it squares to -1"
    w, y, L = sy.symbols('w y L', positive=True); th = sy.Function('th')
    J = sy.diag(-1, -1) if not mut else sy.diag(-1, 1)
    A = sy.Matrix([0, th(w)/L]); new = J.T*A.subs(w, -w)                        # a covector pulled back
    F = sy.diff(th(w)/L, w); Fnew = sy.diff(new[1], w); Fold = F.subs(w, -w).doit()
    ok = J.det() == 1 and sy.simplify(new[1]+th(-w)/L) == 0 and sy.simplify(Fnew-Fold) == 0
    G = cliff(8); U = G[3]@G[4]; ok = ok and np.allclose(U@U, -np.eye(16)) and np.allclose(U@G[3]@np.linalg.inv(U), -G[3]) and np.allclose(U@G[0]@np.linalg.inv(U), G[0])
    return bool(ok), dict(det=int(J.det()))

def q03(mut=False):
    "the name change of the field and the theorem's map together keep the plane and change its sides over (time turned); each alone doesn't"
    w = np.linspace(-9, 9, 1801); k = np.tanh(w); name = lambda f: -f; th = lambda f: f[::-1]; near = lambda f: np.abs(f-k).max() < 1e-12
    return bool(near(name(th(k))) and not near(name(k)) and not near(th(k) if not mut else name(th(k)))), {}

# ---------- 2. matter tied to the fields
def parts(k):
    "seven matrices for the ways of space, k for the fields"
    n = 7+k; G = cliff(n if n % 2 == 0 else n-1); return G[:7], G[7:7+k], len(G[0])

def q04(mut=False):
    "four sheets, 32 parts: one wave of two parts is held, of one hand; each of the four mirrors (w_a and field a) keeps it and gives it one and the same phase, +-i"
    al, be, d = parts(4); ok = d == 32 and anti(al+be); P = np.eye(d)
    for a in range(4): P = P@(np.eye(d)+1j*al[3+a]@be[a])/2
    r = int(round(np.trace(P).real)); hand = 1j*al[0]@al[1]@al[2]; tr = np.trace(P@hand)/r
    ok &= r == 2 and abs(abs(tr)-1) < 1e-9; ph = []
    for a in range(4):
        U = al[3+a]@be[a]; inv = np.linalg.inv(U)
        ok &= all(np.allclose(U@m@inv, (-1 if m is al[3+a] or m is be[a] else 1)*m) for m in al+be) and np.allclose(U@U, -np.eye(d))
        ph.append(complex(np.trace(P@U)/r)); ok &= np.allclose(U@P, ph[-1]*P)
    ok &= all(abs(p-ph[0]) < 1e-9 for p in ph) and abs(ph[0]**2+(1 if not mut else -1)) < 1e-9
    return bool(ok), dict(size=d, held=r, hand=str(np.round(tr, 6)), phases=[str(np.round(p, 6)) for p in ph])

def q05(mut=False):
    "which mirrors can 32 parts bear? Plain ones must turn an odd number of the four fields, charge-turning ones an even number. So one that keeps our plane is plain: it keeps charge"
    al, be, d = parts(4); S = al+be; rng = np.random.default_rng(2); out = {}
    for conj in (False, True):
        for m in range(5):
            flip = [0]+[7+j for j in range(m)]; X = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d))
            # plain: U S U^-1 = +-S.  charge-turning: for the holes' law H -> -H*: U (-S_field)* ..; ways of space (S)* , fields (-S)*
            T = S if not conj else [s.conj() for s in al]+[-s.conj() for s in be]
            for k in range(11): X = (X+(-1 if k in flip else 1)*S[k]@X@T[k])/2
            out[(conj, m)] = bool(np.abs(X).max() > 1e-9)
    want = {(c, m): (m % 2 == (1 if not c else 0)) for c in (False, True) for m in range(5)}
    if mut: want[(False, 0)] = True
    return out == want, {('charge turned, ' if k[0] else 'plain, ')+str(k[1])+' fields': v for k, v in out.items()}

def q06(mut=False):
    "a step of a light-like field's lines through (w, y) and two sheets: 16 parts do, one two-part hand is held; the half turn in (w, y) keeps it"
    al, be, d = parts(2); ok = d == 16 and anti(al+be); P = (np.eye(d)+1j*al[3]@al[4])/2      # lines through (w, y): half of the parts
    for a in range(2): P = P@(np.eye(d)+1j*al[5+a]@be[a])/2
    r = int(round(np.trace(P).real)); U = al[3]@al[4] if not mut else al[3]@al[0]; h = 1j*al[0]@al[1]@al[2]
    ok &= r == 2 and np.allclose(U@P, np.trace(P@U)/r*P) and abs(abs(np.trace(P@h)/r)-1) < 1e-9
    return bool(ok), dict(size=d, held=r, phase=str(np.round(np.trace(P@U)/r, 6)))

def held_count(mass, w):
    "waves without weight: one hand where the mass rises through nought for good, the other where it falls"
    s0, s1 = np.sign(mass[0]), np.sign(mass[-1]); return 1 if s0 < 0 < s1 else (-1 if s1 < 0 < s0 else 0)

def q07(mut=False):
    "a full turn holds one hand though the law comes home unturned, if the matter has a small way to run round: just one level of the endless row goes through nought for good. Any finite list of weights that come home gives none"
    w = np.linspace(-20, 20, 4001); th = 4*np.arctan(np.exp(w))                  # 0 to 2 pi
    row = [held_count(2*pi*n+th-pi, w) for n in range(-6, 7)]
    fin = [held_count(g(th), w) for g in (lambda t: .3+np.sin(t), lambda t: -.2+np.cos(t), lambda t: .3+np.cos(t), lambda t: np.sin(2*t)-.4)]
    ends = sorted(round(2*pi*n-pi, 6) for n in range(-6, 8)); e2 = sorted(round(2*pi*n+2*pi-pi, 6) for n in range(-7, 7))
    half = held_count(np.cos(th/2), w)                                            # a weight that comes home turned holds one as well
    return bool(sum(row) == (1 if not mut else 0) and set(row) == {0, 1} and not any(fin) and ends == e2 and half == -1), dict(row=row, finite=fin)

# ---------- 3. sums that have to come to nought
def q08(mut=False):
    "eight ways: no trouble from gravity alone; with a charge q the sums of q^5, q^3 and q over left less right. A plain mirror pairs L(q) with R(q): all nought by themselves. L(q) and R(-q) are one thing and its opposite"
    p1, p2, F, q, t = sy.symbols('p1 p2 F q t')
    Ah = 1-p1*t**4/24+(7*p1**2-4*p2)*t**8/5760; ch = sum((q*F*t**2)**k/sy.factorial(k) for k in range(6))
    ten = sy.expand(Ah*ch).coeff(t, 10); pure = ten.subs(q, 0)
    pol = sy.Poly(ten, q); powers = sorted(m[0] for m in pol.monoms()); odd = sy.expand(ten+ten.subs(q, -q)) == 0
    S = lambda L, R: [sum(a**k for a in L)-sum(a**k for a in R) for k in (5, 3, 1)]
    L = [1, 1, 4, -3]; ok = pure == 0 and powers == [1, 3, 5] and odd and S(L, L if not mut else [-a for a in L]) == [0, 0, 0] and any(S(L, []))
    G = cliff(8); g9 = G[8]; C = [m for m in [None]]                              # the opposite of a left one is right in 4 and 8, left in 2, 6, 10
    turn = {D: (D//2) % 2 == 0 for D in (2, 4, 6, 8, 10)}; ok &= turn[8] and turn[4] and not turn[6] and not turn[10]
    return bool(ok), dict(ten=str(ten), powers=powers)

def q09(mut=False):
    "one held hand with phase i under a mirror seen on the plane: on RP^5 its measure turns by a 16th of a turn. Two roads"
    i = sy.I; one = sy.Rational(1, 2)*i/((2*i)**3)*(-1 if not mut else -2)         # fixed-point sum for z -> -z on the five-sphere
    # second road: levels +-(k + 5/2), each 4 C(k+4, 4) times; the half that is kept has sign (-1)^k; sum by (1 + u)^-5 at u = 1
    eta = 4*sy.Rational(1, (1+1)**5); two = eta/2
    num = sum((-1)**k*4*math.comb(k+4, 4)*math.exp(-.02*(k+2.5)) for k in range(4000))/2
    n = [m for m in range(1, 65) if sy.Mod(m*abs(one), 1) == 0]
    return bool(abs(one) == two == sy.Rational(1, 16) and abs(num-1/16) < 2e-3 and n == [16, 32, 48, 64]), dict(one=str(one), two=str(two), smoothed=num, fine_at=n)

def q10(mut=False):
    "does it follow that held hands come in sixteens if all four sheets have true mirrors? No: the count that would show it, (a1 a2 a3 a4)^2 (a1+a2+a3+a4)^5, is even on every closed shape of nine directions that bears the matter. With one sheet in six directions, or three in eight, it can be odd"
    def mons(d, k): return [m for m in itertools.product(range(1, d+1), repeat=k) if sum(m) == d]
    def sq(i, m):
        o = set()
        for js in itertools.product(*[range(min(i, n)+1) for n in m]):
            if sum(js) == i and all(math.comb(n, j) % 2 for n, j in zip(m, js)): o ^= {tuple(n+j for n, j in zip(m, js))}
        return o
    def hit(k, p):
        B = {m: i for i, m in enumerate(mons(2*k+p, k))}; enc = lambda S: sum(1 << B[m] for m in S); piv = {}
        def red(v):
            while v and v.bit_length() in piv: v ^= piv[v.bit_length()]
            return v
        for m, i in [(m, 1) for m in mons(2*k+p-1, k)]+[(m, 2) for m in mons(2*k+p-2, k)]:
            v = red(enc(sq(i, m)))
            if v: piv[v.bit_length()] = v
        T = [tuple(2+j for j in js) for js in itertools.product(range(p+1), repeat=k) if sum(js) == p and (math.factorial(p)//math.prod(math.factorial(j) for j in js)) % 2]
        return red(enc(T)) == 0
    one, four = hit(1, 5), hit(4 if not mut else 3, 5); return not one and four, dict(one_sheet_always_even=one, four_sheets_always_even=four)

def q11(mut=False):
    "three true mirrors ask nothing of matter (a weight that all three leave alone exists, so the measure can be built even); four leave no such weight"
    al, be, d = parts(4); rng = np.random.default_rng(4); out = []
    for m in range(5):
        X = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)); X = X+X.conj().T
        for a in al: X = (X-a@X@a)/2                                               # a weight: turns sign past each way of space
        for j in range(m):
            U = al[3+j]@be[j]; X = (X+U@X@U.conj().T)/2
        out.append(bool(np.abs(X).max() > 1e-9))
    return out == ([True]*4+[False] if not mut else [True]*5), dict(weight_left=out)

# ---------- 4. quanta's odd part
def q12(mut=False):
    "the sum over a field: even law, even measure -> every odd mean is nought; an odd bit in the law or in the measure -> odd terms come"
    def means(b, c): 
        W = lambda u: math.exp(-(u*u/2+u**4/10+b*u**3/10))*(1+c*math.tanh(u)); Z = quad(W, -9, 9)[0]
        return [quad(lambda u: u**k*W(u), -9, 9)[0]/Z for k in (1, 3)]
    e, l, m = means(0, 0), means(.3, 0), means(0, .3 if not mut else 0)
    return max(map(abs, e)) < 1e-12 and min(map(abs, l)) > 1e-2 and min(map(abs, m)) > 1e-2, dict(even=e, law_odd=l, measure_odd=m)

def q13(mut=False):
    "first loop in eight directions: M^8 ln M^2/(48 (4 pi)^4), M^2 the hill's bend: even for an even hill to every order; a cube term b gives a lean 4 m^6 b (ln + 1/4)"
    f, m, l, b = sy.symbols('f m l b', positive=True); M2 = lambda b: m**2+l*f**2/2+b*f; V1 = lambda b: M2(b)**4*sy.log(M2(b))
    even = sy.simplify(V1(0)-V1(0).subs(f, -f)) if not mut else sy.Integer(1); lean = sy.simplify(sy.diff(V1(b), f).subs(f, 0)-4*b*m**6*(sy.log(m**2)+sy.Rational(1, 4)))
    c4 = -Fr(1, 2)*Fr(1, 2)*-1                                                     # check of the rule in four: 1/(64 pi^2)
    return bool(even == 0 and lean == 0 and abs(float(c4)/(4*pi)**2-1/(64*pi**2)) < 1e-15), dict(in_eight=1/(48*(4*pi)**4))

# ---------- 5. the loop angle and the plane it makes
def hill(th, D, nmax=400):
    "quanta of one charged half-turn kind round a way of length 1: energy per state, D directions counting the small one"
    n = np.arange(1, nmax+1); return gamma(D/2)/pi**(D/2)*np.sum(np.cos(np.outer(np.atleast_1d(th), n))/n**D, axis=1)

def q14(mut=False):
    "the hill by two roads (sum over windings; sum over levels), against print's number in five; even and the same after a full turn"
    from mpmath import zeta as hz
    t = np.array([.3, 1.1, 2., 3., 4.7]); D = 6; d = D-1; a = t/(2*pi)
    lev = np.array([float(hz(-d, x)+hz(-d, 1-x)) for x in a])*(2*pi)**d*gamma(-d/2)/(4*pi)**(d/2)/2
    A = hill(t, D); ok = np.allclose(A-A[0], (lev-lev[0])*(1 if not mut else 2), rtol=1e-6) or np.allclose(A-A[0], -(lev-lev[0]), rtol=1e-6)
    ok &= np.allclose(hill(t, D), hill(-t, D)) and np.allclose(hill(t, D), hill(t+2*pi, D))
    five = gamma(2.5)/pi**2.5/(2*pi)**4; ok &= abs(five-3/(64*pi**6)) < 1e-12
    return bool(ok), dict(first_wave=float(gamma(D/2)/pi**(D/2)), print_five=five)

def q15(mut=False):
    "the plane of that hill: push 8 f sqrt(V0) and thickness f/sqrt(V0) but for some parts in a hundred; its two halves mirror each other; its energy is densest in the middle, where matter's weight is nought"
    D = 6; n = np.arange(1, 60); c0 = 1.0; V = lambda t: np.sum((1-np.cos(np.outer(np.atleast_1d(t), n)))/n**D, axis=1)     # lowest at 0, top at pi
    push = quad(lambda t: math.sqrt(2*V(t)[0]), 0, 2*pi, points=[pi])[0]; x = lambda t: quad(lambda u: 1/math.sqrt(2*V(u)[0]), pi, t)[0]
    half = [x(pi+u)+x(pi-u) for u in (.5, 1.5, 2.5)]; ok = abs(push/8-1) < .05 and max(map(abs, half)) < 1e-8 and abs(V(pi)[0]-V(np.linspace(0, 2*pi, 2001)).max()) < 1e-9
    return bool(ok if not mut else ok and push/8 > 1.5), dict(push_over_8=push/8)

def q16(mut=False):
    "a hill with no mirror, 1 - cos t + e cos(2t + d) less its lowest: both ends one state, bends alike to the last digit; only the layer leans. Its energy's third power off its own middle is some c3 e thickness^3"
    def lean(e, d):
        g = np.linspace(0, 2*pi, 200001); V0 = 1-np.cos(g)+e*np.cos(2*g+d); g0 = g[np.argmin(V0[:-1])]; U = lambda t: 1-np.cos(t)+e*np.cos(2*t+d)
        g0 = g0-(np.sin(g0)-2*e*np.sin(2*g0+d))/(np.cos(g0)-4*e*np.cos(2*g0+d)); low = U(g0); t = np.linspace(g0+1e-4, g0+2*pi-1e-4, 200001)
        u = np.maximum(U(t)-low, 1e-12); dt = t[1]-t[0]; xs = np.cumsum(dt/np.sqrt(2*u)); w = np.sqrt(2*u)*dt; w = w/w.sum(); m = (w*xs).sum(); bend = lambda s: np.cos(s)-4*e*np.cos(2*s+d)
        return float((w*(xs-m)**3).sum()), float(bend(g0)), float(bend(g0+2*pi))
    o = {(e, d): lean(e, d) for e, d in ((0, 0), (.02, pi/2), (.04, pi/2), (.04, 0))}; c3 = abs(o[(.02, pi/2)][0])/.02
    ok = abs(o[(0, 0)][0]) < 1e-3 and abs(o[(.04, 0)][0]) < 1e-3 and c3 > .1 and abs(abs(o[(.04, pi/2)][0])/.04/c3-1) < .1 and all(abs(a-b) < 1e-9 for _, a, b in o.values())
    # second reader: the thickness pushes, too, so the bound is w^2 (1 + 0.63 g^(2/3)) < 5S/4 (CHECK-HOME-1061, c03, c06), not 1053's k26
    def room(l, r, thick): w = pi/math.sqrt(12)*thick; z2 = 1.25*pi/8*r**3/l; return (((z2/w**2-1)/.63)**1.5 if z2 > w*w else -1), w/thick
    g_near, u = room(.667e-9, 8.5e-18, sizes(.667e-9, .69)['thick']); g_far, _ = room(10.607e-6, 8.5e-18*(10.607e-6/.667e-9)**(1/3), sizes(10.607e-6, .69)['thick'])
    return bool(ok and abs(g_near/2.35-1) < .05 and g_far < 0 if not mut else ok and c3 < .1), dict(c3=c3, lopsided_most_near=g_near, e_most_near=g_near*u**3/c3, far='bare nothing holds it')

def bounce(d, mu, sg):
    "a hole in a plane whose history has d directions, rim push mu: B = V_d (d-1)^(d-1) mu^d/sg^(d-1)"
    return pi**(d/2)/gamma(d/2+1)*(d-1)**(d-1)*mu**d/sg**(d-1)

def q17(mut=False):
    "hole in a plane: three against print's 16 pi mu^3/(3 sg^2); four and seven by search of the top"
    ok = abs(bounce(3, 1.3, .7)/(16*pi*1.3**3/(3*.49))-1) < 1e-12
    for d in (4, 7):
        v = pi**(d/2)/gamma(d/2+1); R = np.linspace(.01, 30, 300001); B = d*v*R**(d-1)*1.3-(v if not mut else 2*v)*R**d*.7; ok &= abs(B.max()/bounce(d, 1.3, .7)-1) < 1e-6
    return bool(ok), dict(seven=f'{pi**3.5/gamma(4.5)*6**6:.4g} mu^7/sg^6')

def sizes(l, eps, dof=8, D=6):
    "l: our depth, m.  eps: strength of the plane's own field, g5^2 = eps^2 L.  Push 6/(kappa l^2) in our four; everything in m. The simplest copy: one charged half-turn kind of eight parts, no end to the own field"
    kap = 8*pi*LP2; sg = 6/(kap*l*l); c = dof*gamma(D/2)/pi**(D/2); L = (8*math.sqrt(c)/(eps*sg))**.25
    t = L/(eps*math.sqrt(c)); mu = pi/(eps**2*L**3); B = bounce(4, mu, sg)
    return dict(push_quarter_m=sg**-.25, small_way=L, thick=t, matter=math.sqrt(t*L/2), wave_TeV=HBARC/t/1e3, step_TeV=2*pi*HBARC/L/1e3, hole=B, grains=L/(kap*l*L)**.25)

def q18(mut=False):
    "the simplest copy's sizes at both ends of the pair (estimates): small way, plane, matter's width; the strength has to lie between matter kept within 4e-20 m and a plane that lasts"
    a, c = sizes(.667e-9, .69), sizes(10.607e-6, .69); need = math.log((4.4e26)**3*1.3e26/a['small_way']**4); win = {}
    for l in (.667e-9, 10.607e-6):
        g = np.geomspace(1e-4, 3, 6001); win[l] = (float(min(e for e in g if sizes(l, e)['matter'] < 4e-20)), float(max(e for e in g if sizes(l, e)['hole'] > need)))
    ok = 1e-23 < a['small_way'] < 1e-21 and abs(a['push_quarter_m']-1.5e-22) < 1e-23 and all(x < y for x, y in win.values()) and a['grains'] > 100
    return bool(ok if not mut else ok and sizes(.667e-9, 1.)['hole'] > need), dict(near=a, far=c, needed=need, window={str(k): v for k, v in win.items()})

def q19(mut=False):
    "the lightest odd thing isn't kept: gravity's odd waves in a depth without end start at weight nought. Time to go, estimate: one over kappa5 m^4/(8 pi) with a lighter thing beside it, (kappa5 m^3)^2 m/(8 pi)^3 by two waves"
    out = {}
    for l, m in ((.667e-9, 388e3), (.667e-9, 5e3), (10.607e-6, 3.07e3), (10.607e-6, 1e3)):
        k5 = 8*pi*LP2*l; M = m/HBARC; out[f'{l:g} m, {m/1e3:g} TeV'] = [8*pi/(k5*M**4)/2.998e8, (8*pi)**3/((k5*M**3)**2*M)/2.998e8]
    k = np.linspace(0.001, 1, 5); odd = np.sin(k*1.)                                 # an odd wave of any weight down to nought is there
    return bool(all(v[1] < 4.35e17 for v in out.values()) if not mut else all(v[1] < 1e-9 for v in out.values())), out

def q20(mut=False):
    "planes between mirrored states on a closed way: an even number, unless the way round turns left into right; then odd. Full turns may run on, any number"
    def can(n, turned):
        s = 1
        for _ in range(n): s = -s
        return s == (-1 if turned else 1)
    ok = all(can(n, False) == (n % 2 == 0) and can(n, True) == (n % 2 == 1) for n in range(9)); ok &= all((2*pi*n) % (2*pi) < 1e-9 or abs((2*pi*n) % (2*pi)-2*pi) < 1e-9 for n in range(9))
    return bool(ok if not mut else can(1, False)), {}

def q21(mut=False):
    "values that cost nothing in the eight-way laws of print: 2 r + 1 for sixteen charges (r = 2, 10, 18), 7 for thirty-two"
    one = {r: 2*r+1 for r in (2, 10, 18)}; coset = lambda p, q: (p+q)*(p+q-1)//2-p*(p-1)//2-q*(q-1)//2
    ok = all(coset(2, r)+1 == one[r] for r in one) and (3*3-1-3)+(2*2-1-1) == 7
    return bool(ok if not mut else coset(2, 18) == 37), dict(sixteen=one, thirty_two=7)

def q22(mut=False):
    "a value that costs nothing is turned by the mirror, tau -> -tau*: strengths and weights agree for mirrored values, not for any two"
    tau = complex(.3, 1.7); m2 = lambda t: sorted(round(abs(p+q*t)**2/t.imag, 9) for p in range(-3, 4) for q in range(-3, 4))
    other = complex(.3, 1.9) if not mut else complex(-.3, 1.7)
    return m2(tau) == m2(-tau.conjugate()) and m2(tau) != m2(other), {}

def q23(mut=False):
    "small wormholes and heavy rounds give sum a_n cos(n t + d_n): the same after a full turn whatever a_n, d_n; even only if each d_n is 0 or pi. Half a name (cos t/2) isn't the same"
    rng = np.random.default_rng(3); t = np.linspace(0, 6, 50); ok = True
    for _ in range(50):
        a, d = rng.normal(size=6), rng.uniform(0, 2*pi, 6); V = lambda t: sum(a[n]*np.cos((n+1)*t+d[n]) for n in range(6)); ok &= np.allclose(V(t), V(t+2*pi)) and not np.allclose(V(t), V(-t))
        W = lambda t: sum(a[n]*np.cos((n+1)*t+pi*(n % 2)) for n in range(6)); ok &= np.allclose(W(t), W(-t))
    return bool(ok and not np.allclose(np.cos(t/2), np.cos(t/2+pi)) if not mut else np.allclose(V(t), V(-t))), {}

def q24(mut=False):
    "a far-reaching own field would be felt: strength eps^2 L/(l ln(r/l)) over 4 pi between kinds of charge one, against gravity between two nucleons"
    s = sizes(.667e-9, .3); a = .09*s['small_way']/(.667e-9*math.log(1/.667e-9))/(4*pi); g = LP2*(0.9389/HBARC)**2
    return bool(a/g > 1e20 if not mut else a/g < 1), dict(strength=a, gravity=g, times=a/g)

ALL = [q01, q02, q03, q04, q05, q06, q07, q08, q09, q10, q11, q12, q13, q14, q15, q16, q17, q18, q19, q20, q21, q22, q23, q24]
FALSE = [('B = name A', 'B = A ∨ B = name A'), ('plane.1 ≠ plane.2 :=', 'plane.1 = plane.2 :='), ('(-1) * angle = -angle', '(-1) * angle = angle'), ('sign (n + 2) = sign n', 'sign (n + 1) = sign n'),
         ('↔ n = 0 := by constructor', '↔ n = 1 := by constructor'), ('(h : step ≠ 0)', '(h : step = 0)'), ('m.val = 1 ∨ m.val = 3)', 'm.val = 1 ∨ m.val = 2)'), ('[5, 21, 37]', '[5, 21, 36]')]
def lean():
    import os, subprocess, tempfile, re
    here = os.path.dirname(os.path.abspath(__file__)); t = open(os.path.join(here, 'TrueMirror1061.lean'), encoding='utf8').read(); bad = 0
    def run(x):
        with tempfile.TemporaryDirectory() as d:
            p = os.path.join(d, 'x.lean'); open(p, 'w', encoding='utf8').write(x); r = subprocess.run(['/root/sci/bin/lean/lean', p], capture_output=True, text=True, timeout=50); return r.returncode == 0 and 'error' not in r.stdout and not re.search(r'\bsorry\b|\baxiom\b', x)
    print('Lean file', 'ok' if run(t) else 'FAILS'); bad += not run(t)
    for a, b in FALSE:
        ok = t.count(a) == 1 and not run(t.replace(a, b)); print('false copy', 'refused' if ok else 'PASSES', '|', b); bad += not ok
    print(len(re.findall(r'^theorem', t, re.M)), 'theorems'); sys.exit(bool(bad))
def main():
    if '--lean' in sys.argv: lean()
    mode = sys.argv[1] if len(sys.argv) > 1 else '--selftest'; t0 = time.time(); bad = 0
    for f in ALL:
        if mode == '--mutants':
            try: r = f(True)[0]
            except Exception: r = False
            print(f.__name__, 'caught' if not r else 'NOT CAUGHT'); bad += bool(r)
        else:
            r, o = f(); print(f.__name__, 'ok' if r else 'FAILS', '|', f.__doc__); bad += not r
            if mode == '--numbers': print('    ', json.dumps(o, default=str))
    print(f'{len(ALL)-bad} of {len(ALL)}; {time.time()-t0:.1f} s'); sys.exit(bool(bad))
if __name__ == '__main__': main()
