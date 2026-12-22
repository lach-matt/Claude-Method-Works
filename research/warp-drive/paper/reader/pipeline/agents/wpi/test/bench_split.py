"""WP-I test: split the node pass's per-t-node cost into its parts, on synthetic inputs of the production sizes.
  (a) node jets + residual per node (cert.seed_jets per (t, sigma) node, cert.node_jets + cert.residual_at per node);
  (b) ball matrix products at 192 bits, in mult-adds per second, at the shapes of the (sigma, x) transform.
usage: bench_split.py NJETS  (number of nodes for (a))"""
import sys, os, time
HERE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpi/code'
sys.path.insert(0, os.path.join(HERE, 'reused', 'napp1B')); sys.path.insert(0, HERE)
import flint
from flint import arb, arb_mat, fmpq
import cert, s5guard
import random

flint.ctx.prec = 192
nj = int(sys.argv[1]) if len(sys.argv) > 1 else 400
cpu = lambda: time.process_time()
# (a) one t-node of element (2,1): xi in the box, v over sigma-nodes, x over x-nodes
a_ch = arb(fmpq(1, 500)); one = arb(1)
mx, hx = arb(fmpq(-813, 100) + fmpq(-3421, 500)) / 2, (arb(fmpq(-3421, 500)) - arb(fmpq(-813, 100))) / 2
mv, hv = (arb(fmpq(1, 2)) + arb(fmpq(21231, 10000))) / 2, (arb(fmpq(21231, 10000)) - arb(fmpq(1, 2))) / 2
xi = mx + hx * arb('0.3'); u = -1 + a_ch * xi.sinh(); ch = xi.cosh()
p1 = 1 / (ch * hx * a_ch); p2 = -(p1 * p1) * (xi.sinh() / ch) * hx
random.seed(1)
FN = ('R', 'm', 'n', 'W', 's')
nsig = max(1, nj // 50)
t0 = cpu(); seeds = []
for q in range(nsig):
    v = mv + hv * arb(-0.9 + 1.8 * q / max(1, nsig - 1))
    seeds.append((v, cert.seed_jets(u, v)))
t_seed = (cpu() - t0) / nsig
t0 = cpu(); n = 0
for q in range(nsig):
    v, sj = seeds[q]
    for l3 in range(50):
        x = arb(-1 + 2 * l3 / 49)
        Gd = {F: {nm: arb(random.uniform(-1, 1) * 1e-6) for nm in cert.DER} for F in FN}
        J = cert.node_jets(Gd, (p1, p2, 1 / hv), sj, v - one / 2, x, 1)
        f = cert.residual_at(J, x, one)
        n += 1
t_jet = (cpu() - t0) / n
print('seed_jets %.3f ms per (t, sigma) node; node_jets + residual %.3f ms per node (%d nodes)' % (t_seed * 1e3, t_jet * 1e3, n), flush=True)
# (b) products at 192 bits
def rmat(r, c, scale=1.0):
    return arb_mat([[arb(random.uniform(-1, 1) * scale) for _ in range(c)] for _ in range(r)])
for (r, k, c) in ((245, 137, 185), (245, 185, 389), (245, 245, 389), (245, 389, 389), (6, 105, 4000)):
    A = rmat(r, k); B = rmat(k, c, 1e-50)
    t0 = cpu(); C = A * B; dt = cpu() - t0
    print('product %d x %d x %d: %.2f s, %.1f ns per mult-add' % (r, k, c, dt, dt / (r * k * c) * 1e9), flush=True)
    del A, B, C
print(s5guard.usage(), flush=True)
