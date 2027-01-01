#!/usr/bin/env python3.11
"""Second reader's own sums for the three pages of item 1051 (makers, state at birth, one object).
--selftest, --mutants, or nothing: the numbers.  --tables: the amounts of the list of demands.
One arrangement held fixed for each sum. Pairs: l = 0.667 nm, an example; 10.607 um. 1.4e28 bits.
h01 size, two roads            h02 which face can send to which  h03 grain by grain: how near, how quick
h04 many grains, two laws      h05 long hole: when it swells     h06 its halves: room, pairs, bill
h07 free ends run in           h08 one fall brings N^(3/4)       h09 fed by halves, three parts counted
h10 odds: field, heat          h11 space's kind in five ways     h12 two skies by one long hole
h13 life of ours, not of 2.5e28  h14 two bodies, least weight    h15 cold lump, bells
h16 whole states that part     h17 a side closed by itself       h18 spin and room
h19 which pieces keep lines"""
import math as m, os, sys
for k in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"): os.environ.setdefault(k, "1")
import numpy as np
G, c, hb, e = 6.6743e-11, 2.99792458e8, 1.054571817e-34, 1.602176634e-19
pi, ln2, GeV = m.pi, m.log(2), 1e9*e
ELL, NB = (0.667e-9, 10.607e-6), 1.4e28
K0 = dict(quarter=4.0, mass=3*pi/8, sign=1, barrier=1.0, lj=4.0, ode=8.0, string=4*pi, bead=2*pi**2, pull=0.5, heap=0.75,
          glow=2.0, hot=2*pi, chi=2, lifep=4/3, trap=0.5, bell=0.5, rest=True, closed=True, spin=1.0, neck=1)
K = dict(K0)
def near(a, b, t=.01): return abs(a/b-1) <= t
def hole(l, N=NB):
    G5 = G*l; r = (K['quarter']*N*ln2*G5*hb/(c**3*2*pi**2))**(1/3); M = K['mass']*r*r*c*c/G5
    return r, M, M*c*c
def h01():
    a = [hole(l) for l in ELL]
    law = all(near(4*pi/3*E*r/(hb*c), NB*ln2, 1e-9) for r, M, E in a)        # heat law: E = (3/2) T S, T = hc/2pi r
    return law and near(a[0][0], 7.0e-18) and near(a[1][0], 1.76e-16) and near(a[0][2], 1.047e19) and near(a[1][2], 4.16e17), \
        'r %.3g; %.3g m, %.3g; %.3g J, %.4g; %.3g kg' % (a[0][0], a[1][0], a[0][2], a[1][2], a[0][1], a[1][1])
def h02():
    """marks U, V that only grow along any way a body or ray can take. Our black face: U=0, V>0; their white: U=0, V<0"""
    rng = np.random.default_rng(2); bw = wb = ray = 0
    for _ in range(4000):
        p = rng.uniform(-1, 1, 2); q = p+rng.uniform(0, 1, 2)*K['sign']      # two spots, the second later
        if p[1] > 0 > q[1]: bw += 1                                            # from our black side's V to their white side's V
        if p[1] < 0 < q[1]: wb += 1
    gen = [(0, v) for v in (-.5, 0, .5)]; ray = gen[0][1] < gen[2][1]          # the ray that keeps to the face
    film = lambda s: [dict(W='B', B='W')[x] for x in reversed(s)]
    return bw == 0 and wb > 0 and ray and film(list('WB')) == list('WB') and film(list('BW')) == list('BW') and 'BW' != 'WB', \
        'bridge: from their white to our black in %d of 4000 tries, never back; the film run backwards has white first again' % wb
def h03():
    out = True; rng = np.random.default_rng(3)
    for f in (.5, .999, 1.001, 2.):                                            # cold grain let go far off: a wall or none
        x = np.geomspace(1.0000001, 1e5, 200000); V = (1-1/x**2)*(1+(f*K['barrier'])**2/x**2)
        out &= (V.max() <= 1+1e-12) == (f < 1)
    x = np.linspace(1.0001, 20, 400000); b = 1/m.sqrt(((1-1/x**2)/x**2).max())  # a ray: passes if aimed under 2 r
    for _ in range(200):                                                        # free flight: nearest = b vs/v >= b vs/c
        p = rng.normal(size=4); v = rng.normal(size=4); s = rng.uniform(.01, 1); v *= s/np.linalg.norm(v)
        t = -(p@v)/(v@v); d = np.linalg.norm(p+t*v); R = np.linalg.norm(p); side = m.sqrt(max(0, v@v-(p@v/R)**2))
        out &= abs(d-R*side/s) < 1e-9 and d >= R*side-1e-12
    x = np.geomspace(1.0000001, 1e5, 200000)                                    # a thread: round its line the wall is that of four directions
    out &= all((((1-1/x)*(1+(f*2)**2/x**2)).max() <= 1+1e-12) == (f < 1) for f in (.99, 1.01))
    a = [hole(l)[0]*c for l in ELL]
    return out and near(b, 2, 1e-4) and near(a[0], 2.1e-9) and near(a[1], 5.28e-8), \
        'cold grain: caught just if b*vs < r c (round a thread 2 r0 c); ray: if b < %.3f r; r c = %.3g; %.3g m2/s' % (b, a[0], a[1])
def h04():
    """I'' = 4 E for many grains that pull as 1/R^2 (five directions), not for 1/R (four): so weight of motion against pull decides"""
    rng = np.random.default_rng(4); res = []
    for pw in (2, 1):
        X = rng.normal(size=(7, 3)); V = rng.normal(size=(7, 3))*.3
        def acc(X):
            D = X[:, None]-X[None]; R = np.sqrt((D**2).sum(2))+np.eye(7); w = pw/R**(pw+2)*(1-np.eye(7)); return -(D*w[:, :, None]).sum(1)
        R = np.sqrt(((X[:, None]-X[None])**2).sum(2))+np.eye(7)
        E = .5*(V**2).sum()-(((1-np.eye(7))/R**pw).sum())/2; Ipp = 2*(V**2).sum()+2*(X*acc(X)).sum()
        res.append(Ipp/(K['lj']*E))
    return near(res[0], 1, 1e-9) and abs(res[1]-1) > .05, 'second slope of spread over 4 E: %.6f in five directions, %.3f in four' % tuple(res)
def kcrit():
    from scipy.integrate import solve_ivp
    from scipy.optimize import brentq
    def go(k, R=18.):
        f = lambda s, y, p, d: [y[1]*d(s), ((2*k*k*p(s)**3-3*k*k*p(s)**2+K['ode'])*y[0]+(-8*p(s)**2+22*p(s)-12)*y[1])/(p(s)*(2*p(s)-3)*(p(s)-1))*d(s)]
        h = 1e-4; b1 = (k*k-8)/2; rad = (1-h)/2; mid = (3+h)/2
        y = solve_ivp(f, (0, 1), np.array([1+b1*h, b1], complex), args=(lambda s: mid-rad*np.exp(-1j*pi*s), lambda s: 1j*pi*rad*np.exp(-1j*pi*s)),
                      rtol=1e-9, atol=1e-11).y[:, -1]
        y = solve_ivp(f, (2, R), y, args=(lambda s: s, lambda s: 1.), rtol=1e-9, atol=1e-11).y[:, -1]
        return (y[1]+k*y[0]).real*m.exp(-k*R)
    return brentq(go, .7, 1.1, xtol=1e-6)
def h05():
    k = kcrit(); return near(k, .8762, .002), 'a long even hole swells if a swell is longer than %.3f of its own radii (k = %.4f)' % (2*pi/k, k)
def bead(x):
    """a stretch x r0 of a long hole gathers into one round hole: its radius over r0, and room over the stretch's"""
    b = m.sqrt(4*x/(3*pi)); return b, K['bead']*b**3/(K['string']*x)
def h06():
    eq = [x for x in np.linspace(4, 7, 30001) if bead(x)[1] >= 1][0]; rows = []
    for x in (7.171, 10.76, 14.34):
        b, g = bead(x); p = 1/g; need = 2/(1+p); rows.append((2*x, p, need, 2*need**(2/3), 2*need**(2/3)+need**(-1/3)/3, 2*x/b))
    ok = near(eq, 5.30, .002) and near(rows[0][1], .86, .005) and near(rows[0][2], 1.075, .003) and near(rows[2][1], .608, .005)
    return ok, 'face alike at %.2f r0 a half; ' % eq + '; '.join('whole %.1f r0 (%.1f r): pairs %.2f of a half\'s room, room asked %.3f N, holes %.2f E, all %.2f E' % (L, Lr, p, n, E2, al) for L, p, n, E2, al, Lr in rows)
def h07():
    """a free end is drawn in by half the weight a length; the lump it sweeps up runs at sqrt(pull) of light's pace"""
    v = m.sqrt(K['pull']); dt = 1e-3; M = x = 1e-6; P = t = 0.0
    while x < 7.17: P += K['pull']*dt; u = P/M; x += u*dt; M += u*dt; t += dt
    meet = 7.17/v
    return near(t, meet, .02) and near(v, .7071, 1e-3) and meet < 12 < 116, 'ends of a hole 14.3 r0 long meet after %.1f beats of its own; a swell takes 12 to grow by e, an even one 116 to part' % t
def heap(g, l=ELL[0]):
    r, M, E = hole(l); V = 4*pi/3*r**3; T = (30*E*(hb*c)**3/(pi**2*g*V))**.25; return 4/3*E/T/ln2
def h08():
    f = heap(2)/NB, heap(106.75)/NB; law = m.log(heap(2)/NB/(.643*NB**(K['heap']-1)))
    mu = (NB/8)**.25                                                            # cold: steps (w m v/hb)^3 against grains N/mu: both alike at N^(3/4)
    return near(f[0], 5.9e-8) and near(f[1], 1.6e-7) and abs(law) < .01 and near(f[1], heap(106.75, ELL[1])/NB, 1e-6), \
        'one fall, hot or cold: %.1e N of light, %.1e N of every known kind; steps and grains balance at %.0e a side' % (f[0], f[1], mu)
def h09():
    """halves x times as warm as the hole, along lines; n, hole and glow are one whole: what two of them hold together"""
    out = []
    for x in (1.1, 2., 3., 5.):
        Pin, Gl, R = K['glow']*x, K['glow'], x*x-1; H = min(R, Pin+Gl)
        most = (Pin+H-Gl)/2/R; sure = (Pin-Gl)/R; out.append((x, sure, most))
    w = (3+1.1)/(2*2.1)
    return near(out[0][1], 2/2.1, 1e-9) and near(out[0][2], w, 1e-9) and near(out[2][2], .75, 1e-9) and near(out[3][2], 10/24, 1e-9) \
        and all(s <= t+1e-12 for _, s, t in out), 'pairs over room, surely and at most: ' + ', '.join('x %.1f: %.2f, %.2f' % o for o in out)
def h10():
    r, M, E = hole(ELL[0]); S = NB*ln2; P = 43000; h = 2*pi*hb
    B = P*h/e/(4*pi*r*r); F = P*h/e*B/(4e-7*pi); x = pi*E*E/(hb*c*F); top = pi*E*r/(hb*c)/S; heat = E*K['hot']*r/(hb*c)/S-1
    bulk = pi*E*ELL[0]/(hb*c)
    return near(x, 2.7e44, .03) and near(top, .75, 1e-9) and near(heat, .5, 1e-9) and near(2*E/F, .51, .02), \
        'field with the fewest lines: e^-%.1e, ends %.2f m apart; hardest pull that fits: %.2f of the room; by the bulk\'s bend alone e^-%.1e; heat: %.2f of the room' % (x, 2*E/F, top, bulk, heat)
def h11():
    """counts of corners less edges and so on: a ball's skin of four ways 2, a handle S1 x S3 0, joined a + b - 2"""
    sky = K['chi']; handle = 0; joined = sky+handle-2
    return joined == 0 and joined != sky and joined+2 == sky, 'five ways: a sky counts %d, with one way through %d: no smooth shape joins them, loops in time or not, without a piece left over' % (sky, joined)
def h12():
    v = []
    for l in ELL:
        r = hole(l)[0]; d = .5*l*ln2; v.append((4/(3*pi)*d/r, d/(7.171*r/bead(7.171)[0])))
    near_ = 14.34/bead(7.171)[0]
    return near(v[0][0], 1.4e7, .02) and near(v[1][0], 8.9e9, .02) and near(near_, 8.2, .01), \
        'two ends and no chain: places at most %.1f r apart. At half our gravity a hole as wide as ours would weigh %.1e; %.1e E' % (near_, v[0][0], v[1][0])
def h13():
    f = (1.4/2.5)**K['lifep']; t = 276*f, 11880*f; P = [hole(l)[2]/(2*x) for l, x in zip(ELL, t)]
    return near(t[0], 127) and near(t[1], 5480, .02) and near(P[0], 4.1e16, .02) and near(P[1], 3.8e13, .02), \
        'ours of 1.4e28 bits lives %.0f; %.0f s let alone, and glows %.1e; %.1e W' % (t[0], t[1], P[0], P[1])
def h14():
    Om = lambda n: 2*pi**((n+1)/2)/m.gamma((n+1)/2)
    f = [K['trap']*((D-2)*Om(D-2)/(2*Om(D-3)))**(1/(D-2)) for D in (4, 5)]
    return near(f[0], .7071, 1e-3) and near(f[1], .6653, 1e-3), 'head on at least %.3f (four), %.3f (five) of the energy stays: %.2f E is enough' % (f[0], f[1], 1/f[1])
def h15():
    """least weight of a lump of quanta all in one step, pull 1/s^2, on three ways: one bell, and two bells"""
    from scipy.optimize import minimize
    def J(p):
        a = [1., m.exp(p[0])]; w = [1., p[1]]
        q = [(w[i]*w[j]*(pi/(a[i]+a[j]))**1.5, a[i]+a[j], 6*a[i]*a[j]/(a[i]+a[j])) for i in (0, 1) for j in (0, 1)]
        n = sum(x for x, _, _ in q); T = sum(x*z for x, _, z in q)
        W = sum(x*X*2*y*Y/(y+Y) for x, y, _ in q for X, Y, _ in q); return T*n/W
    one = 3/8/(K['bell']/2*4/(3*pi)); two = min(minimize(J, [s, .5], method='Nelder-Mead').fun for s in (-1.2, 1.2))*3*pi/4
    return near(one, 9*pi/8, 1e-9) and near(two, 3.38, .01) and two < one, 'M m^2 G l/hb^2: one bell %.3f, two %.3f (the page: 3.36)' % (one, two)
def ent(p): p = p[p > 1e-15]; return float(-(p*np.log2(p)).sum())
def h16():
    rng = np.random.default_rng(16); out = []
    for a, b in ((6, 6), (4, 8)):
        v = rng.normal(size=(2**a, 2**b))+1j*rng.normal(size=(2**a, 2**b)) if K['rest'] else np.outer(rng.normal(size=2**a), rng.normal(size=2**b))
        v = v/np.linalg.norm(v); out.append(ent(np.linalg.svd(v, compute_uv=False)**2))
    return abs(out[0]-(6-.72)) < .05 and abs(out[1]-(4-.045)) < .03, 'stirred halves of 6 and 6 bits: %.2f pairs; 4 and 8: %.2f. Counted in the long hole\'s room' % tuple(out)
def h17():
    """our side and hole by themselves without loss: n's state never moves. All readable here, n may still hold a copy of a plain list"""
    rng = np.random.default_rng(17)
    U = lambda d: np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]
    psi = rng.normal(size=(8, 4))+0j; psi /= np.linalg.norm(psi); r0 = psi.T@psi.conj(); w = 0
    for _ in range(6):
        p = U(8)@psi if K['closed'] else (U(32)@psi.reshape(-1)).reshape(8, 4); w = max(w, abs(p.T@p.conj()-r0).max())
    copies = [(s, s) for s in range(2)]                                          # a plain bit written twice: both sides tell it
    return w < 1e-12 and copies[0][1] != copies[1][1], 'n\'s state moves by %.0e at most' % w
def h18():
    """five directions, turning about one axle: room goes as sqrt(1 - j^2), j over the most; one part in a hundred"""
    j = m.sqrt(1-.99**2); most = 2/3*K['spin']
    return near(j, .141, .01) and near(j*most, .094, .01), 'to lose 1 in 100 of its room the hole may turn with %.2f of the most, %.3f M r c' % (j, j*most)
def h19():
    """lines along a long hole: a piece between two necks keeps what came in by its sides, the rest ran through"""
    rng = np.random.default_rng(19); ok = True
    for _ in range(50):
        side = rng.integers(0, 9, 6); through = np.cumsum(side)                # what runs through the neck after each piece
        net = [through[0]]+[through[i]-through[i-1] for i in range(1, 6)]; ok &= list(net) == list(side)
    even = [7-7*K['neck'] for _ in range(4)]; ends = [7, 0, 0, -7]              # even ring or endless thread; a straight one fed at its ends
    return ok and not any(even) and sum(ends) == 0 and ends[0] == 7, 'beads of an even ring or endless thread: net nought each; only the two with an end keep N, -N'
CH = [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19]
MUT = [('quarter', 2., h01), ('mass', pi/4, h01), ('sign', -1, h02), ('barrier', 1.1, h03), ('lj', 2., h04), ('ode', 6., h05), ('string', 8*pi, h06),
       ('bead', pi**2, h06), ('pull', 1., h07), ('heap', .8, h08), ('glow', 1., h09), ('hot', 4*pi, h10), ('chi', 0, h11), ('quarter', 2., h12),
       ('lifep', 2., h13), ('trap', 1., h14), ('bell', 1., h15), ('rest', False, h16), ('closed', False, h17), ('spin', 1.5, h18), ('neck', 0, h19)]
def tables():
    for nm, n in (('(i) room N', 1.), ('(ii) room 2.001 N', 2.001), ('(iii) each of two, 0.86 tied', 1.075), ('(iii) each of two, 0.61 tied', 1.244)):
        print(nm)
        for l in ELL:
            r, M, E = hole(l, n*NB); k = 2 if 'two' in nm else 1; b, _ = bead(7.171 if '0.86' in nm else 14.34); E1 = hole(l)[2]
            print('   l %.4g: r %.3g m, each %.4g J, all holes %.3g J = %.2f E, flash %.3g J, README %.2g J, thread %.2g m wide %.2g m long, two beats %.2g s, r c %.2g m2/s, hb c/r %.3g GeV'
                  % (l, r, E, k*E, k*E/E1, 1.01*k*E, E1/3*n**(-1/3), r/b, 2*r/b*(7.171 if '0.86' in nm else 14.34), 2*r/c, r*c, hb*c/r/GeV))
if __name__ == '__main__':
    if '--tables' in sys.argv: tables(); sys.exit(0)
    if '--mutants' in sys.argv:
        n = 0
        for k, v, f in MUT:
            K.update(K0); K[k] = v
            try: ok = f()[0]
            except Exception: ok = False
            n += not ok; print('caught' if not ok else 'MISSED', f.__name__, k, v)
        print(n, 'of', len(MUT), 'broken copies caught'); sys.exit(n != len(MUT))
    bad = 0
    for f in CH: ok, s = f(); bad += not ok; print('ok  ' if ok else 'FAIL', f.__name__, s)
    print(len(CH)-bad, 'of', len(CH), 'hold'); sys.exit(bad > 0)
