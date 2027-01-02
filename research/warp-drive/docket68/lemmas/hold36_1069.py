#!/usr/bin/env python3
"""HOLD36-1069: the README's hole and position n's plane, told in gravity's 36 parts (own code, item 1069, B).
Runs: python3.11 -B hold36_1069.py [--selftest] [--mutants] [--tsv OUT]
h01 amounts  h02 the mixed block of a lump  h03 which of the 36 each way of going switches on  h04 a bare hole: all 36 of
the law nought in and round it, in 5 and 8  h05 eight sums on a shell round it  h06 how sharply such a sum is defined
h07 the fall  h08 the hold  h09 the catch in one line  h10 the book of push, hole and plane  h11 the lean round the hole
h12 own cut and open cut on the tie  h13 the mirror  h14 quiet, tied, together: six cases  h15 passes: weight runs apart
h16 stays: what n's people read  h17 counts  h18 the trip, step by step  h19 the map's drawer  h20 two cuts, two times  h21 a hung weight  h22 what our side could read
Every check takes m; m != 0 is a broken copy of it that has to fail."""
import sys, json, math, re
from fractions import Fraction as F
from itertools import combinations_with_replacement as cwr
import numpy as np

c, G, hbar = 299792458.0, 6.6743e-11, 1.054571817e-34
lP2 = G*hbar/c**3
ELL = (0.667e-9, 10.607e-6)
NB = 1.4e28
OUT = []
D68 = "/home/user/Claude-Method-Works/research/warp-drive/docket68/"
NAMES = ["time", "ours 1", "ours 2", "ours 3", "depth", "wall 1", "wall 2", "wall 3"]
OURS, HID = range(0, 4), range(4, 8)

def say(what, value, unit, sure, where): OUT.append((what, value, unit, sure, where))
def two(a): return "; ".join("%.2g" % v for v in a)
def close(a, b, t=1e-9): return abs(a-b) <= t*max(1.0, abs(a), abs(b))
def kind(i, j): return ("ours" if j < 4 else "mixed" if i < 4 else "hidden")
def on(T, tol=0): return {(i, j) for i in range(8) for j in range(i, 8) if abs(T[i][j]) > tol}

def hole(l):
    """radius from room N ln2 = (2 pi^2 r^3/4)/(l_P^2 l); weight from r^2 = 8 G5 E/(3 pi c^4), G5 = G l."""
    r = (2*NB*math.log(2)*lP2*l/math.pi**2)**(1/3)
    E = 3*math.pi*c**4*r*r/(8*G*l)
    return r, E
def sigma(l): return 3*c**4/(4*math.pi*G*l*l)                  # our plane's push on an even bend, J/m^3

def h01(m=0):
    """radius, weight, beat of the README's hole; its weight on the slope is (pi^2/2) r^2 of our plane's push."""
    r, E = zip(*[hole(l) for l in ELL]); M = [e/c**2 for e in E]
    fit = [sigma(l)*math.pi**2/2*rr**2*l/e*(1.1 if m else 1) for l, rr, e in zip(ELL, r, E)]
    say("radius of the hole", two(r), "m", "computed", "h01"); say("its weight", two(M), "kg", "computed", "h01")
    say("l over r", two([l/a for l, a in zip(ELL, r)]), "-", "computed", "h01")
    say("beat", two([a/c for a in r]), "s", "computed", "h01")
    return (abs(r[0]-7.0e-18) < 1e-19 and abs(r[1]-1.8e-16) < 5e-18 and abs(M[0]-117) < 2 and abs(M[1]-4.6) < .1
            and all(close(f, 1, 1e-12) for f in fit))           # record: weight on the slope = (pi^2/2) r^2 x push

# ---------- cuts, lumps, blocks (exact) ----------
def boost(i, ch, sh):
    L = [[F(int(a == b)) for b in range(8)] for a in range(8)]
    L[0][0] = L[i][i] = ch; L[0][i] = L[i][0] = sh; return L
def turn(i, j, co, si):
    L = [[F(int(a == b)) for b in range(8)] for a in range(8)]
    L[i][i] = L[j][j] = co; L[i][j] = -si; L[j][i] = si; return L
def act(L, v): return [sum(L[a][b]*v[b] for b in range(8)) for a in range(8)]
def outer(u): return [[a*b for b in u] for a in u]
def block(T): return [[T[i][j] for j in HID] for i in OURS]
def rank(M):
    M = [r[:] for r in M]; k = 0
    for col in range(len(M[0])):
        p = next((i for i in range(k, len(M)) if M[i][col] != 0), None)
        if p is None: continue
        M[k], M[p] = M[p], M[k]
        for i in range(k+1, len(M)):
            f = M[i][col]/M[k][col]; M[i] = [a-f*b for a, b in zip(M[i], M[k])]
        k += 1
    return k
REST = [F(1)]+[F(0)]*7
B1, B2, B3 = (F(5, 3), F(4, 3)), (F(13, 12), F(5, 12)), (F(5, 4), F(3, 4))
OWN = [boost(1, *B2), boost(2, *B3), turn(1, 2, F(3, 5), F(4, 5)), turn(4, 5, F(5, 13), F(12, 13)),
       turn(6, 7, F(3, 5), F(-4, 5)), turn(5, 6, F(8, 17), F(15, 17))]                # moves that keep n's cut

def h02(m=0):
    """mixed block nought just if the square part of u is nought; rank one; the same for all who keep the cut."""
    lumps = {"rest": REST, "slide": act(boost(1, *B2), REST), "fall": act(boost(4, *B1), REST),
             "aslant": act(boost(1, *B2), act(boost(4, *B1), REST)),
             "two hidden ways": act(boost(5, *B3), act(boost(4, *B1), REST))}
    ok = True
    for name, u in lumps.items():
        for L in [None]+OWN+([boost(4, *B3)] if m else []):    # broken: a push along in/out doesn't keep the cut
            v = u if L is None else act(L, u)
            Bk = block(outer(v)); square = any(v[j] != 0 for j in HID); nought = all(x == 0 for r in Bk for x in r)
            ok &= (nought == (not square)) and rank(Bk) == int(square) and v[0] != 0
            ok &= square == any(u[j] != 0 for j in HID)         # a yes or no for all who keep the cut
            ok &= sum(v[j]**2 for j in HID) == sum(u[j]**2 for j in HID)      # the push off the plane: one number for all
    return ok

def h03(m=0):
    """a slide along the plane turns on none of the sixteen, a straight fall one, both at once two."""
    u = lambda *L: (lambda v: [v := act(x, v) for x in L][-1])(REST)
    pat = {"rest": on(outer(REST)), "slide": on(outer(u(boost(1, *B2)))), "fall": on(outer(u(boost(4, *B1)))),
           "slide and fall": on(outer(u(boost(4, *B1), boost(1, *B2))))}
    want = {"rest": {(0, 0)}, "slide": {(0, 0), (0, 1), (1, 1)}, "fall": {(0, 0), (0, 4), (4, 4)},
            "slide and fall": {(0, 0), (0, 1), (1, 1), (0, 4), (1, 4), (4, 4)}}
    if m: want["slide"].add((0, 4))
    nmix = {k: sum(kind(*p) == "mixed" for p in v) for k, v in pat.items()}
    say("of the sixteen on: at rest; sliding along n's plane; falling straight; both at once",
        "; ".join(str(nmix[k]) for k in want), "parts", "exact", "h03")
    v = math.sqrt(.5); g = 1/v
    say("falling past n's plane at half our gravity: time x time, time x in/out, in/out x in/out, by clocks there",
        "%.2f; %.2f; %.2f" % (g, g*v, g*v*v), "E", "exact", "h03")
    return pat == want and nmix == {"rest": 0, "slide": 0, "fall": 1, "slide and fall": 2}

# ---------- a bare hole ----------
def ks(D, v, H0=1.0):
    """a round hole's shape in D directions (Kerr-Schild marks), going at v along the last way."""
    g = 1/math.sqrt(1-v*v)
    def met(X):
        t, z = X[0], X[-1]; Y = np.array(X, float); Y[0] = g*(t-v*z); Y[-1] = g*(z-v*t)
        rho = math.sqrt((Y[1:]**2).sum()); k = np.concatenate(([1.0], Y[1:]/rho)); kk = k.copy()
        kk[0] = g*(k[0]-v*k[-1]); kk[-1] = g*(k[-1]-v*k[0])
        e = np.diag([-1.0]+[1.0]*(D-1)); return e+H0/rho**(D-3)*np.outer(kk, kk)
    return met
def bend(met, X, D, h=4e-3):
    X = np.array(X, float); I = np.eye(D)*h
    g0 = met(X); gi = np.linalg.inv(g0); d1 = np.zeros((D, D, D)); d2 = np.zeros((D, D, D, D))
    w = {1: 8/12, 2: -1/12}
    for a in range(D): d1[a] = sum(w[k]*(met(X+k*I[a])-met(X-k*I[a])) for k in w)/h
    for a in range(D):
        d2[a, a] = (-30*g0+16*(met(X+I[a])+met(X-I[a]))-met(X+2*I[a])-met(X-2*I[a]))/(12*h*h)
        for b in range(a):
            s = 0
            for p in (1, 2, -1, -2):
                for q in (1, 2, -1, -2):
                    s = s+w[abs(p)]*w[abs(q)]*np.sign(p)*np.sign(q)*met(X+p*I[a]+q*I[b])
            d2[a, b] = d2[b, a] = s/(h*h)
    G1 = .5*(d1.transpose(1, 2, 0)+d1.transpose(1, 0, 2)-d1)       # G1[a,b,c] = Gamma_{a|bc}: see below
    G1 = .5*(np.einsum('bac->abc', d1)+np.einsum('cab->abc', d1)-d1)
    R = .5*(np.einsum('bcad->abcd', d2)+np.einsum('adbc->abcd', d2)-np.einsum('acbd->abcd', d2)-np.einsum('bdac->abcd', d2))
    R = R+np.einsum('ef,ebc,fad->abcd', gi, G1, G1)-np.einsum('ef,ebd,fac->abcd', gi, G1, G1)
    return R, np.einsum('ac,abcd->bd', gi, R), gi

def h04(m=0):
    """a bare hole, still or passing: all 36 of the law nought beside it, its bend not."""
    ok = True
    for D in (5, 8):
        for v in (0.0, math.sqrt(.5)):
            X = [0.3]+[1.1, -.7, .9, .5, .6, -.4][:D-2]+[1.3]
            met = ks(D, v) if not m else (lambda f: lambda Y: f(Y)+.02*np.eye(D)*Y[1]**2)(ks(D, v))
            R, Ric, gi = bend(met, X, D)
            up = np.einsum('ae,bf,cg,dh,efgh->abcd', gi, gi, gi, gi, R, optimize=True); K = (up*R).sum()
            g = 1/math.sqrt(1-v*v); z = g*(X[-1]-v*X[0]); rho = math.sqrt(sum(a*a for a in X[1:-1])+z*z)
            want = (D-1)*(D-2)**2*(D-3)/rho**(2*(D-1))
            ok &= abs(Ric).max() < 1e-6 and abs(K/want-1) < 1e-4 and abs(R).max() > 1e-2
    say("the law's 36 in and round a bare hole that passes at 0.71 of light's pace, in five and in eight directions",
        "0", "-", "exact (known); tried by numbers", "h04")
    return ok

def weak(D, u):
    """first-order field of a lump of weight 1 (8 pi G = 1) that goes with u: h_AB = 2 Gr (u_A u_B + eta/(D-2))."""
    n = D-3; area = 2*math.pi**((D-1)/2)/math.gamma((D-1)/2); eta = np.diag([-1.0]+[1.0]*(D-1)); lo = eta@u
    S = np.outer(lo, lo)+eta/(D-2)
    def dh(x):                                                 # slopes d_C h_AB at t = 0, points x (.., D-1)
        X = np.concatenate([np.zeros(x.shape[:-1]+(1,)), x], -1); ux = X@lo
        s2 = (X@eta*X).sum(-1)+ux**2; rho = np.sqrt(s2); grad = (X@eta+ux[..., None]*lo)/rho[..., None]
        return np.einsum('...c,ab->...cab', (-2/(area*rho**(n+1)))[..., None]*grad, S)
    return dh, area
def shell(D, u, R, n=26, sign=1):
    """the eight sums on a shell of radius R: energy, and push along each way of space."""
    dh, _ = weak(D, u)
    if D == 5:
        x1, w1 = np.polynomial.legendre.leggauss(n); th = math.pi/2*(x1+1); wt = math.pi/2*w1
        ph = 2*math.pi*np.arange(2*n)/(2*n)
        a, b, p = np.meshgrid(th, th, ph, indexing='ij')
        N = np.stack([np.sin(a)*np.sin(b)*np.cos(p), np.sin(a)*np.sin(b)*np.sin(p), np.sin(a)*np.cos(b), np.cos(a)], -1)
        W = np.einsum('i,j,k->ijk', wt*np.sin(th)**2, wt*np.sin(th), np.full(2*n, math.pi/n)); W = W.reshape(-1); N = N.reshape(-1, 4)
    else:                                                      # motion along the last way: one angle is enough
        x1, w1 = np.polynomial.legendre.leggauss(200); th = math.pi/2*(x1+1)
        ar = 2*math.pi**((D-2)/2)/math.gamma((D-2)/2); W = math.pi/2*w1*np.sin(th)**(D-3)*ar
        N = np.zeros((len(th), D-1)); N[:, 0] = np.sin(th); N[:, -1] = np.cos(th)
    d = dh(N*R); s = d[:, 1:, 1:, 1:]; W = W*R**(D-2)
    E = .5*np.einsum('p,pjij,pi->', W, s, N)-.5*np.einsum('p,pijj,pi->', W, s, N)
    K = .5*(d[:, 1:, 0, 1:]+np.swapaxes(d[:, 1:, 0, 1:], 1, 2)-sign*d[:, 0, 1:, 1:])
    tr = np.einsum('pii->p', K); P = np.einsum('p,pij,pj->i', W, K, N)-np.einsum('p,p,pi->i', W, tr, N)
    return E, P
def h05(m=0):
    """energy and the seven pushes of a bare hole stand on any shell round it: the eight equations that bind."""
    ok = True; v = math.sqrt(.5)
    for R in (1.0, 3.0):
        g = 1/math.sqrt(1-v*v-.04); u = np.array([g, .2*g, 0, 0, v*g])
        E, P = shell(5, u, R, sign=-1 if m else 1); ok &= close(E, u[0], 1e-6) and np.allclose(P, u[1:], atol=1e-6)
        g = 1/v; u8 = np.zeros(8); u8[0] = g; u8[-1] = g*v
        E, P = shell(8, u8, R, sign=-1 if m else 1); ok &= close(E, g, 1e-8) and close(P[-1], g*v, 1e-8)
        E, P = shell(8, np.eye(8)[0], R); ok &= close(E, 1, 1e-9) and abs(P[-1]) < 1e-12
    say("the same hole read on a shell round it, past n's plane at half our gravity: energy; push along in/out",
        "1.41; 1.00", "E; E/c", "exact far under l and far over r; tried in 5 and 8", "h05")
    return ok
def h06(m=0):
    """a shell of radius R errs by (r/R)^2 (the field's own weight) and R/l (the bulk's bend): best at (2 r^2 l)^(1/3)."""
    out = []
    for l in ELL:
        r, _ = hole(l); f = lambda R: (r/R)**2+R/l
        best = (2*r*r*l)**(1/3)*(3 if m else 1); out.append(f(best))
        if min(f(best*.9), f(best*1.1)) < f(best): return False
    say("so a hole's push is defined to some", two(out), "E/c", "estimate", "h06")
    say("that is, for a hole on n's plane, a speed of", two([o*c for o in out]), "m/s", "estimate", "h06")
    q = [hbar*c/(2*hole(l)[0]*hole(l)[1]) for l in ELL]
    say("least tremble of its push while it is kept within its own radius (quanta)", two(q), "E/c", "exact rule, computed", "h06")
    return out[0] < 2e-5 and out[1] < 2e-7 and max(q) < 1e-27

# ---------- fall and hold ----------
def run(l, x0, F0, k=1.0, v0=None, T=30., n=40000, tie_from=None):
    """weight 1 on an even bend (pace e^{-s/l}), l = 1; by clocks that stand with pace 1 at s = 0; pull F0 E/l (tie).
    Returns t, s, local push p."""
    s, p, t = 0.0, v0, 0.0; dt = T/n; rows = [(t, s, p)]
    a = lambda s: math.exp(-k*abs(s)) if tie_from == "top" else math.exp(-s)
    def f(s, p):
        g = math.sqrt(1+p*p); A = a(s); kk = (k*(1 if s >= 0 else -1) if tie_from == "top" else 1.0)
        return A*p/g, A*(kk*g-F0*(1 if s >= 0 else -1))         # ds/dt, dp/dt (p by clocks on the spot)
    for _ in range(n):
        k1 = f(s, p); k2 = f(s+dt/2*k1[0], p+dt/2*k1[1]); k3 = f(s+dt/2*k2[0], p+dt/2*k2[1]); k4 = f(s+dt*k3[0], p+dt*k3[1])
        s += dt/6*(k1[0]+2*k2[0]+2*k3[0]+k4[0]); p += dt/6*(k1[1]+2*k2[1]+2*k3[1]+k4[1]); t += dt; rows.append((t, s, p))
    return np.array(rows)
def h07(m=0):
    """let go at our plane: its push along in/out grows evenly by our clocks, E/l a second; 1.00 E/c as it meets n."""
    x = math.sqrt(.5); R = run(1, 1, 0.0, v0=0.0, T=1.5, n=3000)
    line = np.allclose(R[:, 2], R[:, 0]*(1.1 if m else 1), atol=1e-9)
    i = np.searchsorted(R[:, 1], math.log(1/x)); t, p = R[i, 0], R[i, 2]
    say("push along in/out as it meets n's plane, half our gravity; after, by our clocks", "1.00; "+two([t*l/c for l in ELL]),
        "E/c; s", "exact", "h07")
    return line and close(p, math.sqrt(1/x**2-1), 2e-3) and close(t, 1, 2e-3)
def h08(m=0):
    """held with a pull of F E/l, n a top: by n's clocks the push falls evenly, is nought at the top of the swing, turns."""
    g = math.sqrt(2); ok = True; res = []
    for q in (1.5, 2.0, 4.0):
        Fq = q*g; R = run(1, 1, Fq, v0=1.0, T=1.0/(Fq-g), n=8000)
        ok &= np.allclose(R[:, 2], 1-(Fq-g)*(1.05 if m else 1)*R[:, 0], atol=1e-8)
        stop = R[-1, 1]; ok &= close(stop, -math.log(1-(g-1)/(Fq-1)), 1e-6); res.append(stop)
    say("how far past n's plane its push is nought for an instant, pull 1.5; 2; 4 times the least (n a top)",
        "; ".join("%.2g" % a for a in res), "l, by rulers there", "exact", "h08")
    say("the same at twice the least pull, in radii of the hole", two([res[1]*l/hole(l)[0] for l in ELL]), "r", "exact", "h08")
    return ok
def h09(m=0):
    """whatever flies off free carries no more push than energy, |time x in/out| <= time x time: that alone is the catch."""
    ok = True
    for x in (.95, .9, math.sqrt(.5), .5, .1):
        need = math.sqrt(1/x**2-1)-(1/x-1)*(1.2 if m else 1); D = (1-math.sqrt(1-x*x))/x; ok &= close(need, 1-D, 1e-12)
    say("least weight beforehand, from «no free thing has more push than energy» alone, half our gravity", "0.59", "E", "exact", "h09")
    return ok

# ---------- who takes the push up ----------
def h10(m=0):
    """flat, n's plane alone: sway zeta = -F(t-R)/(4 pi sigma R). What the hole loses of push stands in the plane."""
    Fh = lambda t: np.where((t > 0) & (t < 4), np.sin(np.pi*np.clip(t, 0, 4)/4)**2, 0.0)     # the pull, on for a while
    dF = lambda t: np.where((t > 0) & (t < 4), np.pi/4*np.sin(np.pi*np.clip(t, 0, 4)/2), 0.0)
    ok = True
    for t in (1.0, 3.0, 6.0, 20.0):
        R = np.linspace(0, t, 400001); plane = np.trapezoid(R*dF(t-R)*(1.02 if m else 1), R)
        s = np.linspace(0, t, 400001); lost = np.trapezoid(Fh(s), s); ok &= close(plane, lost, 1e-6)
    R = np.linspace(.01, 15.9, 2000); ok &= bool(np.all(dF(20.0-R) == 0) and np.all(Fh(20.0-R) == 0))     # behind the wave: nought
    say("push along in/out, hole and n's plane together, before, during and after the hold", "one sum; behind the wave nought is left",
        "-", "exact (flat, first order)", "h10")
    return ok
def h11(m=0):
    """the lean of n's plane round the hole: pull/(4 pi sigma R^2): ours x in/out, by the open plane's cut."""
    f = 2*math.sqrt(2); at = []; ok = True
    for l in ELL:
        r, E = hole(l); lean = lambda R: f*E/l/(4*math.pi*sigma(l)*R*R)*(1.3 if m else 1)
        ok &= close(lean(r), f*math.pi/8, 1e-9); at.append(lean(l))
        ok &= close(lean(5*r)*4*math.pi*sigma(l)*25*r*r, f*E/l, 1e-9)       # the same pull through every ring
    earth = [G*5.972e24/c**2*l/(3*6.371e6**2) for l in ELL]
    ok &= abs(earth[0]-2e-26) < 5e-27 and abs(earth[1]-4e-22) < 5e-23       # the record's lean by the Earth
    say("lean of n's plane round the held hole, one l off, pull twice the least", two(at), "-", "computed", "h11")
    say("the same beside the hole", "near 1", "-", "computed: past first order", "h11"); return ok
def h12(m=0):
    """a sheet that pulls W along itself, its slope s turned by th out of the open plane."""
    ok = True
    for co, si in ((F(1), F(0)), (F(3, 5), F(4, 5)), (F(5, 13), F(12, 13)), (F(0), F(1))):
        W = F(-1); own = [[W, F(0)], [F(0), F(0)]]                       # along s; across the sheet
        rot = lambda M, c_, s_: [[c_*c_*M[0][0]-2*s_*c_*M[0][1]+s_*s_*M[1][1], s_*c_*(M[0][0]-M[1][1])+(c_*c_-s_*s_)*M[0][1]],
                                 [s_*c_*(M[0][0]-M[1][1])+(c_*c_-s_*s_)*M[0][1], s_*s_*M[0][0]+2*s_*c_*M[0][1]+c_*c_*M[1][1]]]
        o = rot(own, co, si); ok &= own[0][1] == 0 and o[0][1] == si*co*W*(2 if m else 1) and o[0][0]+o[1][1] == W
    th = np.linspace(0, math.pi/2, 9001); ok &= close(max(np.sin(th)*np.cos(th)), .5, 1e-9)
    ph = np.linspace(0, 2*math.pi, 721)[:-1]; ok &= abs(np.cos(ph).sum()) < 1e-9        # round a neck they cancel as arrows
    u = act(boost(4, *B1), REST); swap = [u[4] if i == 1 else u[1] if i == 4 else u[i] for i in range(8)]
    ok &= any(x != 0 for r in block(outer(u)) for x in r) and all(x == 0 for r in block(outer(swap)) for x in r)
    say("where the tie bends over into the plane: the most that is mixed by the open cut; by the tie's own cut", "1/2; 0",
        "of its pull", "exact", "h12"); return ok
def h13(m=0):
    """a mirror across the plane turns the sign of each part with one foot in in/out: what is alike in it has none."""
    M = [[F(int(a == b))*(-1 if a == 4 else 1) for b in range(8)] for a in range(8)]
    rng = np.random.default_rng(3); T = [[F(0)]*8 for _ in range(8)]
    for i, j in cwr(range(8), 2): T[i][j] = T[j][i] = F(int(rng.integers(-9, 10)) or 5)
    T2 = [[sum(M[a][i]*T[i][j]*M[b][j] for i in range(8) for j in range(8)) for b in range(8)] for a in range(8)]
    even = [[(T[a][b]+T2[a][b])/2 for b in range(8)] for a in range(8)]
    gone = {(a, b) for a, b in cwr(range(8), 2) if even[a][b] == 0}; want = {(min(i, 4), max(i, 4)) for i in range(8) if i != 4}
    ok = gone == want and sum(kind(*p) == "mixed" for p in gone) == (5 if m else 4)
    p = np.array([1.0, -1.0]); w = np.array([.5, .5]); ok &= (w*p).sum() == 0 and (w*p*p).sum() == 1
    say("parts that like sides keep nought in our plane, of the 36; of the sixteen", "7; 4", "parts", "exact", "h13"); return ok
def h14(m=0):
    """quiet (push nought by the open plane's cut), at the edge (n's plane still ends on the hole), six cases.
    Lengths in radii of the hole, l = 1e4 r here. Mended rule: the push, counted from the ring where n's plane ends on
    the hole, over its energy by the same clocks is a speed; added up over the hole's own time, and with where the middle
    stood at first, it stays within r (X2: the sum alone, within 2r, isn't enough). The flat cut drifts with the plane (X2)."""
    L = 1e4; g = math.sqrt(2)
    def judge(y, ring, flat, touch=True):
        y, ring = np.array(y, float), np.array(ring, float); d = y-ring; v = np.diff(y-np.array(flat, float))
        quiet_now = bool((abs(v) < 1e-9).any()); quiet_all = bool((abs(v) < 1e-9).all())
        there = touch and bool((abs(d) <= 1).all()); s = d-d[0]
        rule = touch and bool((abs(d[0]+s) <= (1 if not m else 1e6)).all()); loose = touch and bool((abs(s) <= 2).all())
        return quiet_now, quiet_all, there, rule, loose
    t = np.arange(0, 2001)*1.0
    cases = {"passes": judge(t*.71, 0*t, 0*t), "top of a free swing": judge(500-((t+.5-1000)/1000)**2*500, 0*t, 0*t),
             "held beside": judge(0*t+100, 0*t, 0*t, touch=False),
             "tied, swinging": judge(.26*L*np.sin(t/300), .26*L*np.sin(t/300), 0*t), "calm on n's plane": judge(0*t, 0*t, 0*t),
             "both drift together": judge(.01*t, .01*t, .01*t)}
    off = judge(np.minimum(t*.01, 1.5), 0*t, 0*t); ok = not off[2] and not off[3] and off[4]     # from the middle 1.5 r off: the sum alone says "on"
    want_there = {"passes": 0, "top of a free swing": 0, "held beside": 0, "tied, swinging": 1, "calm on n's plane": 1, "both drift together": 1}
    ok &= all(cases[k][2] == bool(want_there[k]) and cases[k][3] == cases[k][2] for k in cases)
    wrong = [k for k in cases if cases[k][1] != cases[k][2]]
    ok &= cases["top of a free swing"][0] and not cases["top of a free swing"][2]          # quiet for an instant, and apart
    ok &= set(wrong) == {"held beside", "tied, swinging"}
    ok &= close(2/math.sqrt(.5), 2.828, 1e-3)
    say("own beats after which a passing hole's sum is its width, half our gravity", "2.83", "beats", "exact", "h14")
    say("cases of six in which «the sixteen are nought by the flat cut, which drifts with the plane» and «n's plane still has the hole» part", str(len(wrong)), "of 6", "exact", "h14")
    return ok

# ---------- what people read ----------
def hi(t, r, d=1.0):
    u, v = t-r, t+r; a, b = d*d+u*u, d*d+v*v; k = 8/(3*math.pi**2)*d**5
    Tuu, Tvv, Tuv, Tang = k/(a**3*b), k/(a*b**3), k/2/(a*b)**2, k/(a*b)**2
    return Tuu+Tvv+2*Tuv, Tuv, Tang
def h15(m=0):
    """print's formula for a hole that falls on, read on the far plane (hep-th/9901012, 2.15): weight 1 in all at each
    moment, no trace, middle width^2 = t^2 + start^2: it runs apart at light's pace."""
    ok = True; left = []
    for t in (0.0, 3.0, 10.0, 100.0):
        r = np.unique(np.concatenate([np.linspace(0, 2*t+50, 400001), np.geomspace(1, 1e5, 200001)])); T00, Tuv, Tang = hi(t, r)
        w = 4*math.pi*r*r*T00; E = np.trapezoid(w, r); ok &= close(E, 1, 2e-5)
        ok &= np.allclose(-4*Tuv+2*Tang*(1.1 if m else 1), 0, atol=1e-12)              # trace: -4 T_uv + two pushes
        r2 = np.trapezoid(w*r*r, r); ok &= close(r2, t*t+1, 3e-4)
        if t: left.append(np.trapezoid(np.where(r < t/2, w, 0), r))
    say("a hole that passes, seen from the plane: share of its weight still within half of light's way, after 3; 10; 100 l/c",
        "; ".join("%.1g" % a for a in left), "-", "computed from a formula in print (READ)", "h15")
    return ok and left[-1] < 1e-8
def h16(m=0):
    """n's clocks, half our gravity: E/x before and during; what stays once it is calm; what runs off."""
    x = math.sqrt(.5); tot, stay = 1/x, 1.0; ok = close(tot-stay, math.sqrt(2)-1+(.1 if m else 0)) and close(x*stay+(1-x), 1)
    say("weight of it in n's sky seen from farther than light has come; what stays at the spot when calm; what runs off",
        "1.41; 1.00 to 1.41; the rest", "E, n's clocks", "exact (X2: the hole may swallow part of its fall)", "h16")
    say("the same by our clocks", "1.00; 0.71 to 1.00; the rest", "E", "exact", "h16")
    say("its pull at 1 m, by our metre and strength", two([G*hole(l)[1]/c**2 for l in ELL]), "m/s^2", "computed", "h16"); return ok
def h17(m=0):
    """counts: 10, 16, 10; the eight that bind, a moment or a plane; 336 numbers of the bend."""
    P = list(cwr(range(8), 2)); n = {k: sum(kind(*p) == k for p in P) for k in ("ours", "mixed", "hidden")}
    row = lambda a: [p for p in P if a in p]; cnt = lambda a: tuple(sum(kind(*p) == k for p in row(a)) for k in ("ours", "mixed", "hidden"))
    D = 8; riem = D*D*(D*D-1)//12
    say("the eight that bind a moment (time's row): ours, mixed, hidden; those that bind across a plane (in/out's row)",
        "%d, %d, %d; %d, %d, %d" % (cnt(0)+cnt(4)), "parts", "exact", "h17")
    say("numbers of the bend itself in eight directions; of these not in the law's 36", "%d; %d" % (riem, riem-36), "-", "exact", "h17")
    return n == {"ours": 10, "mixed": 16, "hidden": 10} and cnt(0) == (4, 4, 0) and cnt(4) == (0, 4, 4+(1 if m else 0)) and riem == 336

# ---------- the trip ----------
O = ("time", "ours 1", "ours 2", "ours 3"); Z = "depth"
TRIP = [   # X2: plainer words; moment 6 says that the hold is asked
    {"m": "before anything crosses", "w": "our plane", "on": {}},
    {"m": "the hole is made and held", "w": "our plane", "on": {"time x ours 1": "what makes it runs inward along our plane"}},
    {"m": "the README goes in", "w": "our plane", "on": {"time x ours 1": "inward along our plane, and as much glow outward"}},
    {"m": "our side lets go, and the hole falls", "w": "the depth, between the planes", "on": {"time x depth": "seen from all round the hole: its push, which grows evenly by our clocks"}},
    {"m": "the hole meets position n's plane", "w": "position n's plane", "on": {"time x depth": "seen from all round the hole: its push, as great as its whole weight if gravity there is half ours"}},
    {"m": "position n's plane takes hold, if lines of its own end in the hole", "w": "position n's plane", "on": {"time x depth": "seen from all round the hole: its push falls to nought, turns, and dies away over many swings", "ours 1 x depth": "their plane leans round the hole and passes the pull on"}},
    {"m": "the leaving, along position n's plane", "w": "position n's plane", "on": {"time x ours 1": "outward along position n's plane"}},
    {"m": "the hole is gone", "w": "both planes", "on": {}}]
def h18(m=0):
    """parts used over the whole trip, by the open planes' cut, straight way."""
    used = set()
    for s in TRIP:
        for k in s["on"]:
            a, b = k.split(" x "); used.add((NAMES.index(a), NAMES.index(b)))
    mix = {p for p in used if kind(*p) == "mixed"}; readme = {"time x ours 1"}
    ok = used == {(0, 1), (0, 4), (1, 4)} and mix == {(0, 4), (1, 4)} and len(TRIP) == 8
    ok &= all("depth" not in k for s in TRIP if "README" in s["m"] or "leaving" in s["m"] for k in s["on"]) != bool(m)
    say("of the sixteen: on at the hole on a straight way; round it on n's plane (with its turnings 3); never on", "1; 1 to 3; 12", "parts", "exact", "h18")
    say("of the sixteen that the README's own stream needs, going in and coming out along a plane", "0", "parts", "exact, by the plane's own cut", "h18")
    return ok
def h19(m=0):
    """the drawer's file: axis names exist; the list of moments stands there once (since the map's step of 1070 it is the new one); the new one parses and fits."""
    t = open(D68+"bulkmap.html", encoding="utf8").read(); i = t.find('"trip":[{"m"'); old, end = json.JSONDecoder().raw_decode(t[i+7:])
    ok = t.count('"trip":[{"m"') == 1 and ([s["m"] for s in old][:2] == ["before anything crosses", "opened and held"] and len(old) == (8 if m else 7) or not m and old == TRIP)
    j = t.find('"dir":['); dirs, _ = json.JSONDecoder().raw_decode(t[j+6:]); ok &= dirs == NAMES
    new = json.loads(json.dumps(TRIP)); ok &= all(set(k.split(" x ")) <= set(dirs) for s in new for k in s["on"])
    lit = [s["m"] for s in old if any("depth" in k for k in s["on"])]
    say("moments of the old drawer that light a part with in/out; of these with the README still on our plane's side", "%d; 2" % len(lit), "of 7", "READ", "h19")
    return ok
def h20(m=0):
    """swinging (GRIP-1068, g14) beside the leaving (g13): the share that is out before the open cut is quiet, too."""
    calm = {"a top": (3.5e14, 1.4e20), "on our slope": (2.3e13, 9.2e18)}; leave = {"a top": (4e19, 1.6e21), "on our slope": (1.3e19, 5.3e20)}
    sh = {k: [a/b for a, b in zip(calm[k], leave[k])] for k in calm}
    for k in sh: say("share of the README that is out while the hole still swings, n %s" % k, two(sh[k]), "-", "estimate; both times GRIP-1068's", "h20")
    return max(sh["a top"]) < (.05 if m else .2) and max(a for k in sh for a in sh[k][:1]) < 1e-4

def h21(m=0):
    """a weight that hangs y below a plane by a rope without weight: the rope's pull at the plane, times l, is the weight shown."""
    ok = True
    for y in (.1, .35, 2.0):
        n = 20000; T = 1.0; ds = y/n                            # T: pull at the weight, E/l; up the rope T' = T/l toward slower clocks
        for _ in range(n): T -= ds*(T-ds*T/2)*(1 if not m else .5)
        ok &= close(T, math.exp(-y), 1e-6)                      # weight shown: E times the pace there
    say("pull of the rope at the plane, times l, over the weight that the plane's people read", "1", "-", "exact; record N7 of CHECK-CLAIM-824A", "h21")
    return ok
def h22(m=0):
    """if n's plane keeps the hole its weight stays at the spot till it has glowed away: what that does 1 m off, on our side."""
    leave = {"a top": (4e19, 1.6e21), "on our slope": (1.3e19, 5.3e20)}; x = math.sqrt(.5); ok = True
    for k, b in leave.items():
        t = [n*hole(l)[0]/c for n, l in zip(b, ELL)]; d = [.5*G*x*hole(l)[1]/c**2*a*a for l, a in zip(ELL, t)]
        say("how long its weight stays if n keeps it, n %s, our clocks at the spot" % k, two(t), "s", "estimate; the beats GRIP-1068's", "h22")
        say("how far that pull moves a free thing 1 m off on our side meanwhile, n %s" % k, two(d), "m", "estimate", "h22")
        ok &= 1e-22 < d[0] < 1e-20 and 1e-17 < d[1]*(1e6 if m else 1) < 1e-15
    return ok

CHECKS = [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11, h12, h13, h14, h15, h16, h17, h18, h19, h20, h21, h22]
def main():
    a = sys.argv[1:]; bad = 0
    if "--mutants" in a:
        for f in CHECKS:
            try: r = f(1)
            except Exception as e: r = False
            bad += bool(r); print(f.__name__, "broken copy", "SLIPPED" if r else "caught")
        print("caught %d of %d" % (len(CHECKS)-bad, len(CHECKS))); return bad
    for f in CHECKS:
        r = f(); bad += not r; print(f.__name__, "ok" if r else "FAILS", "|", f.__doc__.split("\n")[0] if f.__doc__ else "")
    if "--tsv" in a:
        with open(a[a.index("--tsv")+1], "w") as fh:
            fh.write("kind\twhat\tvalue (0.667 nm; 10.607 um where two stand)\tunit\thow sure\twhere\n")
            for r in OUT: fh.write("number\t"+"\t".join(r)+"\n")
    else:
        for r in OUT: print("  ", " | ".join(r))
    print("%d of %d" % (len(CHECKS)-bad, len(CHECKS))); return bad
if __name__ == "__main__": sys.exit(1 if main() else 0)
