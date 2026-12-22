"""W-DEC: one proved run at the given switches (wdproved.py; WD_* environment), from the cached base build: the query for
W (WP-F's loop, with QLEV/QTOP/QMAX) and the node stage at WP-F's 1,000 nodes (seed 11) against the evaluator.

usage: wdrun.py SEED DOM TAG    writes out/wdrun_sSEED_DOM_TAG.json (+ _cells.npz with the top query cells)"""
import sys, os, time, json, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import numpy as np
import wpfrun as WR
import wdproved as WP


def main():
    SEED, DOM, TAG = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    T0 = time.time(); C0 = time.process_time()
    st = WR.NodeStub(WR.dump_paths(SEED, DOM)[0])
    MUD = {(1, 'A'): '1e-05'}[(SEED, DOM)]
    lg = open(os.path.join(WR.OUT, 'wdrun_s%d_%s_%s.log' % (SEED, DOM, TAG)), 'a')
    def log(s):
        print(s, flush=True); lg.write(s + '\n'); lg.flush()
    os.chdir(WR.PB)
    WR.TK.set_order(3)
    bg = WR.CL.Background(SEED); dom = WR.FC.Domain(DOM)
    cs = WR.ChartStub(st)
    prov, L = WR.aleph_providers(st, cs)
    ro = WR.PH.PLRate(st.sg['g_uu'], st.sg['g_a_o'], -10.0); ri = WR.PH.PLRate(st.sg['g_vv'], st.sg['g_a_i'], 0.5)
    wt = WR.PH.Weight(ro, ri, dom.ustar, 3.5)
    sw = WP.switches_from_env()
    log('W-DEC wdrun (%d, %s) tag %s switches %s' % (SEED, DOM, TAG, json.dumps(sw)))
    cache = os.path.join(WR.OUT, os.environ.get('WD_CACHE', 'build_s%d_%s_base.pkl' % (SEED, DOM)))
    E = WP.build(bg, dom, SEED, DOM, MUD, prov, wt, sw, log, cache=cache, st=st)
    cb = time.process_time() - C0
    log('built and switched: %d cover cells, cpu %.0fs' % (len(E.cover), cb))
    if os.environ.get('WD_SAVE'):
        E.save(os.path.join(WR.OUT, os.environ['WD_SAVE'])); log('saved build %s' % os.environ['WD_SAVE'])
    q = WP.query(E, dom, wt, st.mu, sw, log)
    cq = time.process_time() - C0 - cb
    log('query: log10 W %.6f %s; at_W %s; box %s; cpu %.0fs' % (q['log10W'], json.dumps(q['log10W_all']), json.dumps(q['at_W']),
                                                               json.dumps(q['at_W_box']), cq))
    np.savez_compressed(os.path.join(WR.OUT, 'wdrun_s%d_%s_%s_cells.npz' % (SEED, DOM, TAG)), top_boxes=q.pop('top_boxes'), top_W=q.pop('top_W'))
    res = dict(tag=TAG, switches=sw, cover=len(E.cover), query=q, cpu_build_s=cb, cpu_query_s=cq,
               record_log10W=st.scal('w_LSUP') / math.log(10) + math.log10(st.scal('w_qm_')))
    if os.environ.get('WD_NODES', '1') == '1' and sw.get('LEAF', 'wpf') == 'wpf':
        res['nodes'], _ = WR.node_stage(E, st, cs, dom, 1000, log)
    res['wall_s'] = time.time() - T0; res['cpu_s'] = time.process_time() - C0; res['VmHWM_MB'] = WR.vmhwm_mb()
    json.dump(res, open(os.path.join(WR.OUT, 'wdrun_s%d_%s_%s.json' % (SEED, DOM, TAG)), 'w'), indent=1, default=float)
    log('DONE %s log10W %.6f (record %.6f, +%.4f) cpu %.0fs wall %.0fs VmHWM %.0f MB' % (
        TAG, q['log10W'], res['record_log10W'], q['log10W'] - res['record_log10W'], res['cpu_s'], res['wall_s'], res['VmHWM_MB']))


if __name__ == '__main__':
    main()
