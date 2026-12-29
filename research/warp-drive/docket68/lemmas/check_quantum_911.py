#!/usr/bin/env python3
"""Second reader's own sums for items 910, 911 to 913 (written before the pages' scripts were opened).
   --selftest: every check; --mutants: every broken copy must fail; --words FILE...: old words stand once."""
import sys, math, itertools, random
from fractions import Fraction as Fr
import numpy as np

HB, G, C, KB, QE, E0 = 1.054571817e-34, 6.67430e-11, 2.99792458e8, 1.380649e-23, 1.602176634e-19, 8.8541878128e-12
NA, U = 6.02214076e23, 1.66053907e-27
LP = math.sqrt(HB*G/C**3)

# ---------- own algebra: polynomials in q,p (one pair) and Q,P (other pair), normal order q..p.. Q..P.. ----------
# element: dict {(i,j,k,l): complex-free coefficient as (re, im) Fractions via Python complex of Fractions is not
# there -> pair}
def cadd(a, b): return (a[0]+b[0], a[1]+b[1])
def cmul(a, b): return (a[0]*b[0]-a[1]*b[1], a[0]*b[1]+a[1]*b[0])
def padd(x, y, s=1):
    r = dict(x)
    for k, v in y.items():
        w = cadd(r.get(k, (Fr(0), Fr(0))), (s*v[0], s*v[1]))
        if w == (0, 0): r.pop(k, None)
        else: r[k] = w
    return r
def pscal(x, c):
    c = c if isinstance(c, tuple) else (Fr(c), Fr(0))
    return {k: cmul(v, c) for k, v in x.items() if cmul(v, c) != (0, 0)}
def reorder(j, i2, h):
    """p^j q^i2 = sum_s C(j,s) C(i2,s) s! (-i h)^s q^(i2-s) p^(j-s)"""
    out = []
    for s in range(min(j, i2)+1):
        c = Fr(math.comb(j, s)*math.comb(i2, s)*math.factorial(s))*Fr(h)**s
        ph = [(1, 0), (0, -1), (-1, 0), (0, 1)][s % 4]
        out.append((i2-s, j-s, (c*ph[0], c*ph[1])))
    return out
def pmul(x, y, ha, hb):
    r = {}
    for (i, j, k, l), v in x.items():
        for (i2, j2, k2, l2), w in y.items():
            vw = cmul(v, w)
            for a, b, c1 in reorder(j, i2, ha):
                for c, d, c2 in reorder(l, k2, hb):
                    key = (i+a, b+j2, k+c, d+l2)
                    t = cadd(r.get(key, (Fr(0), Fr(0))), cmul(vw, cmul(c1, c2)))
                    if t == (0, 0): r.pop(key, None)
                    else: r[key] = t
    return r
def comm(x, y, ha, hb): return padd(pmul(x, y, ha, hb), pmul(y, x, ha, hb), -1)
ONE = (Fr(1), Fr(0))
q, p, Qb, Pb = ({(1, 0, 0, 0): ONE}, {(0, 1, 0, 0): ONE}, {(0, 0, 1, 0): ONE}, {(0, 0, 0, 1): ONE})
def dpart(x, n):
    r = {}
    for k, v in x.items():
        if k[n]:
            kk = list(k); kk[n] -= 1; r[tuple(kk)] = (v[0]*k[n], v[1]*k[n])
    return r

def c01(m=False):
    """T1: [P, p] grows by i (g1 hB - g2 hA) d2V/dQdq, any tie of places."""
    rnd = random.Random(1)
    for _ in range(12):
        V = {(rnd.randint(1, 4), 0, rnd.randint(1, 4), 0): (Fr(rnd.randint(-9, 9)), Fr(0)) for _ in range(4)}
        ha, hb, g1, g2 = (Fr(rnd.randint(1, 9), 7) for _ in range(4))
        pd, Pd = pscal(dpart(V, 0), -g1), pscal(dpart(V, 2), -g2)
        lhs = padd(comm(Pd, p, ha, hb), comm(Pb, pd, ha, hb))
        c = (g1*hb-g2*ha) if not m else (g1*ha-g2*hb)
        rhs = pscal(dpart(dpart(V, 0), 2), (Fr(0), c))
        if padd(lhs, rhs, -1): return False, 'differs'
    return True, 'exact, 12 random ties'

# time derivative by Leibniz on words: law qdot=p/m, pdot=-V'(q)Q g, Qdot=P/M, Pdot=-g F(q); start: B plain
def deriv(x, law, ha, hb):
    """Leibniz on normal-ordered words; every word is rebuilt as a product of letters."""
    gens = [q, p, Qb, Pb]; r = {}
    for k, v in x.items():
        word = [g for n in range(4) for g in [n]*k[n]]
        for pos in range(len(word)):
            t = {(0, 0, 0, 0): v}
            for z, n in enumerate(word): t = pmul(t, law[n] if z == pos else gens[n], ha, hb)
            r = padd(r, t)
    return r

def c02(m=False):
    """Without 'two stay two': a plain B at the start still doesn't stay plain. Places at two times:
       [Q(t), Q(t')] = i h g^2 F'(q)^2/(12 m M^2) (t^2 t'^3 - t^3 t'^2) + ..., for any F. (F = q, q^2, q + q^3)"""
    ha, hb, g, mm, M = Fr(3, 5), Fr(0), Fr(2, 3), Fr(7, 4), Fr(5, 2)
    for F in ({(1, 0, 0, 0): ONE}, {(2, 0, 0, 0): ONE}, {(1, 0, 0, 0): ONE, (3, 0, 0, 0): ONE}):
        dF = dpart(F, 0)
        law = [pscal(p, 1/mm), pscal(pmul(dF, Qb, ha, hb), -g), pscal(Pb, 1/M), pscal(F, -g)]
        D = [Qb]
        for _ in range(4): D.append(deriv(D[-1], law, ha, hb))
        for a, b in ((0, 1), (0, 2), (0, 3), (1, 2), (1, 3)):
            if comm(D[a], D[b], ha, hb): return False, 'lower order not nought'
        got = comm(D[2], D[3], ha, hb)
        want = pscal(pmul(dF, dF, ha, hb), (Fr(0), ha*g*g/(mm*M*M)*(1 if not m else 2)))
        if padd(got, want, -1): return False, 'differs'
    return True, 'plain start, quantum afterwards: exact, three ties'

def c03(m=False):
    """'Plain' must be said of places at all times: with a hidden partner lam ([P, lam]=ih) A pushes B by products alone,
       [Q,P]=0 at every moment, yet Q at two times doesn't go together (5th derivative)."""
    # letters: q,p,Q,P,lQ,lP as 6 numbers in a linear law; brackets by matrix. H = p^2/2m + P lQ/M - g q lP + g...
    # linear tie
    mm, M, g = 1.3, 0.7, 0.9
    A = np.zeros((6, 6))                       # order q,p,Q,P,lQ,lP
    A[0, 1] = 1/mm; A[1, 5] = g                # pdot = +g lP (from -g q lP)
    A[2, 3] = 1/M; A[3, 0] = -g; A[5, 4] = -1/M   # Pdot=-g q ; lPdot = -lQ/M ; lQdot = 0
    W = np.zeros((6, 6)); W[0, 1] = 1; W[2, 4] = 1; W[3, 5] = 1; W = W-W.T
    if np.abs(A@W+W@A.T).max() > 1e-12: return False, 'not a law of products'
    if m: A[1, 5] = 0
    from scipy.linalg import expm
    T = [0.0, 0.8, 1.7, 2.9]; Z = [expm(A*t) for t in T]
    same = max(abs((z@W@z.T)[2, 3]) for z in Z)
    two = max(abs((Z[i]@W@Z[j].T)[2, 2]) for i in range(4) for j in range(4))
    return (same < 1e-9 and two > 1e-3), f'one moment {same:.0e}, two moments {two:.3f}'

# ---------- jitter: linear laws. N = jitter matrix; allowed if N + i/2 (A W + W A^T) >= 0 for the wanted W ----------
def allowed(N, A, W, tol=1e-12):
    return np.linalg.eigvalsh(N+0.5j*HBAR*(A@W+W@A.T)).min() > -tol
HBAR = 1.0
def tie_law(kap, m1, m2, k1=0., k2=0.):
    """q,p,Q,P: H = p^2/2m1 + P^2/2m2 + k1 q^2/2 + k2 Q^2/2 - kap (q-Q)^2/2"""
    A = np.zeros((4, 4)); A[0, 1] = 1/m1; A[2, 3] = 1/m2
    A[1, 0] = -k1+kap; A[1, 2] = -kap; A[3, 2] = -k2+kap; A[3, 0] = -kap
    H = np.diag([k1-kap, 1/m1, k2-kap, 1/m2]).astype(float); H[0, 2] = H[2, 0] = kap
    return A, H
def om(a, b):
    W = np.zeros((4, 4)); W[0, 1] = a; W[1, 0] = -a; W[2, 3] = b; W[3, 2] = -b; return W

def c04(m=False):
    """Floors: B plain: sqrt(Np NP) >= h k/2; two quantum things kept unshared: >= h k."""
    kap = 1.7; A, H = tie_law(kap, 1.1, 0.6)
    ok = True
    for r in (0.3, 1.0, 5.0):
        for W, f in ((om(1, 0), 0.5), (om(1, -1), 1.0)):
            if m: f *= 0.9
            for s, want in ((1.001, True), (0.999, False)):
                N = np.diag([0, f*kap*r*s, 0, f*kap/r*s]); ok &= (allowed(N, A, W) == want)
    return ok, 'floors h k/2 and h k, at any split'

def c05(m=False):
    """T4 fails for a pull that curves down: floor of push jitter + jitter of place, h/m each, keeps the mean energy
       of every start (rate = tr(N Hess)/2 = 0 and A kept), and no sharing is made."""
    kap, m1, m2 = 0.8, 1.3, 0.45; A, H = tie_law(kap, m1, m2)
    N = np.diag([1/m1, kap, 1/m2, kap]) if not m else np.diag([0, kap, 0, kap])
    ok = allowed(N, A, om(1, -1)) and allowed(N, A, om(1, 0)) and abs(np.trace(N@H)) < 1e-12
    # and for swings (all curves up) it can't: rate > 0 for every allowed N
    A2, H2 = tie_law(-kap, m1, m2, 1.0, 1.0)
    ok &= np.linalg.eigvalsh(H2).min() > 0
    return ok, f'mean energy rate {np.trace(N@H)/2:.1e}; heat of the pushes alone {kap*(1/m1+1/m2)/2:.3f}'

def c06(m=False):
    """Exact energy: any chances-whole linear map (box of A x plain labels) that keeps H and H^2 gives a mean of any
       B-label which goes together with H. Random maps built to keep H exactly; control: a map that keeps only the
       mean."""
    rng = np.random.default_rng(3); dA, nB = 3, 4
    # H = sum_z h_z (x) |z><z| ; energies chosen from one ladder so that hops between labels can hand over exact amounts
    U_ = []; hs = []
    for z in range(nB):
        X = rng.normal(size=(dA, dA))+1j*rng.normal(size=(dA, dA)); Q_, _ = np.linalg.qr(X)
        U_.append(Q_); hs.append(Q_@np.diag([0., 1., 2.])@Q_.conj().T)
    # Kraus K_{z' z}: sum over exact-energy transitions; Heisenberg map: Phi(X)_z = sum_z' K^* X_z' K
    P = [[np.outer(U_[z][:, e], U_[z][:, e].conj()) for e in range(3)] for z in range(nB)]
    Ks = []
    for z in range(nB):
        lst = []
        for z2 in range(nB):
            for _ in range(2):
                K = sum((rng.normal()+1j*rng.normal())*np.outer(U_[z2][:, e], U_[z][:, e].conj()) for e in range(3))
                if m: K = K+0.3*(rng.normal(size=(dA, dA)))
                lst.append((z2, K))
        S = sum(K.conj().T@K for _, K in lst); w, v = np.linalg.eigh(S); R = v@np.diag(w**-.5)@v.conj().T
        Ks.append([(z2, K@R) for z2, K in lst])
    Phi = lambda X: [sum(K.conj().T@X[z2]@K for z2, K in Ks[z]) for z in range(nB)]
    I = np.eye(dA); keep1 = max(np.abs(a-b).max() for a, b in zip(Phi(hs), hs))
    keep2 = max(np.abs(a-b@b).max() for a, b in zip(Phi([h@h for h in hs]), hs))
    lab = [z*I for z in range(nB)]; out = Phi(lab)
    cm = max(np.abs(o@h-h@o).max() for o, h in zip(out, hs)); moved = max(np.abs(o-l).max() for o, l in zip(out, lab))
    dep = max(np.ptp(np.linalg.eigvalsh(o)) for o in out)
    return (keep1 < 1e-9 and keep2 < 1e-9 and cm < 1e-9 and dep >
        1e-2), f'[H, mean label] {cm:.0e}; label does learn of A (spread {dep:.2f})'

def c07(m=False):
    """The amount behind it: |<[H, push on B]>|^2 <= 4 D(H,H) D(P,P) gives back the floor Np NP >= (h k/2)^2:
       with only kicks on p, D(H,H) = v^2 Np, [H, L(P)] = i h v k."""
    kap, v = 0.8, 1.9; NP = 0.37
    Np_least = (HBAR*v*kap)**2/(4*v*v*NP) if not m else (HBAR*v*kap)**2/(2*v*v*NP)
    return abs(Np_least*NP-(HBAR*kap/2)**2) < 1e-12, 'floor again'

def c08(m=False):
    """Lines: F whole and at rest in number, a plain shape x pushed by F^2 V'(x)/2: a sum over n of plain laws.
    Energy exact
       in every run, B plain, no jitter seen, and l steps. (A law kept apart by n; the push goes together with H.)"""
    def run(n, dt=1e-3, T=6.0):
        x, v = 1.0, 0.0; V = lambda x: 1/x**2; dV = lambda x: -2/x**3; E = lambda: v*v/2+n*n*V(x)/2+x*x/2
        e0 = E()
        for _ in range(int(T/dt)):
            v -= dt/2*(n*n*dV(x)/2+x); x += dt*v; v -= dt/2*(n*n*dV(x)/2+x)
        return x, abs(E()-e0)/e0
    rest = [(n*n)**0.25 for n in (1, 2, 3, 4)]            # shape at which pull and lines balance: x^4 = n^2
    ok = max(run(n)[1] for n in (1, 2, 3)) < 1e-4
    steps = np.diff(rest)
    if m: steps = steps*0
    # jitter on the angle alone: decay of |n><n'| only; N on (x,v) nought
    return ok and steps.min() > 0.1, 'l at rest: '+', '.join(f'{r:.3f}' for r in
        rest)+' for 1..4 lines; gravity plain, no jitter'

def c09(m=False):
    """The split: gravity's jitter k x least, blur 1/k x least; both kick, so both make X-rays: total (k + 1/k)/2 >= 1.
       Grain from which it opens, if X-rays shut everything finer than 4.5e-10 m at k = 1 and go as grain^-3."""
    X = 4.5e-10; best = 1e9
    for k in np.logspace(-14, 14, 2801):
        tot = (k+1/k)/2 if not m else k/2
        best = min(best, X*tot**(1/3))
    return abs(best/X-1) < 1e-3, f'opens at {best:.2e} m for the kindest split'

def c10(m=False):
    """X-rays by own rough sum (READ formula, 2610.35608 eq. 3; xenon, nucleus together, electrons one by one)."""
    Na = 1e6/131.293*NA; Z = 54
    r = lambda R: 2/3*G*QE**2*(Z*Z+Z)*Na/(math.pi**1.5*E0*C**3*R**3)*3.156e7/20   # per tonne, year, keV at 20 keV
    a = r(4.5e-10 if not m else 4.5e-9); lone = r(5.5e-14)
    return 1 < a/16 < 40 and lone > 1e12, f'{a:.0f} a tonne-year-keV at 4.5e-10 m against some 16 seen ' \
        f'(recalled); at 5.5e-14 m {lone:.0e}'

def c11(m=False):
    """Pathfinder: least jitter of two gold-platinum cubes, one-sided, against 1.74 fm/s2 a root Hz."""
    M, L, d = 1.928, 0.046, 0.376
    S = 2*(2*HB*4*math.pi/3*G/L**3)+8*HB*G/d**3 if not m else 2*HB*G/L**3
    a = math.sqrt(S); f = 1.74e-15/a
    return 4.8e4 < f < 5.5e4, f'least {a:.2e}, too loud {f:.2e} times ({f*f:.1e} in energy)'

def c12(m=False):
    """'84 in 100' hangs on where one starts counting."""
    top, op = 4e-5, 4.5e-10; out = []
    for lo in (LP, 1e-15, 1e-13):
        out.append(math.log10(top/op)/math.log10(top/(lo if not m else LP)))
    t2 = math.log10(1.7e-3/op)/math.log10(1.7e-3/1e-15)
    return out[0] < 0.17 and out[1] > 0.45 and t2 > 0.5, 'open share: '+', '.join(f'{100*o:.0f}' for o in
        out)+f' in 100 from 1.6e-35, 1e-15, 1e-13 m; {100*t2:.0f} with the print top'

def c13(m=False):
    """Heaviest in two places against lightest whose pull was felt."""
    h = 172e3*U; a, b = 7.6e-6/h, 87e-6/h
    if m: a = b
    return abs(a/2.7e16-1) < 0.03 and abs(b/3e17-1) < 0.05, f'{h:.2e} kg; {a:.2e}; with 87 mg {b:.1e}'

def c14(m=False):
    """Field and size in eight. 3/14: the field's own law has no size in it (exact); yet by the energy tie the size's
       rush is read off the field's energy: two energies, two histories of the size."""
    import sympy as sp
    t, k = sp.symbols('t k', positive=True); D = 8
    a, x = sp.Function('a')(t), sp.Function('x')(t); xi = sp.Rational(3, 14) if not m else sp.Rational(1, 6)
    R = (D-1)*(2*a.diff(t, 2)/a+(D-4)*a.diff(t)**2/a**2)/a**2
    f = x*a**(-sp.Rational(D-2, 2))
    L = a**D*(f.diff(t)**2/(2*a**2)-k**2*f**2/(2*a**2)-xi*R*f**2/2)
    # equation for x from L (R holds a'' but x enters without second derivatives)
    e = sp.simplify(sp.diff(L, x)-sp.diff(sp.diff(L, x.diff(t)), t)+x.diff(t, 2)+k**2*x)
    ok = sp.simplify(e) == 0
    def grow(E):                                 
        # own time unit: a'^2 = E a^-(D-2)... in this clock (a^((D-4)/2) a')^2 = E
        u, T, n = 1.0, 0.0, 2000
        for _ in range(n): u += 1.0/n*math.sqrt(E)*u**(-(D-4)/2)
        return u
    s = grow(1.0), grow(2.0)
    return ok and s[1]-s[0] > 0.1, f'no size in the field law; size after one unit: {s[0]:.3f} or {s[1]:.3f} ' \
        f'for energy 1 or 2'

def c15(m=False):
    """One wave in eight directions: 12 of the 28 pairs of ways change, their sum doesn't."""
    rng = np.random.default_rng(5); D = 8; e = rng.normal(size=6); e -= e.mean() if not m else 0
    n = np.zeros(D); n[0], n[7] = (-1.0 if not m else -2.0), 1.0               # k_a: wave along the last way
    h = np.zeros((D, D)); h[range(1, 7), range(1, 7)] = e
    R = lambda a, b, c, d: 0.5*(-1)*(n[b]*n[c]*h[a, d]+n[a]*n[d]*h[b, c]-n[a]*n[c]*h[b, d]-n[b]*n[d]*h[a, c])
    g = np.diag([-1.0]+[1.0]*7)
    pairs = [R(a, b, a, b)*g[a, a]*g[b, b] for a in range(D) for b in range(a)]
    ch = sum(abs(v) > 1e-9 for v in pairs)
    return ch == 12 and abs(sum(pairs)) < 1e-12, f'{ch} of {len(pairs)} change; sum {sum(pairs):.1e}'

def c16(m=False):
    """The count's weak-field step in seven ways of space, straight across a sheet (a crease): skin lost at fixed room
       = weighed bend inside, creases too; any ball, middle on the sheet or not."""
    from scipy.integrate import quad
    from scipy.special import gamma
    d, R = 7, 1.0; vol = lambda n: math.pi**(n/2)/gamma(n/2+1); sph = lambda n: n*vol(n)
    out = []
    for s in (0.0, 0.35, 0.8):
        psi = lambda x: abs(x-s)
        A = quad(lambda x: psi(x)*sph(d-1)*R*(R*R-x*x)**((d-3)/2), -R, R, points=[s])[0]
        V = quad(lambda x: psi(x)*vol(d-1)*(R*R-x*x)**((d-1)/2), -R, R, points=[s])[0]
        left = (d-1)*(A-d/R*V)
        r2 = R*R-s*s                                    # crease: second slope 2 on the disc x = s
        w = quad(lambda r: (r2-r*r)/2*sph(d-1)*r**(d-2), 0, math.sqrt(r2))[0]
        right = (d-1)/R*w*(2 if not m else 1)
        out.append(abs(left-right))
    return max(out) < 1e-9, f'worst miss {max(out):.0e}; then bend = 8 pi G x weight for a count of 1/(4 hbar ' \
        f'G) a unit of skin'

def c17(m=False):
    """The matter side of the same step: the ball's own flow keeps the sheet only if the ball's middle lies on it."""
    flow = lambda t, s, R=1.0: -2*t*s/(2*R)               # part of the flow across the sheet x1 = s, at time t
    on, off = abs(flow(0.3, 0.0)), abs(flow(0.3, 0.4))
    if m: off = on
    return on == 0 and off > 0.1, f'across the sheet: {on} with the middle on it, {off:.2f} off it'

def c18(m=False):
    """Guiding waves, gravity following the thing's real place (no jitter, no mean): two parcels cross. Not
    told apart far
       away: paths can't cross, all turn back. Told apart far away: each goes on. So a far choice shows at once."""
    s0, v, T, n = 1.0, 6.0, 4.0, 4000; dt = T/n; x0 = 12.0
    def pk(x, t, c, u):
        st = s0*(1+1j*t/(2*s0*s0)); y = x-c-u*t
        return (s0/st)**.5*np.exp(-y*y/(4*s0*st)+1j*u*(x-c)-1j*u*u*t/2)
    def dpk(x, t, c, u):
        st = s0*(1+1j*t/(2*s0*s0)); return pk(x, t, c, u)*(-(x-c-u*t)/(2*s0*st)+1j*u)
    rng = np.random.default_rng(2); st = rng.normal(size=60)*s0-x0
    def run(told):
        x = st.copy()
        for i in range(n):
            def vel(x, t):
                a, da = pk(x, t, -x0, v), dpk(x, t, -x0, v)
                if told: return (da/a).imag
                b, db = pk(x, t, x0, -v), dpk(x, t, x0, -v); return ((da+db)/(a+b)).imag
            k = vel(x, i*dt); x = x+dt*vel(x+dt/2*k, (i+.5)*dt)
        return float((x > 0).mean())
    a, b = run(False), run(True if not m else False)
    return a < 0.05 and b > 0.95, f'crossed over: {a:.2f} if nobody looks far away, {b:.2f} if somebody does'

def c19(m=False):
    """SAME's small numbers: price of one full trade between two like swings pi/4 quanta each; least jitter 1
    mm, 10 cm."""
    g, w, mm = 0.01, 1.0, 1.0; T = math.pi*mm*w/g; heat = (HBAR*g/2)/(2*mm)*T/(HBAR*w)
    a = [math.sqrt(2*HB*2*G/r**3) for r in (1e-3, 0.1)]
    if m: a[0] *= 2
    return abs(heat-math.pi/4) < 1e-9 and abs(a[0]/5.3e-18-1) < .03 and abs(a[1]/5.3e-21-1) < .03, \
        f'{heat:.3f}; {a[0]:.1e}, {a[1]:.1e} m/s2 a root Hz'

def c20(m=False):
    """Gravity's own energy tie does the work by itself: bend at a spot = number x weight there. A plain bend
    (one number a run)
       can't equal a weight that is two ways: best miss = the weight's spread; so
       the tie holds up to a jitter, or for the mean."""
    rho = np.diag([0.0, 1.0]); psi = np.array([1, 1])/2**.5
    miss = min(float(psi@((rho-g*np.eye(2))@(rho-g*np.eye(2)))@psi) for g in np.linspace(-1, 2, 3001))
    if m: miss = 0
    return abs(miss-0.25) < 1e-9, f'least miss squared {miss:.2f} (the spread)'

def c21(m=False):
    """The jitter of place that would keep the mean energy (hbar/m a second) is shut by atoms: rubidium kept fringes for
       2 s with 90 light-pushes between its two ways (READ, 2611.38148, V.B: 54 cm, 2.04 s; pushes recalled)."""
    mm, k = 86.9*U, 2*math.pi/780e-9; dp = 90*HB*k
    rate = (HB/mm)*dp**2/(2*HB**2)*(1 if not m else 1e-9); over = rate*2.04/math.log(1/0.28)
    return over > 1e7, f'{rate:.1e} a second: {math.log10(over):.1f} powers too fast'

def c22(m=False):
    """Where the grain opens, by how high the jitter reaches: X-rays, cold copper, slow atoms; nuclei as grains."""
    Gh = G*HB; sp = math.sqrt(math.pi)
    cu = (Gh/(4*sp*1e-11))**(1/3); rb = (Gh*86.9*U/(6*sp*KB*80e-12))**(1/3)*(1 if not m else 0.1)
    nuc = 1.2e-15*23**(1/3); p = 3*math.log10(4.5e-10/nuc)
    return abs(cu/4.6e-12-1) < .03 and abs(rb/4.4e-13-1) < .03 and p > 15, \
        f'copper {cu:.1e}, atoms {rb:.1e} m; nuclei as grains shut by {p:.1f} powers'

CH = [c01, c02, c03, c04, c05, c06, c07, c08, c09, c10, c11, c12, c13, c14, c15, c16, c17, c18, c19, c20, c21, c22]
def words():
    """the word changes: every old one is gone from its page, or stands once"""
    import re, os
    here = os.path.dirname(os.path.abspath(__file__)); bad = tot = 0
    for line in open(os.path.join(here, '..', 'CHECK-QUANTUM-911.md'), encoding='utf-8'):
        mm = re.match(r'\| \*\*In `([^`]+)`:\*\* \|(.*)\|\s*$', line)
        if not mm: continue
        text = ' '.join(open(os.path.join(here, '..', mm.group(1)), encoding='utf-8').read().split())
        for old, new in re.findall(r'«([^«»]*)» → «([^«»]*)»', mm.group(2)):
            old = ' '.join(old.replace('¦', '|').replace('⏎', ' ').split()); tot += 1
            if text.count(old) > 1: bad += 1; print('  ', mm.group(1), text.count(old), 'times:', old[:90])
    print(f'{tot} changes, {bad} bad'); return bad

if __name__ == '__main__':
    a = sys.argv[1:] or ['--selftest']
    if a[0] == '--words': sys.exit(1 if words() else 0)
    mut = a[0] == '--mutants'; n = 0
    for f in CH:
        ok, s = f(True) if mut else f()
        good = (not ok) if mut else bool(ok); n += good
        print(('ok  ' if good else 'BAD ')+f.__name__, ('caught' if mut and good else s))
    print(f'{n} of {len(CH)}'+(' broken copies caught' if mut else ' hold')); sys.exit(0 if n == len(CH) else 1)
