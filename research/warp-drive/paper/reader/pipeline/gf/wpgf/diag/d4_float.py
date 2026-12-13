"""FLOAT sampling of g-hat and of R^2 and the other denominators of che.Chart / phic.Side over cells.
usage: d4_float.py I J CELL [CELL..]   (cells by index in the element's G^Phi cover); 'L' I J t0 t1 s0 s1 x0 x1 for a box"""
import sys
sys.path.insert(0, '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/wpgf/diag')
from gfloat import *
def sample(i, j, box, n=21):
    g = [np.linspace(box[a][0], box[a][1], n) for a in range(3)]
    F, aux = fields_grid(i, j, *g)
    x = aux['x']; xp1 = 1 + x; om = 1 - x
    m, n_ = F['m'], F['n']
    Pf = (2 * xp1 * m - om * n_) / 3; Qf = (2 * om * n_ - xp1 * m) / 3
    R = F['R']
    out = dict(R=R, Rsq=R * R, W=F['W'], m=m, n=n_, s=F['s'], P=Pf, Q=Qf, Rsq_om_e2Q=R * R * om * np.exp(2 * Qf),
               PR=aux['P']['R'], Pm=aux['P']['m'], Pn=aux['P']['n'], PW=aux['P']['W'], Ps=aux['P']['s'])
    return out, aux
args = sys.argv[1:]
if args[0] == 'L':
    i, j = int(args[1]), int(args[2]); b = [float(a) for a in args[3:9]]
    boxes = [('box', [[b[0], b[1]], [b[2], b[3]], [b[4], b[5]]])]
else:
    i, j = int(args[0]), int(args[1])
    _, _, cells, _ = gcells(i, j)
    boxes = [(c, cells[int(c)].tolist()) for c in args[2:]]
for name, box in boxes:
    out, aux = sample(i, j, box)
    print('cell', name, box, 'u [%.4g, %.4g] v [%.4g, %.4g]' % (aux['u'].min(), aux['u'].max(), aux['v'].min(), aux['v'].max()),
          'weights', {k: (float(w.min()), float(w.max())) for k, w in aux['wts'].items()})
    for k, v in out.items():
        print('   %-12s FLOAT range [%.6g, %.6g]' % (k, v.min(), v.max()))
