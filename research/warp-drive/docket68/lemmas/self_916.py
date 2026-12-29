#!/usr/bin/env python3
"""Item 916, self: does Einstein's law, true in every single run, leave a gravity that isn't quantum? Own code.
   --selftest: every check; --mutants: every broken copy must fail. Units hbar = m = c = 1 unless said."""
import sys, math, time, itertools
from fractions import Fraction as Fr
import numpy as np
import sympy as sp

HB, G, C = 1.054571817e-34, 6.67430e-11, 2.99792458e8
LP2 = HB*G/C**3

# ---- A. sorted by push: any law that gives chances and keeps the chances of the whole push ----
def s01(m=False):
    """A on a ring of 5 places, plain B with 4 labels, each with a push of its own. Random laws (any jumps, any
    jitter) that keep
       the whole push mod 5 in every run: B's chances are then the same for every place of A. Broken: one kick hangs
       on the place."""
    rng = np.random.default_rng(1); n, nB = 5, 4; pB = [0, 1, 3, 4]
    F = np.exp(2j*np.pi*np.outer(range(n), range(n))/n)/math.sqrt(n)          # places x pushes
    Ks = {}
    for z in range(nB):
        lst = []
        for z2 in range(nB):
            for _ in range(3):
                K = np.zeros((n, n), complex)
                for k in range(n): K[(k+pB[z]-pB[z2]) % n, k] = rng.normal()+1j*rng.normal()
                K = F@K@F.conj().T                                              # now in places
                if m: K = K@np.diag(1+0.4*np.arange(n))
                lst.append((z2, K))
        T = sum(K.conj().T@K for _, K in lst); w, v = np.linalg.eigh(T); R = v@np.diag(w**-.5)@v.conj().T
        Ks[z] = [(z2, K@R) for z2, K in lst]
    P = F@np.diag(np.exp(2j*np.pi*np.arange(n)/n))@F.conj().T                   # e^{i push of A}
    kept = 0; same = 0; learn = 0
    for z in range(nB):
        # all chances of the whole push: its powers
        for r in range(1, n):
            Pr = np.linalg.matrix_power(P, r); ph = lambda y: np.exp(2j*np.pi*r*pB[y]/n)
            kept = max(kept, np.abs(sum(K.conj().T@(Pr*ph(z2))@K for z2, K in Ks[z])-Pr*ph(z)).max())
        for t in range(nB):
            E = sum(K.conj().T@K for z2, K in Ks[z] if z2 == t); d = np.diag(E).real
            same = max(same, np.ptp(d)); ev = np.linalg.eigvalsh(E); learn = max(learn, np.ptp(ev))
    return kept < 1e-10 and same < 1e-10 and learn > 0.05, (f'push kept to {kept:.0e}; B '
            f'by place of A: {same:.0e}; B by push of A: {learn:.2f}')

def s02(m=False):
    """The step in the proof: 0 <= Y <= c E, E a span: then Y = E Y E. (Only 'no chance below nought' is used.)
    Random."""
    rng = np.random.default_rng(2); worst = 0
    for _ in range(200):
        d = 6; X = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)); Q, _ = np.linalg.qr(X); E = Q[:, :3]@Q[:,
            :3].conj().T
        A = rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)); Y = A@A.conj().T
        # largest part of Y under E: Y shrunk to E. A Y with a rest outside E is never <= c E:
        Yin = E@Y@E; c = np.linalg.eigvalsh(Yin).max()
        if m: Yin = Yin+1e-3*Y
        ok = np.linalg.eigvalsh(c*1.01*E-Yin).min() > -1e-9; worst = max(worst, np.abs(Yin-E@Yin@E).max() if ok else 1)
    return worst < 1e-9, f'{worst:.0e}'

# ---- B. the run's own mean ----
def s03(m=False):
    """<C> = <A><B> in every state of two places, A with unlike values: then B is a number: the run's chance knows
    nothing of A.
       (A: whole energy at the start; B: chance of the run; C: energy at its end x its chance.) Exact, solved by
       coefficients."""
    a1, a2, c, s, f = sp.symbols('a1 a2 c s f', real=True)
    b1, b2, bx, by, c1, c2, cx, cy = sp.symbols('b1 b2 bx by c1 c2 cx cy', real=True)
    sol_ok = True
    for ph in ((1, 0), (0, 1)):                                                 # two phases between the places
        B = c*c*b1+s*s*b2+2*c*s*(bx*ph[0]+by*ph[1]); Cc = c*c*c1+s*s*c2+2*c*s*(cx*ph[0]+cy*ph[1])
        A = c*c*a1+s*s*a2
        co = sp.Poly(sp.expand((c*c+s*s)*Cc-A*B), c, s).coeffs()
        o = (bx, cx) if ph[0] else (by, cy)
        val = {a1: 1, a2: 2} if not m else {a1: 1, a2: 1}
        r = sp.solve([e.subs(val) for e in co], [b1, c1, c2, o[0], o[1]], dict=True)
        sol_ok &= len(r) == 1 and r[0].get(o[0], None) == 0 and sp.simplify(r[0].get(b1, 0)-b2) == 0
    return sol_ok, 'B = one number, exact'

def s04(m=False):
    """The mean of what is recorded in one's own past: two resting halves at L = -3, R = 5; found at L, record made
    at 0. The tally
       changes at L by +1/2, at R by -1/2, each as light gets there, with nothing flowing: and in between there is
       3/2 or 1/2 of it."""
    half = Fr(1, 2); L, R = -3, 5; T = 8
    def N(t, x):
        rec = t >= abs(x) and not m
        if x == L: return Fr(1) if rec else half
        if x == R: return Fr(0) if rec else half
        return Fr(0)
    br = {(t, x): N(t+1, x)-N(t, x) for t in range(T) for x in range(-6, 7) if N(t+1, x) != N(t, x)}
    tot = [sum(N(t, x) for x in range(-6, 7)) for t in range(T)]
    return br == {(2, L): half, (4, R): -half} and max(tot) == Fr(3,
        2), f'breaks {[(k, str(v)) for k, v in br.items()]}; whole by time {[str(x) for x in tot]}'

def s05(m=False):
    """The purse that pays the difference: what it must hold at L right after: 1/2 - 1 = -1/2: weight below nought.
    And its bill tells
       two like mixtures apart: started at L or R the bill is 0; started in both (either sign) it is 1/2."""
    # mean of (new weight - old mean) at the found place
    def bill(psi): return sum(p*(1-p) for p in psi)
    one = [(Fr(1), Fr(0)), (Fr(0), Fr(1))]; both = [(Fr(1, 2), Fr(1, 2))]*2
    a = sum(bill(q) for q in one)/2; b = sum(bill(q) for q in both)/2; need = Fr(1, 2)-(1 if not m else 0)
    return need < 0 and a == 0 and b == Fr(1, 2), f'purse at L {need}; bill {a} against {b}'

# ---- C. the mean between start and end ----
def chain(n, J=1.0): return -J*(np.eye(n, k=1)+np.eye(n, k=-1))
def s06(m=False):
    """N_j = Re <end|w_j|start>/<end|start>, both led by the same law: kept with its flow in every run, sits where
    the thing is found;
       but it shows the later question beforehand: 1 or 0 if one will ask 'where', 1/2 and 1/2 if one will let the
       two ways meet."""
    from scipy.linalg import expm
    n = 7; H = chain(n); rng = np.random.default_rng(4); psi = rng.normal(size=n)+1j*rng.normal(
        size=n); psi /= np.linalg.norm(psi)
    T = 1.3; k = 4; end = np.eye(n)[k].astype(complex); worst = 0
    def two(t):
        f = expm(-1j*H*t)@psi; b = expm(1j*H*(T-t))@end; z = b.conj()@f
        N = (b.conj()*f/z).real; Jf = np.array([(1j*(b[j+1].conj()*H[j+1, j]*f[j]-b[j].conj()*H[j,
            j+1]*f[j+1])/z).real for j in range(n-1)])
        return N, Jf
    for t in (0.2, 0.7, 1.1):
        h = 1e-5; dN = (two(t+h)[0]-two(t-h)[0])/(2*h); J = two(t)[1]
        fl = np.concatenate([[0], J])-np.concatenate([J, [0]])
        worst = max(worst, np.abs(dN+(fl if not m else -fl)).max(), abs(two(t)[0].sum()-1))
    if worst > 1e-6: J_ok = False
    else: J_ok = True
    at_end = abs(two(T)[0][k]-1)
    s = np.array([1, 1])/math.sqrt(2)
    early = lambda e: float((e[0]*s[0])/(e@s))
    show = [early(np.array([1., 0.])), early(np.array([0., 1.])), early(s)]
    return J_ok and at_end < 1e-12 and np.allclose(show, [1, 0,
        .5]), f'kept to {worst:.0e}; at the found place; weight at L beforehand: {show}'

# ---- D. the dark middle ----
def free(psi, x, t):
    k = 2*np.pi*np.fft.fftfreq(len(x), x[1]-x[0]); return np.fft.ifft(np.exp(-.5j*k*k*t)*np.fft.fft(psi))
def s07(m=False):
    """A thing sent two ways, with half a turn between them: never found in the middle. Its mean way from the middle
    has to grow by
       (hbar/m)^2 |slope at the middle|^2 a second squared; a tally that goes straight and never crosses can't
       (nought)."""
    x = np.linspace(-60, 60, 2**14, endpoint=False); a = 2.0; sg = -1 if not m else 1
    psi = np.exp(-(x-a)**2/2)+sg*np.exp(-(x+a)**2/2); psi = psi/np.sqrt((abs(psi)**2).sum()*(x[1]-x[0])); dx = x[1]-x[0]
    E = lambda t: (np.abs(x)*abs(free(psi, x, t))**2).sum()*dx
    out = []; mid = 0
    for t in (0.0, 0.8, 1.6):
        h = 0.02; dd = (E(t+h)-2*E(t)+E(t-h))/h**2; p = free(psi, x, t); i = len(x)//2
        sl = (p[i+1]-p[i-1])/(2*dx); out.append((dd, abs(sl)**2)); mid = max(mid, abs(p[i])**2)
    ok = mid < 1e-20 and all(abs(u/v-1) < 5e-3 for u, v in out) and min(u for u, _ in out) > 1e-3
    e = [E(-1.5), E(0), E(1.5)]
    return ok, f'middle {mid:.0e}; growth: law, slope^2: '+', '.join(f'{u:.4f} {v:.4f}' for u,
        v in out)+f'; mean way at -1.5, 0, 1.5: {e[0]:.3f} {e[1]:.3f} {e[2]:.3f}'

def lp_misfit(times, coh, half=5., bins=60, k=3., x0=8.):
    """Two parcels run through one another. Over all chances on straight lines: the least share of finds that come
    out wrong, on
       the mean over the asked times. coh: the two ways can meet; else a plain mixture of the two (then lines must
       do)."""
    from scipy.optimize import linprog
    from scipy.sparse import coo_matrix, hstack, identity, vstack
    x = np.linspace(-80, 80, 2**14, endpoint=False); dx = x[1]-x[0]
    A = np.exp(-(x+x0)**2/2+1j*k*(x+x0)); B = np.exp(-(x-x0)**2/2-1j*k*(x-x0)); tc = x0/k
    Xc, V = np.meshgrid(np.linspace(-9, 9, 181), np.linspace(-6.5, 6.5, 131)); Xc, V = Xc.ravel(), V.ravel()
    kp = np.abs(np.abs(Xc-V*tc)-x0) < 4.2; Xc, V = Xc[kp], V[kp]; N = len(Xc); rows, rhs = [], []
    for t in times:
        pa, pb = free(A, x, t), free(B, x, t); pr = abs(pa+pb)**2 if coh else abs(pa)**2+abs(pb)**2; pr = pr/pr.sum()
        c = np.cumsum(pr)-pr/2; w = half if abs(t-tc) < 1.2 else 14; ed = np.linspace(-w, w, bins+1)
        rhs.append(np.diff(np.concatenate([[0], np.interp(ed, x, c), [1]])))
        rows.append(coo_matrix((np.ones(N), (np.searchsorted(ed, Xc+V*(t-tc), side='right'), np.arange(N))),
            shape=(bins+2, N)))
    M_ = vstack(rows); M = M_.shape[0]; I = identity(M)
    Aeq = vstack([hstack([M_, I, -I]), hstack([coo_matrix(np.ones((1, N))), coo_matrix((1, 2*M))])]).tocsr()
    return linprog(np.concatenate([np.zeros(N), np.ones(2*M)/(2*len(times))]), A_eq=Aeq,
        b_eq=np.concatenate(rhs+[[1.0]]),
                   bounds=(0, None), method='highs').fun
def s08(m=False):
    """The same by brute force, no theorem used: 11 times of asking, 10,873 straight lines, all chances over them."""
    tc = 8/3; T = [0]+list(tc+np.linspace(-.6, .6, 9))+[2*tc]
    a, b = lp_misfit(T, not m), lp_misfit(T, False)
    return a > 0.12 and b < 1e-3, f'wrong at least {100*a:.1f} in 100; if the ways can not meet {100*b:.2f}'

def s09(m=False):
    """How far off must a plain tally be? Blur place and push of the one-node state by s^2 each: the chances stop
    being below nought
       just when s^2 = 1/2, that is place blur x push blur = hbar/2. Exact."""
    r, s = sp.symbols('r s', positive=True)
    val = sp.integrate((2*r**2-1)*sp.exp(-r**2)*sp.exp(-r**2/(2*s**2))*2*sp.pi*r, (r, 0, sp.oo))
    root = sp.solve(sp.Eq(sp.simplify(val), 0), s); want = sp.sqrt(sp.Rational(1, 2)) if not m else 1
    sign = sp.simplify(val.subs(s, sp.Rational(1, 2))) < 0 and sp.simplify(val.subs(s, 1)) > 0
    return bool(sign) and any(sp.simplify(q-want) == 0 for q in root), f'below nought for s^2 < 1/2: root s = {root}'

def s10(m=False):
    """Guiding waves: two free parcels run at one another, nobody else there. The true place comes in at +3 and goes
    out at -3:
       its push isn't kept, though the law's own push is."""
    def g(x, t, x0, k):
        z = 1+1j*t; u = x-x0-k*t; f = np.exp(-u*u/(2*z)+1j*k*(x-x0)-.5j*k*k*t)/np.sqrt(z); return f, f*(-u/z+1j*k)
    def v(x, t):
        a, da = g(x, t, -8., 3.); b, db = g(x, t, 8., -3.)
        if m: b = db = 0
        return ((da+db)/(a+b)).imag
    x, t, dt = -7.7, 0.0, 2e-4; v0 = v(x, t)
    while t < 6:
        k1 = v(x, t); k2 = v(x+dt/2*k1, t+dt/2); k3 = v(x+dt/2*k2, t+dt/2); k4 = v(x+dt*k3,
            t+dt); x += dt*(k1+2*k2+2*k3+k4)/6; t += dt
    v1 = v(x, t); xm = x-v1*t
    return v0 > 2.9 and v1 < -2.5 and x < 0, f'push in {v0:+.2f}, out {v1:+.2f}'

# ---- E. the tie at every spot ----
def algebra_dim(gens):
    n = gens[0].shape[0]; basis = []; rows = np.zeros((0, n*n)); todo = [np.eye(n)]+list(gens)
    while todo:
        X = todo.pop(); X = X/max(1, np.abs(X).max()); M = np.vstack([rows, X.ravel()])
        if np.linalg.matrix_rank(M, tol=1e-9) > len(rows): rows = M; basis.append(X); todo += [X@g for g in gens]
    return len(rows)
def s11(m=False):
    """A hopping thing on n places; weight of link j: e_j. A plain bend asks one sure answer of every link: no state
    has it (the e_j
       make all n x n boxes). A mirror shape with the same quantum meets every tie at once, exactly. Least miss of a
       plain bend."""
    from scipy.optimize import minimize
    out = []; ok = True
    for n in (3, 4, 5):
        es = []
        for j in range(n-1):
            e = np.zeros((n, n)); e[j, j+1] = e[j+1, j] = 1 if not m else 0; e[j, j] = j if m else 0; es.append(e)
        ok &= algebra_dim(es) == n*n
        Om = np.eye(n).ravel().astype(int); I = np.eye(n)
        ok &= max(np.abs((np.kron(e, I)-np.kron(I, e.T))@Om).max() for e in es) == 0
        def var(p):
            z = p[:n]+1j*p[n:]; z = z/np.linalg.norm(z); return sum((z.conj()@(e@(e@z))).real
                -(z.conj()@(e@z)).real**2 for e in es)
        rng = np.random.default_rng(n); out.append(min(minimize(var, rng.normal(size=2*n)).fun for _ in range(12)))
    return ok and min(out) > 0.1, 'least miss (squares, all links) '+', '.join(f'{v:.3f}' for v
        in out)+' for 3, 4, 5 places'

def spin(j):
    d = int(2*j+1); mz = np.array([j-k for k in range(d)]); up = np.diag([math.sqrt(j*(j+1)-q*(q+1)) for q in mz[1:]], 1)
    return [(up+up.T)/2, (up-up.T)/2j, np.diag(mz).astype(complex)]
def s12(m=False):
    """Three ties that make one another, as his do: C_a = (shape)_a + (matter)_a. Shape's quantum r, matter's 1. All
    three hold in some
       state just when r = 1 (and like size); a plain shape misses by the matter's own least spread, j."""
    j = 1.0; T = spin(j); res = {}
    for r in (1.0, 0.5, 0.25, 0.75):
        best = 1e9
        for s2 in range(1, 13):
            Sx = [r*q for q in spin(s2/2)]; d1, d2 = len(Sx[0]), len(T[0])
            Q = sum((lambda c: c@c)(np.kron(a, np.eye(d2))+np.kron(np.eye(d1), b)) for a, b in zip(Sx,
                T)); best = min(best, np.linalg.eigvalsh(Q)[0])
        res[r] = best
    plain = min(L*L+j*(j+1)-2*L*j for L in np.linspace(0, 3, 3001))
    ok = abs(res[1.0]) < 1e-9 and all(res[r] > 0.05 for r in (.5, .25, .75)) and abs(plain-j) < 1e-6
    if m: ok = ok and abs(res[0.5]) < 1e-9
    return ok, 'least miss^2 by quantum: '+', '.join(f'{r}: {v:.3f}' for r,
        v in sorted(res.items()))+f'; plain: {plain:.3f}'

def s13(m=False):
    """A plain bend held to the weight in every run: look n times in the time in which the thing would cross over
    once. The miss
       between looks and the motion go to nought together."""
    out = []
    for n in (1, 10, 100, 1000):
        th = math.pi/2/n; U = np.array([[math.cos(th), math.sin(th)], [math.sin(th), math.cos(th)]])**2
        if m: U = np.array([[0.5, 0.5], [0.5, 0.5]])
        P = np.linalg.matrix_power(U, n); miss = np.mean([math.sin(q)**2*math.cos(q)**2 for q in np.linspace(0, th,
            200)]); out.append((n, P[0, 1], miss))
    return out[-1][1] < 3e-3 and out[
        -1][2] < 1e-5 and out[0][1] > 0.99, '; '.join(f'{n}: moved {p:.4f}, miss {q:.1e}' for n, p, q in out)

# ---- F. what the identity gives by itself ----
def rnd_poly(rng, X, deg):
    return sum(int(rng.integers(-4, 5))*sp.prod([v**int(rng.integers(0, 3)) for v in X[:3]])*X[int(rng.integers(0,
        len(X)))] for _ in range(deg))
def s14(m=False):
    """Any shape whatever, jittering or not: the bend's losses are nought (small bends, 4 and 5 directions, exact).
    So the identity alone
       shuts no jitter. And for any break J a purse exists: Theta = d psi + d psi - eta div psi with box psi = J: its
       loss is just J."""
    rng = np.random.default_rng(7); ok = True
    for D in (4, 5):
        X = sp.symbols(f'x0:{D}'); eta = sp.diag(-1, *[1]*(D-1)); d = lambda f, a: sp.diff(f, X[a])
        h = sp.zeros(D)
        for a in range(D):
            for b in range(a, D): h[a, b] = h[b, a] = sp.expand(rnd_poly(rng, X, 2))
        up = lambda a: eta[a, a]
        tr = sum(up(a)*h[a, a] for a in range(D)); dv = [sum(up(c)*d(h[c, b], c) for c in range(D)) for b in range(D)]
        box = lambda f: sum(up(c)*d(d(f, c), c) for c in range(D)); ddh = sum(up(b)*d(dv[b], b) for b in range(D))
        R = sp.Matrix(D, D, lambda a, b: (d(dv[b], a)+d(dv[a], b)-box(h[a, b])-d(d(tr, a), b))/2); Rs = ddh-box(tr)
        Gm = sp.Matrix(D, D, lambda a, b: sp.expand(R[a, b]-eta[a, b]*Rs/(2 if not m else 3)))
        ok &= all(sp.expand(sum(up(c)*d(Gm[c, b], c) for c in range(D))) == 0 for b in range(D))
        psi = [rnd_poly(rng, X, 3) for _ in range(D)]; dp = sum(up(c)*d(psi[c], c) for c in range(D))
        Th = sp.Matrix(D, D, lambda a, b: d(psi[b], a)+d(psi[a], b)-eta[a, b]*dp)
        ok &= all(sp.expand(sum(up(c)*d(Th[c, b], c) for c in range(D))-box(psi[b])) == 0 for b in range(D))
    return ok, 'exact, 4 and 5 directions'

# ---- G. the least miss in a patch where nothing is but a field in its least motion ----
def s15(m=False):
    """Spread of the weight of one weightless field, over a time s (soft): 1/sqrt(1120 pi^4) hbar c/s^4 = 0.0030. By
    quanta and by
       the field's own two-point sum (exact): <TT> = (3/2 pi^4)/t^8."""
    from scipy.integrate import dblquad
    I, _ = dblquad(lambda u, w: u**3*w**3*math.exp(-(u+w)**2), 0, 9, 0, 9)
    var = I*(4*math.pi/(2*math.pi)**3)**2*(4/3)/8; ex = 1/(1120*math.pi**4) if not m else 1/(1120*math.pi**3)
    t, a, b, c = sp.symbols('t a b c', real=True); D = 1/(4*sp.pi**2*(a*a+b*b+c*c-t*t)); X = (t, a, b, c); z = {a: 0,
        b: 0, c: 0}
    dd = lambda i, j: -sp.diff(D, X[i], X[j]).subs(z)
    TT = sp.simplify(sum(dd(i, j)**2 for i in range(4) for j in range(4))/2*t**8)
    two = float(TT)/5040*3
    miss = 8*math.pi*math.sqrt(ex)*LP2
    return abs(var/ex-1) < 1e-6 and abs(two/ex
        -1) < 1e-9, f'{math.sqrt(var):.5f}; <TT>t^8 = {TT}; bend off by {miss:.1e} m^-2 over a metre'

def s16(m=False):
    """Against s01: with two quantum things, plain B may learn how far apart they are and still keep the whole push
    in every run.
       Their energy isn't kept, though. So 'where' inside the matter needs the energy form (or one light cone, patch
       by patch)."""
    n = 5; w = np.exp(2j*np.pi*np.arange(n)/n); F = np.exp(2j*np.pi*np.outer(range(n), range(n))/n)/math.sqrt(n)
    P1 = F@np.diag(w)@F.conj().T; T = np.kron(P1, P1); hop = np.roll(np.eye(n), 1, 0); hop = -(hop+hop.T); I = np.eye(n)
    H = np.kron(hop, I)+np.kron(I, hop); pr = []
    for r in range(n): pr.append(np.diag([1.0 if ((a-b) % n if not m else a) == r else 0.0 for a in range(n) for b
        in range(n)]))
    push = max(np.abs(sum(q@np.linalg.matrix_power(T, k)@q for q in pr)-np.linalg.matrix_power(T,
        k)).max() for k in range(1, n))
    en = np.abs(sum(q@H@q for q in pr)-H).max()
    return push < 1e-10 and en > 0.5, f'push kept to {push:.0e}; energy off by {en:.1f} hops'

CH = [s01, s02, s03, s04, s05, s06, s07, s08, s09, s10, s11, s12, s13, s14, s15, s16]
def run(mut):
    bad = 0; t0 = time.time()
    for f in CH:
        try: ok, msg = f(mut)
        except Exception as e: ok, msg = False, f'{type(e).__name__}: {e}'
        good = ok != mut; bad += not good
        print(('ok  ' if good else 'BAD ')+f.__name__,
            ('broken copy caught' if not ok else 'BROKEN COPY PASSED') if mut else msg)
    print(f'{len(CH)-bad} of {len(CH)}; {time.time()-t0:.1f} s'); return bad
if __name__ == '__main__':
    if '--mutants' in sys.argv: sys.exit(run(True) > 0)
    sys.exit(run(False) > 0)
