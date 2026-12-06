"""WPF item F9: W = sup over D^kappa of mu^-2 e^(phi/2) E, E the entry (1 - x^psi_q)^-1 max(C_P^0, C_1, k_rec) (87:6415,
9566-9568, eq:tl5-hfr-krec 87:8683), by branch and bound in the manner of bnbW.py (RIG-S3): every cell gets an upper bound
from interval arithmetic on its enclosures, the lower bound is the largest value at a point, and a cell whose upper bound
exceeds L (1 + tol) is split in four.  The result [L, U] is returned under EVERY stopping rule (tolerance, levels, cells,
CPU budget): U is the largest upper bound over the current leaves, which cover D^kappa, so U bounds the supremum of the
function as the provider defines it whatever stopped the loop.

Cells: slabg.Cells on the evaluator's (u, v) grid (grid_cells, extended to u*, v*), clipped exactly to D^kappa; the leaf
S^3 is the provider's x nodes ('nodes' reading).  Ingredients: from a provider (wprov.grid_provider on the FLOAT stub):
C_P^0, C_1 (= C_1^r at n = 1), C_S^h, r_sharp, and for each u of the evaluator's grid UGR the pair (K_sharp^u C_1^r[omega(u)],
z1^u, z2^u), with k_rec^r the least over the grid per cell and x node (a per-cell choice of u, FLOAT reading, see report).
The weight: mode 'tau' is the text's phi = Phi_o(tau1) + Phi_i(tau2) (prop:tl5-hf-linear), mode 'uv' the evaluator's
Phi_o(u) + Phi_i(v); rates = the evaluator's node rates (PLRate, FLOAT).

usage: bnbw.py SEED DOM [MODE tau|uv] [TOL] [MAXLEV] [MAXCELLS] [CPU_S] [USUB argmin|all]"""
import sys, os, json, math, time
from fractions import Fraction as Fr
import numpy as np
import wpf as F
from slabg import IV, rup, rdn, Domain, grid_cells, Cells
import phi as PH
from wprov import NodeStub, dump_paths, grid_provider, degen


def ingredients(st, usub='argmin'):
    """usub 'argmin': only the u of the grid that are the evaluator's argmin at some node (r18_ib); any u gives a valid
    k_rec^r, so the least over a subset is still an upper bound of the least over the grid, and at every node it is the
    same number (its argmin is in the subset).  'all': the whole grid."""
    z = st.z
    ug = list(np.ravel(z['w_UGR'])); om = list(np.ravel(z['w_OMGA']))
    ST = np.stack([np.asarray(z['w_C1W2_%r' % float(w)], float).ravel() * np.ones(st.n) for w in om] + [np.asarray(z['w_C1W7'], float).ravel() * np.ones(st.n)])
    ar = np.arange(st.n)
    names, extra = ['x_CP0v', 'x_C1', 'r18_C1v', 'r18_CSh'], {}
    rsh = (np.asarray(z['w_Rc'], float) * 2 + np.asarray(z['w_exC1'], float)) * np.ones(st.n)
    extra['rsh'] = rsh
    k = -1
    pairs = []
    keep = set(int(i) for i in np.unique(np.asarray(z['r18_ib']).astype(int))) if usub == 'argmin' else None
    while 'u%d_K' % (k + 1) in z:
        k += 1
        if keep is not None and k not in keep:
            continue
        iw = np.asarray(z['u%d_iw' % k]).astype(int).ravel() * np.ones(st.n, int)
        G = ST[iw, ar]
        K = np.asarray(z['u%d_K' % k], float) * np.ones(st.n)
        extra['P%d' % k] = K * G
        extra['z1_%d' % k] = np.asarray(z['u%d_z1' % k], float) * np.ones(st.n)
        extra['z2_%d' % k] = np.asarray(z['u%d_z2' % k], float) * np.ones(st.n)
        pairs.append(k)
    return names, extra, pairs, ug


class WBB:
    def __init__(self, seed, dom, mode='tau', which=0, leaf='nodes', usub='argmin'):
        self.st = st = NodeStub(dump_paths(seed, dom)[which])
        self.mu = st.mu; self.N = st.N
        self.usub = usub
        names, extra, self.pairs, self.ug = ingredients(st, usub)
        self.prov = grid_provider(st, names, extra, leaf=leaf)
        self.h = st.scal('w_HMAX'); self.xq = 1.0 - 1.0 / st.scal('x_fx')
        sg = st.sg
        self.uu, self.vv = sg['g_uu'], sg['g_vv']
        ust = Fr(-2) if dom == 'A' else Fr(-11, 10)
        self.dom = Domain(ust)
        self.C, self.ext = grid_cells(self.dom, self.uu, self.vv, extend=True)
        self.ao = PH.PLRate(self.uu, sg['g_a_o'], -10.0); self.ai = PH.PLRate(self.vv, sg['g_a_i'], 0.5)
        self.wt = PH.Weight(self.ao, self.ai, ust, Fr(7, 2))
        self.mode = mode
        self.pref = rup(rup(1.0 / (self.mu * self.mu)))

    def phi_up(self, ids):
        C = self.C
        if self.mode == 'tau':
            return np.array([self.wt.sup(C.t1[i][1], C.t2[i][1]) for i in ids])
        # the evaluator's weight: Phi_o(u) + Phi_i(v), nondecreasing in u and v (rates >= 0)
        return np.array([PH.up(self.ao.Phi(PH._fr(min(C.u1[i], float(self.dom.us)))) + self.ai.Phi(PH._fr(min(C.v1[i], 3.5)))) for i in ids])

    def phi_at(self, u, v):
        if self.mode == 'tau':
            t1 = Fr(float(u)) + Fr(1, 100) * (Fr(float(v)) - Fr(1, 2)); t2 = Fr(float(v)) + Fr(1, 100) * (Fr(float(u)) + 10)
            return float(self.ao.Phi(min(t1, self.dom.us)) + self.ai.Phi(min(t2, Fr(7, 2))))
        return float(self.ao.Phi(PH._fr(u)) + self.ai.Phi(PH._fr(v)))

    def entry_cells(self, ids):
        P = self.prov; C = self.C
        g = lambda k: P.cell(k, C, ids)
        C1 = g('x_C1'); C1r = g('r18_C1v'); CSh = g('r18_CSh'); rsh = g('rsh')
        kr = None
        for k in self.pairs:
            v = F.krec_r(g('P%d' % k), g('z1_%d' % k), g('z2_%d' % k), C1r, CSh, rsh, self.h, self.mu)
            kr = v if kr is None else IV(np.minimum(kr.lo, v.lo), np.minimum(kr.hi, v.hi))
        return F.entry(g('x_CP0v'), C1, kr, self.xq)

    def upper(self, ids):
        E = self.entry_cells(ids)
        eh = np.max(np.atleast_2d(E.hi), axis=1) if np.ndim(E.hi) == 2 else E.hi
        ph = self.phi_up(ids)
        return self.pref * np.array([PH.exp_half_up(p) for p in ph]) * eh * (1 + 2 ** -50)

    def entry_nodes(self):
        """the stub's entry at every evaluator node (n = nu nv nx), from the same arrays the provider interpolates"""
        st = self.st; n = st.n
        names, extra, pairs, _ = ingredients(st, self.usub)
        A = {k: degen(np.broadcast_to(np.asarray(st.z[k], float), (n,))) for k in names}
        A.update({k: degen(v) for k, v in extra.items()})
        C1 = A['x_C1']; kr = None
        for k in pairs:
            v = F.krec_r(A['P%d' % k], A['z1_%d' % k], A['z2_%d' % k], A['r18_C1v'], A['r18_CSh'], A['rsh'], self.h, self.mu)
            kr = v if kr is None else IV(np.minimum(kr.lo, v.lo), np.minimum(kr.hi, v.hi))
        return F.entry(A['x_CP0v'], C1, kr, self.xq)

    def lower_nodes(self):
        """a lower bound of sup mu^-2 e^(phi/2) E for the stub's function: its value at the grid nodes inside D^kappa
        (rounded down), maximised; the grid nodes are points of the provider's interpolant where it equals the node
        values.  Also the same maximum over ALL grid nodes with the evaluator's own CP and g_phi (its LSUP's reading)."""
        nu, nv = len(self.uu), len(self.vv)
        E = self.entry_nodes().lo.reshape(nu, nv, -1).max(axis=2)
        CPev = np.asarray(self.st.z['x_CP'], float).reshape(nu, nv, -1).max(axis=2)
        pdn = rdn(rdn(1.0 / (self.mu * self.mu)))
        best = (-np.inf, None); ev_all = -np.inf; ev_in = -np.inf
        for i in range(nu):
            for j in range(nv):
                u, v = Fr(float(self.uu[i])), Fr(float(self.vv[j]))
                t1 = u + Fr(1, 100) * (v - Fr(1, 2)); t2 = v + Fr(1, 100) * (u + 10)
                ev = math.log(CPev[i, j]) + float(self.st.sg['g_phi'][i, j]) / 2 - 2 * math.log(self.mu)
                ev_all = max(ev_all, ev)
                if t1 > self.dom.us or t2 > self.dom.vs:
                    continue
                ev_in = max(ev_in, ev)
                ph = (PH.down(self.ao.Phi(t1) + self.ai.Phi(t2)) if self.mode == 'tau' else PH.down(self.ao.Phi(u) + self.ai.Phi(v)))
                val = pdn * PH.exp_half_down(ph) * E[i, j]
                if val > best[0]:
                    best = (val, (i, j))
        self.ev_nodes = dict(log10_all=ev_all / math.log(10), log10_in_Dkappa=ev_in / math.log(10))
        return best

    def point_entry(self, U, V):
        """the stub's entry at points (u, v) (the provider's interpolant, clamped outside the grid as in cell()), lower end
        of the outward-rounded evaluation, max over the x nodes"""
        P = self.prov
        i, wu = P._idx(U, P.uu); j, wv = P._idx(V, P.vv)
        def f(name):
            a = P.A[name]
            v = ((1 - wu) * (1 - wv))[:, None] * a[i, j] + (wu * (1 - wv))[:, None] * a[i + 1, j] \
                + ((1 - wu) * wv)[:, None] * a[i, j + 1] + (wu * wv)[:, None] * a[i + 1, j + 1]
            return degen(v)
        C1r = f('r18_C1v'); CSh = f('r18_CSh'); rsh = f('rsh'); kr = None
        for k in self.pairs:
            v = F.krec_r(f('P%d' % k), f('z1_%d' % k), f('z2_%d' % k), C1r, CSh, rsh, self.h, self.mu)
            kr = v if kr is None else IV(np.minimum(kr.lo, v.lo), np.minimum(kr.hi, v.hi))
        E = F.entry(f('x_CP0v'), f('x_C1'), kr, self.xq)
        return np.asarray(E.lo).max(axis=1)

    def lower_vertices(self, ids):
        """the stub's function mu^-2 e^(phi/2) E at the vertices of the cells' polygons in D^kappa (exact membership and exact
        phi at the binary64 vertex), maximised: a value of the function, so a lower bound of its supremum"""
        pts = []
        for i in ids:
            for (a, b) in self.dom.polygon(self.C.u0[i], self.C.u1[i], self.C.v0[i], self.C.v1[i]):
                uf, vf = float(a), float(b); u, v = Fr(uf), Fr(vf)
                t1 = u + Fr(1, 100) * (v - Fr(1, 2)); t2 = v + Fr(1, 100) * (u + 10)
                if t1 <= self.dom.us and t2 <= self.dom.vs and u >= -10 and v >= Fr(1, 2):
                    pts.append((uf, vf, t1, t2, u, v))
        if not pts:
            return -np.inf, None
        pts = list({(p[0], p[1]): p for p in pts}.values())
        E = self.point_entry(np.array([p[0] for p in pts]), np.array([p[1] for p in pts]))
        pdn = rdn(rdn(1.0 / (self.mu * self.mu)))
        best = (-np.inf, None)
        for k, p in enumerate(pts):
            ph = PH.down(self.ao.Phi(p[2]) + self.ai.Phi(p[3])) if self.mode == 'tau' else PH.down(self.ao.Phi(p[4]) + self.ai.Phi(p[5]))
            val = pdn * PH.exp_half_down(ph) * E[k]
            if val > best[0]:
                best = (val, (p[0], p[1]))
        return best

    def run(self, tol=0.01, maxlev=8, maxcells=200000, cpu_s=1800.0, log=lambda m: print(m, file=sys.stderr, flush=True)):
        T = time.process_time()
        live = list(range(len(self.C)))
        ub = dict(zip(live, self.upper(live)))
        L, at = self.lower_nodes()
        self.L_nodes = (float(L), at)
        Lv, atv = self.lower_vertices(live)
        if Lv > L: L, at = Lv, ('vertex',) + tuple(atv)
        hist = []; stop = None
        for lev in range(maxlev + 1):
            U = max(ub[i] for i in live)
            hist.append(dict(level=lev, cells=len(live), U=float(U), L=float(L), slack=float(U / L - 1), cpu=time.process_time() - T))
            log(json.dumps(hist[-1]))
            if U <= L * (1 + tol): stop = 'tol'; break
            if lev == maxlev: stop = 'levels'; break
            if time.process_time() - T > cpu_s: stop = 'cpu'; break
            hot = [i for i in live if ub[i] > L * (1 + tol) and self.C.splittable(i)]
            if not hot: stop = 'unsplittable'; break
            if len(live) + 3 * len(hot) > maxcells: stop = 'cells'; break
            kids = []
            for i in hot:
                kids += self.C.children(i)
            hs = set(hot)
            live = [i for i in live if i not in hs] + kids
            ub.update(zip(kids, self.upper(kids)))
            Lv, atv = self.lower_vertices(kids)
            if Lv > L: L, at = Lv, ('vertex',) + tuple(atv)
        U = max(ub[i] for i in live)
        clamped = int(sum(1 for i in live if self.C.u1[i] > float(self.uu[-1]) or self.C.v1[i] > float(self.vv[-1])))
        return dict(U=float(U), L=float(L), log10U=math.log10(U), log10L=math.log10(L), slack=float(U / L - 1), stop=stop,
                    levels=hist, cells=len(live), cells_in_clamped_band=clamped, lower_node=at, cpu_s=time.process_time() - T,
                    L_grid_nodes=self.L_nodes[0], mode=self.mode, usub=self.usub, n_upsilon=len(self.pairs), ev_nodes=self.ev_nodes, label='FLOAT (stub letters and stub face constants; the machinery outward-rounded)')


if __name__ == '__main__':
    seed, dom = int(sys.argv[1]), sys.argv[2]
    mode = sys.argv[3] if len(sys.argv) > 3 else 'tau'
    tol = float(sys.argv[4]) if len(sys.argv) > 4 else 0.01
    maxlev = int(sys.argv[5]) if len(sys.argv) > 5 else 8
    maxc = int(sys.argv[6]) if len(sys.argv) > 6 else 200000
    cpu = float(sys.argv[7]) if len(sys.argv) > 7 else 1800.0
    usub = sys.argv[8] if len(sys.argv) > 8 else 'argmin'
    B = WBB(seed, dom, mode, usub=usub)
    R = B.run(tol, maxlev, maxc, cpu)
    R['evaluator_LSUP_log10'] = float(B.st.z['w_LSUP']) / math.log(10)
    R['case'] = [seed, dom]; R['ncells0'] = len(B.C)
    import resource
    ru = resource.getrusage(resource.RUSAGE_SELF)
    R['cpu_total_s'] = ru.ru_utime + ru.ru_stime; R['maxrss_MB'] = ru.ru_maxrss / 1024
    print(json.dumps({k: v for k, v in R.items() if k != 'levels'}, default=str))
    json.dump(R, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out', 'bnbw_s%d_%s_%s_tol%g_L%d_%s.json' % (seed, dom, mode, tol, maxlev, usub)), 'w'), indent=1, default=str)
