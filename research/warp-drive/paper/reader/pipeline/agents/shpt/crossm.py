# Margins of the crossing argument (lem:s14-crossings / sec:tab-a-crossings) in kappa units, numerically:
# for the real root iota_B (x >= 0.5) |iota_B - n|/h ~ |kappa - K_n|; for iota_P, |Re iota_P - n|/(3h/4) ~ |kappa - K'_n|.
import sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/shpt')
import mpmath as mp, numpy as np, engine
mp.mp.dps = 30
def margins(g):
    hv = mp.mpf(1)/g; pc, cc = engine.coeffs_in_kappa(hv)
    best = {'B<=17': (1e99,), 'B>=18': (1e99,), 'P<=28': (1e99,), 'P>=29': (1e99,)}
    l = 1
    while True:
        k = l*(l+2); x = hv*k
        if x > 70: break
        if x >= 0.5:
            cs = [a[0] + k*(a[1] + k*(a[2] + k*a[3])) for a in pc]
            for r0 in np.roots([float(c) for c in cs]):
                if abs(r0) < 1000 and r0.real > 2.4:
                    r = engine.polish(cs, complex(r0), it=30)
                    n = int(mp.nint(r.real))
                    if not (3 <= n <= 51): continue
                    if abs(r.imag) < 1e-20:
                        key = 'B<=17' if n <= 17 else 'B>=18'; m = abs(r.real - n)/hv
                    elif r.imag > 0:
                        key = 'P<=28' if n <= 28 else 'P>=29'; m = abs(r.real - n)/(3*hv/4)
                    else: continue
                    if m < best[key][0]: best[key] = (float(m), l, n)
        l += 1
    return best
for gs in sys.argv[1:]:
    print(gs, margins(int(gs)), flush=True)
