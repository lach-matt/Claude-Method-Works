"""WPP end to end: SLAB-G's S_F and r_w (lib/integrals.py, a copy of R-SLAB-G's S/rslabg/code_fix/integrals.py bd46f5fd) run with WPPProvider in
the loop, over a FLOAT base that interpolates the letters, couplings and inputs of the evaluator's dump on SLAB-G's own
grid (SLAB-G's GridFloatProvider, lib/provider.py 1e8ab12f), against SLAB-G's own stub (the evaluator's e_ao, e_ai
interpolated, lib/sg_validate.py = S/slabg/validate.py 7698b6af).  This measures what the proved run costs with the
products of level four formed per cell, and how far the bound with a_o, a_i formed from interpolated letters lies from
the bound with a_o, a_i interpolated.  FLOAT in, FLOAT out: nothing here is a bound of the text's quantity.

usage: python3 wpp_e2e.py WPPDUMP.npz SGDUMP.npz [K ...]"""
import sys, os, json, math, time
from fractions import Fraction as Fr
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'lib'))
import wpp as W
import wpp_validate as WV
import sg_validate as V
import integrals as IG
from slabg import Domain, Slabs
from provider import GridFloatProvider


def base_provider(Dw, c, st, mode):
    """the letters (Lk1..4, LR0..4), couplings (H0..3 = the evaluator's Q11_s) and the inputs of mode E (direct C_P^0,
    C_(P,0)^0) or T (the text's C_P^0 from C_S^h, C_S^f) on SLAB-G's grid, interpolated as SLAB-G interpolates e_ao"""
    sh = st['sh']
    A = {}
    R = lambda a: np.asarray(a, float).reshape(sh) if np.size(a) > 1 else float(a)
    for a in range(1, 5):
        A['Lk%d' % a] = R(Dw['Lk%d' % a])
    for a in range(5):
        A['LR%d' % a] = R(Dw['LR%d' % a])
    for m in range(4):
        A['H%d' % m] = R(Dw['Q11_%d' % m])
    I = WV.inputs_E(Dw, c) if mode == 'E' else WV.inputs_T(Dw, c)
    for k, v in I.items():
        A[k] = R(v)
    gp = GridFloatProvider(st['uu'], st['vv'], A, st['sc'], (st['ro'], st['ri']))
    if os.environ.get('WPPROV_STORE'):                     # WP-PROV switch: the store under WPPProvider (hybrid or pure)
        return wpprov_base(gp, sh)
    return gp


WPPROV = {}


def wpprov_base(gp, sh):
    """WP-PROV: Lk1..Lk4, LR0..LR4, H0..H3 from the store (adapters.wpp_map) over the store's x pieces; every other input,
    and every cell the store refuses, from SLAB-G's stub re-read on those pieces (WPPROV_PURE=1: refuse instead)"""
    sys.path.insert(0, os.environ.get('WPPROV_PATH', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'prov')))
    import storeprov as SP, adapters as AD
    from slabg import IV
    ex = os.environ.get('WPPROV_EXPECT', '')
    St = SP.Store(os.environ['WPPROV_STORE'], os.environ.get('WPPROV_CASE', '1A'), expect=(SP.PILOT_EXPECT[ex] if ex else None))
    xg = np.cos(np.pi * (np.arange(sh[2]) + 0.5) / sh[2])[::-1]          # the evaluator's x nodes (progx.egrid: Gauss)
    pure = os.environ.get('WPPROV_PURE', '0') == '1'
    b = AD.SlabStore(St, AD.wpp_map(), fallback=gp, xg=xg, IV=IV)
    if pure:
        b.pure = True
    b.ntrace = int(os.environ.get('WPPROV_TRACE', '40')); b.compare = os.environ.get('WPPROV_COMPARE', '1') == '1'
    WPPROV['base'] = b; WPPROV['store_args'] = (os.environ['WPPROV_STORE'], os.environ.get('WPPROV_CASE', '1A'), ex)
    return b


def slabs(st, us_fr, us_f, K):
    vs = 3.5
    S1 = Slabs.by_density(-10, us_fr, K, V.logdens(st['ro'], -10.0, us_f))
    S2 = Slabs.by_density(Fr(1, 2), Fr(7, 2), K, V.logdens(st['ri'], 0.5, vs))
    return S1, S2


def s1_check(Dw, Ds, cs):
    """WP-PROV2 step 2c: G forms nothing with s1 itself; s1 enters only through SLAB-G's dump (and the evaluator's).  With
    an s1 file (WPPROV_S1) every dump's k_s1 must equal the file's s1 exactly, else G is refused (exit 3): it needs
    SLAB-G's dump at that s1.  Without one, the dump's k_s1 is used and said so (refused in a pure store run)."""
    sys.path.insert(0, os.environ.get('WPPROV_PATH', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'prov')))
    import s1file
    ks = [('sgdump', float(Ds['k_s1']))] + ([('wppdump', float(Dw['k_s1']))] if 'k_s1' in Dw else [])
    pure = bool(os.environ.get('WPPROV_STORE')) and os.environ.get('WPPROV_PURE', '0') == '1'
    try:
        s1, info = s1file.for_consumer('G', (cs[0], {'-2.0': 'A', '-1.1': 'S'}[cs[1]]), ks[0][1], pure=pure)
    except s1file.S1Refused as e:
        print('REFUSED %s' % e, flush=True); sys.exit(3)
    bad = [(n, k) for n, k in ks if Fr(k) != Fr(s1)]
    if bad:
        print('REFUSED G needs SLAB-G\'s dump at s1 %s (%r): %s' % (info['s1'], s1, ', '.join('the %s has k_s1 %r' % b for b in bad)), flush=True)
        sys.exit(3)
    info['dumps_k_s1'] = dict((n, repr(k)) for n, k in ks)
    return info


def run(wfn, sfn, Ks=(50, 200), mode='E', do_rw=True):
    Dw = WV.load(wfn); Ds = V.load(sfn)
    cs = WV.case_of(wfn); c = WV.CASES[cs]
    s1info = s1_check(Dw, Ds, cs)
    st = V.setup(Ds)
    assert np.array_equal(np.asarray(Dw['e_ao'], float).ravel(), np.asarray(Ds['e_ao'], float).ravel()), 'dumps on different grids'
    us_f = float(Ds['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
    lmu = -1.5 * math.log10(st['mu'])
    base = base_provider(Dw, c, st, mode)
    out = dict(case=c['name'], wppdump=wfn, sgdump=sfn, mode=mode, grid=list(st['sh']), steps=[], s1_used=s1info,
               store=os.environ.get('WPPROV_STORE'), store_pure=os.environ.get('WPPROV_PURE', '0') == '1')
    for K in Ks:
        S1, S2 = slabs(st, us_fr, us_f, K)
        row = dict(K=K)
        # SLAB-G's stub (reference)
        t0 = time.process_time()
        A0 = IG.Assembly(st['P'], Domain(us_fr), st['uu'], st['vv'], mode='tau', dmax=6)
        r0 = IG.S_F(A0, S1, S2)
        row['ref'] = dict(SF_o=math.log10(r0['o']) + lmu, SF_i=math.log10(r0['i']) + lmu, nref=r0['nref'], cells=len(A0.C),
                          cpu=time.process_time() - t0, label=r0['label'])
        # WPP in the loop
        wp = W.WPPProvider(base, c['sb'], c['mu'], float(c['theta']), zeroth='direct' if mode == 'E' else 'text',
                           keep=('ao', 'ai', 'bro', 'bri', 'b0o', 'b0i'))
        t0 = time.process_time()
        A1 = IG.Assembly(wp, Domain(us_fr), st['uu'], st['vv'], mode='tau', dmax=6)
        r1 = IG.S_F(A1, S1, S2)
        t1 = time.process_time()
        row['wpp'] = dict(SF_o=math.log10(r1['o']) + lmu, SF_i=math.log10(r1['i']) + lmu, nref=r1['nref'], cells=len(A1.C),
                          cpu=t1 - t0, label=r1['label'], stats=dict(wp.stats))
        row['diff_dec'] = dict(SF_o=row['wpp']['SF_o'] - row['ref']['SF_o'], SF_i=row['wpp']['SF_i'] - row['ref']['SF_i'])
        if do_rw:
            s0 = dict(wp.stats); t0 = time.process_time()
            rr = IG.r_w(A1, S1, S2, names=('bro', 'bri')); r0_ = IG.r_w(A1, S1, S2, names=('b0o', 'b0i'))
            row['wpp_rw'] = dict(R_rho=float(rr['R']), R_0=float(r0_['R']), nref=(rr['nref'], r0_['nref']), cells=len(A1.C),
                                 cpu=time.process_time() - t0, builds=wp.stats['builds'] - s0['builds'],
                                 built_cells=wp.stats['built_cells'] - s0['built_cells'])
        if 'base' in WPPROV:
            import storeprov as SP, adapters as AD
            row['wpprov'] = WPPROV['base'].account()
            sd, sc, ex = WPPROV['store_args']
            St2 = SP.Store(sd, sc, expect=(SP.PILOT_EXPECT[ex] if ex else None))
            pt, allsame = AD.passthrough(St2, WPPROV['base'].trace, Domain(us_fr))
            row['wpprov']['passthrough'] = pt; row['wpprov']['passthrough_all_same'] = allsame
        out['steps'].append(row)
        print(json.dumps(row, default=str), flush=True)
    return out


if __name__ == '__main__':
    Ks = [int(a) for a in sys.argv[3:]] or [50, 200]
    mode = os.environ.get('WPP_MODE', 'E')
    o = run(sys.argv[1], sys.argv[2], Ks, mode=mode, do_rw=os.environ.get('WPP_RW', '1') != '0')
    print(json.dumps(o, indent=1, default=str))
    if os.environ.get('WPP_OUT'):                          # WP-PROV2 (m5): G's result as a file, which drun hashes
        tmp = os.environ['WPP_OUT'] + '.tmp'
        json.dump(o, open(tmp, 'w'), indent=1, default=str); os.replace(tmp, os.environ['WPP_OUT'])
