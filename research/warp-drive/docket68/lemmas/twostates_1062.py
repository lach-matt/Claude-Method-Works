#!/usr/bin/env python3
"""Matter with two states across a plane (item 1062). Own code; r01 to r15.
   --selftest runs every check; --mutants a broken copy of each, which has to fail; --show prints the numbers.
   Units inside: the turn's own width d = 1, field = tanh(y/d); a = grip = (matter's weight far off) x d / (hbar c)."""
import sys, json, time
from math import pi, sqrt, log, log2, exp, gamma, acosh, tanh
import numpy as np
import scipy.sparse as sp, scipy.sparse.linalg as sla
from scipy.integrate import quad
from scipy.optimize import brentq
HB, C, EV, YR = 1.054571817e-34, 2.99792458e8, 1.602176634e-19, 3.15576e7; HBC = HB*C; TEV = 1e12*EV
L1, L2, S1, S2 = .667e-9, 10.607e-6, 6.5e61, 2.6e53                # the record's pairs: depth's reach, our plane's push J/m^3
T1, T2 = HBC/(1100*TEV), HBC/(8.9*TEV)                            # our plane's thickness at strength one (record)
E1, E2, N = 1.5e19, 6.1e17, 1.4e28                                 # the README's energy (record), its bits

def levels(Phi, h, k=6, side=-1):
    "lowest weights squared of one hand: -f'' + (Phi^2 + side Phi') f"
    n = len(Phi); dP = np.gradient(Phi, h); V = Phi**2+side*dP
    M = sp.diags([np.full(n-1, -1/h**2), 2/h**2+V, np.full(n-1, -1/h**2)], [-1, 0, 1]).tocsc()
    w, U = sla.eigsh(M, k=k, sigma=-.05); i = np.argsort(w); return w[i], U[:, i]/sqrt(h)
def grid(L=14, n=5601): y = np.linspace(-L, L, n); return y, y[1]-y[0]
count = lambda a: int(np.ceil(a-1e-12))

def r01(mut=False):
    "the ladder: weight^2 = n (2a - n), n < a: two levels just for 1 < a <= 2; a turn without thickness holds one at any grip"
    y, h = grid(); ok = True; out = {}
    for a in (.7, 1.5, 2., 2.6, 3.7):
        w, _ = levels(a*np.tanh(y), h); held = [x for x in w if x < a*a-2e-2]; say = [n*(2*a-n) for n in range(count(a))]
        if mut: say = [n*(2*a+n) for n in range(count(a))]
        out[a] = [round(float(x), 3) for x in held]; ok &= len(held) == len(say) and np.allclose(held, say, atol=4e-3)
    thin = []
    for b in (1., .3, .1):                                         # matter's weight far off kept at 5, the turn ever thinner: a = 5 b
        y2, h2 = grid(8, 16001); w, _ = levels(5*np.tanh(y2/b), h2); thin.append(sum(w < 25-.15))
    return bool(ok and thin == [5, 2, 1]), dict(levels=out, thinner=thin)

def r02(mut=False):
    "which grip: fourth-power hill a = 2 M/m, sine hill with the half angle a = M/m (m the field's own weight); for any shape M x (the integral of 1 - field^2) > 2 is enough"
    y = np.linspace(-9, 9, 36001); h = y[1]-y[0]; ok = True
    for name, f, hill, m in (('fourth', np.tanh(y), lambda f: .5*(1-f*f)**2, 2.), ('sine', 4*np.arctan(np.exp(y)), lambda f: 1-np.cos(f), 1.)):
        ok &= np.abs(.5*np.gradient(f, h)**2-hill(f))[9:-9].max() < 1e-5                    # a still turn of that hill
        e = 1e-4; rest = 1. if name == 'fourth' else 2*pi; own = (hill(rest+e)+hill(rest-e)-2*hill(rest))/e**2; ok &= abs(sqrt(own)-(m if not mut else 1.5)) < 1e-3
    from scipy.integrate import solve_ivp
    def first(shape, dshape, far_=30., kink=()):                    # grip at which the other hand's lowest wave comes under the edge: its slope far off is nought
        def slope(a):
            g = [1., 0.]; cuts = [0.]+[k for k in kink]+[far_]
            for u, v in zip(cuts, cuts[1:]):
                g = solve_ivp(lambda y, q: [q[1], (a*a*shape(y)**2+a*dshape(y)-a*a)*q[0]], [u+1e-12, v-1e-12], g, rtol=1e-10, atol=1e-12).y[:, -1]
            return g[1]
        return brentq(slope, .3, 1.6)
    ang = lambda y: (4*np.arctan(np.exp(y))-pi)/pi
    shapes = dict(tanh=(np.tanh, lambda y: 1/np.cosh(y)**2, ()), straight_piece=(lambda y: np.clip(y, -1, 1), lambda y: 1.*(abs(y) < 1), (1.,)), whole_angle=(ang, lambda y: 2/pi/np.cosh(y), ()))
    got = {}
    for name, (f, df, k) in shapes.items():
        W = 2*quad(lambda y: 1-f(y)**2, 0, 30, points=[1.])[0]; got[name] = (first(f, df, kink=k), 2/W)          # found; and the rule for any shape: a W > 2 is enough
    ok &= all(x <= y+1e-6 for x, y in got.values()) and abs(got['tanh'][0]-1) < 1e-6 and abs(got['straight_piece'][1]-1.5) < 1e-9
    return bool(ok), dict(found_and_enough=got)

def r03(mut=False):
    "the second state: both hands; its own hand odd with one nought, the other hand even with none; the first one hand, even"
    y, h = grid(); a = 1.7; w, U = levels(a*np.tanh(y), h); v, W = levels(a*np.tanh(y), h, side=+1); par = lambda f: float(np.sum(f*f[::-1])*h)
    g = lambda k, f: int(np.sum(np.diff(np.sign(f[np.abs(f) > 1e-3*np.abs(f).max()])) != 0))
    ok = abs(w[0]) < 1e-4 and abs(w[1]-v[0]) < 1e-4 and w[1] < a*a and v[1] > a*a-.1
    signs = [round(par(U[:, 0])), round(par(U[:, 1])), round(par(W[:, 0]))]; noughts = [g(0, U[:, 0]), g(1, U[:, 1]), g(0, W[:, 0])]
    return bool(ok and signs == ([1, -1, 1] if not mut else [1, 1, 1]) and noughts == [0, 1, 0]), dict(weight2=(float(w[1]), float(v[0])), mirror=signs, noughts=noughts)

def r04(mut=False):
    "whole-turn things by the square of the field: a^2 - (l - n)^2, l(l+1) = a^2, none weightless, two from a^2 > 2; the field's own waves: fourth power two, sine one"
    y, h = grid(); ok = True; out = {}
    plain = lambda V, k=4: np.sort(sla.eigsh(sp.diags([np.full(len(V)-1, -1/h**2), 2/h**2+V, np.full(len(V)-1, -1/h**2)], [-1, 0, 1]).tocsc(), k=k, sigma=-.05, return_eigenvectors=False))
    for a in (1., 2., 3.):
        l = (-1+sqrt(1+4*a*a))/2; say = [a*a-(l-n)**2 for n in range(count(l))]; w = plain(a*a*np.tanh(y)**2); held = [x for x in w if x < a*a-5e-3*a]
        out[a] = [round(float(x), 3) for x in held]; ok &= len(held) == len(say) and np.allclose(held, say, atol=3e-3) and held[0] > .5
    f4 = [float(x) for x in plain(4-6/np.cosh(y)**2) if x < 4-.02]; s1 = [float(x) for x in plain(1-2/np.cosh(y)**2) if x < 1-.02]
    return bool(ok and len(f4) == (2 if not mut else 1) and abs(f4[1]-3) < 1e-3 and len(s1) == 1), dict(square_tie=out, own_fourth=f4, own_sine=s1)

def r05(mut=False):
    "four walls: k steps cost k (2a - 1), the edge lies at a^2; with two levels a wall only ONE step is under it; k steps from a = k + root(k(k-1)) on"
    least = {k: k+sqrt(k*(k-1)) for k in (1, 2, 3, 4)}; ok = all(abs(k*(2*a-1)-a*a) < 1e-12 for k, a in least.items())
    under = {}
    import itertools
    for a in (1.01, 1.5, 2., 3.5, 7.5):
        n = count(a); one = [k*(2*a-k) for k in range(n)]; S = {}
        for q in itertools.product(range(n), repeat=4):
            if sum(one[k] for k in q) < a*a-1e-12: z = sum(1 for k in q if k); S[q] = 2**z
        under[a] = (len(S), sum(S.values()))
    return bool(ok and under[1.01] == under[1.5] == under[2.] == ((5, 9) if not mut else (16, 81)) and least[4] > 7.46), dict(a_for_k_steps=least, patterns_and_states=under, levels_a_wall=count(least[4]+1e-9))

def r06(mut=False):
    "with gravity the edge sinks down the depth; running off takes exp(-2 (M/k)(b - tanh b)), cosh b = M/m: nothing unless a is within 4 parts in 10,000 of one"
    out = {}; ok = True
    for tag, l, t in (('small', L1, T1), ('large', L2, T2)):
        S = lambda a: 2*a*l/t*((lambda b: b-tanh(b))(acosh(a/sqrt(2*a-1))) if a > 1 else 0)
        need = log(13.8e9*YR*C/t); edge = brentq(lambda e: S(1+e)-need, 1e-7, .5); out[tag] = dict(at_1p5=S(1.5), safe_from_a_less_1=edge); ok &= 1e-5 < edge < 4e-4 and S(1.5) > 1e10
        # the same number by the plain road: twice the integral of root(M^2 - m^2 e^(2ky)) down to where it ends
        a = 1.5; m = sqrt(2*a-1); end = log(a/m); I = 2*quad(lambda y: sqrt(max(a*a-m*m*exp(2*y), 0)), 0, end)[0]*l/t; ok &= abs(I/S(a)-1) < (1e-6 if not mut else 0)
    return bool(ok), out

def parts(a):
    y, h = grid(18, 14401); N2 = gamma(a+.5)/(sqrt(pi)*gamma(a)); f0 = sqrt(N2)/np.cosh(y)**a; m = sqrt(2*a-1)
    g1 = 1/np.cosh(y)**(a-1); g1 /= sqrt(np.sum(g1*g1)*h); f1 = (-np.gradient(g1, h)+a*np.tanh(y)*g1)/m; return y, h, f0, f1, g1, m
def r07(mut=False):
    "what it weighs and how soon it falls: 1 to root 3 over the thickness; by shaking the plane, by the Higgs"
    out = {}; ok = True
    for a in (1.3, 1.5, 2.):
        y, h, f0, f1, g1, m = parts(a); c = np.sum(f0*np.gradient(f1, h))*h; other = np.sum(f0*a/np.cosh(y)**2*g1)*h/m
        ok &= abs(abs(c)-abs(other)*(1 if not mut else 2)) < 2e-3 and abs(np.sum(f1*f1)*h-1) < 2e-3; out[a] = float(abs(c))
    w = {f'{t:.1e} m': [HBC/t/TEV, sqrt(3)*HBC/t/TEV] for t in (T1, T2, 2e-22, 4e-20)}; life = {}
    for tag, S, t in (('small', S1, T1), ('large', S2, T2)):
        a = 1.5; m = sqrt(2*a-1)*HBC/t; g2 = (m*out[a]/t)**2*HBC**2/(S*HBC**3); life[tag+', by shaking the plane'] = HB*32*pi/(g2*m); life[tag+', g'] = sqrt(g2)
        life[tag+', electron by the Higgs'] = HB*32*pi/((.511e-3/174)**2*m)
    return bool(ok and 8 < w[f'{T2:.1e} m'][0] < 10 and life['small, by shaking the plane'] < 1e-24), dict(shift=out, TeV=w, life_s=life)

def r08(mut=False):
    "light that is even across can't knock it down, for the two have nothing in common; the ladder's ratio: third over second under root 2, whatever the grip"
    y, h, f0, f1, g1, m = parts(1.6); over = float(np.sum(f0*f1)*h); r = [sqrt(2*(2*a-2)/(2*a-1)) for a in np.linspace(2.001, 200, 4000)]
    fam = dict(tau_mu=1776.9/105.66, top_charm=172.6/1.27, bottom_strange=4.18/.0935)
    return bool(abs(over) < 1e-4 and max(r) < sqrt(2) and min(r) > 1.15 and all((v > max(r)) == (not mut) for v in fam.values())), dict(overlap=over, ratio=(min(r), max(r)), families=fam)

# ---------- two sheets
def pair(a, d, L=None, n=6001):
    "lowest weight of matter at a turn and a turn back, d apart"
    L = L or d/2+12; y = np.linspace(-L, L, n); h = y[1]-y[0]; P = a*(np.tanh(y+d/2)-np.tanh(y-d/2)-1)
    m = .5*(P[1:]+P[:-1]); A = sp.diags([(-1/h+m/2), (1/h+m/2)], [0, 1], shape=(n-1, n)).tocsr()
    A = A[:, 1:-1]; w = sla.eigsh((A.T@A).tocsc(), k=2, sigma=-1e-9, return_eigenvectors=False); return sqrt(max(np.sort(w)[0], 0)), sqrt(np.sort(w)[1])
def tail(a, d): return gamma(a+.5)/(sqrt(pi)*gamma(a))*4**a*exp(-a*d)
def r09(mut=False):
    "a sheet and the next one: one thing with one hand here and one there; what joins them falls as exp(-(a) gap)"
    out = {}; ok = True
    for a in (1., 1.5, 2.):
        for d in (5., 7.):
            t = pair(a, d)[0]; out[f'{a}, {d}'] = (float(t), float(t/tail(a, d))); ok &= abs(t/tail(a if not mut else a+.5, d)-1) < .03
    return bool(ok), out
def far(T, t, a):
    "gap, in thicknesses, at which a thing takes the time T to be wholly over: T = pi hbar/(2 w), w the joining weight"
    w = pi*HB/(2*T); return (log(HBC/t/w)+log(gamma(a+.5)/(sqrt(pi)*gamma(a))*4**a))/a
def r10(mut=False):
    "how far matter still goes over: about 110 thicknesses over the grip in the sky's age; at c(n)'s spot never; the swing itself, weights alike and unlike"
    sky = 13.8e9*YR; g = {tag: {T: [far(x, t, a) for a in (1., 2.)] for T, x in (('a second', 1.), ('a year', YR), ('the sky s age', sky))} for tag, t in (('small', T1), ('large', T2))}
    m = {tag: g[tag]['the sky s age'][0]*t for tag, t in (('small', T1), ('large', T2))}; cn = [1.7e-17/T1, 4.2e-16/T2]; hill = [log(L1/T1), log(L2/T2)]
    at = {tag: [pi*HB/(2*HBC/t*tail(a, x)) for a in (1., 2.)] for tag, t, x in (('small', T1, hill[0]), ('large', T2, hill[1]))}
    w, t0 = .3, .02; H = np.array([[w, t0], [t0, w]]); e, U = np.linalg.eigh(H); T = pi/(2*t0); z = U@np.diag(np.exp(-1j*e*T))@U.T@np.array([1, 0]); ok = abs(abs(z[1])**2-1) < 1e-12
    D = .3; H = np.array([[w, t0], [t0, w+D]]); e, U = np.linalg.eigh(H); most = max(abs((U@np.diag(np.exp(-1j*e*T))@U.T)[1, 0])**2 for T in np.linspace(0, 40, 8001)); ok &= abs(most-4*t0*t0/(4*t0*t0+D*D)) < 1e-5
    ok &= 95 < g['large']['the sky s age'][0] < 130 and min(cn) > 1e4*(1 if not mut else 10)
    return bool(ok), dict(gap_in_thicknesses=g, metres=m, cn_in_thicknesses=cn, the_973_hill_in_thicknesses=hill, time_there_s=at)

def r11(mut=False):
    "a sheet split in two: the wave that is both has no weight; here less there has a small one, and it is the second state come near"
    out = []
    for s in (2., 3., 4.):
        y = np.linspace(-22, 22, 8801); h = y[1]-y[0]; a = 1.5; P = a*(np.tanh(y+s)+np.tanh(y-s)-np.tanh(y)); w, U = levels(P, h, 3)
        both = U[:, 0]; par = [round(float(np.sum(U[:, k]*U[::-1, k])*h)) for k in (0, 1)]; out.append((float(sqrt(max(w[0], 0))), float(sqrt(w[1])), par, float(np.sum(both[y > 0]**2)*h)))
    ok = all(x[0] < 3e-3*(1 if x[1] > .1 else 2) and x[2] == [1, -1] and abs(x[3]-.5) < 1e-3 for x in out) and out[0][1] > 3*out[1][1] > (9 if not mut else 90)*out[2][1]
    return bool(ok), dict(both_odd_parity_half=out)

def r12(mut=False):
    "what lost matter shuts out: a neutron taken as one thing under 59 to 76 thicknesses over the grip, as three quarks that pass together under 27 to 32"
    p = 3.1e-11; dE = 1.67e-7; join = dE*sqrt(p/2); beat = HB/EV/448; out = {}
    for tag, t in (('small', T1), ('large', T2)):
        top = HBC/t/EV*2; out[tag] = dict(stereo=log(top/join), beat448=log(top/beat), sky=log(top/(pi*HB/EV/(2*13.8e9*YR))))
    cube = {tag: (log(2*HBC/t/EV)-log((join*(2e8)**2)**(1/3)))*(1 if not mut else 5) for tag, t in (('small', T1), ('large', T2))}
    return bool(55 < out['large']['stereo'] < 62 and 65 < out['large']['beat448'] < 75 and all(25 < v < 34 for v in cube.values())), dict(joining_eV=join, one_thing=out, three_quarks=cube)

# ---------- 4. ties
Hb = lambda p: 0. if p in (0, 1) else -p*log2(p)-(1-p)*log2(1-p)
def r13(mut=False):
    "bits and price: under the edge five states a hand, 2.32 bits; a full pair in the two levels costs one partner on the mean; a body's pairs 3e4 to 2e5 README energies"
    five = log2(5); out = {}
    for tag, t, E in (('small', T1, E1), ('large', T2, E2)):
        m = sqrt(2*1.5-1)*HBC/t; out[tag] = dict(partner_TeV=m/TEV, J=N*m, in_README_energies=N*m/E, five_states=N/five*1.6*m/E, kg=N*m/C**2)
    # thinner ties: bits per partner's weight go up as log 1/p only; to come down to the README's own energy a bit asks
    need = {tag: N*sqrt(2.)*HBC/t/E for tag, t, E in (('small', T1, E1), ('large', T2, E2))}; gain = {p: Hb(p)/p for p in (1e-1, 1e-3, 1e-6)}
    ok = abs(five-2.3219) < 1e-4 and all(abs(v-(log2(1/p)+1/log(2))) < .1 for p, v in gain.items()) and min(need.values()) > (1e4 if not mut else 1e6)
    return bool(ok), dict(bits=(1, five, 4), cost=out, bits_per_partner=gain, things_for_one_bit_then='2^%d' % int(min(need.values())))

def r14(mut=False):
    "the uncut wave and the one stepped up in all four ways, half and half, tie the four ways in full; that state is under the edge only from eight levels a wall"
    up = lambda a: 4*(2*a-1) < a*a; least = brentq(lambda a: a*a-8*a+4, 4, 9); v = np.zeros(16); v[0] = v[15] = 1/sqrt(2); R = v.reshape(2, 8); each = -sum(x*log2(x) for x in np.linalg.svd(R, compute_uv=False)**2 if x > 1e-12)
    return bool(abs(each-1) < 1e-12 and abs(least-7.4641) < 1e-3 and not up(7.4) and up(7.5) and count(least) == (8 if not mut else 2)), dict(least_grip=least, levels=count(least), each_way_to_rest=each)

def r15(mut=False):
    "second reader: a wall thinner than half our plane's thickness has each of its steps over our plane's edge; then two patterns are left, one bit"
    ok = True; left = set()
    for a0 in np.linspace(1.01, 2, 12):                            # our plane: d = 1, edge a0^2
        for thin in ((.5, .1, 1e-3) if not mut else (1.,)):
            for aw in np.linspace(1.0001, 8, 40): ok &= (2*aw-1)/thin**2 > a0*a0; left.add(1+sum([(2*a0-1) < a0*a0]+[(2*aw-1)/thin**2 < a0*a0]*3))
    return bool(ok and left == {2}), dict(patterns_left=sorted(left), bits=log2(2))

ALL = [r01, r02, r03, r04, r05, r06, r07, r08, r09, r10, r11, r12, r13, r14, r15]
if __name__ == '__main__':
    t0 = time.time(); mode = sys.argv[1] if len(sys.argv) > 1 else '--selftest'; bad = 0; only = sys.argv[2:]
    for f in ALL:
        if only and f.__name__ not in only: continue
        t = time.time(); ok, d = f(mode == '--mutants'); good = ok if mode != '--mutants' else not ok; bad += not good
        print(f.__name__, ('ok' if good else 'FAIL') if mode != '--mutants' else ('caught' if good else 'SLIPPED'), f'{time.time()-t:.1f}s', f.__doc__)
        if mode == '--show': print('    ', json.dumps(d, default=str))
    print(f'{len(only) or len(ALL)} run, {bad} wrong, {time.time()-t0:.0f} s'); sys.exit(bad > 0)
