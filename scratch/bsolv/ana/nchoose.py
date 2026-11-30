# choose N (per direction) for cert3 so that the E_alpha tails up to |alpha| = K stay below a target, with fewest nodes
import sys, itertools
sys.path.insert(0, '/home/user/Claude-Method-Works/research/warp-drive/paper/reader/solver/napp1')
import cert, rep
case, i, j = sys.argv[1], int(sys.argv[2]) - 1, int(sys.argv[3]) - 1
M = float(sys.argv[4]); rho = [float(q) for q in sys.argv[5].split(',')]; T = float(sys.argv[6]); K = int(sys.argv[7]) if len(sys.argv) > 7 else 3
L = rep.layout(case); sub = cert.use_region(L, i, j); th, sh = float(sub[1]), float(sub[3])
Sall = [[cert.Ssum(rho[d], l, 0) for l in range(K + 1)] for d in range(3)]
cache = {}
def Sgt(d, l, N):
    k = (d, l, N)
    if k not in cache: cache[k] = cert.Ssum(rho[d], l, N + 1)
    return cache[k]
alphas = [a for a in itertools.product(range(K + 1), repeat=3) if sum(a) <= K]
def worst(N):
    w = 0
    for al in alphas:
        Ea = 16 * M * sum(Sgt(d, al[d], N[d]) * eval('*'.join(str(Sall[e][al[e]]) for e in range(3) if e != d)) for d in range(3))
        w = max(w, Ea / (th ** al[0] * sh ** al[1]))
    return w
# per-direction minimal N with the other two at infinity (then a joint correction by 3x)
best = None
for d in range(3):
    pass
def mind(d):
    for N in range(10, 1200, 2):
        NN = [2000, 2000, 2000]; NN[d] = N
        if worst(NN) < T / 3: return N
N = [mind(d) for d in range(3)]
print('sub-box half-widths', th, sh, '; N', N, 'nodes %.2fM' % (N[0] * N[1] * N[2] / 1e6), 'worst tail %.2e' % worst(N))
