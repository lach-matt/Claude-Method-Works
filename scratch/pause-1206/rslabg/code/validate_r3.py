"""[R-SLAB-G copy validate_r3: ONLY=S runs the S-norms alone] SLAB-G validation of r_w, r_M, eps_M and the S-norms of eps against the evaluator (dump2: levelM_sg2.py), per case.
usage: python3 validate_r.py DUMP2.npz RECORD.json [K ...]
Leaves (natural numbers, not logs): Rrho, R0 (r_w's coefficients of rho and eta_0, the evaluator's u-slice form with its
level picks), rMr, rM0 (r_M's), eMc (eps_M / (rho eta_0)), conv_s = S[s_N[2Ric]], conv_r = S[the rho part's function].
Columns: E (the evaluator, from the dump), E' (reproduced from the dump's point arrays), B(K) slab bounds, 'tau' (text)
and 'uv' (the evaluator's phi) modes; for the S-norms also without e^(-phi) (the evaluator's weight 1)."""
import sys, json, math, time
from fractions import Fraction as Fr
import numpy as np
import slabg
from slabg import Domain, Slabs, IV, HALF
from provider import GridFloatProvider
import integrals as IG
import validate as V


def setup_r(D):
    st = V.setup(D)
    sh = st['sh']; nu, nv, nx = sh
    R = lambda k: np.asarray(D[k], float).reshape(sh)
    TLEV = D['g_TLEV']; tb = float(D['g_tb_'])
    kT = int(np.searchsorted(TLEV, tb * (1 - 1e-12)))
    T = TLEV[min(kT, len(TLEV) - 1)] * (1.0 if kT < len(TLEV) else tb / TLEV[-1])
    k2 = R('g_k2')
    rs = lambda k: np.broadcast_to(np.asarray(D['r_' + k], float).ravel() if np.asarray(D['r_' + k]).size > 1 else D['r_' + k], (nu * nv * nx,)).reshape(sh)
    Cr = rs('fx') * np.maximum(T * rs('ra'), T * rs('rb') + k2)
    A = st['A']
    A.update(bro=rs('Ao') * Cr, bri=rs('Ai') * Cr, b0o=rs('b0o'), b0i=rs('b0i'),
             v6=D['F4_v6R3'] * R('g_R') ** 3, v4=D['F4_v4R3'] * R('g_R') ** 3, k2z=k2, vol=2 * math.pi ** 2 * R('g_R') ** 3)
    O2, c = R('g_O2'), R('g_c')
    sN = R('g_sigN') * R('g_ric'); sr = np.asarray(D['r_convr_f'], float).reshape(sh)
    A.update(so_N=A['vol'] * (2 * O2 * sN) ** 2, si_N=A['vol'] * (2 * np.sqrt(c) * O2 * sN) ** 2,
             so_r=A['vol'] * (2 * O2 * sr) ** 2, si_r=A['vol'] * (2 * np.sqrt(c) * O2 * sr) ** 2)
    sc = dict(st['sc'], rmn=float(D['g_rmn']), Tq=float(D['g_Tq']), xz=float(D['k_xl']))
    P = GridFloatProvider(st['uu'], st['vv'], A, sc, (st['ro'], st['ri']))
    st.update(P=P, A=A, sc=sc, T=T, kT=kT, sN=sN, sr=sr)
    return st


def snorm_np(st, D, sfun, wt=None):
    """the evaluator's Snorm (levelM_dz 480): u-slices, max over x separately, e^(-phi) omitted (wt = 1)"""
    sh = st['sh']; uu, vv = st['uu'], st['vv']
    O2, c, R = (np.asarray(D[k], float).reshape(sh) for k in ('g_O2', 'g_c', 'g_R'))
    so = 2 * O2 * sfun.reshape(sh); si = 2 * np.sqrt(c) * O2 * sfun.reshape(sh)
    Ro = (2 * np.pi ** 2 * R ** 3).max(axis=2); wt = 1.0 if wt is None else wt
    No = np.sqrt(np.trapezoid(wt * so.max(axis=2) ** 2 * Ro, vv, axis=1)); Ni = np.sqrt(np.trapezoid(wt * si.max(axis=2) ** 2 * Ro, uu, axis=0))
    return float(np.trapezoid(No, uu) + np.trapezoid(Ni, vv))


def evaluator_leaves(st, D):
    sh = st['sh']; uu, vv = st['uu'], st['vv']; mu = st['mu']; A = st['A']
    face = lambda f: f.reshape(sh).max(axis=(1, 2))
    integ = lambda Fo, Fi: np.trapezoid(face(Fo), uu) + np.trapezoid(Fi.reshape(sh).max(axis=(0, 2)), vv)
    ephi_t = D['g_phi'][:, -1] / 2
    lt = lambda y: math.exp(V.logtrap(ephi_t + np.log(y), uu))
    q3, q4, rmn, Tq = float(D['g_q3u']), float(D['g_q4u']), float(D['g_rmn']), float(D['g_Tq'])
    E = dict(Rrho=float(D['e_Rrho'][st['kT']]) if st['kT'] < len(D['e_Rrho']) else float(D['e_Rrho'][-1]) * float(D['g_tb_']) / float(D['g_TLEV'][-1]),
             R0=float(D['g_t0b_']) * float(D['e_R0']), rMr=float(D['g_rMr']), rM0=float(D['g_rM0']), eMc=float(D['g_eMc']),
             conv_s=float(D['g_conv_s']), conv_r=float(D['g_conv_r']))
    Ep = dict(Rrho=mu ** -1.5 * integ(A['bro'], A['bri']), R0=float(D['g_t0b_']) * mu ** -1.5 * integ(A['b0o'], A['b0i']),
              rMr=mu ** -1.5 * lt(q3 * rmn ** 1.5 * D['e_RMRu0'] + q4 * Tq * rmn ** 2 * D['e_RMRu1']),
              rM0=lt(q3 * D['e_RM0u0'] + q4 * D['e_RM0u1']), eMc=q4 * Tq * rmn ** 2 * lt(D['e_EMu']),
              conv_s=snorm_np(st, D, st['sN']), conv_r=snorm_np(st, D, st['sr']))
    # sig_x as the evaluator forms it, against the dumped one
    fa = D['g_facearea'][:, -1]
    sigchk = float(np.max(np.abs(face(A['k2z']) * np.sqrt(fa) / (1 - float(D['k_xl'])) / D['sg_sig_x'] - 1)))
    return E, Ep, sigchk


def run(dumpfn, recfn, Ks=(50, 200, 800)):
    t0 = time.time()
    D = V.load(dumpfn); rec = V.record(recfn)
    st = setup_r(D)
    us_f = float(D['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
    E, Ep, sigchk = evaluator_leaves(st, D)
    rho = 10 ** rec[2]; eta0 = 10 ** rec[4]; r = rec[8]
    out = dict(dump=dumpfn, record=recfn, E=E, Erepro=Ep, sig_check=sigchk, rho=rho, eta0=eta0, r=r, T_level=st['T'], kT=st['kT'],
               rates_nonneg=bool(min(np.min(D['g_a_o']), np.min(D['g_a_i'])) >= 0), B={})
    import os
    MODES = os.environ.get('MODES', 'tau,uv').split(',')
    SL = os.environ.get('SLABS', 'uniform')
    out['slabs'] = SL; out['modes'] = MODES
    for mode in MODES:
        for K in (Ks if mode == 'tau' else Ks[len(Ks) // 2: len(Ks) // 2 + 1]):
            t1 = time.time()
            A = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode=mode)
            if SL == 'mass':     # R-SLAB-G copy: validate.py's equal-mass slabs (MIX 0.2), as the S_F/S_M validation used
                S1 = Slabs.by_density(-10, us_fr, K, V.logdens(st['ro'], -10.0, us_f))
                S2 = Slabs.by_density(HALF, Fr(7, 2), K, V.logdens(st['ri'], 0.5, 3.5))
            else:
                S1 = Slabs.uniform(-10, us_fr, K); S2 = Slabs.uniform(HALF, Fr(7, 2), K)
            ONLY = os.environ.get('ONLY', '')
            if ONLY in ('S', 'SW'):   # R-SLAB-G: S-norms only (slack of conv_s, conv_r with K); SW adds r_w
                if ONLY == 'SW':
                    rw = IG.r_w(A, S1, S2, ('bro', 'bri')); r0 = IG.r_w(A, S1, S2, ('b0o', 'b0i'), factor=float(D['g_t0b_']))
                t2 = t3 = time.time()
            else:
                rw = IG.r_w(A, S1, S2, ('bro', 'bri')); r0 = IG.r_w(A, S1, S2, ('b0o', 'b0i'), factor=float(D['g_t0b_']))
                t2 = time.time()
                sm = IG.S_M(A, S1); rm = IG.r_M(A, S1, sm)
                t3 = time.time()
            sn = {}
            DEPTHS = [int(x) for x in os.environ.get('DEPTHS', '0').split(',')]     # R-SLAB-G: the S-norm's line depth
            for d in DEPTHS:
                for nm in ('N', 'r'):
                    for wt in (True, False):
                        s = IG.S_norm(A, S1, S2, lambda g, o, nm=nm: g('so_' + nm), lambda g, o, nm=nm: g('si_' + nm), weight=wt, depth=d)
                        sn['%s|%s%s' % (nm, 'w' if wt else '1', '' if d == DEPTHS[0] else '|d%d' % d)] = s['S']
                if d != DEPTHS[0]:
                    print('  depth', d, {k: '%.6g' % v for k, v in sn.items() if k.endswith('|d%d' % d)}, '%.0f s' % (time.time() - t1), flush=True)
            t4 = time.time()
            if ONLY in ('S', 'SW'):
                B = dict(conv_s=sn['N|1'], conv_s_w=sn['N|w'], conv_r=sn['r|1'], conv_r_w=sn['r|w'], cells=len(A.C), t_S=t4 - t3, K=K,
                         depths=os.environ.get('DEPTHS', '0'), **{('conv_s' if k[0] == 'N' else 'conv_r') + ('_w' if '|w' in k else '') + k[3:].replace('|', '_'): v for k, v in sn.items() if '|d' in k})
                if ONLY == 'SW':
                    B.update(Rrho=rw['R'], R0=r0['R'], t_rw=t2 - t1)
                out['B']['%s|%d' % (mode, K)] = B
                print(mode, K, {k: ('%.6g' % v if isinstance(v, float) else v) for k, v in B.items()}, flush=True)
                continue
            # the text's combined r_w at the record's (rho, eta_0): sup of the sum, not the sum of sups
            A.P.A['bc_o'] = rho * A.P.A['bro'] + eta0 * float(D['g_t0b_']) * A.P.A['b0o']
            A.P.A['bc_i'] = rho * A.P.A['bri'] + eta0 * float(D['g_t0b_']) * A.P.A['b0i']
            A.P.labels['bc_o'] = A.P.labels['bc_i'] = 'FLOAT'
            rc = IG.r_w(A, S1, S2, ('bc_o', 'bc_i'))
            B = dict(Rrho=rw['R'], R0=r0['R'], rMr=rm['rMr'], rM0=rm['rM0'], eMc=rm['eMc'],
                     conv_s=sn['N|1'], conv_s_w=sn['N|w'], conv_r=sn['r|1'], conv_r_w=sn['r|w'],
                     rw_text_at_record=rc['R'], rw_split_at_record=rho * rw['R'] + eta0 * r0['R'],
                     r_rho_side=rho * (rw['R'] + rm['rMr']), r_eta_side=eta0 * (r0['R'] + rm['rM0']), r_half=r / 2,
                     epsM=rho * eta0 * rm['eMc'], cells=len(A.C), t_rw=t2 - t1, t_rM=t3 - t2, t_S=t4 - t3, K=K,
                     n_circ=sm['n_circ'])
            out['B']['%s|%d' % (mode, K)] = B
            print(mode, K, {k: ('%.6g' % v if isinstance(v, float) else v) for k, v in B.items()}, flush=True)
    out['time'] = time.time() - t0
    return out


if __name__ == '__main__':
    Ks = [int(a) for a in sys.argv[3:]] or [50, 200, 800]
    o = run(sys.argv[1], sys.argv[2], Ks)
    import os
    fn = sys.argv[1].replace('.npz', '_valr_%s%s.json' % (os.environ.get('SLABS', 'uniform'), ('_' + os.environ['ONLY'] + ('_D' + os.environ['DEPTHS'].replace(',', '') if os.environ.get('DEPTHS') else '')) if os.environ.get('ONLY') in ('S', 'SW') else '')).split('/')[-1]
    json.dump(o, open(fn, 'w'), indent=1, default=lambda x: x.tolist() if hasattr(x, 'tolist') else str(x))
    print(json.dumps({k: o[k] for k in ('E', 'Erepro', 'sig_check', 'rho', 'eta0', 'r', 'rates_nonneg')}, indent=1, default=str))
    print('wrote', fn)
