"""S-RIG prototype P2 (scoping only): a rigorous enclosure of inf R and inf lambda_M = R^2 min(e^-2(P+Q), e^2P, e^2Q)
(eq:tl5-hf-lambda) over D x S^3, from G0's provisional Chebyshev approximant, by branch and bound with arb balls.
Each box: centred (mean-value) form f(box) in f(c) + sum_d [d_d f](box) [-h_d, h_d]; [d_d f](box) by ball evaluation of the
derivative tensor (chebder in float64, coefficients given a radius covering its rounding); T_k on a ball as cos(k acos).
Compared with the program's grid (Lobatto t, sigma; 15 Gauss x; u <= u* nodes).  usage: proto_lamM.py SEED USTAR TOL"""
import sys, time, math, numpy as np
from numpy.polynomial import chebyshev as Ch
from flint import arb, arb_mat, ctx
sys.path.insert(0, '../g0')
import sources as S, evalapp as EA
ctx.prec = 80
SEED = int(sys.argv[1]); UST = float(sys.argv[2]); TOL = float(sys.argv[3]) if len(sys.argv) > 3 else 1e-4
Z = np.load({1: '../g0/appC_R528_264_40_48.npz', 2: '../g0/appC2_R528_264_40_48.npz'}[SEED])
ch = S.Chart(-10.0, -1.1, 0.5, 3.5)
def t_of_u(u): return (math.asinh((u + 1) / ch.a) - ch.xa) / ch.h - 1
T0, T1 = -1.0, t_of_u(UST)
FIELDS = ('R', 'm', 'n')
def to_mat(C):
    a, b, c = C.shape
    return arb_mat(a * b, c, [arb(float(z)) for z in C.reshape(-1)]), (a, b, c)
def to_mat_r(C, rad):
    a, b, c = C.shape
    return arb_mat(a * b, c, [arb(float(z), rad) for z in C.reshape(-1)]), (a, b, c)
MAT = {k: to_mat(Z[k]) for k in FIELDS}
DER = {}
for k in FIELDS:
    for ax in range(3):
        Cd = Ch.chebder(Z[k], axis=ax)
        rad = 1e-12 * float(np.abs(Cd).max())                     # covers chebder's float64 rounding (prototype)
        DER[(k, ax)] = to_mat_r(Cd, rad)
def Tvec(z, n):
    """T_0..T_(n-1) at the ball z (in [-1, 1]) as cos(k acos z), intersected with [-1, 1]"""
    if z.rad() == 0 and abs(float(z.mid())) < 1:
        out = [arb(1), z]
        for k in range(2, n):
            out.append(2 * z * out[-1] - out[-2])
        return out[:n]
    lo, hi = float(z.mid()) - float(z.rad()), float(z.mid()) + float(z.rad())
    lo, hi = max(lo, -1.0), min(hi, 1.0)
    th0, th1 = math.acos(hi), math.acos(lo)                      # theta range (acos decreasing); exact enough for a prototype
    out = []
    for k in range(n):
        a_, b_ = k * th0, k * th1
        # range of cos on [a_, b_]
        if b_ - a_ >= 2 * math.pi:
            mn, mx = -1.0, 1.0
        else:
            ca, cb = math.cos(a_), math.cos(b_); mn, mx = min(ca, cb), max(ca, cb)
            m0 = math.ceil(a_ / math.pi)
            for m_ in range(m0, int(math.floor(b_ / math.pi)) + 1):
                if m_ % 2 == 0: mx = 1.0
                else: mn = -1.0
        out.append(arb((mn + mx) / 2, (mx - mn) / 2 + 1e-15))
    return out
def contract(M, shp, tv, sv, xv):
    a, b, c = shp
    X = M * arb_mat(c, 1, xv[:c])                                # (a*b) x 1
    vals = X.entries()
    tot = arb(0)
    for i in range(a):
        acc = arb(0)
        row = vals[i * b:(i + 1) * b]
        for j in range(b):
            acc += row[j] * sv[j]
        tot += acc * tv[i]
    return tot
def enclose(box):
    (t0, t1), (s0, s1), (x0, x1) = box
    tc, sc, xc = (t0 + t1) / 2, (s0 + s1) / 2, (x0 + x1) / 2
    ht, hs, hx = (t1 - t0) / 2, (s1 - s0) / 2, (x1 - x0) / 2
    out = {}
    for k in FIELDS:
        M, shp = MAT[k]
        f0 = contract(M, shp, Tvec(arb(tc), shp[0]), Tvec(arb(sc), shp[1]), Tvec(arb(xc), shp[2]))
        tb, sb, xb = arb(tc, ht), arb(sc, hs), arb(xc, hx)
        rad = arb(0)
        for ax, h in ((0, ht), (1, hs), (2, hx)):
            Md, shpd = DER[(k, ax)]
            g = contract(Md, shpd, Tvec(tb, shpd[0]), Tvec(sb, shpd[1]), Tvec(xb, shpd[2]))
            rad += abs(g).upper() * h if hasattr(abs(g), 'upper') else (abs(g.mid()) + g.rad()) * h
        out[k] = f0 + arb(0, float(arb(rad).mid() + arb(rad).rad()))
    x = arb(xc, hx)
    P = (2 * (1 + x) * out['m'] - (1 - x) * out['n']) / 3; Q = (2 * (1 - x) * out['n'] - (1 + x) * out['m']) / 3
    e = [(-2 * (P + Q)).exp(), (2 * P).exp(), (2 * Q).exp()]
    lo = min(float(z.mid() - z.rad()) for z in e); hi = min(float(z.mid() + z.rad()) for z in e)
    R = out['R']
    Rlo, Rhi = float(R.mid() - R.rad()), float(R.mid() + R.rad())
    return (Rlo, Rhi), (Rlo * Rlo * lo, Rhi * Rhi * hi)
def bnb(which, nt=6, ns=6, nx=6, tol=TOL, maxbox=int(sys.argv[4]) if len(sys.argv) > 4 else 1500):
    t_ = np.linspace(T0, T1, nt + 1); s_ = np.linspace(-1, 1, ns + 1); x_ = np.linspace(-1, 1, nx + 1)
    boxes = [((t_[i], t_[i + 1]), (s_[j], s_[j + 1]), (x_[k], x_[k + 1])) for i in range(nt) for j in range(ns) for k in range(nx)]
    best_hi = math.inf; nev = 0; t0 = time.time(); keep = []
    while boxes and nev < maxbox:
        nxt = []
        res = []
        for b in boxes:
            e = enclose(b)[which]; nev += 1
            res.append((e, b)); best_hi = min(best_hi, e[1])
        for (lo, hi), b in res:
            if lo > best_hi * (1 - tol):
                continue                                        # cannot hold the infimum to within tol
            w = [b[d][1] - b[d][0] for d in range(3)]; d = int(np.argmax([w[0] * 20, w[1] * 20, w[2] * 8]))
            m = (b[d][0] + b[d][1]) / 2
            b1 = list(b); b2 = list(b); b1[d] = (b[d][0], m); b2[d] = (m, b[d][1])
            if max(w) < 1e-6:
                keep.append((lo, hi)); continue
            nxt += [tuple(b1), tuple(b2)]
        lowest = min([r[0][0] for r in res] + [k[0] for k in keep]) if res else None
        boxes = nxt
    lows = [r[0][0] for r in res if r[0][0] <= best_hi * (1 - tol)] + [k[0] for k in keep]
    rig_lo = min(lows) if lows else best_hi * (1 - tol)
    return rig_lo, best_hi, nev, time.time() - t0, len(boxes)
def grid():
    tg, sg, xg = EA.nodes(48), EA.nodes(37), EA.gauss(15)
    u = ch.u_of_t(tg); tg = tg[u <= UST + 1e-9]
    vals = {}
    for k in FIELDS:
        C = Z[k]
        vals[k] = np.einsum('ijk,ai,bj,ck->abc', C, Ch.chebvander(tg, C.shape[0] - 1), Ch.chebvander(sg, C.shape[1] - 1), Ch.chebvander(xg, C.shape[2] - 1))
    X = xg[None, None, :]
    P = (2 * (1 + X) * vals['m'] - (1 - X) * vals['n']) / 3; Q = (2 * (1 - X) * vals['n'] - (1 + X) * vals['m']) / 3
    lam = vals['R'] ** 2 * np.minimum.reduce([np.exp(-2 * (P + Q)), np.exp(2 * P), np.exp(2 * Q)])
    return vals['R'].min(), lam.min(), float(u[u <= UST + 1e-9].max())
if __name__ == '__main__':
    t0 = time.time(); e = enclose(((T0, T1), (-1, 1), (-1, 1))); print('one coarse box %.2f s' % (time.time() - t0), e, flush=True)
    tg0 = time.time(); gR, gL, ulast = grid(); tgrid = time.time() - tg0
    print('vectorised float64 evaluation of R, m, n at the %d program nodes: %.2f s' % (int(np.sum(ch.u_of_t(EA.nodes(48)) <= UST + 1e-9)) * 37 * 15, tgrid), flush=True)
    # densified float check (not rigorous): 4x denser Lobatto grid with the axes and the end node u = u*
    tg0 = time.time(); td = np.linspace(T0, T1, 4 * 24 + 1); sd = np.cos(np.pi * np.arange(4 * 36 + 1) / (4 * 36))[::-1]; xd = np.cos(np.pi * np.arange(61) / 60)[::-1]
    vd = {}
    for k in FIELDS:
        C = Z[k]; vd[k] = np.einsum('ijk,ai,bj,ck->abc', C, Ch.chebvander(td, C.shape[0] - 1), Ch.chebvander(sd, C.shape[1] - 1), Ch.chebvander(xd, C.shape[2] - 1))
    X = xd[None, None, :]; P = (2 * (1 + X) * vd['m'] - (1 - X) * vd['n']) / 3; Q = (2 * (1 - X) * vd['n'] - (1 + X) * vd['m']) / 3
    lamd = vd['R'] ** 2 * np.minimum.reduce([np.exp(-2 * (P + Q)), np.exp(2 * P), np.exp(2 * Q)])
    print('dense float grid %dx%dx%d (axes in, u* in): inf R %.10g, inf lambda_M %.10g (%.1f s)' % (len(td), len(sd), len(xd), vd['R'].min(), lamd.min(), time.time() - tg0), flush=True)
    print('seed %d u* %g (last grid u %.4f): grid inf R %.10g, inf lambda_M %.10g' % (SEED, UST, ulast, gR, gL), flush=True)
    for which, name, g_ in ((0, 'R', gR), (1, 'lambda_M', gL)):
        lo, hi, nev, dt, left = bnb(which)
        print('%s: rigorous inf in [%.10g, %.10g] (tol %g); grid %.10g; log10 grid/rig_lo %.5f; boxes %d, %.0f s, %.1f ms/box, open %d'
              % (name, lo, hi, TOL, g_, math.log10(g_ / lo), nev, dt, 1e3 * dt / nev, left), flush=True)
