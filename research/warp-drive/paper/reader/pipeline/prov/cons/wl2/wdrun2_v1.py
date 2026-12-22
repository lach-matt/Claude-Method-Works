"""W-DEC: proved runs of W at (1, D_A) over a list of switch settings (wdproved.py), one process, each variant from its
build cache (built and cached first if absent).  Each variant writes out/wdv_<tag>.json: the query history (log10 W per
level, the cell part), the lead at the max cell, the costs (CPU-s of build, switches, query; VmHWM).

usage: wdrun2.py VARIANTS.json      [{"tag": ..., "sw": {...}}, ...]  (switch values as in wdproved.DEF)"""
import sys, os, time, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
import wdproved as WP

WPF_W = 11.928497971430184          # WP-F's proved log10 W at (1, D_A) (text factor), reproduced by the defaults


def main():
    vf = sys.argv[1]
    V = json.load(open(vf))
    SEED, DOM = 1, 'A'
    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])
    MUD = '1e-05'
    lg = open(os.path.join(WR.OUT, 'wdrun2.log'), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    os.chdir(WR.PB)
    WR.TK.set_order(3)
    bg = WR.CL.Background(SEED); dom = WR.FC.Domain(DOM)
    cs = WR.ChartStub(st)
    ro = WR.PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = WR.PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = WR.PH.Weight(ro, ri, dom.ustar, 3.5)
    rec = st.scal('w_LSUP') / math.log(10) + math.log10(st.scal('w_qm_'))
    for v in V:
        tag = v['tag']; sw = dict(WP.DEF, **v.get('sw', {}))
        fn = os.path.join(WR.OUT, 'wdv_%s.json' % tag)
        if os.path.exists(fn) and not v.get('force'):
            log('skip %s (done)' % tag); continue
        C0 = time.process_time(); T0 = time.time()
        prov, L = WR.aleph_providers(st, cs)
        log('=== variant %s: %s' % (tag, json.dumps({k: x for k, x in sw.items() if WP.DEF.get(k) != x})))
        btag = WP.build_tag(sw)
        cache = os.path.join(WR.OUT, 'build_s%d_%s_%s.pkl' % (SEED, DOM, btag))
        built = not os.path.exists(cache)
        E = WP.build(bg, dom, SEED, DOM, MUD, prov, wt, sw, log, cache=cache, st=st)
        cb = time.process_time() - C0
        log('built%s and switched: %d cover cells, cpu %.0fs' % (' (new build %s)' % btag if built else '', len(E.cover), cb))
        q = WP.query(E, dom, wt, st.mu, sw, log)
        cq = time.process_time() - C0 - cb
        top = q.pop('top_boxes'); topW = q.pop('top_W')
        lead = q.get('at_W', {})
        res = dict(tag=tag, switches=sw, build=btag, new_build=built, cover=int(len(E.cover)), query=q,
                   record_log10W=rec, over_record=q['log10W'] - rec, vs_WPF=q['log10W'] - WPF_W,
                   cpu_build_and_switch_s=cb, cpu_query_s=cq, cpu_s=time.process_time() - C0, wall_s=time.time() - T0,
                   VmHWM_MB=WR.vmhwm_mb(), n_forms0=int(len(np.unique(E.SEL))), n_forms1=int(len(np.unique(E.SEL1))),
                   top_boxes=top[:8].tolist(), top_W=[float(x) for x in topW[:8]])
        json.dump(res, open(fn, 'w'), indent=1, default=float)
        log('DONE %s log10W %.6f (record %.6f, %+.4f; WP-F %+.4f) levels %d cpu %.0fs (query %.0fs) wall %.0fs VmHWM %.0f MB; at_W %s' % (
            tag, q['log10W'], rec, q['log10W'] - rec, q['log10W'] - WPF_W, len(q['levels']), res['cpu_s'], cq, res['wall_s'],
            res['VmHWM_MB'], json.dumps(lead)))
        del E


if __name__ == '__main__':
    main()
