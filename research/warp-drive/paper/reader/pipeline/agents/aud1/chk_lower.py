import sys, json, numpy as np, mpmath as mp
import indep as I
pts = {(1,'A'): ([-0.029330313205718994, -0.103515625, -0.998046875], 4.086425175804162, -2),
       (2,'A'): ([-0.029779791831970215, -0.03515625, 0.93359375], 3.9330716208434344, -2),
       (1,'S'): ([0.9502015709877014, -0.20947265625, -0.99951171875], 17.092576079096624, mp.mpf(-11)/10),
       (2,'S'): ([0.9423278570175171, -0.076171875, 0.998046875], 20.538236579996717, mp.mpf(-11)/10)}
mp.mp.dps = 50
for (seed, dom), ((t, s, x), L, us) in pts.items():
    a, xa, h, va, vb = (mp.mpf(float(z)) for z in (I.CH.a, I.CH.xa, I.CH.h, I.CH.va, I.CH.vb))
    u = -1 + a * mp.sinh(xa + (mp.mpf(t) + 1) * h); v = (mp.mpf(s) * (vb - va) + va + vb) / 2
    val, tt, ss = I.rnorm_mp(seed, u, v, x)
    mp.mp.dps = 50
    tau1 = u + mp.mpf(1)/100 * (v - mp.mpf(1)/2); tau2 = v + mp.mpf(1)/100 * (u + 10)
    fl = float(I.rnorm_uvx(I.Fields(seed), float(u), float(v), x))
    print('(%d,%s) point t=%s s=%s x=%s  u=%s v=%s  tau1-u*=%s tau2-v*=%s  |R^| mp=%s  float=%.15f  L=%.15f  mp>=L: %s'
          % (seed, dom, t, s, x, mp.nstr(u, 12), mp.nstr(v, 12), mp.nstr(tau1 - us, 3), mp.nstr(tau2 - mp.mpf(7)/2, 3), mp.nstr(val, 20), fl, L, val >= L), flush=True)
