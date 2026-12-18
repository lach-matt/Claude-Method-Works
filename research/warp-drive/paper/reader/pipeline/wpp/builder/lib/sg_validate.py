"""SLAB-G validation against the evaluator levelM_dz.py (38c26247), through its dump copy ev/levelM_sg.py, in the four
cases of COMB27's XSC records.  usage: python3 validate.py DUMP.npz RECORD.json [K ...]

Every quantity is in log10 unless stated.  Leaves:
  SF_o, SF_i  the two face integrals of S_F without mu^(-3/2) and the post-factor qm (the record's SFoi carry mu^(-3/2))
  SM_A, SM_B  the two parts of S_M (the record's SMab[0:2], with q3, q4 and mu^(-3/2))
Columns (each differs from the one before by one thing):
  E     the record's value;  E'  reproduced from the dump (must equal E)
  Et    the evaluator's u-slices and quadrature with the TEXT's bracket forms (S_M only): Et - E' is the bracket form (i)
  Tuv   the text's tau-faces, phi(u, v), fine sampled quadrature of the stub (not a bound): Tuv - Et is u-slices -> faces
        (ii, with the grid's end at u*) and quadrature
  Ttau  the same with phi(tau1, tau2): Ttau - Tuv is the weight's argument (iii)
  B(K)  the slab sum with K slabs, phi(tau1, tau2), an upper bound of the stub's text integral: B - Ttau is the slack (iv)
"""
import sys, os, json, math, time
from fractions import Fraction as Fr
import numpy as np
import slabg
from slabg import Domain, Slabs, IV, KAP, KAPP, HALF
from phi import PLRate
from provider import GridFloatProvider
import integrals as IG

LN10 = math.log(10)


def logtrap(ly, x):
    m = ly.max(); return m + math.log(np.trapezoid(np.exp(ly - m), x))


def logadd(a, b):
    m = max(a, b); return m + math.log(math.exp(a - m) + math.exp(b - m))


def load(fn):
    z = np.load(fn); return {k: z[k] for k in z.files}


def record(fn):
    J = json.load(open(fn)); R = J[list(J)[0]]; return R['rule']['1|-']


def setup(D):
    uu, vv = D['g_uu'], D['g_vv']; nu, nv = len(uu), len(vv); nx = D['F4_m_nodes'].shape[2]
    sh = (nu, nv, nx)
    R = lambda k: np.asarray(D[k], float).reshape(sh)
    mu = float(D['g_mu']); KAPf = float(D['g_KAP'])
    O2, c = R('g_O2'), R('g_c')
    kk2 = R('sg_kk2') if 'sg_kk2' in D else (1 / R('g_zlb') + np.maximum(1 / c, 1 / KAPf)) / (2 * O2)
    A = dict(ao=R('e_ao'), ai=R('e_ai'),
             Om=2 * O2 * np.sqrt(1 + c / KAPf), m=D['F4_m_nodes'], v6R3=D['F4_v6R3'], v4R3=D['F4_v4R3'],
             v8R3=D['F4_v4R3'] ** 2 * R('g_R') ** 3, kk2=kk2, k2p=R('g_k2p_'), k0u=R('g_k0u_'), kmu=R('g_kmu_'),
             w1=R('sg_w1'), w2=R('sg_w2_'), lG=np.broadcast_to(D['sg_lG'], (nu * nv * nx,)).reshape(sh),
             lJG=np.broadcast_to(D['sg_lJG'], (nu * nv * nx,)).reshape(sh), LP2=D['sg_LP2_'].reshape(sh), D=R('g_Ddg'),
             dg2=2 * R('g_dgam') ** 2, kg=R('g_SD_KG'), l2=np.broadcast_to(D['sg_l2pt'], (nu * nv * nx,)).reshape(sh))
    C3 = math.sqrt(float(np.median(D['FQ_px3'] / (2 * D['F4_x3'])))); C4 = math.sqrt(float(np.median(D['FQ_px4h'] / D['F4_x4'])))
    UM = np.exp(np.linspace(math.log(0.1), math.log(1e5), 49))
    sc = dict(mu=mu, cA=float(D['g_cMq1']) * float(D['g_q3u']), cB=float(D['g_cMq2']) * float(D['g_q4u']), C3=C3, C4=C4,
              U_Om=IV(np.asarray(D['g_SH_UGS'], float)), UM=IV(UM))
    ro = PLRate(uu, D['g_a_o'], -10); ri = PLRate(vv, D['g_a_i'], 0.5)
    checks = dict(
        Om_face=float(np.max(np.abs(A['Om'].max(axis=(1, 2)) / D['g_Om_t'] - 1))),
        kk2_face=float(np.max(np.abs(kk2.max(axis=(1, 2)) / D['g_kk2t'] - 1))),
        m_face=float(np.max(np.abs(A['m'].max(axis=(1, 2)) / D['F4_mt'] - 1))),
        x3_face=float(np.max(np.abs(A['v6R3'].max(axis=(1, 2)) / D['F4_x3'] - 1))),
        x4_face=float(np.max(np.abs(A['v8R3'].max(axis=(1, 2)) / D['F4_x4'] - 1))),
        l2_face=float(np.max(np.abs(A['l2'].max(axis=(1, 2)) / D['sg_l2'] - 1))),
        C3_spread=float(np.ptp(D['FQ_px3'] / (2 * D['F4_x3'])) / C3 ** 2), C4_spread=float(np.ptp(D['FQ_px4h'] / D['F4_x4']) / C4 ** 2),
        phi=float(np.max(np.abs(np.array([[float(ro.Phi(a) + ri.Phi(b)) for b in vv] for a in uu]) - D['g_phi']))))
    P = GridFloatProvider(uu, vv, A, sc, (ro, ri))
    return dict(P=P, A=A, sc=sc, uu=uu, vv=vv, sh=sh, mu=mu, ro=ro, ri=ri, checks=checks, UM=UM)


# ------------------------------------------------------------------ the evaluator's leaves, reproduced from the dump
def eval_leaves(D):
    uu, vv = D['g_uu'], D['g_vv']; sh = tuple(int(x) for x in D['g_sh']); mu = float(D['g_mu'])
    lef = (D['g_phi'] / 2)[:, :, None]; ephi_t = D['g_phi'][:, -1] / 2
    lo = -1.5 * math.log(mu) + logtrap((np.log(D['e_ao']).reshape(sh) + lef).max(axis=(1, 2)), uu)
    li = -1.5 * math.log(mu) + logtrap((np.log(D['e_ai']).reshape(sh) + lef).max(axis=(0, 2)), vv)
    q3, q4 = float(D['g_q3u']), float(D['g_q4u'])
    la = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(q3 * D['e_SMu0']), uu)
    lb = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(q4 * D['e_SMu1']), uu)
    # the factors as the evaluator forms them (normalised by [k2]_t; cf. levelM_dz 2228)
    wS = D['g_Om_t'] * D['g_mt'] * D['g_kk2t']
    smA = wS * float(D['g_cMq1']) * D['d_X1u'] * D['d_Y1u']; smB = wS * float(D['g_cMq2']) * D['d_X2u'] * D['g_Y2']
    return dict(SF_o=lo / LN10, SF_i=li / LN10, SM_A=la / LN10, SM_B=lb / LN10,
                SMu_check=float(max(np.max(np.abs(smA / D['e_SMu0'] - 1)), np.max(np.abs(smB / D['e_SMu1'] - 1)))))


# -------------------------------------------- the text's bracket forms on the evaluator's u-slices (S_M; difference i)
def text_rows(st, D):
    """per u-row (the evaluator's face = the grid column) the text's factors, with the evaluator's quadrature"""
    A, sc, mu = st['A'], st['sc'], st['mu']
    F = lambda a: a.max(axis=(1, 2))
    x3, x4, Om, m, kk2 = F(A['v6R3']), F(A['v8R3']), F(A['Om']), F(A['m']), F(A['kk2'])
    XA = F(A['k2p'] + A['w1'] * A['k0u'])
    XB = F(A['lG'] * np.sqrt(A['k2p']) + (A['lJG'] + math.sqrt(mu) * np.sqrt(A['w2'])) * np.sqrt(A['kmu']))
    X1 = sc['C3'] * np.sqrt(x3) * np.sqrt(XA); X2 = sc['C4'] * np.sqrt(x4) * XB
    U = sc['U_Om'].hi; UM = st['UM']
    l2 = F(A['l2']); t31 = F(A['v6R3'] * A['dg2'])
    t30 = np.array([F(A['v6R3'] * (uM + 18 * A['D'] ** 2 / uM)) for uM in UM])
    circ = np.sqrt(np.min(mu * t30 + (t31[None, :] / UM[:, None]) * l2[None, :] ** 2, axis=0) * kk2)
    best = circ.copy(); ch = np.full(len(x3), -1); n = 0
    opts = [(u, f) for u in U for f in (1, 2)]
    for n, (u, f) in enumerate(opts):
        c0 = (u + 18 * A['D'] ** 2 / u) if f == 1 else (u + 6 * A['D']); c1 = (2.0 if f == 1 else 1.0) / u
        y = np.sqrt(F(A['v6R3'] * (mu * c0 * A['k2p'] + c1 * A['LP2'])))
        k = y < best; best = np.where(k, y, best); ch = np.where(k, n, ch)
    Y1 = best
    y2 = np.sqrt(F(A['v4R3'] * np.maximum(1 + 8 * A['D'] ** 2, A['dg2'])) * kk2)
    for (u, f) in opts:
        c0 = (u + 8 * A['D'] ** 2 / u) if f == 1 else (u + 4 * A['D']); c1 = (2.0 if f == 1 else 1.0) / u
        y2 = np.minimum(y2, np.sqrt(F(A['v4R3'] * np.maximum(c0 * A['k0u'], c1 * A['kg']))))
    ephi_t = D['g_phi'][:, -1] / 2
    pa = Om * m * sc['cA'] * X1 * Y1; pb = Om * m * sc['cB'] * X2 * y2
    la = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(pa), st['uu']); lb = -1.5 * math.log(mu) + logtrap(ephi_t + np.log(pb), st['uu'])
    # the evaluator's own factors in the text's units, for the factor-by-factor comparison
    kk2t = D['g_kk2t']
    ev = dict(X1=D['d_X1u'] * np.sqrt(kk2t), Y1=D['d_Y1u'] * np.sqrt(kk2t), X2=D['d_X2u'] * np.sqrt(kk2t), Y2=D['g_Y2'] * np.sqrt(kk2t))
    tx = dict(X1=X1, Y1=Y1, X2=X2, Y2=y2)
    ratio = {k: (float(np.min(tx[k] / ev[k])), float(np.median(tx[k] / ev[k])), float(np.max(tx[k] / ev[k]))) for k in tx}
    evch = np.where(D['sg_tk_'] > 0, 1, 0)
    return dict(SM_A=la / LN10, SM_B=lb / LN10, ratio=ratio, choice_rows=ch, n_circ_rows=int((ch < 0).sum()),
                eval_new_rows=int(evch.sum()), rows=len(x3))


# ------------------------------------------------------ fine sampled tau-integrals of the stub (quadrature, not bounds)
def interp(st, name, u, v):
    """the stub at points (u, v): (..., nx)"""
    uu, vv = st['uu'], st['vv']; a = st['A'][name]
    i = np.clip(np.searchsorted(uu, u, side='right') - 1, 0, len(uu) - 2)
    j = np.clip(np.searchsorted(vv, v, side='right') - 1, 0, len(vv) - 2)
    wu = np.clip((u - uu[i]) / (uu[i + 1] - uu[i]), 0, 1)[..., None]; wv = np.clip((v - vv[j]) / (vv[j + 1] - vv[j]), 0, 1)[..., None]
    return (1 - wu) * (1 - wv) * a[i, j] + wu * (1 - wv) * a[i + 1, j] + (1 - wu) * wv * a[i, j + 1] + wu * wv * a[i + 1, j + 1]


def face_points(t, which, us, vs, nv):
    """points of Sigma_1(t, v*) (which 1) or Sigma_2(u*, t) (which 2), (len(t), nv) arrays u, v"""
    k, kp = float(KAP), float(KAPP); t = np.asarray(t, float)[:, None]; s = np.linspace(0, 1, nv)[None, :]
    if which == 1:
        # v from 1/2 to v_top: tau2 <= v*, u >= -10
        vtop = np.minimum((vs - k * (t + 10) - k * kp / 2) / (1 - k * kp), 0.5 + (t + 10) / kp)
        v = 0.5 + s * (vtop - 0.5); u = t - kp * (v - 0.5)
    else:
        utop = np.minimum((us - kp * (t - 0.5) + kp * k * 10) / (1 - k * kp), -10 + (t - 0.5) / k)
        u = -10 + s * (utop + 10); v = t - k * (u + 10)
    return u, v


def phi_float(r, x):
    """Phi of a PLRate at many points, in floats (for the quadrature estimates only; the bounds use the exact Phi)"""
    t = r.nodes_f; a = r.vals_f; x = np.asarray(x, float)
    cum = np.concatenate([[0.0], np.cumsum(0.5 * (a[1:] + a[:-1]) * np.diff(t))])
    k = np.clip(np.searchsorted(t, x, side='right') - 1, 0, len(t) - 2)
    d = np.clip(x - t[k], 0, None); h = t[k + 1] - t[k]
    inner = cum[k] + a[k] * np.minimum(d, h) + (a[k + 1] - a[k]) * np.minimum(d, h) ** 2 / (2 * h)
    val = np.where(x <= t[0], a[0] * (x - t[0]), np.where(x >= t[-1], cum[-1] + a[-1] * (x - t[-1]), inner))
    return val - float(r.off)


NSUB = int(os.environ.get('NSUB', '16'))


def tgrid(lo, hi, nodes, nt, nsub=None):
    """quadrature nodes in t: nt uniform points, and every interval of the evaluator's own nodes (which cluster where its
    integrands are steep: in D* the last u steps are 5e-4) cut into nsub pieces"""
    nsub = NSUB if nsub is None else nsub
    x = [np.linspace(lo, hi, nt)]
    nd = np.asarray(nodes, float); nd = nd[(nd > lo) & (nd < hi)]
    e = np.concatenate([[lo], nd, [hi]])
    for a, b in zip(e[:-1], e[1:]):
        x.append(np.linspace(a, b, nsub + 1))
    return np.unique(np.concatenate(x))


def T_SF(st, us, vs, mode, nt=1200, nv=300):
    ro, ri = st['ro'], st['ri']
    out = {}
    for which, nm, lo, hi in ((1, 'ao', -10.0, us), (2, 'ai', 0.5, vs)):
        t = tgrid(lo, hi, st['uu'] if which == 1 else st['vv'], nt)
        gm = []
        for c in range(0, len(t), 200):
            tc = t[c:c + 200]
            u, v = face_points(tc, which, us, vs, nv)
            f = interp(st, nm, u, v).max(axis=2)
            if mode == 'tau':
                a = u + float(KAPP) * (v - 0.5); b = v + float(KAP) * (u + 10)
            else:
                a, b = u, v
            ph = phi_float(ro, a) + phi_float(ri, b)
            gm.append((np.log(f) + ph / 2).max(axis=1))
        out[which] = (-1.5 * math.log(st['mu']) + logtrap(np.concatenate(gm), t)) / LN10
    return out


def _T_SF_old(st, us, vs, mode, nt=1200, nv=300):
    ro, ri = st['ro'], st['ri']
    out = {}
    for which, nm, lo, hi in ((1, 'ao', -10.0, us), (2, 'ai', 0.5, vs)):
        t = np.linspace(lo, hi, nt)
        u, v = face_points(t, which, us, vs, nv)
        f = interp(st, nm, u, v).max(axis=2)
        if mode == 'tau':
            a = u + float(KAPP) * (v - 0.5); b = v + float(KAP) * (u + 10)
        else:
            a, b = u, v
        ph = phi_float(ro, a) + phi_float(ri, b)
        g = np.log(f) + ph / 2
        out[which] = (-1.5 * math.log(st['mu']) + logtrap(g.max(axis=1), t)) / LN10
    return out


def T_SM(st, us, vs, mode, nt=500, nv=200):
    """on the t grid of tgrid, in chunks of t (the arrays are (nt, nv, nx) per point function)"""
    t = tgrid(-10.0, us, st['uu'], nt)
    la, lb = [], []
    for c in range(0, len(t), 100):
        r = _T_SM_rows(st, us, vs, mode, t[c:c + 100], nv)
        la.append(r[0]); lb.append(r[1])
    mu = st['mu']
    return dict(SM_A=(-1.5 * math.log(mu) + logtrap(np.concatenate(la), t)) / LN10,
                SM_B=(-1.5 * math.log(mu) + logtrap(np.concatenate(lb), t)) / LN10)


def _T_SM_rows(st, us, vs, mode, t, nv):
    A, sc, mu = st['A'], st['sc'], st['mu']; ro, ri = st['ro'], st['ri']
    u, v = face_points(t, 1, us, vs, nv)
    G = {k: interp(st, k, u, v) for k in A if k not in ('ao', 'ai')}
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
    if mode == 'tau':
        ph = phi_float(ro, t) + float(ri.Phi(vs))
    else:
        # w_t's phi(t, v*) is Phi_o(t) + Phi_i(v*) in both readings (the evaluator's ephi_t at u = t is the same)
        ph = phi_float(ro, t) + float(ri.Phi(st['vv'][-1]))
    pa = Om * m * sc['cA'] * X1 * Y1; pb = Om * m * sc['cB'] * X2 * Y2
    return ph / 2 + np.log(pa), ph / 2 + np.log(pb)


MIX = float(os.environ.get('MIX', '0.2'))


def logdens(r, lo, hi):
    """log of MIX/L + (1 - MIX) e^(Phi/2)/Z on [lo, hi] (floats: it only places the slab ends, which are then exact)"""
    def f(x):
        e = 0.5 * phi_float(r, x); e = e - e.max(); w = np.exp(e); w = w / np.trapezoid(w, x)
        return np.log(MIX / (hi - lo) + (1 - MIX) * w)
    return f


def save(o, fn):
    json.dump(o, open(fn, 'w'), indent=1, default=lambda x: x.tolist() if hasattr(x, 'tolist') else str(x))


def run(dumpfn, recfn, Ks=(50, 200, 800), us=None, dmax=6, quick=False, fn=None):
    t0 = time.time()
    D = load(dumpfn); rec = record(recfn)
    st = setup(D)
    us_f = float(D['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
    vs = 3.5
    E = dict(SF_o=rec[29]['SFoi'][0], SF_i=rec[29]['SFoi'][1], SM_A=rec[29]['SMab'][0], SM_B=rec[29]['SMab'][1])
    Ep = eval_leaves(D)
    out = dict(dump=dumpfn, record=recfn, checks=st['checks'], E=E, Erepro={k: Ep[k] for k in E}, SMu_check=Ep['SMu_check'],
               record_lSF=rec[23], record_lSM=rec[24], log_qm=rec[26], grid=dict(nu=len(st['uu']), nv=len(st['vv']), nx=st['sh'][2],
               u_last=float(st['uu'][-1]), u_first=float(st['uu'][0])))
    tr = text_rows(st, D)
    out['Et'] = dict(SM_A=tr['SM_A'], SM_B=tr['SM_B']); out['factor_ratio_text_over_eval_rows'] = tr['ratio']
    out['rows_choice'] = dict(circ_rows=tr['n_circ_rows'], eval_new_rows=tr['eval_new_rows'], rows=tr['rows'])
    out['T'] = {}
    for mode in ('uv', 'tau'):
        sf = T_SF(st, us_f, vs, mode); sm = T_SM(st, us_f, vs, mode)
        out['T'][mode] = dict(SF_o=sf[1], SF_i=sf[2], SM_A=sm['SM_A'], SM_B=sm['SM_B'])
    out['T_time'] = time.time() - t0
    out['B'] = {}
    # order: everything cheap first, so a timeout cuts only the last step.  S_F at every K; S_M at all but the largest
    # K; uv (S_F only: S_M's weight w_t is the same in both readings) at the middle K; S_M at the largest K last,
    # on the cells already refined by S_F at that K
    Km = Ks[len(Ks) // 2]
    seq = [('tau', K, 'FM' if (K != Ks[-1] or len(Ks) == 1) else 'F') for K in Ks]
    if not quick:
        seq.insert(len(Ks) - 1 if len(Ks) > 1 else 1, ('uv', Km, 'F'))
    if len(Ks) > 1 and Ks[-1] <= int(os.environ.get('SMKMAX', '100000')):
        seq.append(('tau', Ks[-1], 'M'))        # SMKMAX: no S_M above it (its cost, not its bound)
    keep = {}
    lmu = -1.5 * math.log10(st['mu'])
    for mode, K, parts in seq:
        key = '%s|%d' % (mode, K)
        t1 = time.time()
        if key in keep:
            A, S1, S2 = keep[key]
        else:
            A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode=mode, dmax=dmax)
            if MIX >= 1:
                S1 = Slabs.uniform(-10, us_fr, K); S2 = Slabs.uniform(HALF, Fr(7, 2), K)
            else:
                # slabs of equal mass of MIX/L + (1 - MIX) e^(Phi/2)/Z: the weight that multiplies each slab's maximum
                S1 = Slabs.by_density(-10, us_fr, K, logdens(st['ro'], -10.0, us_f))
                S2 = Slabs.by_density(HALF, Fr(7, 2), K, logdens(st['ri'], 0.5, vs))
            keep[key] = (A, S1, S2)
            out['B'][key] = dict(K=K, K1=S1.K, K2=S2.K, base_cells=len(A.C), ext=dict((k, float(v)) for k, v in A.ext.items()), mix=MIX,
                                 min_width=[float(min(S.e[i + 1] - S.e[i] for i in range(S.K))) for S in (S1, S2)])
        b = out['B'][key]
        if 'F' in parts:
            rf = IG.S_F(A, S1, S2)
            b.update(SF_o=math.log10(rf['o']) + lmu, SF_i=math.log10(rf['i']) + lmu, label_SF=rf['label'],
                     refinements_SF=rf['nref'], cand_cells_SF=rf['ncells'], time_SF=time.time() - t1)
        t2 = time.time()
        if 'M' in parts:
            rm = IG.S_M(A, S1)
            b.update(SM_A=math.log10(rm['A']) + lmu, SM_B=math.log10(rm['B']) + lmu, label_SM=rm['label'],
                     refinements_SM=rm['nref'], n_circ=rm['n_circ'], n_form2=rm['n_form2'], time_SM=time.time() - t2)
        b['cells'] = len(A.C)
        b['label'] = slabg.weakest(*[b[k] for k in ('label_SF', 'label_SM') if k in b])
        print(mode, K, parts, {k: round(v, 5) if isinstance(v, float) else v for k, v in b.items()}, flush=True)
        if fn:
            out['time'] = time.time() - t0; save(out, fn)      # after every step: a timeout keeps what was done
    out['time'] = time.time() - t0
    return out


if __name__ == '__main__':
    Ks = [int(a) for a in sys.argv[3:]] or [50, 200, 800]
    fn = sys.argv[1].replace('.npz', os.environ.get('VALSFX', '_valw.json')).split('/')[-1]
    o = run(sys.argv[1], sys.argv[2], Ks, fn=fn)
    save(o, fn)
    print(json.dumps({k: o[k] for k in ('checks', 'E', 'Erepro', 'Et', 'T', 'SMu_check')}, indent=1, default=str))
    print('wrote', fn)
