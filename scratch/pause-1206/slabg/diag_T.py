"""how much the quadrature T of S_M moves with the face sampling (nv) and the t grid (nt): T is a sampled estimate of the
text's tau-integral of the stub, and S_M multiplies ~8 separately sampled face suprema (each sampled from below)"""
import sys, math, numpy as np
from fractions import Fraction as Fr
import validate as V
dump = sys.argv[1]
D = V.load(dump); st = V.setup(D)
us = float(D['g_ust']); vs = 3.5
A, sc, mu = st['A'], st['sc'], st['mu']; ro = st['ro']; ri = st['ri']


def factors(t, nv):
    u, v = V.face_points(t, 1, us, vs, nv)
    G = {k: V.interp(st, k, u, v) for k in A if k not in ('ao', 'ai')}
    F = lambda a: a.max(axis=(1, 2))
    x3, x4, Om, m, kk2 = F(G['v6R3']), F(G['v8R3']), F(G['Om']), F(G['m']), F(G['kk2'])
    XA = F(G['k2p'] + G['w1'] * G['k0u'])
    XB = F(G['lG'] * np.sqrt(G['k2p']) + (G['lJG'] + math.sqrt(mu) * np.sqrt(G['w2'])) * np.sqrt(G['kmu']))
    X1 = sc['C3'] * np.sqrt(x3) * np.sqrt(XA); X2 = sc['C4'] * np.sqrt(x4) * XB
    UM = st['UM']; l2 = F(G['l2']); t31 = F(G['v6R3'] * G['dg2'])
    t30 = np.array([F(G['v6R3'] * (uM + 18 * G['D'] ** 2 / uM)) for uM in UM])
    Y1 = np.sqrt(np.min(mu * t30 + (t31[None, :] / UM[:, None]) * l2[None, :] ** 2, axis=0) * kk2)
    for u_ in sc['U_Om'].hi:
        for f in (1, 2):
            c0 = (u_ + 18 * G['D'] ** 2 / u_) if f == 1 else (u_ + 6 * G['D']); c1 = (2.0 if f == 1 else 1.0) / u_
            Y1 = np.minimum(Y1, np.sqrt(F(G['v6R3'] * (mu * c0 * G['k2p'] + c1 * G['LP2']))))
    Y2 = np.sqrt(F(G['v4R3'] * np.maximum(1 + 8 * G['D'] ** 2, G['dg2'])) * kk2)
    for u_ in sc['U_Om'].hi:
        for f in (1, 2):
            c0 = (u_ + 8 * G['D'] ** 2 / u_) if f == 1 else (u_ + 4 * G['D']); c1 = (2.0 if f == 1 else 1.0) / u_
            Y2 = np.minimum(Y2, np.sqrt(F(G['v4R3'] * np.maximum(c0 * G['k0u'], c1 * G['kg']))))
    return dict(Om=Om, m=m, X1=X1, Y1=Y1, X2=X2, Y2=Y2)


def T(nt, nv, chunk=25):
    t = np.linspace(-10.0, us, nt)
    out = {k: [] for k in ('Om', 'm', 'X1', 'Y1', 'X2', 'Y2')}
    for i in range(0, nt, chunk):
        f = factors(t[i:i + chunk], nv)
        for k in out:
            out[k].append(f[k])
    f = {k: np.concatenate(v) for k, v in out.items()}
    ph = V.phi_float(ro, t) + float(ri.Phi(vs))
    pa = f['Om'] * f['m'] * sc['cA'] * f['X1'] * f['Y1']; pb = f['Om'] * f['m'] * sc['cB'] * f['X2'] * f['Y2']
    la = (-1.5 * math.log(mu) + V.logtrap(ph / 2 + np.log(pa), t)) / V.LN10
    lb = (-1.5 * math.log(mu) + V.logtrap(ph / 2 + np.log(pb), t)) / V.LN10
    return la, lb, f, t


import os
RUN = os.environ.get('DIAG_T_SKIP', '0') != '1'
ref = None
for nt, nv in (() if not RUN else  ((500, 200), (500, 800), (500, 3200), (2000, 800))):
    la, lb, f, t = T(nt, nv)
    if nt == 500 and nv == 200:
        f0 = f
    if nt == 500 and nv == 3200:
        f2 = f
    print('nt %d nv %d  SM_A %.5f SM_B %.5f' % (nt, nv, la, lb), flush=True)
if RUN:
    print('per-factor log10 max over t of (nv 3200 / nv 200):', {k: round(float(np.log10(f2[k] / f0[k]).max()), 5) for k in f0},
      'mean', {k: round(float(np.log10(f2[k] / f0[k]).mean()), 5) for k in f0})
for nt, nv in (((1200, 300), (600, 1200), (1200, 1200)) if RUN else ()):
    r = V.T_SF(st, us, vs, 'tau', nt=nt, nv=nv)
    print('T_SF tau nt %d nv %d  SF_o %.5f SF_i %.5f' % (nt, nv, r[1], r[2]), flush=True)
