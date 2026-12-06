"""WPF providers.  NodeStub: the FLOAT stub at the evaluator's nodes, every letter, coupling and letter-free field read from
the evaluator's own arrays (wpfdump_*.npz written by ev/levelM_wpf.py at the record optimum), each as a degenerate interval
(one step outward each way).  grid_provider(): the same arrays as a slabg/provider GridFloatProvider on the (u, v) grid with
the x nodes as the leaf (multilinear interpolant; SLAB-G's FLOAT stub), for cell enclosures and the branch and bound.

The stub's readings of the text's letters (each FLOAT; the record's evaluator is the source, never a bound):
  Lambda_k := Lk[k] (the growth-model letters, levelM_dz 872-874), ||A_CJ|| sums := al[|C|][|J|] (COUPL_AL),
  a_C^aleph := al[|C|][|C|]/sqrt7 (the evaluator's SL_K1L2 same-level reading, levelM_dz 889-891),
  M^aleph := max_(i>=1) al[i][i]/(i sqrt7) (the reading under which a_C^aleph <= |C| M^aleph),
  x^psi := x R22[mu], x^psi_q := x R22T3[mu] (= 1 - 1/fx), s1 := HMAX (FH = (1 - HMAX)^-1),
  r_sharp := 2 Rc + C1 (= RS/FH), K_rec, K_rec^r, k_sharp, z' (DZP), u1 (u1n), k_dir (SD_KDIR), and the face constants
  C1W (C_1 at n = 1, 7), C1W2 (the omega grid), C_S^h, C_S^f (the evaluator's floats standing for PORT-B's proved ones)."""
import glob, os, math
import numpy as np
from slabg import IV, rup, rdn

HERE = os.path.dirname(os.path.abspath(__file__))
EV = os.path.join(HERE, 'ev')
CASES = {(1, 'A'): ('-2.0', 1e-5, 0.03, 3e-4, 0.6875, 0.2), (2, 'A'): ('-2.0', 3e-5, 0.01, 1e-4, 0.75, 0.25),
         (1, 'S'): ('-1.1', 1e-6, 0.1, 1e-3, 0.75, 0.65), (2, 'S'): ('-1.1', 3e-6, 0.03, 1e-4, 0.875, 0.45)}
THETA1 = {(1, 'A'): 0.005613, (2, 'A'): 0.001871, (1, 'S'): 0.004297, (2, 'S'): 0.001289}


def dump_paths(seed, dom):
    u, mu, t2, sb, th, x = CASES[(seed, dom)]
    pat = os.path.join(EV, 'wpfdump_s%d_%s_mu%g_t*_%g_sb%g_th%g_x%g_s1.npz' % (seed, u, mu, t2, sb, th, x))
    fs = sorted(glob.glob(pat))
    # the record optimum: t1 = vartheta_1 (the smaller t1 of the two dumps)
    def t1(f):
        return float(os.path.basename(f).split('_t')[1].split('_')[0])
    fs.sort(key=t1)
    return fs


def sgdump_path(wpf_path):
    return wpf_path.replace('wpfdump_', 'sgdump2_')


def degen(a):
    a = np.asarray(a, float)
    return IV(rdn(rdn(a)), rup(rup(a)))


class NodeStub:
    """the evaluator's arrays at its nodes (n = nu nv nx), as degenerate intervals labelled FLOAT"""
    label = 'FLOAT'

    def __init__(self, path):
        self.path = path
        z = np.load(path)
        self.z = {k: z[k] for k in z.files}
        sg = sgdump_path(path)
        self.sg = {k: v for k, v in np.load(sg).items()} if os.path.exists(sg) else {}
        self.n = int(np.size(self.z['x_CP']))
        self.N = int(self.z.get('w_N', 4))
        self.mu = float(self.z['k_mu']); self.x = float(self.z['k_xl'])

    def raw(self, k):
        return np.broadcast_to(np.asarray(self.z[k], float), (self.n,)) if np.size(self.z[k]) in (1, self.n) else np.asarray(self.z[k], float)

    def iv(self, k):
        return degen(self.raw(k))

    def has(self, k):
        return k in self.z

    # ---- letters and couplings, as the stub reads them
    def A(self):
        N = self.N
        return [[self.raw('w_al%d_%d' % (i, jj)) for jj in range(i + 1)] for i in range(N)]

    def aC(self):
        A = self.A()
        return [np.zeros(self.n)] + [A[i][i] / math.sqrt(7.0) for i in range(1, self.N)]

    def M(self):
        A = self.A()
        return np.max(np.array([A[i][i] / (i * math.sqrt(7.0)) for i in range(1, self.N)]), axis=0)

    def scal(self, k):
        return float(np.ravel(self.z[k])[0])


def grid_provider(stub, names, extra=None, leaf='nodes'):
    """a GridFloatProvider on the evaluator's (u, v) grid with the x nodes as the leaf, from the stub's arrays"""
    from provider import GridFloatProvider
    uu = stub.sg['g_uu']; vv = stub.sg['g_vv']
    arrs = {}
    for k in names:
        arrs[k] = np.broadcast_to(np.asarray(stub.z[k], float), (stub.n,)).reshape(len(uu), len(vv), -1)
    for k, v in (extra or {}).items():
        arrs[k] = np.asarray(v, float).reshape(len(uu), len(vv), -1)
    return GridFloatProvider(uu, vv, arrs, {}, (None, None), label='FLOAT', leaf=leaf)
