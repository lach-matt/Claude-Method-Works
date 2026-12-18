"""WP-G1: G's r_w with the m1 adapter in the loop -- R_rho, R_0 and G's factor Phi, on SLAB-G's stub or on the store.

    python3 g1run.py --s1 S1.json --K 50 --out OUT.json [--store RUNDIR] [--c0 C0TABLE.npz] [--f2 j|branch] [--no-m1]
                     [--compare N]

Pipeline (wpp_e2e.run's, vendored at vendor/wpp, WP-PROV2 30fd2b4b, with two changes): (1) the base provider -- the
stub, or with --store WP-PROV2's SlabStore over the store with the stub as fallback (wpp_e2e.base_provider, mode E) --
is wrapped in m1.M1Provider, which serves zfr, f2o, f2i (and f0, f1 where a C0 table covers the cell) from their
producers; (2) only r_w is formed (S_F is WP-PROV2's G run), with WPPProvider keeping bro, bri, b0o, b0i and CPr, and
a thin provider serving Pho := bro/C_(P,rho)^v and Phi := bri/C_(P,rho)^v at the upper ends:

    R_rho = mu^(-3/2) (int sup_S1 bro dt + int sup_S2 bri dt)               (87:5837 with 5833-5834, the aleph form 11990)
    R_0   = the same with b0o, b0i
    Phi   = the same with Pho = f0 + f2o K^D(1, k_B), Phi = f1 + f2i K^D(1, k_B)  (K^D_rho = C_(P,rho)^v K^D(1, k_B),
            def:tl5-hfd-constants 7413-7416; K_rho = C_(P,rho)^v k_B)

so that R_rho <= sup C_(P,rho)^v * Phi and, where C_(P,0)^0 k_A <= C_(P,0)^v k_B (K_0 = C_(P,0)^v k_B), R_0 <= sup
C_(P,0)^v * Phi: G's side is Phi; C_(inf,rho) = C_(P,rho)^v and C_(inf,0) = C_(P,0)^v are F's (WP-F1).

The s1 is bound as wpp_e2e binds it (s1_check: the file's s1 must equal the dumps' k_s1 exactly).  With --store the
store's digest (vendor/prov/rundigest.py) is taken before and after and written to the output; a moved store fails."""
import os, sys, json, math, time, argparse, hashlib, resource
from fractions import Fraction as Fr
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
VW = os.path.join(HERE, 'vendor', 'wpp')
VP = os.path.join(HERE, 'vendor', 'prov')
sys.path[:0] = [HERE, VW, os.path.join(VW, 'lib'), VP]
DATA = os.path.join(HERE, '..', 'data')
WPPDUMP = os.path.join(DATA, 'wppdump_s1_-2.0_mu1e-05_sb0.0003_x0.2.npz')
SGDUMP = os.path.join(DATA, 'sgdump_s1_-2.0_mu1e-05_t0.00561258_0.03_sb0.0003_th0.6875_x0.2_s1.npz')


def md5(fn):
    return hashlib.md5(open(fn, 'rb').read()).hexdigest()


def vmhwm():
    for ln in open('/proc/self/status'):
        if ln.startswith('VmHWM'):
            return int(ln.split()[1]) // 1024
    return -1


class PhiProvider:
    """serves Pho, Phi (bro, bri over C_(P,rho)^v at matching ends) beside every name of the WPPProvider below it"""
    def __init__(self, wp):
        from slabg import IV, rup, rdn
        self.IV, self.rup, self.rdn = IV, rup, rdn
        self.wp = wp; self.label = wp.label; self.labels = dict(wp.labels)
        self.labels['Pho'] = self.labels['Phi'] = wp.label
        self.M = getattr(wp, 'M', None)

    def names(self):
        return sorted(set(self.wp.names()) | {'Pho', 'Phi'})

    def _ratio(self, num, C, ids):
        b = self.wp.cell(num, C, ids); c = self.wp.cell('CPr', C, ids)
        assert np.all(c.hi > 0), 'C_(P,rho)^v must be positive'
        hi = self.rup(self.rup(b.hi / c.hi))
        with np.errstate(divide='ignore', invalid='ignore'):
            lo = np.where(c.lo > 0, self.rdn(self.rdn(b.lo / np.where(c.lo > 0, c.lo, 1.0))), 0.0)
        return self.IV(np.minimum(np.maximum(lo, 0.0), hi), hi)

    def cell(self, name, C, ids):
        if name == 'Pho':
            return self._ratio('bro', C, ids)
        if name == 'Phi':
            return self._ratio('bri', C, ids)
        return self.wp.cell(name, C, ids)

    def corners(self, name, C, ids):
        if name in ('Pho', 'Phi'):
            b = np.asarray(self.wp.corners('bro' if name == 'Pho' else 'bri', C, ids), float)
            c = np.asarray(self.wp.corners('CPr', C, ids), float)
            return b / np.where(c > 0, c, 1.0)
        return self.wp.corners(name, C, ids)

    def scalar(self, name):
        return self.wp.scalar(name)

    def rates(self):
        return self.wp.base.rates()


def compare_cells(mb, base, C, n=3000, names=('f2o', 'f2i', 'zfr', 'f0', 'f1')):
    """log10(m1 / base) at the upper ends, on up to n cells of C: the producers against the evaluator's interpolated values"""
    ids = np.arange(min(n, len(C)))
    out = {}
    for k in names:
        if k not in mb.serve:
            continue
        a = mb.cell(k, C, ids).hi; b = base.cell(k, C, ids).hi
        a = np.broadcast_to(a, np.broadcast_shapes(np.shape(a), np.shape(b))); b = np.broadcast_to(b, a.shape)
        with np.errstate(divide='ignore', invalid='ignore'):
            r = np.log10(a / b)
        r = r[np.isfinite(r)]
        if r.size:
            out[k] = dict(n=int(r.size), min=float(r.min()), p05=float(np.percentile(r, 5)), median=float(np.median(r)),
                          p95=float(np.percentile(r, 95)), max=float(r.max()), frac_below=float(np.mean(r < 0)))
    return out


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument('--s1', required=True); ap.add_argument('--K', type=int, default=50)
    ap.add_argument('--out', required=True); ap.add_argument('--store'); ap.add_argument('--c0')
    ap.add_argument('--f2', default='j', choices=('j', 'branch')); ap.add_argument('--no-m1', action='store_true')
    ap.add_argument('--compare', type=int, default=3000); ap.add_argument('--names', default='rho,0,phi')
    a = ap.parse_args(argv)
    os.environ['WPPROV_PATH'] = VP
    os.environ['WPPROV_S1'] = os.path.abspath(a.s1)
    os.environ.pop('WPPROV_STORE', None)
    if a.store:
        os.environ['WPPROV_STORE'] = os.path.abspath(a.store); os.environ['WPPROV_CASE'] = '1A'
        os.environ['WPPROV_TRACE'] = '0'; os.environ['WPPROV_COMPARE'] = '0'
    import wpp as W, wpp_validate as WV, sg_validate as V, integrals as IG, wpp_e2e as E
    from slabg import Domain
    import m1 as M1
    t00 = time.process_time(); w00 = time.time()
    out = dict(schema='WPG1-G/1', argv=sys.argv[1:] if argv is None else argv, started=time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()))
    code = {f: md5(os.path.join(HERE, f)) for f in ('g1run.py', 'm1.py', 'fport.py', 'weights.py')}
    code.update({'vendor/' + os.path.relpath(os.path.join(d, f), os.path.join(HERE, 'vendor')): md5(os.path.join(d, f))
                 for d in (VW, os.path.join(VW, 'lib'), VP) for f in sorted(os.listdir(d)) if f.endswith('.py')})
    out['code_md5'] = code
    out['inputs_md5'] = {os.path.basename(f): md5(f) for f in (WPPDUMP, SGDUMP, a.s1, M1.O1, M1.PI2) + ((a.c0,) if a.c0 else ())}
    if a.store:
        import rundigest as RD
        out['store_before'] = RD.store_digest(a.store)
    Dw = WV.load(WPPDUMP); Ds = V.load(SGDUMP)
    cs = WV.case_of(WPPDUMP); c = WV.CASES[cs]
    out['s1_used'] = E.s1_check(Dw, Ds, cs)
    st = V.setup(Ds)
    us_f = float(Ds['g_ust']); us_fr = Fr(-2) if abs(us_f + 2) < 1e-12 else Fr(-11, 10)
    base = E.base_provider(Dw, c, st, 'E')
    out['base'] = type(base).__name__; out['base_label'] = base.label
    S1, S2 = E.slabs(st, us_fr, us_f, a.K)
    T = None if a.no_m1 else M1.BoxTable(c0=a.c0)
    mb = base if a.no_m1 else M1.M1Provider(base, T, f2form=a.f2)
    keep = ('bro', 'bri', 'b0o', 'b0i', 'CPr')
    wp = W.WPPProvider(mb, c['sb'], c['mu'], float(c['theta']), zeroth='direct', keep=keep)
    pp = PhiProvider(wp)
    A1 = IG.Assembly(pp, Domain(us_fr), st['uu'], st['vv'], mode='tau', dmax=6)
    out['case'] = c['name']; out['K'] = a.K; out['f2'] = a.f2; out['m1'] = not a.no_m1
    out['setup_cpu'] = time.process_time() - t00
    res = {}
    ROWS = {'rho': ('bro', 'bri'), '0': ('b0o', 'b0i'), 'phi': ('Pho', 'Phi')}
    for nm in a.names.split(','):
        names = ROWS[nm]
        t0 = time.process_time(); b0 = dict(wp.stats)
        r = IG.r_w(A1, S1, S2, names=names)
        res[nm] = dict(R=float(r['R']), R_hex=float(r['R']).hex(), o=float(r['o']), i=float(r['i']), nref=r['nref'],
                       label=r['label'], cells=len(A1.C), cpu=time.process_time() - t0,
                       builds=wp.stats['builds'] - b0['builds'], built_cells=wp.stats['built_cells'] - b0['built_cells'])
        print(json.dumps({nm: res[nm]}), flush=True)
        out['r_w'] = res; json.dump(out, open(a.out + '.part', 'w'), indent=1, default=str)
    out['r_w'] = res
    if 'rho' in res and 'phi' in res:
        out['ratio_Rrho_over_Phi'] = res['rho']['R'] / res['phi']['R']
    if '0' in res and 'phi' in res:
        out['ratio_R0_over_Phi'] = res['0']['R'] / res['phi']['R']
    if not a.no_m1:
        out['m1_stats'] = dict(mb.stats)
        out['m1_serve'] = list(mb.serve); out['m1_labels'] = {k: (mb.effective_labels() if hasattr(mb, 'effective_labels') else mb.labels)[k] for k in mb.serve}  # R-WP-G1
        out['m1_src'] = T.src
        t0 = time.process_time()
        out['compare_m1_over_base'] = compare_cells(mb, base, A1.C, a.compare)
        out['compare_cpu'] = time.process_time() - t0
    if a.store:
        import rundigest as RD
        out['store_after'] = RD.store_digest(a.store)
        out['store_moved'] = out['store_after']['digest'] != out['store_before']['digest']
        b = E.WPPROV.get('base')
        if b is not None:
            acc = b.account() if hasattr(b, 'account') else {}
            out['store_account'] = {k: v for k, v in acc.items() if k not in ('trace',)}
    out['cpu_total'] = time.process_time() - t00; out['wall_total'] = time.time() - w00; out['VmHWM_MB'] = vmhwm()
    ru = resource.getrusage(resource.RUSAGE_SELF); out['ru_utime'] = ru.ru_utime; out['ru_maxrss_MB'] = ru.ru_maxrss // 1024
    out['finished'] = time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime())
    tmp = a.out + '.tmp'
    json.dump(out, open(tmp, 'w'), indent=1, default=str); os.replace(tmp, a.out)
    print(json.dumps({k: out[k] for k in ('r_w', 'cpu_total', 'VmHWM_MB')}, default=str))
    return 1 if out.get('store_moved') else 0


if __name__ == '__main__':
    sys.exit(main())
