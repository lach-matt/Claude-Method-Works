"""WP-PROV, consumer E: WPE's rate test (R-WPE's fixed ratetest.py, read in place) on the R1c cells of a case at a depth
with the R1c rates of that depth, exactly as R-WPE's r2cmp.py runs it, with a switch for the provider:
    --prov stub   WPE's FLOAT stub (wpe/r2/stub.py through R-WPE's copy rwpe/w/r2/stub.py), unchanged: reproduces
                  r2cmp's 'fix' line (adopted) bit for bit;
    --prov store  adapters.SlabStore over the store (WPPROV_STORE, WPPROV_CASE, WPPROV_EXPECT), names by adapters.wpe_map;
                  hybrid: where the store refuses a cell, the stub's value re-read on the store's x pieces (FLOAT);
                  --pure: refuse instead.
usage: e_run.py CASE DEPTH [--prov stub|store] [--pure] [--out OUT.json]"""
import sys, os, time, json, importlib.util, argparse
import numpy as np
from fractions import Fraction as Fr
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
sys.path.insert(0, S + '/rwpe/w/m'); sys.path.insert(0, S + '/rwpe/w/r2'); sys.path.insert(0, S + '/rwpe/w/lib')
from stub import provider, MU_EXACT, USTAR
from slabg import grid_cells, IV
sys.path.insert(0, S + '/rwpprov/w/prov')


def load_mod(name, path):
    sp = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m); return m


def gauss_nodes(n):
    return np.cos(np.pi * (np.arange(n) + 0.5) / n)[::-1]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('case'); ap.add_argument('depth', type=int)
    ap.add_argument('--prov', default='stub'); ap.add_argument('--pure', action='store_true'); ap.add_argument('--out')
    a = ap.parse_args()
    new = load_mod('rt_new', S + '/rwpe/code_fix/ratetest.py')
    t0 = time.process_time()
    P0, Z = provider(a.case)
    N = Z['C'].shape[0] - 1; uu, vv = Z['uu'], Z['vv']; t1, t2 = float(Z['t1']), float(Z['t2'])
    R = np.load('%s/wpe/r1/phi_%s_c%d.npz' % (S, a.case, a.depth)); Pp = R['pairs']
    k = int(np.argmin(np.abs(Pp[:, 0] - t1) + np.abs(Pp[:, 1] - t2)))
    Pr, _ = provider(a.case, rates=(uu, R['tao_%d' % k], vv, R['tai_%d' % k]))
    prov = Pr; acct = None
    if a.prov == 'store':
        import storeprov as SP, adapters as AD
        ex = os.environ.get('WPPROV_EXPECT', '')
        St = SP.Store(os.environ['WPPROV_STORE'], os.environ.get('WPPROV_CASE', a.case), expect=(SP.PILOT_EXPECT[ex] if ex else None))
        nx = Pr.A['B_0_0'].shape[2]
        prov = AD.SlabStore(St, AD.wpe_map(os.environ.get('WPPROV_CASE', a.case)), fallback=None if a.pure else Pr,
                            xg=gauss_nodes(nx), IV=IV, fb_alias=AD.wpe_fb_alias(N, new.S2_UP),
                            rates=(Pr.rates()[:2] if a.pure else None))   # the rates are no store quantity: FLOAT either way
        prov.ntrace = 60; prov.compare = True
    T = new.RateTest(prov, N, MU_EXACT[a.case], Fr(t1), Fr(t2), USTAR[a.case])
    C, _ = grid_cells(T.dom, uu, vv); ids = list(range(len(C)))
    for d in range(a.depth):
        nxt = []
        for i in ids:
            nxt.extend(C.children(i) if C.splittable(i) else [i])
        ids = nxt
    try:
        r = T.test(C, ids)
    except Exception as e:
        if type(e).__name__ != 'Refusal':
            raise
        print('REFUSED %s: %s  (cpu %.1f s)' % (e.kind, e, time.process_time() - t0), flush=True)
        if a.out:
            json.dump(dict(case=a.case, depth=a.depth, prov=a.prov, pure=a.pure, refused=e.kind, msg=str(e),
                           cpu_s=time.process_time() - t0), open(a.out, 'w'), indent=1)
        sys.exit(3)
    lam = r['lam']
    line = 'fix %s depth %d: %d cells, max lam %.13f, %d fail, cpu %.1f s' % (a.case, a.depth, len(ids), lam.max(), int(np.sum(lam > 1)), time.process_time() - t0)
    print(line, flush=True)
    out = dict(case=a.case, depth=a.depth, prov=a.prov, pure=a.pure, cells=len(ids), max_lam=float(lam.max()), fail=int(np.sum(lam > 1)),
               line=line, label=getattr(prov, 'label', 'FLOAT'))
    if a.prov == 'store':
        out['account'] = prov.account()
        # cells with at least one (name, piece) served by the store: their lam against the stub's lam at the same cells
        served = []
        for j, i in enumerate(ids):
            e = prov._enc.get((id(C), int(i)))
            if e is not None and not isinstance(e, SP.Refusal) and any(x is None for rr in e[1].values() for x in rr):
                served.append(j)
        out['cells_served'] = len(served)
        if served:
            T0 = new.RateTest(Pr, N, MU_EXACT[a.case], Fr(t1), Fr(t2), USTAR[a.case])
            r0 = T0.test(C, [ids[j] for j in served])
            out['served_lam_store'] = [float(lam[j]) for j in served]
            out['served_lam_stub'] = [float(x) for x in r0['lam']]
            out['served_cells'] = [[C.u0[ids[j]], C.u1[ids[j]], C.v0[ids[j]], C.v1[ids[j]]] for j in served]
        # pass-through: each traced value handed to RateTest equals (i) a fresh Store.enclose over the cell's box and
        # piece and (ii) the max (upper) / min (lower) of the meeting leaves' raw records, read with numpy directly
        chk = []
        St2 = SP.Store(os.environ['WPPROV_STORE'], os.environ.get('WPPROV_CASE', a.case), expect=(SP.PILOT_EXPECT[ex] if ex else None))
        for tr in prov.trace:
            i = tr['cell']; P = C.dom.polygon(C.u0[i], C.u1[i], C.v0[i], C.v1[i])
            Qc = St2.from_uv(min(p[0] for p in P), max(p[0] for p in P), min(p[1] for p in P), max(p[1] for p in P), -1, 1)
            pc = St2.xpieces[tr['piece']]
            o, ac = St2.enclose([tr['canonical']], Qc, [pc])
            fresh = float(o[tr['canonical']][0])
            _, kept = St2._kept(Qc)
            req = [k for k in kept if St2.c_ex[k][2][0] <= pc[1] and pc[0] <= St2.c_ex[k][2][1]]
            role, key, end = SP.qspec(tr['canonical'])
            raw = []
            for k in req:
                lev, idx = int(St2.c_lev[k]), int(St2.c_idx[k]); c = int(St2.plans[lev]['chunk'][idx])
                base = os.path.join(St2.run, 'store', 'L%02d' % lev, 'c%05d' % c)
                fn = base + '.npz' if role == 'chunk' else base + '.%s.npz' % St2.side[role]
                Zr = np.load(fn); pos = int(np.nonzero(Zr['id'] == idx)[0][0]); raw.append(float(Zr[key][pos]))
            rawv = max(raw) if end == 'up' else min(raw)
            chk.append(dict(name=tr['name'], canonical=tr['canonical'], cell=i, piece=tr['piece'], in_iv=tr['in_iv'],
                            fresh=fresh, raw=rawv, leaves=len(req), same=(tr['in_iv'] == fresh == rawv)))
        out['passthrough'] = chk
        out['passthrough_all_same'] = all(c['same'] for c in chk) if chk else None
        print('pass-through: %d traced values, all identical to a fresh enclose and to the raw leaf records: %s' % (
            len(chk), out['passthrough_all_same']), flush=True)
    if a.out:
        np.savez(a.out.replace('.json', '_lam.npz'), lam=lam, alpha=r['alpha'], beta=r['beta'], ids=np.array(ids))
    hw = int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024
    out['cpu_s'] = time.process_time() - t0; out['VmHWM_MB'] = hw
    print(json.dumps({k: v for k, v in out.items() if k not in ('served_lam_store', 'served_lam_stub', 'served_cells')}, default=str), flush=True)
    if a.out:
        json.dump(out, open(a.out, 'w'), indent=1, default=str)


if __name__ == '__main__':
    main()
