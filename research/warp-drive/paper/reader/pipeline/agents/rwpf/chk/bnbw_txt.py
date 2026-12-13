"""R-WPF: bnbw's text W with the text's g1 = 1 + 2 s_b (in place of the evaluator's G1X) in C_P^0, and optionally the
leaf's s1 (in place of HMAX) as h in k_rec^r; everything else as bnbw.py (imported from the run copy, unaltered).
usage: bnbw_txt.py SEED DOM MODE TOL MAXLEV [g1|g1h]"""
import sys, os, json, math
C = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rwpf/code'
sys.path.insert(0, C)
import numpy as np
import bnbw as BW
from wprov import CASES
seed, dom, mode, tol, maxlev, what = int(sys.argv[1]), sys.argv[2], sys.argv[3], float(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
sb = CASES[(seed, dom)][3]
g1t = 1 + 2 * sb
orig_ing = BW.ingredients
def ing(st, usub='argmin'):
    names, extra, pairs, ug = orig_ing(st, usub)
    T = st.scal('w_T_CP0S'); G = st.scal('w_G1X')
    CSh = np.asarray(st.raw('x_CShm'), float); CSf = np.asarray(st.raw('x_CSfm'), float)
    ev = np.asarray(st.raw('x_CP0v'), float)
    chk = T * np.maximum(G * CSh, CSf)
    print('T_CP0S %r G1X %r g1_text %r; evaluator x_CP0v vs T max(G1X CSh, CSf): max rel %.2e' % (T, G, g1t, np.max(np.abs(chk / ev - 1))))
    extra['x_CP0v_txt'] = T * np.maximum(g1t * CSh, CSf)
    print('C_P^0 text / evaluator: min %.6f max %.6f' % ((extra['x_CP0v_txt'] / ev).min(), (extra['x_CP0v_txt'] / ev).max()))
    return names, extra, pairs, ug
BW.ingredients = ing
class WT(BW.WBB):
    def __init__(self, *a, **k):
        BW.WBB.__init__(self, *a, **k)
        if what == 'g1h':
            print('h: HMAX %r -> leaf s1 %r' % (self.h, self.st.scal('k_s1')))
            self.h = self.st.scal('k_s1')
    def entry_cells(self, ids):
        P = self.prov; Cc = self.C
        g = lambda k: P.cell(k, Cc, ids)
        C1 = g('x_C1'); C1r = g('r18_C1v'); CSh = g('r18_CSh'); rsh = g('rsh'); kr = None
        for k in self.pairs:
            v = BW.F.krec_r(g('P%d' % k), g('z1_%d' % k), g('z2_%d' % k), C1r, CSh, rsh, self.h, self.mu)
            kr = v if kr is None else BW.IV(np.minimum(kr.lo, v.lo), np.minimum(kr.hi, v.hi))
        return BW.F.entry(g('x_CP0v_txt'), C1, kr, self.xq)
    def entry_nodes(self):
        st = self.st; n = st.n
        names, extra, pairs, _ = BW.ingredients(st, self.usub)
        A = {k: BW.degen(np.broadcast_to(np.asarray(st.z[k], float), (n,))) for k in names}
        A.update({k: BW.degen(v) for k, v in extra.items()})
        kr = None
        for k in pairs:
            v = BW.F.krec_r(A['P%d' % k], A['z1_%d' % k], A['z2_%d' % k], A['r18_C1v'], A['r18_CSh'], A['rsh'], self.h, self.mu)
            kr = v if kr is None else BW.IV(np.minimum(kr.lo, v.lo), np.minimum(kr.hi, v.hi))
        return BW.F.entry(A['x_CP0v_txt'], A['x_C1'], kr, self.xq)
    def point_entry(self, U, V):
        P = self.prov
        i, wu = P._idx(U, P.uu); j, wv = P._idx(V, P.vv)
        def f(name):
            a = P.A[name]
            v = ((1 - wu) * (1 - wv))[:, None] * a[i, j] + (wu * (1 - wv))[:, None] * a[i + 1, j] \
                + ((1 - wu) * wv)[:, None] * a[i, j + 1] + (wu * wv)[:, None] * a[i + 1, j + 1]
            return BW.degen(v)
        C1r = f('r18_C1v'); CSh = f('r18_CSh'); rsh = f('rsh'); kr = None
        for k in self.pairs:
            v = BW.F.krec_r(f('P%d' % k), f('z1_%d' % k), f('z2_%d' % k), C1r, CSh, rsh, self.h, self.mu)
            kr = v if kr is None else BW.IV(np.minimum(kr.lo, v.lo), np.minimum(kr.hi, v.hi))
        return np.asarray(BW.F.entry(f('x_CP0v_txt'), f('x_C1'), kr, self.xq).lo).max(axis=1)
B = WT(seed, dom, mode)
assert 'x_CP0v_txt' in B.prov.A, 'provider did not take the text C_P^0'
R = B.run(tol, maxlev, log=lambda m: None)
out = {k: R[k] for k in ('log10L', 'log10U', 'slack', 'stop', 'cells', 'lower_node')}
out.update(case=[seed, dom], mode=mode, what=what, g1_text=g1t)
print(json.dumps(out, default=str))
import time
print('cpu %.1f s, VmHWM %s' % (time.process_time(), [l.split()[1] + ' kB' for l in open('/proc/self/status') if l.startswith('VmHWM')][0]))
