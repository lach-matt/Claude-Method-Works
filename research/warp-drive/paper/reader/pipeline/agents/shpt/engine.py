# Numerical scan engine (not a proof): roots of C, P_l in (2, 3 + margin) at h, least lattice excesses.
import pickle, math, sys
import mpmath as mp, numpy as np
from fractions import Fraction as F
mp.mp.dps = 50
D = pickle.load(open('/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt/polys.pkl','rb'))
z = mp.mpf(1)/250000
d0 = (mp.sqrt(562501) - 750)/500
d1 = (mp.sqrt(17 + 2*z - mp.sqrt(1000001000001)/125000) - 3)/2
eps0 = d0 - 4*d1

def coeffs_in_kappa(hv):
    """For P: list over iota-degree (6..0) of list of kappa-coefficients (deg 0..3) as mpf; for C: list (3..0)."""
    out = []
    for dct in D['P']:
        a = [mp.mpf(0)]*4
        for (j, m), c in dct.items():
            a[j] += mp.mpf(c.p)/c.q * hv**m
        out.append(a)
    cc = []
    for dct in D['C']:
        s = mp.mpf(0)
        for (m,), c in dct.items():
            s += mp.mpf(c.p)/c.q * hv**m
        cc.append(s)
    return out, cc

def polish(cs, r0, it=60):
    r = mp.mpc(r0)
    n = len(cs) - 1
    for _ in range(it):
        p = cs[0]; dp = 0
        for c in cs[1:]:
            dp = dp*r + p
            p = p*r + c
        dr = p/dp
        r -= dr
        if abs(dr) < mp.mpf(10)**(-44):
            break
    return r

def m2(y):
    """least positive excess of p d0 + q d1 over y (p, q >= 0), with its (p, q)."""
    nplus = int(mp.floor(y/d1)); nminus = int(mp.floor(4*y/d0))
    best = ((nplus+1)*d1 - y, 0, nplus+1)
    for n in range(nminus+1, nplus+1):
        p = int(mp.floor((y - n*d1)/eps0)) + 1
        if 4*p <= n:
            val = p*d0 + (n-4*p)*d1 - y
            if val < best[0]: best = (val, p, n-4*p)
    return best

def m1(y):
    n = int(mp.floor(y/d1))
    return (n+1)*d1 - y, n

def roots_at(hv, xmax=1.08):
    """Return list of (l, iota) for roots of C (l = 0) and P_l with 1.9 < Re < 3 + 0.05, l up to x <= xmax."""
    pc, cc = coeffs_in_kappa(hv)
    res = []
    # C
    cf = [float(c) for c in cc]
    for r0 in np.roots(cf):
        if abs(r0) < 100:
            r = polish(cc, complex(r0))
            res.append((0, r))
    l = 1
    while True:
        k = l*(l+2)
        if hv*k > xmax: break
        cs = [a[0] + k*(a[1] + k*(a[2] + k*a[3])) for a in pc]
        cf = [float(c) for c in cs]
        for r0 in np.roots(cf):
            if abs(r0) < 1000:
                r = polish(cs, complex(r0))
                res.append((l, r))
        l += 1
    return res

def scan(hv, detail=False):
    hv = mp.mpf(hv) if not isinstance(hv, mp.mpf) else hv
    rs = roots_at(hv)
    ex2 = []; ex1 = []; above = []
    S1 = mp.mpf(0); S2 = mp.mpf(0); N3 = 0; Nc = 0; Nfl = 0
    for l, r in rs:
        x = r.real
        if abs(r - 2) < mp.mpf(10)**-30:   # the root 2 at l = 1
            continue
        if 2 < x < 3:
            y = 3 - x
            N3 += 1; S1 += y; S2 += y*y
            if abs(r.imag) > mp.mpf(10)**-30: Nc += 1
            v, p, q = m2(y)
            ex2.append((v, l, p, q, r))
            w, n = m1(y)
            ex1.append((w, l, n, r)); Nfl += n + 1
        elif x >= 3:
            above.append((x - 3, l, r))
    ex2.sort(key=lambda t: t[0]); ex1.sort(key=lambda t: t[0]); above.sort(key=lambda t: t[0])
    out = dict(h=hv, N3=N3, Nc=Nc, S1=S1, S2=S2, ex2=ex2[:6], ex1=ex1[:6], above=above[:4], Nfl=Nfl)
    return out

if __name__ == "__main__":
    import time
    for hs in sys.argv[1:]:
        t = time.time()
        o = scan(mp.mpf(F(hs).numerator)/F(hs).denominator)
        print(hs, o['N3'], o['Nc'], mp.nstr(o['S2'], 9), mp.nstr(o['S1'], 10),
              'mu2', [(mp.nstr(t[0], 6), t[1], t[2], t[3]) for t in o['ex2'][:3]],
              'mu1', [(mp.nstr(t[0], 6), t[1]) for t in o['ex1'][:2]],
              'above', [(mp.nstr(t[0], 4), t[1]) for t in o['above'][:2]], 'Nfl', o['Nfl'],
              '%.1fs' % (time.time()-t), flush=True)
