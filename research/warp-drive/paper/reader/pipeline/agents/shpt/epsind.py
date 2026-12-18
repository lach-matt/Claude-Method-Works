# Numerical checks at one h (not a proof): eps_ind(h) (least distance from Z of Re of damping roots with |i-1|<=50),
# the least distance from Z of the real roots in Z with Re <= 6, and the closest pair of roots of one P_l in (2, 3).
import sys, math
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt')
import mpmath as mp, numpy as np
import engine
mp.mp.dps = 40
def check(g):
    hv = mp.mpf(1)/g
    pc, cc = engine.coeffs_in_kappa(hv)
    worst = []      # (dist, kind, l, root)
    real6 = []      # real roots in Z with Re <= 6: (dist, l, root)
    pair = []       # closest two roots of one P_l with Re in (2, 3.5)
    for r0 in np.roots([float(c) for c in cc]):
        if abs(r0) < 100:
            r = engine.polish(cc, complex(r0)); x = r.real
            d = abs(x - mp.nint(x)); worst.append((d, 'C', 0, r)); real6.append((d, 0, r))
    l = 1
    while True:
        k = l*(l+2)
        if hv*k > 70.5: break
        cs = [a[0] + k*(a[1] + k*(a[2] + k*a[3])) for a in pc]
        near = []
        for r0 in np.roots([float(c) for c in cs]):
            if abs(r0) < 1000:
                r = engine.polish(cs, complex(r0), it=40)
                near.append(r)
                if abs(r - 2) < mp.mpf(10)**-25: continue        # root 2 at l = 1
                if abs(r - 1) <= 50:
                    x = r.real; d = abs(x - mp.nint(x))
                    worst.append((d, 'P', l, r))
                    if abs(r.imag) < mp.mpf(10)**-25 and x <= 6: real6.append((d, l, r))
        nr = [r for r in near if 2 < r.real < 3.5]
        for a in range(len(nr)):
            for b in range(a+1, len(nr)):
                pair.append((abs(nr[a]-nr[b]), l))
        l += 1
    # vector type: larger root of p_v, l >= 2, iota_v <= 51
    N = mp.mpf(g - 2)/2
    l = 2
    while True:
        k = l*(l+2)
        iv = -N + mp.sqrt(N*N + k + 3*g)
        if iv > 51.5: break
        d = abs(iv - mp.nint(iv)); worst.append((d, 'v', l, iv))
        if iv <= 6: real6.append((d, l, iv))
        l += 1
    worst.sort(key=lambda t: t[0]); real6.sort(key=lambda t: t[0]); pair.sort(key=lambda t: t[0])
    return worst[:4], real6[:3], pair[:2]
if __name__ == "__main__":
    for gs in sys.argv[1:]:
        w, r6, pr = check(int(gs))
        print(gs, 'eps_ind-type', [(mp.nstr(t[0], 5), t[1], t[2], mp.nstr(t[3].real if hasattr(t[3],'real') else t[3], 12)) for t in w],
              'real<=6', [(mp.nstr(t[0], 5), t[1], mp.nstr(t[2].real, 12)) for t in r6],
              'pair', [(mp.nstr(t[0], 4), t[1]) for t in pr], flush=True)
