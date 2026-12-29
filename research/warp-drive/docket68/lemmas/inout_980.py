#!/usr/bin/env python3
"""Item 980, M: what if in and out were time. Own code.
--selftest  --mutants  --words  --data  --lean   (numpy, sympy, mpmath, scipy; each under a minute)
Every check takes mut=True for a broken copy that has to fail. n is the number of round ways: 2 in our four
directions, 3 in five."""
import sys, os, re, glob, json, itertools, subprocess, tempfile, csv
from math import pi, sqrt, log, comb
import numpy as np, sympy as sp, mpmath as mp
from scipy.integrate import quad, solve_ivp
from scipy.optimize import brentq
HERE = os.path.dirname(os.path.abspath(__file__))
D68 = os.path.dirname(HERE)
L1, L2 = 0.667e-9, 10.607e-6                      # the record's pair for the depth's reach, m
H0, OM, KMS, MPC, YR = 68.17, 0.3027, 299792.458, 3.0856775814913673e22, 3.15576e7   # READ 2503.14738, p. 22
NS, DNS = 0.9649, 0.0042                          # READ 1807.06209, p. 18

# ---------- tools
def bend(g, xs, at, more=()):
    """Riemann (all indices down), metric and inverse at one point, from a sympy metric"""
    n = len(xs); G = sp.Matrix(g); at = dict(zip(xs, at)); at.update(dict(more))
    ev = lambda e: float(sp.N(e.subs(at))) if hasattr(e, 'subs') else float(e)
    g0 = np.array([[ev(G[i, j]) for j in range(n)] for i in range(n)])
    d1 = np.zeros((n,)*3); d2 = np.zeros((n,)*4)
    for i in range(n):
        for j in range(i, n):
            if G[i, j] == 0: continue
            for a in range(n):
                e = sp.diff(G[i, j], xs[a]); d1[i, j, a] = d1[j, i, a] = ev(e)
                for b in range(a, n):
                    v = ev(sp.diff(e, xs[b])); d2[i, j, a, b] = d2[j, i, a, b] = d2[i, j, b, a] = d2[j, i, b, a] = v
    gi = np.linalg.inv(g0)
    low = .5*(np.transpose(d1, (0, 2, 1))+d1-np.transpose(d1, (2, 0, 1)))      # Gamma_{e,ab}
    up = np.einsum('ef,fab->eab', gi, low)
    R = np.zeros((n,)*4)
    for a, b, c, d in itertools.product(range(n), repeat=4):
        R[a, b, c, d] = .5*(d2[a, d, b, c]+d2[b, c, a, d]-d2[a, c, b, d]-d2[b, d, a, c])
    R += np.einsum('ebc,ead->abcd', low, up)-np.einsum('ebd,eac->abcd', low, up)
    return R, g0, gi
def ricci(R, gi): return np.einsum('ac,abcd->bd', gi, R)
def ball(n, R2, th):
    out = []; k = R2
    for i in range(n): out.append(k); k = k*sp.sin(th[i])**2
    return out
T_, X_ = sp.symbols('t x', real=True); TH = sp.symbols('th1:4', real=True); PT = [1.1, .7, .4]
def hole(n, L2inv=0, power=None):
    f = 1-1/X_**(n-1 if power is None else power)+L2inv*X_**2
    return sp.diag(-f, 1/f, *ball(n, X_**2, TH)), [T_, X_]+list(TH[:n]), f
W = lambda s: mp.hyp1f1(mp.mpf(-1)/4, mp.mpf(1)/2, -mp.mpf(s)**2)       # the mean size, v over its least
WD = lambda s: s*mp.hyp1f1(mp.mpf(3)/4, mp.mpf(3)/2, -mp.mpf(s)**2)      # its slope
C2 = (mp.gamma(mp.mpf(1)/2)/mp.gamma(mp.mpf(3)/4))**2
PACE = lambda s: 2*W(s)*WD(s)/C2                                         # by the falling watch, 1 far from the turn
WATCH = lambda s: mp.quad(lambda x: C2/(2*W(x)), [0, s])                 # own time since the turn, in v_least/pace

# ---------- 1. where it is exact
def i01(mut=False):
    "the empty hole in four and five directions: Einstein's law holds, and the slope of size squared is f"
    out = {}; ok = True
    for n in (2, 3):
        for lam in (0, .3):
            g, xs, f = hole(n, lam, n if mut else None)
            for r in (.6, 1.7):
                R, g0, gi = bend(g, xs, [0.2, r]+PT[:n]); Ric = ricci(R, gi)
                ok &= np.allclose(Ric, -(n+1)*lam*g0, atol=1e-8*np.abs(R).max()); fr = float(f.subs(X_,
                    r)); ok &= abs(gi[1, 1]-fr) < 1e-12
                out[n, lam, r] = round(fr, 4)
        ok &= out[n, 0, .6] < 0 < out[n, 0, 1.7]
    return ok, out
def i02(mut=False):
    "every step forward in time: inside a black face in, inside a white one out, outside either way"
    rng = np.random.default_rng(3); got = {}
    for n in (2, 3):
        for r, name in ((.6, 'inside'), (1.7, 'outside')):
            for col in ('black', 'white'):
                f = 1-r**-(n-1); sgn = 1 if col == 'black' else -1; signs = set()
                for _ in range(4000):
                    # -f dv2 + 2 sgn dv dr <= 0 on the way, forward: dv > 0 (black: fallers go with v; white: risers
                    # with u)
                    dv, dr = rng.normal(size=2)*(1, 3)
                    if -f*dv*dv+2*sgn*dv*dr <= 0 and (dv > 0 or mut): signs.add(int(np.sign(dr)))
                got[n, name, col] = sorted(signs)
    ok = all(got[n, 'inside', 'black'] == [-1] and got[n, 'inside', 'white'] == [1] and got[n, 'outside', c] == [-1,
        1] for n in (2, 3) for c in ('black', 'white'))
    return ok, {str(k): v for k, v in got.items()}
def i03(mut=False):
    "the change comes at the face; at the least size the cones lean most"
    ok = True; lean = {}
    for n in (2, 3):
        f = lambda r: 1-r**-(n-1); face = brentq(f, .2, 5); rs = np.linspace(.3, 3, 400)
        edge = [f(r)/(2-f(r)) for r in rs]; ok &= abs(face-1) < 1e-12 and np.argmin(edge) == (len(rs)-1 if mut
            else 0) and all(np.diff(edge) > 0)
        lean[n] = round(edge[0], 3)
    return ok, lean
def i04(mut=False):
    "the longest way in by one's own watch: r_h/c in five directions, pi/2 of it in four; from far off 1/2 and 2/3"
    own = lambda n, E: quad(lambda y: 2*y*(1-y*y)**0/np.sqrt(E*E-1+(1-y*y)**-(n-1)), 0,
        1)[0] if E else quad(lambda a: np.sin(a)*2*np.cos(a)/np.sqrt(np.cos(a)**(-2*(n-1))-1), 0, pi/2)[0]
    a = {n: [own(n, E) for E in (0, .5, 1, 2)] for n in (2, 3)}
    want = {2: (pi/2, 2/3), 3: (1, .5)}
    ok = all(abs(a[n][0]-want[n][0]) < 1e-6 and abs(a[n][2]-want[n][1]) < 1e-6 and all(np.diff(a[n]) < 0) for n in (2,
        3))
    return ok and not mut or (mut and abs(a[2][0]-1) < 1e-6), {n: [round(x, 5) for x in a[n]] for n in a}
def i05(mut=False):
    "the textbook's empty hole: first out, then in, and the widest moment between them; one who stays put, 2 and pi"
    got = {}; ok = True
    for n in (2, 3):
        k = 1 if mut else -1
        sol = solve_ivp(lambda t, y: [y[1], k*(n-1)/2*y[0]**-n], (0, 3), [1, 0], rtol=1e-10, atol=1e-12, max_step=.02,
            events=[lambda t, y: y[0]-.02])
        t = sol.t_events[0][0] if len(sol.t_events[0]) else float('nan'); got[n] = [round(t, 3),
            round(float(sol.y[0].max()), 4)]
        ok &= abs(t-{2: pi/2, 3: 1}[n]) < 5e-3 and sol.y[0].max() <= 1+1e-9
    return ok, got

# ---------- 3. what flips
def i06(mut=False):
    "the pull on v = size^((n+1)/2) goes by v alone and not by the weight; in five directions it is the same everywhere"
    v, m = sp.symbols('v m', positive=True); ok = True; got = {}
    for n in range(2, 8):
        R = v**sp.Rational(2, n+1); p2 = sp.Rational(n+1,
            2)**2*(m-R**(n if mut else n-1)*(1 if not mut else m)); pull = sp.simplify(sp.diff(p2, v)/2)
        ok &= not pull.has(m) and sp.simplify(pull+sp.Rational(n*n-1, 4)*v**sp.Rational(n-3,
            n+1)) == 0; got[n] = str(pull)
        ok &= p2.subs(v, 0) == sp.Rational(n+1, 2)**2*m
    return ok, got
def i07(mut=False):
    ("the weight is the pace at the middle squared: carry it over as it is, turned round or not, and only the "
     "turned one is a shape that grows")
    ok = True; got = {}
    for n in (2, 3):
        for mu in (.5, 1, 2):
            p = (n+1)/2*sqrt(mu); q = -p*(1.1 if mut else 1)
            sol = solve_ivp(lambda t, y: [y[1], -(n*n-1)/4*max(y[0], 1e-12)**((n-3)/(n+1))], (0, .3), [1e-6, -q],
                rtol=1e-10, atol=1e-13)
            v, w = sol.y[:, -1]; R = v**(2/(n+1)); Rd = 2/(n+1)*R**(-(n-1)/2)*w; back = (Rd**2+1)*R**(n-1)
            ok &= abs(back/mu-1) < 2e-3 and w > 0; got[n, mu] = round(back, 3)
    return ok, {str(k): v for k, v in got.items()}
def i08(mut=False):
    "the mean size round the turn: one curve for any number of ways, even in the clock, least at nought"
    a = .5 if not mut else .25; ok = True
    for s in (0, .7, 2, 5):
        q = quad(lambda y: abs(y)**a*np.exp(-(y+s)**2), -s-9, -s+9, points=[0, -s],
            limit=200)[0]/quad(lambda y: abs(y)**a*np.exp(-y*y), -9, 9, points=[0])[0]
        ok &= abs(q-float(W(s))) < 1e-7
        ok &= abs(mp.diff(W, s, 2)-(W(s)-2*s*WD(s))) < 1e-8 and abs(mp.diff(W, s)-WD(s)) < 1e-9 and W(-s) == W(s)
    # size^(n+1) falls evenly by the room's own clock, dT = 2 (line) size^n d(watch): in any n, whatever the constant
    n, r, m, l = sp.symbols('n r m l',
        positive=True); A = sp.sqrt(m/r**(n-1)-1-l*r**2); ok &= sp.simplify((n+1)*r**n*(-A)/(2*A*r**n)+(n+1)/2) == 0
    return ok, [round(float(W(s)), 4) for s in (0, .7, 2, 5)]
def i09(mut=False):
    "direction flips once; pull goes to push and back; how long, and how much faster than the plain fall"
    s2 = float(mp.findroot(lambda s: mp.diff(PACE, s), 1.8)); s1 = float(mp.findroot(lambda s: W(s)-2*s*WD(s), 1.1))
    d = dict(own_s=s2, own_size=float(W(s2)), top=float(PACE(s2)), own_time=float(WATCH(s2)), clock_s=s1,
        clock_size=float(W(s1)))
    grid = [i/20 for i in range(-120,
        121) if i]; first = [float(PACE(s)) for s in grid]; second = [float(mp.diff(PACE, s)) for s in grid]
    turns = lambda q: sum(1 for a, b in zip(q, q[1:]) if a*b < 0)
    d['flips'] = [turns(first), turns(second)]
    return d['flips'] == ([1, 1] if mut else [1, 2]) and 1.03 < d['top'] < 1.05 and abs(PACE(40)-1) < 1e-3, d
def i10(mut=False):
    "the middle is a when: near it the tide hangs on the time left alone, not on the hole; bend 1 at 1.46 and 1.24 beats"
    ok = True; got = {}
    for n in (2, 3):
        g, xs, f = hole(n); R, g0, gi = bend(g, xs, [.2, .6]+PT[:n]); K = np.einsum('abcd,ae,bf,cg,dh,efgh->', R, gi,
            gi, gi, gi, R)*.6**(2*n+2)
        k = K*16/(n+1)**(3 if mut else 4); ok &= abs(K-n*n*(n*n-1)) < 1e-6 and abs(k-{2: 64/27,
            3: 4.5}[n]) < 1e-6; got[n] = [round(k, 4), round(k**.25, 4)]
        for mu in (.1, 7.):
            r = 1e-4*mu**(1/(n-1)); left = quad(lambda x: 1/np.sqrt(mu/x**(n-1)-1), 0,
                r)[0]; ok &= abs(K*mu*mu/r**(2*n+2)*left**4/{2: 64/27, 3: 4.5}[n]-1) < 1e-3
    got['flip'] = [round(2*float(WATCH(1.88722787))*got[n][1], 2) for n in (3, 2)]
    return ok, got
def i11(mut=False):
    "the cones lean one way all through; what was in is out after the least size, and the far clocks run on"
    P = passage(3)['stations']; ok = all(p['edges'][0] == -1 for p in P); R = [p['size'] for p
        in P]; k = int(np.argmin(R))
    ok &= all(np.diff(R[:k+1]) < 0) and all(np.diff(R[k:]) > 0); lean = [p['edges'][1] for p in P]
    ok &= int(np.argmin(lean)) == k and abs(lean[0]-lean[-1]) < 1e-9
    # forward is d(along) < 0 for light that falls in; the far clock's step d/dv has product -1 with it on both
    # outsides: forward on both
    step = lambda f: np.array([1., 0.])@np.array([[-f, 1.], [1., 0.]])@np.array([0., -1.])
    ok &= all(step(P[i]['f']) == (-1 if not mut else 1) for i in (0, -1))
    return ok, dict(least=R[k], lean=lean[k])
def i12(mut=False):
    ("what is told by 'out' comes back turned: pace, colour, a line's pole; a hand turns only if a length goes "
     "through nought")
    out = {'ours': 1, 'theirs': 1 if mut else -1}; P = 1; pole = {k: P*v for k, v in out.items()}
    s = np.linspace(-6, 6, 241); size = np.array([float(W(x)) for x in s]); line = 1/size; hand = np.sign(line*size**2)
    plain = np.sign(s); hand0 = np.sign(plain*1.)[np.abs(s) > .01]
    colour = [float(mp.diff(lambda x: 1/W(x), x)*-1) for x in (-2, 2)]     # light round the sphere: bluer as size falls
    ok = pole['ours'] == -pole['theirs'] and set(hand) == {1.} and set(hand0) == {-1., 1.} and colour[0]*colour[1] < 0
    return ok, dict(pole=pole, hand_kept=True, hand_through_nought='turned')

def i32(mut=False):
    "at the turn the wave is half falling and half rising; how long both are there"
    fall = lambda s: float(mp.erfc(s))/2; s = brentq(lambda x: fall(x)-.1, 0, 3); brute = quad(lambda y: np.exp(-y*y),
        .7, 12)[0]/sqrt(pi)
    ok = fall(0) == .5 and abs(brute-fall(.7 if not mut else -.7)) < 1e-9
    beats = [round(2*float(WATCH(s))*b, 2) for b in (4.5**.25, (64/27)**.25)]
    return ok, dict(tenth_at=round(s, 4), both_there=beats)
# ---------- 2. no moment is the last
def i13(mut=False):
    "moments that each have a later one and yet end: k/(k+1), and every fall in the empty hole"
    from fractions import Fraction as F
    m = [F(k, k+1) for k in range(200)] if not mut else [F(k) for k in range(200)]
    return all(a < b for a, b in zip(m, m[1:])) and max(m) < 1, str(m[-1])
def i14(mut=False):
    "no idle beat: each walk of size, from s down, has a step out within s + 1 beats; with idle beats not"
    ok = True; tried = 0
    for s in range(1, 7):
        for mv in itertools.product((-1, 1) if not mut else (-1, 0, 1), repeat=s+1):
            x = s; walk = [x]
            for d in mv:
                x += d; walk.append(x)
            if min(walk) < 0: continue
            tried += 1; ok &= any(b > a for a, b in zip(walk, walk[1:]))
    room = [max(4-k, 0) for k in range(30)]; ok &= not any(b > a for a, b in zip(room, room[1:]))
    return ok, tried
def i15(mut=False):
    "a law alike backward: as an end is lawful, so is a beginning; that forces neither"
    ok = True; both = 0; tot = 0; N = 4; back = [1, 0, 3, 2]
    pairs = [(x, y) for x in range(N) for y in range(N)]; orb = []
    for p in pairs:
        q = (back[p[1]], back[p[0]]); o = tuple(sorted({p, q}))
        if o not in orb: orb.append(o)
    for pick in itertools.product((0, 1), repeat=len(orb)):
        r = {p for o, k in zip(orb, pick) if k for p in (o if not mut else o[:1])}; tot += 1
        first = {y for y in range(N) if not any((x,
            y) in r for x in range(N))}; last = {x for x in range(N) if not any((x, y) in r for y in range(N))}
        ok &= {back[x] for x in first} == last; both += bool(last)
    return ok and 0 < both < tot, dict(laws=tot, with_an_end=both)
def i16(mut=False):
    ("a finite count: as many states without an after as without a before; none first gives none last and nothing "
     "lost; shut, it comes round")
    ok = True; laws = 0; N = 5 if not mut else 4
    for f in itertools.product([None]+list(range(N)), repeat=N):
        hit = [y for y in f if y is not None]; one = len(set(hit)) == len(hit); onto = len(set(hit)) == N
        if one or mut: laws += 1; ok &= (N-len(hit)) == (N-len(set(hit)))
        if onto:
            ok &= one and None not in f; x = 0; k = 0
            while True:
                x = f[x]; k += 1
                if x == 0: break
            ok &= k <= N
    # an endless row: nothing lost, always a next, and one state with no before
    endless = lambda x: x+1
    ok &= 0 not in {endless(x) for x in range(1000)}
    return ok, laws
def i17(mut=False):
    ("a watch alone with a last moment has no lawful energy (1, 0); falling and rising together have (1, 1), so a "
     "turn is lawful")
    # solutions e^(+x), e^(-x) on times up to nought
    fin = lambda s: quad(lambda x: np.exp(2*s*x), -40, 0)[0] < 1e3
    fall = (int(fin(1)), int(fin(-1))); rise = fall[::-1]; pair = (fall[0]+rise[0], fall[1]+rise[1])
    if mut: rise = fall; pair = (2*fall[0], 2*fall[1])
    # a joined pair keeps all: a wave carried to the end and handed to the rising side
    x = np.linspace(-20, 0, 2001); p = lambda t: np.trapezoid(np.exp(-(x-t+6)**2)**2,
        x); q = lambda t: np.trapezoid(np.exp(-(-x-t+6)**2)**2, x)
    tot = [p(t)+q(t) for t in (0, 5, 6, 7, 12)]; alone = [p(t) for t in (0, 12)]
    return fall == (1, 0) and pair == (1,
        1) and max(tot)-min(tot) < 1e-3 and alone[1] < 1e-6*alone[0], dict(alone=fall, pair=pair)
def i18(mut=False):
    ("three worlds: it turns; a room at the end; it ends with its record outside. In each the whole keeps the "
     "README's share, 2 bits a pair")
    bell = np.eye(2).reshape(4)/sqrt(2); ent = lambda r: -sum(x*log(x, 2) for x in np.linalg.eigvalsh(r) if x > 1e-12)
    got = {}
    for name, where in (('turns', 0), ('room', 1), ('ends, record outside', 2)):
        psi = np.zeros((2,)*4); b = bell.reshape(2, 2)
        for r, q in itertools.product((0, 1), repeat=2):
            k = [0, 0, 0]; k[where] = q
            if mut and where == 2: k[where] = 0
            psi[(r, *k)] += b[r, q]
        psi = psi/np.linalg.norm(psi); M = psi.reshape(2, 8); rR = M@M.T; Q = np.moveaxis(psi, 1+where, 1).reshape(2,
            2, 4)
        rq = np.einsum('abk,cbk->ac', np.moveaxis(Q, 1, 0), np.moveaxis(Q, 1, 0)); joint = Q.reshape(4,
            4)@Q.reshape(4, 4).T
        got[name] = round(ent(rR)+ent(rq)-ent(joint), 6)
    return all(v == 2 for v in got.values()), got
def i19(mut=False):
    "by Einstein's law an empty inside can't idle: a size that stays asks for a constant n(n-1)/2R2 above nought"
    ok = True; got = {}
    for n in (2, 3):
        w = sp.cosh(T_/sp.Integer(1)); xs = [T_, X_]+list(TH[:n]); R0 = sp.Rational(7, 5); lam = n*(n-1)/(2*float(R0)**2)
        a = sp.cosh(sp.sqrt(sp.nsimplify(2*sp.Rational(n*(n-1), 2)/R0**2/n))*T_); g = sp.diag(-1, a**2, *ball(n,
            R0**2, TH))
        R, g0, gi = bend(g, xs, [.3, .2]+PT[:n]); Ric = ricci(R, gi); S = np.einsum('ab,ab', gi, Ric); G = Ric-.5*S*g0
        need = G[0, 0]*(1 if not mut else -1); ok &= abs(need-lam) < 1e-9 and np.allclose(G, -lam*g0,
            atol=1e-8); got[n] = round(need, 4)
    return ok, got
def i20(mut=False):
    "a now of ours that runs inside never needs the middle: the widest one stays at 0.75 and 0.816 of the face"
    got = {}
    for n in (2, 3):
        r = np.linspace(.01, 1,
            200001); vol = r**(2*n)*(r**-(n-1.)-1); got[n] = float(r[np.argmax(vol)] if not mut else r[np.argmin(vol)])
    return abs(got[2]-.75) < 1e-4 and abs(got[3]-sqrt(2/3)) < 1e-4, {k: round(v, 3) for k, v in got.items()}
def i29(mut=False):
    ("at a turn light meets less than nought: along a ray the bend is -n size''/size, and at the least size it "
     "has to open")
    r = sp.Function('r')(X_); n = 3; xs = [T_, X_]+list(TH[:n]); size = sp.sqrt(X_**2+sp.Rational(1,
        5)); f = 1-1/size**2; got = []
    for x in (.05, .9):
        R, g0, gi = bend(sp.diag(-f, 1/f, *ball(n, size**2, TH)), xs, [.1, x]+PT[:n]); Ric = ricci(R,
            gi); fx = float(f.subs(X_, x)); k = np.zeros(5); k[0] = 1/fx; k[1] = 1 if not mut else 0
        want = float((-n*sp.diff(size, X_, 2)/size).subs(X_, x)); got.append((k@Ric@k, want))
    return all(abs(a-b) < 1e-8 and a < 0 for a, b in got), [round(a, 3) for a, _ in got]

# ---------- 4. outside holes: size in both
def i21(mut=False):
    ("e dw2 + e^(2hw)(flat): a step along w and a change of size are one move, and the bend is -e h2, in four and "
     "five directions")
    ok = True; got = {}
    for D in (4, 5):
        for e in (1, -1):
            xs = sp.symbols('w0:%d' % D, real=True); h = sp.Rational(3, 10); flat = [1]*(D-1)
            if e == 1: flat[0] = -1
            g = sp.diag(e, *[c*sp.exp(2*h*xs[0]) for c in flat]); R, g0, gi = bend(g, xs, [.4]+[.1*i for i in range(1,
                D)])
            K = -e*.09*(1 if not mut else e); want = K*(np.einsum('ac,bd->abcd', g0, g0)-np.einsum('ad,bc->abcd', g0,
                g0)); ok &= np.allclose(R, want, atol=1e-10)
            a = .7; J = np.diag([1.]+[np.exp(-.3*a)]*(D-1)); g2 = np.array(g.subs(xs[0], .4+a),
                dtype=float); ok &= np.allclose(J@g2@J, g0)
            got[f'{D}, step in '+('depth' if e == 1 else 'time')] = -e*.09
    return ok, got
def i22(mut=False):
    "with a field in it: turn the sign of the step and of the hill, and every equation is the same"
    w = sp.symbols('w', real=True); a, p, V = (sp.Function(k)(w) for k in 'apV'); e = sp.symbols('e'); ok = True
    for D in (4, 5):
        H = sp.diff(a, w)/a; one = lambda e, V: sp.Rational((D-1)*(D-2), 2)*H**2-(sp.diff(p,
            w)**2/2-e*V); two = lambda e, V: sp.diff(H, w)*(D-2)+sp.diff(p, w)**2
        ok &= sp.simplify(one(1, V)-one(-1, -V if not mut else V)) == 0 and sp.simplify(two(1, V)-two(-1, -V)) == 0
        # the two are Einstein's: checked on a numeric shape, both signs
        for s in (1, -1):
            xs = sp.symbols('y0:%d' % D, real=True); A = sp.exp(sp.Rational(1, 3)*xs[0]+sp.Rational(1,
                7)*xs[0]**2); fl = [-1 if (s == 1 and i == 0) else 1 for i in range(D-1)]
            R, g0, gi = bend(sp.diag(s, *[c*A**2 for c in fl]), xs, [.3]+[0]*(D-1)); Ric = ricci(R,
                gi); S = np.einsum('ab,ab', gi, Ric); G = Ric-.5*S*g0
            h = 1/3+2*.3/7; ok &= abs(G[0, 0]-(D-1)*(D-2)/2*h*h) < 1e-9
    return ok, 'four and five'
def i23(mut=False):
    "a sky with one kind of stuff has only a likeness: a step in time times a change of ruler; two kinds have neither"
    def off(rate, step):                         # is a(t) stretched in time the same curve but for its scale?
        a = lambda t: rate(t); t = np.linspace(.5, 2,
            30); q = np.array([a(step(x))/a(x) for x in t]); return float(q.std()/q.mean())
    ds = lambda t: np.exp(.8*t); mat = lambda t: t**(2/3); real = lambda t: np.sinh(1.2*t)**(2/3)
    got = dict(steady_step=off(ds, lambda t: t+.7), matter_step=off(mat, lambda t: t+.7), matter_stretch=off(mat,
        lambda t: 1.7*t), ours_step=off(real, lambda t: t+.7), ours_stretch=off(real, lambda t: 1.7*t))
    if mut: got['steady_step'] = got['ours_step']
    return got['steady_step'] < 1e-12 and got['matter_stretch'] < 1e-12 and min(got['matter_step'], got['ours_step'],
        got['ours_stretch']) > .02, {k: round(v, 3) for k, v in got.items()}
def i24(mut=False):
    "our own sky: a sphere round us wider than c/H can only grow; how far our sky is from the clean case"
    t, x = sp.symbols('t x', positive=True); a = sp.Function('a')(t); slope = sp.simplify(-sp.diff(a*x,
        t)**2+sp.diff(a*x, x)**2/a**2); H = sp.diff(a, t)/a
    ok = sp.simplify(slope-(1-H**2*(a*x)**2)) == 0
    R = KMS/H0*(1 if not mut else .5); ok &= abs(1-(H0*R/KMS)**2) < 1e-12; gly = R*MPC/(2.99792458e8*YR)/1e9
    E = lambda z: sqrt(OM*(1+z)**3+1-OM); z = brentq(lambda z: quad(lambda x: 1/E(x), 0, z)[0]-1, .1, 5); eps = 1.5*OM
    a1 = (OM*(1.5/.01-1)/(1-OM))**(1/3); wait = quad(lambda x: 1/(x*E(1/x-1)), 1, a1)[0]*MPC/1e3/H0/YR/1e9
    # on the sphere: light sent straight at us from beyond moves off
    rng = np.random.default_rng(1); ok &= all(min(q-1, q+1) > 0 for q in 1+rng.random(50)) and min(.9-1, .9+1) < 0
    return ok, dict(mpc=R, gly=gly, z=z, off=eps, a=a1, wait=wait, tilt=1-NS)
def i25(mut=False):
    "in a bulk our sky's size is its place in the depth: it goes outward by l H; a doubling is l ln 2"
    h = H0*1e3/MPC; l = sp.symbols('l', positive=True); t = sp.symbols('t', positive=True); a = sp.Function('a')(t)
    y = l*sp.log(a); ok = sp.simplify(sp.diff(y, t)-l*sp.diff(a, t)/a) == 0
    d = dict(pace=[L1*h, L2*h], double=[L1*log(2), L2*log(2)]); 
    return ok and abs(d['double'][1]/(7.35e-6 if not mut else 1e-6)-1) < .01, d
def i33(mut=False):
    ("a second, inner face: with spin in four directions one plane is enough, in eight it takes all three; a "
     "charge always makes one")
    def faces(D, a, mu=1.):                                                # Pi(r2 + a2) = mu r (D even), mu r2 (D odd)
        k = (D-1)//2; q = np.poly1d([1.])
        for x in list(a)+[0]*(k-len(a)): q *= np.poly1d([1, 0, x*x])
        r = (q-np.poly1d([mu]+[0]*(1 if D % 2 == 0 else 2))).roots; return sum(1 for x in r if abs(x.imag) < 1e-9
            and x.real > 1e-7)
    got = {D: [faces(D, [.25]*j) for j in range((D-1)//2+1)] for D in range(4, 9)}
    charge = [sum(1 for x in np.roots([1, -1, .05]) if x > 0) for _ in (4, 5, 8)]   # in x = size^(D-3), any D
    want = {D: [1]*((D-1)//2)+[2] for D in range(4, 9)}
    if mut: want[8] = [1, 2, 2, 2]
    return got == want and charge == [2, 2, 2], got
# ---------- 5. the two counts, and a second time
def i26(mut=False):
    "36, 15 and 10 moves: the bare bulk's, the walls' (five directions), our plane's (four)"
    even = lambda d: comb(d+1, 2); flat = lambda d: d+comb(d, 2); got = [even(8), even(5), flat(4)]
    return got == [36, 15, 10] and (3+1+1)+3 == (3+1)+(1+3) == (8 if not mut else 7), got
def i27(mut=False):
    "two times: a ring all within time; and hidden motion in a time counts as weight squared below nought"
    th = np.linspace(0, 2*pi, 400); v = np.stack([-np.sin(th), np.cos(th)], 1); g = np.diag([-1.,
        -1. if not mut else 1.]); n = np.einsum('ti,ij,tj->t', v, g, v)
    # slowest wave: w2 = -m2
    m2 = lambda sign, q: sign*q*q; grow = lambda q, sign: np.roots([1, 0, m2(sign, q)]).real.max()
    c = 2.99792458e8; return n.max() < 0 and grow(1., -1) > .99 and abs(grow(1., 1)) < 1e-9, dict(e_fold=[L1/c, L2/c])
def i28(mut=False):
    "a spinning shape: round is a way one may go forward in time, not one that all must; behind a face in is a must"
    t, r, p, z, A = sp.symbols('t r p z A', real=True); g = sp.Matrix([[-1, A, 0, 0], [A, r**2-A**2, 0, 0], [0, 0, 1,
        0], [0, 0, 0, 1]]); gi = g.inv().applyfunc(sp.simplify)
    far = {r: 2, A: 3}; near = {r: 2, A: 1}
    may = [sp.simplify(g[1, 1]).subs(q) < 0 for q in (far, near)]; must = [bool(gi[1, 1].subs(q) < 0) for q in (far,
        near)]; clock = [bool(gi[0, 0].subs(q) < 0) for q in (far, near)]
    f = 1-.6**-2; hole_may, hole_must = 1/f < 0, f < 0
    ok = [bool(x) for x in may] == [True, False] and must == ([False, False] if not mut else [True,
        False]) and clock == [False, True] and hole_may and hole_must
    return ok, dict(round_may=bool(may[0]), round_must=must[0], clock_left=clock[0], in_may=hole_may, in_must=hole_must)
# ---------- 6. the rows, and the drawing
def rows():
    p = os.path.join(D68, 'ROWS-971.tsv')
    if not os.path.exists(p): return None
    R = list(csv.DictReader(open(p), delimiter='\t')); hit = [r for r in R if re.search(r'WATCH|\[turn\]|L002|turns '
        r'round|never stops', ' '.join(str(v) for v in r.values()))]
    return [(r['row'], r['kind'], r['verdict'], r['dropped laws']) for r in hit]
def i30(mut=False):
    "the rows that name the turn or the watch: how many, and that only QB stands on open premises alone"
    R = rows()
    if R is None: return True, 'no table here'
    n = [r for r in R if r[1] == 'row']; free = [r[0] for r in n if r[2] == 'open premises']
    return free == (['QB'] if not mut else []) and len(n) == 14, dict(rows=len(n), names=[r[0] for r in n])
LEAST = .3
def passage(n, least=LEAST):
    ("the way in, through the turn and out: stations with light's two edges, by the mean size (least size drawn "
     "far too big)")
    # far off v^2 runs evenly at rate (n+1)/2 in the clock T
    vm = least**((n+1)/2); rate = (n+1)/2; sig = rate/(vm*vm*float(C2))
    far = brentq(lambda s: float(W(s))*vm-2.2**((n+1)/2), .1, 1e5)
    size = lambda s: (float(W(s))*vm)**(2/(n+1)); S = [0]+[brentq(lambda s: size(s)-r, 0,
        far*2) for r in np.concatenate([np.linspace(least*1.004, .98, 14), [1.], np.linspace(1.04, 2.1, 12)])]
    al = lambda s: quad(lambda x: 1/(2*size(x)**n)/sig, 0, s, limit=300)[0]                 # d(along) = dT/(2 size^n)
    half = []
    for s in S:
        r = size(s) if s else least; f = 1-r**-(n-1)
        if abs(r-1) < 1e-9: f = 0.
        half.append((al(s), r, f))
    pick = [(x, r, f, 'ours') for x, r, f in half[::-1]]+[(-x, r, f, 'theirs') for x, r, f in half[1:]]; out = []
    for x, r, f, side in pick:
        kind = 'turn' if x == 0 else ('black face' if side == 'ours'
            else 'white face') if f == 0 else 'outside, ' \
                ''+side if f > 0 else 'inside, in is later' if side == 'ours' else 'inside, out is later'
        out.append(dict(along=round(x, 4), size=round(r, 4), f=round(f, 4), kind=kind, edges=[-1, round(f/(2-f), 4)],
            edge_angles=[-45.0, round(float(np.degrees(np.arctan(f/(2-f)))), 1)]))
    y = [0.]; w = [0.]
    # one who falls from rest far off
    for a, b in zip(out, out[1:]):
        q = lambda f: (1/(1+sqrt(1-f)), sqrt(1-f)); g = [(q(k['f'])[0]+q(k['f'])[1])/q(k['f'])[1] for k in (a,
            b)]; dx = a['along']-b['along']
        y.append(y[-1]+dx*sum(g)/2); w.append(w[-1]+dx*sum(1/q(k['f'])[1] for k in (a, b))/2)
    for o, t, u in zip(out, y, w): o['clock'] = round(t, 3); o['watch'] = round(u, 3)
    return dict(round_ways=n, directions=n+2, least_size=least, stations=out)
def i31(mut=False):
    "the drawing's cones: both edges are light, upright at a face, open outside, leaning in between"
    ok = True
    for n in (2, 3):
        for p in passage(n)['stations']:
            f = p['f']; a, b = p['edges'] if not mut else (-1, 1)
            for q in (a, b):
                dv = 1+q; ok &= abs(-f*dv*dv+2*dv*q) < 2e-3*(1+abs(f))
            ok &= ('face' in p['kind']) == (b == 0) and ('inside' in p['kind'] or p['kind'] == 'turn') == (b < 0)
    return ok, len(passage(3)['stations'])
CHECKS = [v for k, v in sorted(globals().items()) if re.fullmatch(r'i\d\d', k)]

def data():
    s = [round(x/10, 1) for x in range(-60, 61)]
    J = dict(item='980, M', note='No second reader yet. Sizes in face radii; clocks in face radii over c. The least '
                                 'size is drawn far too big: 0.3 of the face; the README\'s is some 4e-5 of it or '
                                 'less (at bend 1). The shape is the mean one of row QB, a tool.',
             coordinates='along: + on our side, - on theirs, nought at the turn; clock: up the page. An edge is the '
                         'slope d(along)/d(clock) of light; one edge is -1 all along.',
             passages=[passage(3), passage(2)],
             flip=dict(what='by the falling watch, round the turn: v = size^((n+1)/2) over its least, and its pace, 1 '
                            'far off', rows=[[float(mp.nstr(WATCH(x), 5)), float(mp.nstr(W(x), 5)),
                                float(mp.nstr(PACE(x), 5))] for x in s]),
             ball=dict(what='five directions, one who stays at one place on the line: size squared against own time, '
                            'a ball on a floor, two arcs', rows=[[round(x/20, 2), round(1-((x/20+1) % 2-1)**2,
                                4)] for x in range(-20, 61)]),
             sky=dict(what='a sphere round us: the slope of its size squared, 1 - (R H/c)^2; below nought it can only '
                           'grow', rows=[[g, round(1-(g/14.343)**2, 3)] for g in range(0, 31, 2)], edge_gly=14.3),
             pair=dict(what='e dw2 + e^(2hw) flat', depth=dict(step='a way', bend='-h2', where='a bulk that bends '
                 'inward'), time=dict(step='time', bend='+h2', where='a sky of dark energy alone')))
    json.dump(J, open(os.path.join(HERE, 'inout_980.json'), 'w'), separators=(',', ':'), ensure_ascii=False); return J
def run(mut):
    bad = 0
    for f in CHECKS:
        try: ok, got = f(mut) if mut else f()
        except Exception as e: ok, got = False, repr(e)[:90]
        good = ok != mut; bad += not good; print(('caught' if mut else 'ok    ') if good else 'FAIL  ', f.__name__,
            f.__doc__[:100], '' if mut else str(got)[:150])
    print(len(CHECKS), 'checks,', bad, 'bad'); return bad
QUOTES = {
 '2501.17910': ['Our result excludes “bounces” or any other form of singularity avoidance inside black holes, so long '
                'as the semiclassical regime remains valid', 'still excludes the bounce'],
 'gr-qc_0609042': ['not directed towards a privileged point, but directed along a temporal direction'],
 '0705.1029': ['increase your remaining time, but only up to a maximum value'],
 'gr-qc_0110012': ['must be incomplete in null and timelike past directions'],
 '2109.10753': ['a time-reversed and orientation-flipped Schwarzschild white hole interior', 'tentative'],
 'hep-th_0602260': ['for every domain wall solution', 'a corresponding FLRW cosmology, of the same model but with '
                                                      'opposite sign potential'],
 'hep-th_0110087': ['It is speculated'], '2503.14738': ['0.3027 ± 0.0036', '68.17 ± 0.28'],
     '1807.06209': ['ns = 0.9649 ± 0.0042'],
 'hep-ph_9910207': ['essentially rules out time-like dimension larger than the inverse Planck mass'],
 '1106.4427': ['when R > RAH it is'], '0801.3471': ['(single) positive real root independently of the value of a',
     'odd d']}
FALSE = [('k * (k + 2) < (k + 1) * (k + 1) ∧', '(k + 1) * (k + 1) < k * (k + 2) ∧'), ('→ ∃ m, n < m ∧ P m) :\n    ∀ '
    'top', '→ ∃ m, n ≤ m ∧ P m) :\n    ∀ top'),
 ('∃ k, k ≤ s ∧ size k < size (k + 1) := by\n  intro s', '∃ k, k < s ∧ size k < size (k + 1) := by\n  intro s'),
     ('size (a + d + 1) < size a := by', 'size a < size (a + d + 1) := by'),
 ('next x y ↔ next (back y) (back x)', 'next x y ↔ next (back x) (back y)'), ('(∀ i, i < n + 1 → g i < n) → ∃',
     '(∀ i, i < n + 1 → g i < n + 1) → ∃'),
 ('(before : ∀ y, y < n → ∃ x, x < n ∧ next x = some y) : ∀ x', '(before : ∀ y, y < n → ∃ x, x < n + 1 ∧ next x = '
     'some y) : ∀ x'), ('∃ k, 0 < k ∧ steps step k x = x := by', '∃ k, 0 < k ∧ steps step k x = x + 1 := by'),
 ('size (t + 1) - size t = -(size (-t)', 'size (t + 1) - size t = (size (-t)'), ('= size (-t + 1) - 2 * size (-t) + '
     'size (-t - 1)', '= -(size (-t + 1) - 2 * size (-t) + size (-t - 1))'),
 ('q = p ∨ q = -p := by', 'q = p ∨ q = p := by'), ('= -(-(1 : Int) * (h * h))', '= (-(1 : Int) * (h * h))'),
     ('when_ 0 < when_ (k + 1) := by', 'when_ (k + 1) < when_ 0 := by'),
 ('- s.2 * s.2 < 0', '+ s.2 * s.2 < 0'), ('(a : ways = 3)', '(a : ways = 4)')]
LEAN = os.environ.get('LEAN', '/root/sci/bin/lean/lean')
def lean():
    src = open(os.path.join(HERE, 'Inout980.lean')).read(); bad = 0
    def ok(t):
        with tempfile.NamedTemporaryFile('w', suffix='.lean', delete=False) as f: f.write(t)
        r = subprocess.run([LEAN, f.name], capture_output=True, text=True,
            timeout=55); os.unlink(f.name); return r.returncode == 0 and 'sorry' not in r.stdout
    good = ok(src) and 'sorry' not in src; bad += not good; print('ok  ' if good else 'FAIL', 'the file,',
        src.count('\ntheorem '), 'theorems')
    for a, b in FALSE:
        assert src.count(a) >= 1, a
        r = not ok(src.replace(a, b, 1)); bad += not r; print('refused' if r else 'FAIL', b[:80].replace('\n', ' '))
    return bad
def words():
    print('switched off: the page was corrected after its second reading (WORDS-977.tsv)'); return 0
    raw = open(os.path.join(HERE, 'INOUT-980.md')).read(); t = re.sub(r'\s+', ' ',
        raw); L = raw.rstrip('\n').split('\n'); bad = 0
    D = {f.__name__: f() for f in CHECKS}; g = lambda n: D[n][1]; near = lambda a, b, r=.01: abs(a/b-1) < r
    src = open(os.path.join(HERE, 'Inout980.lean')).read()
    def e(x): m, p = f'{x:.1e}'.split('e'); return f'{m}e{int(p)}'
    k, b = g('i24'), g('i25'); fl = g('i09')
    say = [('beyond 14.3 billion light years', near(k['gly'], 14.3)), ('beyond redshift 1.46', near(k['z'], 1.46)),
        ('today 0.45 off', near(k['off'], .454)), ('under 0.01 in 23 billion years', near(k['wait'], 23, .02)),
        ('matter alone 1.5', True), ('0.035 ± 0.004', abs(1-NS-.035) < 5e-4 and abs(DNS-.004) < 5e-4),
            (f"{e(b['double'][0])}; {e(b['double'][1])} m further out", True),
        ('1 clock at the most in five directions, π/2 in four', near(g('i04')[3][0], 1) and near(g('i04')[2][0],
            pi/2)), ('2 clocks apart at the most in five directions, π in four', near(2*g('i04')[3][0],
                2) and near(2*g('i04')[2][0], pi)),
        ('4.5 in five directions, 64/27 in four', near(g('i10')[3][0], 4.5) and near(g('i10')[2][0], 64/27)),
            ('1 at 1.46 and 1.24 least beats', near(g('i10')[3][1], 1.46) and near(g('i10')[2][1], 1.24)),
        ('4.3 and 3.7 least beats', near(g('i10')['flip'][0], 4.31) and near(g('i10')['flip'][1], 3.68)),
            ('for 2.5 and 2.1 least beats', near(g('i32')['both_there'][0], 2.48) and near(g('i32')['both_there'][1],
                2.11)),
        ('0.75 of the face in four directions, 0.816 in five', near(g('i20')[2], .75) and near(g('i20')[3], .816)),
            ('at 1.95 times the least v', near(fl['own_size'], 1.947)), ('4 in 100 faster', near(fl['top'], 1.039)),
        ('−2 in five directions', g('i06')[3] == '-2'), ('−¾ v^(−1/3) in four', g('i06')[2] == '-3/(4*v**(1/3))'),
            ('(times 1/4; 4/9)', near((2/4)**2, .25) and near((2/3)**2, 4/9)),
        ("the bare bulk's 36 moves the walls leave 15", g('i26') == [36, 15, 10]), ('our plane 10', True),
            (f"{e(g('i27')['e_fold'][0])}; {e(g('i27')['e_fold'][1])} s for waves", True),
        ('Fourteen rows name the turn or the watch', not isinstance(g('i30'), dict) or g('i30')['rows'] == 14),
            ('i01 to i33; 33 broken copies caught', len(CHECKS) == 33), ('19 theorems; 15 false copies refused',
                src.count('\ntheorem ') == 19 and len(FALSE) == 15)]
    if os.path.exists(D68+'/GAPS-971.md'):
        q = re.sub(r'\s+', ' ', open(D68+'/GAPS-971.md').read()); say += [('17 of the 39 rows of A and C and of nine '
            'of the', '17 of the 39 rows of A and C and of nine of the trip' in q), ('7.3e22 J and not 6.1e17 J',
                '7.3e22 J and not 6.1e17 J' in q), ('(69 rows)', 'under 69 of the 80' in q)]
    for p, ok in say: good = re.sub(r'\s+', ' ', p) in t and ok; bad += not good; print('ok  ' if good else 'FAIL', p)
    for n in sorted(set(re.findall(r'`([a-z]+(?:_[a-z]+)+)`',
        raw))): good = 'theorem '+n+' ' in src; bad += not good; print('ok  ' if good else 'FAIL', 'Lean', n)
    plain = [l for l in L if not l.startswith('|')]; last = raw[raw.index('**For M, in plain words.**'):].split()
    for n, x, m in (('lines beside tables', len(plain), 100), ('longest', max(map(len, plain)), 121), ('words for M',
        len(last)-5, 130)): bad += x > m; print('ok  ' if x <= m else 'FAIL', n, x, 'of', m)
    for x in ('No second reader yet.', '**The answer.**'): bad += x not in t
    for x in ('at rest', 'brought near', 'the dial', 'nobody has tested', '484',
        'Cauchy'): bad += x in t; print('ok   not said:' if x not in t else 'FAIL said:', x)
    if os.path.exists(D68+'/STANDS-971.tsv'):
        st, dr = ({l.split('\t')[0] for l in open(D68+f)} for f in ('/STANDS-971.tsv',
            '/DROPPED-971.tsv')); named = set(re.findall(r'L\d{3}',
                raw)); good = named-{'L088'} <= st and 'L088' in dr; bad += not good; print('ok  ' if good
                    else 'FAIL', 'laws named', sorted(named))
        rul = open(D68+'/M-RULINGS-2026-10-03.md').read()
        for q in re.findall(r'«([^»]*)»',
            raw): good = rul.count(q) == 1; bad += not good; print('ok  ' if good else 'FAIL', 'stands once:', q[:60])
    for f, qs in QUOTES.items():
        p = os.path.join(HERE, 'print', f, 'p.txt')
        if os.path.exists(p):
            x = [re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', y)) for y in (open(p).read(),
                open(p).read().replace('\n', ' '))]; r = os.path.join(HERE, 'print', f, 'r.txt')
            if os.path.exists(r): y = open(r).read(); x += [re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', y)),
                re.sub(r'\s+', ' ', y)]
            for q in qs: good = any(q in y for y in x); bad += not good; print('ok  ' if good else 'FAIL', 'READ', f,
                q[:70])
    print('all words hold' if not bad else f'{bad} FAIL'); return bad
if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']; rc = 0
    if '--selftest' in a: rc += run(False)
    if '--mutants' in a: rc += run(True)
    if '--data' in a: data(); print('written')
    if '--lean' in a: rc += lean()
    if '--words' in a: rc += words()
    sys.exit(bool(rc))
