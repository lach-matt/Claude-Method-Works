"""WPF: one compact summary per case from out/*.json (validate, selftest, bnbw, wpfrun) and the record comparison
(this run's levelV_*_WPF.json against COMB27's levelV_*_XSC.json).  usage: summarize.py SEED DOM"""
import sys, os, json, glob, math
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
S = os.path.dirname(HERE)
U = {'A': '-2.0', 'S': '-1.1'}


def leaves(rec):
    """every (path, lsupW) pair in a record, walked recursively"""
    out = []
    def walk(x, p):
        if isinstance(x, dict):
            for k, v in x.items():
                if k == 'lsupW' and isinstance(v, (int, float)):
                    out.append((p, float(v)))
                else:
                    walk(v, p + '/' + str(k))
        elif isinstance(x, list):
            for i, v in enumerate(x):
                walk(v, p + '[%d]' % i)
    walk(rec, '')
    return out


def records(seed, dom):
    a = os.path.join(HERE, 'ev', 'levelV_s%d_4_%s_vq_dDK_WPF.json' % (seed, U[dom]))
    b = os.path.join(S, 'comb27', 'levelV_s%d_4_%s_vq_dDK_XSC.json' % (seed, U[dom]))
    if not (os.path.exists(a) and os.path.exists(b)):
        return None
    la, lb = dict(leaves(json.load(open(a)))), dict(leaves(json.load(open(b))))
    common = sorted(set(la) & set(lb))
    d = [abs(la[k] - lb[k]) for k in common]
    return dict(leaves_wpf=len(la), leaves_xsc=len(lb), common=len(common), max_abs_diff=max(d) if d else None,
                identical=bool(d and max(d) == 0.0))


def main(seed, dom):
    o = os.path.join(HERE, 'out')
    R = dict(case=[seed, dom])
    R['records'] = records(seed, dom)
    v = os.path.join(o, 'val_s%d_%s.json' % (seed, dom))
    if os.path.exists(v):
        V = json.load(open(v))
        R['validate'] = {k: ({kk: V[k].get(kk) for kk in ('min', 'med', 'max', 'outside') if kk in V[k]} if isinstance(V[k], dict) and 'min' in V[k] else V[k])
                         for k in V if k not in ('case', 'dump')}
    s = os.path.join(o, 'selftest_s%d_%s.json' % (seed, dom))
    if os.path.exists(s):
        T = json.load(open(s))
        t6 = T.get('T6', {})
        R['selftest'] = dict(T1_T2=all(all(x.values()) if isinstance(x, dict) else x for x in T['T1_T2'].values()),
                             T3=T['T3'].get('control_caught') and T['T3'].get('contains_brute'), T4=all(T['T4'].values()),
                             T5=all(bool(x) if not isinstance(x, str) else x == 'True' for x in T['T5'].values()),
                             T6={k: (round(x['deviation_l10'], 7), x['tolerance_l10'], x['caught']) for k, x in t6.items() if isinstance(x, dict) and 'caught' in x},
                             T7=T.get('T7'))
    for f in sorted(glob.glob(os.path.join(o, 'bnbw_s%d_%s_*_argmin.json' % (seed, dom)))):
        B = json.load(open(f))
        R[os.path.basename(f)] = dict(log10L=B['log10L'], log10U=B['log10U'], slack=B['slack'], stop=B['stop'], cells=B['cells'],
                                      ncells0=B.get('ncells0'), clamped=B['cells_in_clamped_band'], lower=B['lower_node'],
                                      L_grid_nodes_log10=math.log10(B['L_grid_nodes']), ev=B['ev_nodes'], cpu_loop=B['cpu_s'],
                                      cpu_total=B.get('cpu_total_s'), rss=B.get('maxrss_MB'), n_ups=B['n_upsilon'])
    w = os.path.join(o, 'wpfrun_s%d_%s.json' % (seed, dom))
    if os.path.exists(w):
        W = json.load(open(w))
        R['wpfrun'] = {k: W[k] for k in ('log10W', 'at_W', 'lead_frac', 'cell_over_evaluator_nodes', 'cover_cells', 's1', 'HMAX', 'xpsi',
                                         'xpsiq', 'stub_map_ok', 'cpu_s', 'wall_s') if k in W}
        R['wpfrun']['query_cells'] = W['query_levels'][-1]['cells']
    print(json.dumps(R, indent=1, default=str))


if __name__ == '__main__':
    main(int(sys.argv[1]), sys.argv[2])
