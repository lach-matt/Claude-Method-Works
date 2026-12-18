"""G0c growth model (deduced model on computed sequences).  From growth_<tag>.npz (dgrowth.py):
  gT_Z(a) = |L_T^a pi^Z| (exact), gK_Z(b) = |d_theta^b pi^Z_frame| (proxy for a mixing rotation),
per group Z in {T, E} (E: quadrature over E13..E24, max over two phases).  A word with a letters T, b mixing rotations
(4 letters) and c Cartan rotations (E12, E34; 2 letters) is assigned
  g_Z(a, b, c) = gT_Z(a) * kK_Z(b) / g_Z(0) * 2^c,   kK_Z(b) = sum_i C(b, i) 2^i gK_Z(b - i)   [(d_theta + 2)^b: the
  frame/derivative-of-the-field terms of L_K, |D K| <= 2.2];
Lam_s^2 = sum_Z sum_{a+b+c=s} s!/(a! b! c!) 4^b 2^c g_Z(a,b,c)^2  (quadrature over all words of length s),
X_s = max_Z max_{a+b+c=s} g_Z(a,b,c)  (sup over words).  Beyond the trusted order S (3 for T, 5 for the rotations), the ratio r_S is
continued as r(s) = r_S s/S (factorial continuation, the Cauchy-estimate shape).  Returns gamma_q(s) = Lam_s/Lam_0 and gamma_x(s) = X_s/X_0."""
import math, numpy as np
TRUST_T, TRUST_K, RCLIP = 3, 5, 50.0   # orders trusted on the provisional fits (computed: beyond them the T-sequence peaks at
                                     # the chart's edges, the signature of the fit's endpoint growth); factorial continuation
from scipy.interpolate import RegularGridInterpolator

def sequences(Z, SMAX, scale=1.0):
    out = {}
    lamq = None; lamx = None
    for grp in ('T', 'E'):
        gT = Z['gT_' + grp][:TRUST_T + 1]; gK = Z['gK_' + grp][:TRUST_K + 1]
        def ext(g):
            g = list(g)
            S = len(g) - 1
            r = g[-1] / np.maximum(g[-2], 1e-300)
            sig = g[-1] > 1e-3 * g[-1].max()
            cap = 2 * np.percentile(r[sig], 50)          # robust cap: twice the median ratio over significant nodes
            r0 = np.clip(r, 1.0, cap) * scale
            while len(g) <= SMAX:
                s = len(g)
                g.append(g[-1] * r0 * s / S)
            if scale != 1.0:                              # sensitivity: every continued order scaled
                pass
            return np.array(g)
        gT, gK = ext(gT), ext(gK)
        g0 = np.maximum(gT[0], 1e-300)
        kK = np.zeros_like(gK)
        for b in range(SMAX + 1):
            kK[b] = sum(math.comb(b, i) * 2 ** i * gK[b - i] for i in range(b + 1))
        q = np.zeros((SMAX + 1,) + g0.shape); xm = np.zeros_like(q)
        for s in range(SMAX + 1):
            for a in range(s + 1):
                for b in range(s - a + 1):
                    c = s - a - b
                    g = gT[a] * kK[b] / g0 * 2 ** c
                    mult = math.factorial(s) / (math.factorial(a) * math.factorial(b) * math.factorial(c)) * 4 ** b * 2 ** c
                    q[s] += mult * g ** 2
                    xm[s] = np.maximum(xm[s], g)
        lamq = q if lamq is None else lamq + q
        lamx = xm if lamx is None else np.maximum(lamx, xm)
    lamq = np.sqrt(lamq)
    return lamq / np.maximum(lamq[0], 1e-300), lamx / np.maximum(lamx[0], 1e-300), lamq, lamx

def to_fine(path, tf, sf, xf, SMAX, scale=1.0):
    Z = np.load(path)
    gq, gx, lq, lx = sequences(Z, SMAX, scale)
    tg, sg, xg = Z['tg'], Z['sg'], Z['xg']
    pts = np.stack(np.meshgrid(tf, sf, np.clip(xf, xg.min(), xg.max()), indexing='ij'), -1).reshape(-1, 3)
    shape = (len(tg), len(sg), len(xg))
    def interp(a):
        f = RegularGridInterpolator((tg, sg, xg), np.log(np.maximum(a.reshape(shape), 1e-300)))
        return np.exp(f(pts))
    GQ = np.array([interp(gq[s]) for s in range(SMAX + 1)])
    GX = np.array([interp(gx[s]) for s in range(SMAX + 1)])
    return GQ, GX, (gq, gx, lq, lx)
