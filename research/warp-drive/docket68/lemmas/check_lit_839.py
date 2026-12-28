"""check_lit_839.py -- item 839, second reader of LIT-839.md.  Own code, stdlib only; nothing imported from
sums_839.py.  Closed spheres are worked by another road (the room's own energy curve, not the paper's two equations).
Computed: S1 to S12 below.  Read: the equations of 0904.3106, 2105.06434, hep-th/0006251, hep-th/0406158, and the
record's lines (S12).  Assumed: Einstein's law, thin sheets where said.
Run: python3 -I check_lit_839.py [--selftest | --mutants]        Units: the bulk's gravity 1, c = 1."""
import math, os, sys

MUT = 0
H = os.path.dirname(os.path.abspath(__file__))
D = os.path.dirname(H) + os.sep
LS = (0.667e-9, 10.607e-6)
AS = ((9e-27, 3e-26), (2e-25, 8e-25))
near = lambda a, b, t=1e-6: abs(a - b) <= t*max(1.0, abs(a), abs(b))


def bis(f, a, b, n=200):
    fa = f(a)
    for _ in range(n):
        m = (a + b)/2
        if (f(m) > 0) == (fa > 0): a = m
        else: b = m
    return (a + b)/2


# ---- closed sphere of q hidden directions: V(R) = (1/2)(R*/R)^q [ -q(q-1)/R^2 + 2L + n^2/R^(2q) ], H^2 = V/3 at R = R*
def curve(q, L, n, R):                       # bracket and the slope of R^-q times bracket
    br = -q*(q - 1)/R**2 + 2*L + n*n/R**(2*q)
    dbr = 2*q*(q - 1)/R**3 - 2*q*n*n/R**(2*q + 1)
    return br, dbr - q*br/R


def rest(q, L, n, lo=1e-3, hi=None):         # the small room: first zero of the slope from below (energy least)
    R = lo*1.0
    while curve(q, L, n, R)[1] < 0:
        R *= 1.0005
        if R > (hi or 1e4): return None
    return bis(lambda r: curve(q, L, n, r)[1], R/1.0005, R)


def flat(q, L):                              # number of lines with a flat sky, and its room
    R0 = (q - 1 if MUT != 1 else q)/math.sqrt(2*L)
    return R0**q*math.sqrt(q*(q - 1)/R0**2 - 2*L), R0


def s1():
    """the closed sphere's law, q = 2 and 4, by the energy curve"""
    out = []
    for q, L in ((2, .7), (4, .3)):
        n0, R0 = flat(q, L)
        ok0 = abs(curve(q, L, n0, R0)[0]) < 1e-9 and abs(curve(q, L, n0, R0)[1]) < 1e-9
        out.append(ok0)
        if not ok0: return False, 'flat one wrong'
        for x in (.3, .6, .9, 1.1):
            R = rest(q, L, x*n0, lo=R0/6)
            G = (R0/R)**q; H2 = curve(q, L, x*n0, R)[0]/2/3; b = x*G
            law = ((q - 1 + (3 if MUT != 2 else 2)*b*b)/(q + 2))**(q/2)
            sky = (1 - G)/(9*R0**2) if q == 2 else (1 - math.sqrt(G))/R0**2
            out += [near(G, law, 1e-5), near(H2*R0**2, sky*R0**2, 1e-5)]
    want = []
    for q in (2, 4):
        b = math.sqrt(((q + 2)*2**(2/q) - (q - 1))/3); want.append((b/2, b))
    out += [near(want[0][0], .764, 1e-3), near(want[0][1], 1.528, 1e-3), near(want[1][0], .676, 1e-3),
            near(want[1][1], 1.352, 1e-3)]
    return all(out), 'twice the gravity: lines, field = ' + ', '.join('%.3f %.3f' % w for w in want)


def s2():
    """more lines never more gravity: exact on the shapes that hold their size, false on the others"""
    ok = True; txt = []
    for q in (2, 4):
        G = lambda b: ((q - 1 + 3*b*b)/(q + 2))**(q/2); x = lambda b: b/G(b)
        bt = math.sqrt(1/3) if MUT != 3 else .8
        ok &= x(bt) > x(bt*1.001) and x(bt) > x(bt*.999)
        for k in range(1, 60):
            b1, b2 = bt*(1 + .05*k), bt*(1 + .05*k + .01); ok &= G(b2) > G(b1) and x(b2) < x(b1)       # steady ones
            b1, b2 = bt*k/61, bt*(k + .5)/61; ok &= G(b2) > G(b1) and x(b2) > x(b1)                     # the others
        txt.append('q=%d: most lines %.3f at G %.3f' % (q, x(bt), G(bt)))
        ok &= near(G(math.sqrt(1/3)), (q/(q + 2))**(q/2))
    return ok, '; '.join(txt)


def s3():
    """football: two planes at the ends, share a of the round left: field the same, sky flat, G = 1/lines"""
    q, L = 2, .7; n0, R0 = flat(q, L); ok = True
    for a in (.9, .5, .2):
        lines = a*n0 if MUT != 4 else a*a*n0     # flux through the thinner room = field x a x R^2
        dens = lines/a                           # what stands in the curve is lines per share
        br, sl = curve(q, L, dens, R0)
        ok &= abs(br) < 1e-9 and abs(sl) < 1e-9
        G = 1/a; ok &= near(G, n0/lines)
    # Garriga and Porrati (14): a^2 = (Phi/4 pi)^2 L6/M^4 -> a goes as the lines
    return ok, 'twice the gravity: half the lines, the same field, planes that take half of the round away'


def s4():
    """a closed sphere with the bulk's constant at or below nought: no flat sky at any number of lines"""
    ok = True
    for q in (2, 4):
        for L in ((0., -.4) if MUT != 5 else (.4,)):
            last = None
            for n in (.05, .2, 1, 3, 10):
                R = rest(q, L, n, lo=1e-3, hi=1e6)
                if R is None: return False, 'no room at rest'
                ok &= curve(q, L, n, R)[0] < 0                   # sky below nought
                ok &= last is None or R > last; last = R         # and gravity still falls with lines
    return ok, 'sky below nought every time; gravity still falls with lines'


def s5():
    """hedgehog, one endless direction and a closed three-sphere: 1/lines^2 to 1/lines"""
    def eq(g, l):                                 # own Ricci: us and depth -c^2, sphere 2/g ; U the lines' weight
        U = 1.5/g - l/4; c2 = 2*U/3 - l/3
        return near(4*U/3 + l/3, 2/g), c2, U
    ok = True; ex = []
    for l in (0, -1, -10, -1e4, -1e8, 1.0, 1.9):
        def GQ(g): return math.sqrt(eq(g, l)[1])/g**1.5, math.sqrt(eq(g, l)[2]*g**3)
        t, c2, U = eq(1., l); ok &= t and near(c2, 1 - l/2)
        G1, Q1 = GQ(1.); G2, Q2 = GQ(1.0001); e = math.log(G2/G1)/math.log(Q2/Q1); ex.append((l, e))
        ok &= e < 0 and eq(1.0001, l)[2] < U      # fewer lines: more gravity, and a stronger field
        if l <= 0:
            ok &= -2.001 < e < (-.999 if MUT != 6 else -1.5)
            g = bis(lambda s: GQ(s)[0] - 2*G1, 1e-6, 1); r = GQ(g)[1]/Q1; ok &= .4999 < r < .7072
        else: ok &= e < -2.05
    return ok, ', '.join('l=%g: %.2f' % z for z in ex)


def s6():
    """hedgehog's plane: thin, its null energy round the sphere is below nought; a lump as wide as the sphere needn't"""
    l, g = -1., 1.; c = math.sqrt(1/g - l/2)
    # their (13), (14) at n = 4: 0 = 4 m0 + mr - 3 mt ; -c g^(3/2) = (2/6)(2 m0 - mr - 3 mt) ; m0 - mt is wanted
    left = lambda m0, mt: (2/6)*(2*m0 - (3*mt - 4*m0) - 3*mt) + (c if MUT != 7 else -c)*g**1.5
    ok = all(near(bis(lambda m0: left(m0, mt), -50, 50) - mt, -c/2) for mt in (0, 1, 7))
    # mirrored plane wrapped on the sphere: jump of us/depth slopes; S = -([K] - h tr[K])
    k_us, k_r = -c/2*2, 0.0; tr = 4*k_us + 3*k_r
    push_us, push_r = (k_us - tr), (k_r - tr); null = push_us - push_r      # weight less the pull round the sphere
    ok &= near(null, -c) and push_us > 0
    # exact identity for any smooth middle: int (rho+p_round) W^4 r^3 = [W^3 W' r^3 - W^4 r^2 r'] + 2 int W^4 r
    def lump(w):                                  # middle of width w: r = sin-like rise to 1, W falls to slope -c/2
        N = 4000; h = w/N; s = 0; edge = -c/2
        f = lambda z: (math.sin(math.pi*z/(2*w)), math.cos(math.pi*z/(2*w))*math.pi/(2*w))
        W = lambda z: 1 + c*w/4*(1 - (z/w)**2)
        for i in range(N):
            z = (i + .5)*h; r, rp = f(z); Wz = W(z); Wp = -c*z/(2*w); rpp = -(math.pi/(2*w))**2*r; Wpp = -c/(2*w)
            Rt = -(Wpp/Wz + 3*Wp**2/Wz**2 + 3*Wp*rp/(Wz*r))
            Rq = -(rpp/r + 2*rp**2/r**2 + 4*Wp*rp/(Wz*r)) + 2/r**2
            s += (Rq - Rt)*Wz**4*r**3*h
        return s
    thin, wide = lump(.02), lump(1.6)
    ok &= thin < 0 < wide and near(thin, -c/2, .04)
    return ok, 'thin %.3f (law %.3f), as wide as the sphere %.3f' % (thin, -c/2, wide)


def s7():
    """four-sphere: the shape's own unsteadiness, and where the runs of 2105.06434 lie"""
    tr = lambda lam, x: 2*lam - 6 + 4*x
    det = lambda lam, x: lam*(lam - 6 - (2 if MUT != 8 else 3)*x)
    low = lambda lam, x: tr(lam, x)/2 - math.sqrt(tr(lam, x)**2/4 - det(lam, x))
    ok = True
    for k in (2, 3, 4, 7):                        # no bulk constant (x = 6): the known list k(k-3), (k+3)(k+6)
        lam = k*(k + 3); ok &= near(low(lam, 6), k*(k - 3)) and near(tr(lam, 6) - low(lam, 6), (k + 3)*(k + 6))
    ok &= near(low(10, 2), 0) and low(10, 3) < 0  # print's edge (2.44): x = 2; the flat one x = 3 is unsteady
    n = lambda x: math.sqrt(x)*8*math.pi**2/3*((4.5*(2 - x/3))**1.5)   # H^2 R^2 = 1 - x/3, L = 1 = 4.5(H^2 + 1/R^2)
    ok &= near(n(3), 435.16, 2e-4) and near(n(1.5), 81*math.pi**2/math.sqrt(2), 1e-9)
    xI = bis(lambda x: n(x) - 435.56, 3, 2.9); GI = (3/(6 - xI))**2
    ok &= .997 < GI < 1
    edge = bis(lambda x: low(10, x) + 9/4*(x/3 - 1), 3.01, 5.99); Gs = (3/(6 - edge))**2
    ok &= near(edge, 5.4406, 1e-3) and 28 < Gs < 30 and low(18, 6) >= -1e-9
    return ok, ('flat %.2f lines, crunch up to 435.56 (G %.4f of the flat one), oblate and steady up to %.0f, most %.0f;'
                ' stronger: unsteady to G %.1f') % (n(3), GI, n(2), n(1.5), Gs)


def s8():
    """the slope in eight dimensions: sixteen straight pieces, one constant; edges need no sheet of their own"""
    lp, l, ap = 2.0, 1.0, .5
    K = 1/lp**2 + 3/ap**2; b2 = (K - 1/l**2)/3; app = 1/math.sqrt(b2) if MUT != 9 else ap
    S = [(i, j, k) for i in (1, -1) for j in (1, -1) for k in (1, -1)]
    A = {s: (1/lp,) + tuple(e/ap for e in s) for s in S}; B = {s: (1/l,) + tuple(e/app for e in s) for s in S}
    dot = lambda u, v: sum(p*q for p, q in zip(u, v)); sub = lambda u, v: tuple(p - q for p, q in zip(u, v))
    ok = all(near(dot(k, k), K) for k in list(A.values()) + list(B.values()))
    ours = [math.sqrt(dot(sub(B[s], A[s]), sub(B[s], A[s]))) for s in S]; ok &= max(ours) - min(ours) < 1e-12
    val = lambda y: max([dot(k, y) for k in A.values()] + [dot(k, y) - .3 for k in B.values()])
    # 2D cut (depth, one wall): whole second slope in a box round the crossing = what the four sheets carry
    kA = lambda e: (1/lp, e/ap); kB = lambda e: (1/l, e/app); z0 = .3/(1/l - 1/lp)
    def grad(z, w):
        e = 1 if w > 0 else -1; a, b = kA(e), kB(e)
        return a if a[0]*z + a[1]*w > b[0]*z + b[1]*w - .3 else b
    lean = (1/ap - 1/app)/(1/l - 1/lp); zc = lambda w: z0 + lean*abs(w); h = .1; N = 40000; box = [[0, 0], [0, 0]]
    for i in range(N):
        t = -h + 2*h*(i + .5)/N; dt = 2*h/N
        for side in (1, -1):
            g = grad(z0 + side*h, t); box[0][0] += side*g[0]*dt; box[0][1] += side*g[1]*dt
            g = grad(z0 + t, side*h); box[1][0] += side*g[0]*dt; box[1][1] += side*g[1]*dt
    sheets = [[0, 0], [0, 0]]
    def add(j, n, length):
        for p in (0, 1):
            for r in (0, 1): sheets[p][r] += j*n[p]*n[r]*length
    add(2/ap, (0, 1), h); add(2/app, (0, 1), h)
    for e in (1, -1):
        v = (1/l - 1/lp, e*(1/app - 1/ap)); J = math.hypot(*v); add(J, (v[0]/J, v[1]/J), h*math.sqrt(1 + lean**2))
    miss = max(abs(box[p][r] - sheets[p][r]) for p in (0, 1) for r in (0, 1)); ok &= miss < 1e-3
    ok &= near(2*(1/l - 1/lp)*lean, 2/ap - 2/app)       # the walls' missing pull is the lean of our plane
    ok &= app > ap and val((zc(0), 0, 0, 0)) > 0
    return ok, 'edge left over %.0e; lean %.4f' % (miss, lean)


def s9():
    """the same with the record's sizes, and what the slope does to our own G and push"""
    ok = True; txt = []
    for ell, aa in zip(LS, AS):
        for a in aa:
            lp = 2*ell; d = (1/ell**2 - 1/lp**2)*a*a/6; ln = a/6*(1/ell + 1/lp)
            txt.append('%.1e/%.1e' % (d, ln)); ok &= 4e-41 < d < 3e-34
    def V(R, lp, l):                                # 1/G on our plane over 1/G5, summed step by step
        N = 20000; Y = lp*math.log(R)/2; s = 0
        for i in range(N): s += math.exp(2*(i + .5)*Y/N/lp)*Y/N
        for (scale, amp) in ((lp, R), (l, 1)):
            s += amp*sum(math.exp(-2*(i + .5)*12*scale/N/scale)*12*scale/N for i in range(N))
        return s
    v = V(2, 2, 1); ok &= near(v, (2*2 - 1)*2/2 + 1/2 if MUT != 10 else 3, 1e-3)
    ok &= near((1/1 - 1/2)/(2/1), .25)              # our push over the push with like sides
    return ok, 'walls less by / our plane leans: ' + ', '.join(txt) + '; R=2: our G is 1/%.2f of G5/l' % v


def s10():
    """how long: pi/|H| is the most, stuff makes it less; seconds; how near a match our sky's age asks"""
    H2 = -1/9; T = math.pi/math.sqrt(1/9); ok = near(T, 9.42, 1e-3) and near(math.pi/math.sqrt(2**.5 - 1), 4.88, 1e-3)
    def life(m):                                    # a'^2 = m/a - a^2/9 + 1 (open) ; twice the time to the top
        f = lambda a: m/a - a*a/9 + 1
        top = bis(f, 1e-9, 1e3); s = 0; N = 20000
        for i in range(N):
            u = math.pi/2*(i + .5)/N; a = top*math.sin(u); s += top*math.cos(u)/math.sqrt(f(a))*math.pi/2/N
        return 2*s
    ok &= near(life(0), T, 1e-3) and life(1) < T and life(30) < life(1)
    c = 299792458.; t0 = 13.8e9*3.15576e7
    sec = [T*l/c for l in LS]; tol = [(3*math.pi*l/(c*t0))**2 for l in LS]
    ok &= near(sec[0]*1e17, 2.1, .02) and near(sec[1]*1e13, 3.3, .02)
    ok &= near(tol[0]*1e69, 2.3, .02) and near(tol[1]*1e61, 5.9 if MUT != 11 else 7.0, .02)
    return ok, 'empty %.2f, with stuff %.2f, %.2f R0/c; %.1e, %.1e s; match to %.0e, %.0e' % (
        life(0), life(1), life(30), *sec, *tol)


def s11():
    """M's two words: one line in a hundred fewer gives how much more gravity, and how much more field"""
    out = []; e = 1e-5
    for q in (2, 4):
        G = lambda b: ((q - 1 + 3*b*b)/(q + 2))**(q/2); x = lambda b: b/G(b)
        dx = math.log(x(1 + e)/x(1 - e)); out.append((-math.log(G(1 + e)/G(1 - e))/dx, -2*e/dx))
    for l in (0, -1e8):
        G = lambda g: math.sqrt(1/g - l/2)/g**1.5; F = lambda g: math.sqrt(6/g - l); Q = lambda g: F(g)*g**1.5
        dx = math.log(Q(1 + e)/Q(1 - e))
        out.append((-math.log(G(1 + e)/G(1 - e))/dx, -math.log(F(1 + e)/F(1 - e))/dx))
    want = [(3, 2), (2, 1), (2, .5), (1, 0)] if MUT != 12 else [(3, 1)]*4
    return all(near(a, b, 1e-3) for u, v in zip(out, want) for a, b in zip(u, v)), \
        ', '.join('+%.1f %% gravity, +%.1f %% field' % u for u in out)


ROWS = (('LAW-729.md', 65, 'So G goes as Q and ell as 1/Q, with G5 shared.'),
        ('LAW-729.md', 152, 'Keep K8 and let a step'), ('LAW-729.md', 165, 'A bubble of finite size exists'),
        ('LAW-729.md', 169, 'Upward never happens from a flat or'),
        ('DEPTH-823.md', 23, 'With one constant for the whole bulk any push above nought misses'),
        ('DEPTH-823.md', 39, 'one ℓ in 1.9 ℓ/c, 4e-18; 7e-14 s'),
        ('OTHERSIDE-684.md', 20, 'It came only from the two sides'),
        ('PLANCK-803.md', 52, "Magnetism alone can't."), ('PLANCK-803.md', 50, 'Light held in a thickness T'),
        ('FIELD-804.md', 24, 'A plane so filled can\'t rest'), ('CROSSING-757.md', 57, 'm² is never below nought'))


def s12():
    """quoted words: the record's lines in place, and the two papers whose whole text is saved here"""
    ok = True
    for f, k, w in ROWS:
        src = open(D + f, encoding='utf-8').read().split('\n')
        ok &= w in ' '.join(src[k - 1:k + 1]) if MUT != 13 else w in src[k + 5]
    seen = 0
    for f, ws in (('a.txt', ('The vacuum inside the bubble has its extra-dimensional magnetic flux reduced by one unit '
                             'compared to the vacuum outside.',)),
                  ('b.txt', ('The smaller the flux, the shorter the timescale of instability',
                             'The four-dimensional spacetime undergoes a crunch.',
                             'where the external space is anti-de'))):
        p = os.path.join(H, f)
        if os.path.exists(p):
            t = open(p, encoding='utf-8').read(); ok &= all(w in t for w in ws); seen += len(ws)
    return ok, '%d record lines, %d printed lines' % (len(ROWS), seen)


ALL = (s1, s2, s3, s4, s5, s6, s7, s8, s9, s10, s11, s12)


def run(show=True):
    good = True
    for f in ALL:
        try: ok, note = f()
        except (ValueError, ZeroDivisionError, OverflowError) as e: ok, note = False, repr(e)
        good &= bool(ok)
        if show: print(('ok   ' if ok else 'FAIL ') + f.__name__ + '  ' + f.__doc__.split('\n')[0] + '\n       ' + note)
    return good


if __name__ == '__main__':
    if '--mutants' in sys.argv:
        caught = 0
        for m in range(1, 14):
            MUT = m; r = run(False); caught += not r; print('mutant', m, 'caught' if not r else 'NOT CAUGHT')
        print(caught, 'of 13 caught'); sys.exit(caught != 13)
    r = run(); print('ALL OK' if r else 'SOMETHING FAILS'); sys.exit(not r)
