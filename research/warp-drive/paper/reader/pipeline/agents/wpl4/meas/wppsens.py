"""WP-L4: how much precision WPP needs of Lambda_4 and Lambda^R_4.  At every node of WPP's four dumps (the evaluator's
FLOAT letters, COMB27's choice), WPP's P1 and products (S/wpp/wpp.py, imported read only) are formed with Lk4 and LR4
multiplied by a factor F, and each output's upper end is compared with F = 1: the largest relative increase over the
nodes, per output.  The same is done for Lk3 and LR3 as a scale.  FLOAT (the inputs are the evaluator's floats); what it
measures is the sensitivity of WPP's forms, which are exact transcriptions (WPP §1)."""
import sys, os, json, time
S = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(S, 'wpp', 'lib')); sys.path.insert(0, os.path.join(S, 'wpp'))
import numpy as np
import wpp_validate as V
from wpp import P1, products

OUTS = ['K', 'Kp', 'Kr', 'K0', 'KD', 'KDr', 'KD0', 'Kal', 'ao', 'ai', 'bro', 'bri', 'b0o', 'b0i']
P1OUT = ['gJs', 'grt', 'grq', 'grql', 'grhol']


def run(fn, factors, which):
    D = V.load(fn); c = V.CASES[V.case_of(fn)]
    sh = V.shape_of(D)
    bc = lambda a: np.array(np.broadcast_to(np.asarray(a, float), sh))
    I = {k: bc(v) for k, v in V.inputs_E(D, c).items()}
    def build(fac):
        Lk = [None] + [bc(D['Lk%d' % a]) for a in range(1, 5)]
        LR = [bc(D['LR%d' % a]) for a in range(5)]
        for nm in which:
            if nm.startswith('Lk'):
                Lk[int(nm[2])] = Lk[int(nm[2])] * fac
            else:
                LR[int(nm[2])] = LR[int(nm[2])] * fac
        H = [bc(D['Q11_%d' % s]) for s in range(4)]
        p = P1(Lk, LR, H, c['sb'], c['mu'], float(c['theta']))
        o = products(I, p)
        r = {k: o[k].upper() for k in OUTS}
        r.update({k: getattr(p, k).upper() for k in P1OUT})
        return r
    base = build(1.0)
    out = {}
    for f in factors:
        r = build(f)
        out[str(f)] = {k: float(np.max(r[k] / base[k] - 1.0)) for k in r}
    mags = {nm: [float(np.min(D[nm])), float(np.median(D[nm])), float(np.max(D[nm]))] for nm in ('Lk3', 'Lk4', 'LR3', 'LR4')}
    return dict(case=c['name'], mu=c['mu'], nodes=int(np.prod(sh)), letters_min_med_max=mags, rel_increase=out)


if __name__ == '__main__':
    t0 = time.process_time()
    res = {}
    import glob
    for fn in sorted(glob.glob(os.path.join(S, 'wpp', 'ev', 'wppdump_*.npz'))):
        cs = V.case_of(fn)
        res['%s %s' % cs] = dict(L4=run(fn, [10.0, 1e2, 1e3, 1e4, 1e6], ['Lk4', 'LR4']),
                                 L3=run(fn, [1.01, 1.1, 2.0, 10.0], ['Lk3', 'LR3']))
        print(cs, json.dumps(res['%s %s' % cs]['L4']['rel_increase']['1000.0']), flush=True)
    res['cpu_s'] = time.process_time() - t0
    for ln in open('/proc/self/status'):
        if ln.startswith('VmHWM:'):
            res['vmhwm_mb'] = int(ln.split()[1]) // 1024
    json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'wppsens.json'), 'w'), indent=1)
    print('cpu', res['cpu_s'], 'vmhwm', res.get('vmhwm_mb'))
