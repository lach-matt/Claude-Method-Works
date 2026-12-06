"""RIG-LIE: timing and width of the letters on real level-0 cells of a case's grid (bnbk3's grid and D^kappa filter).
usage: tim_letters.py SEED DOM MODE K NC [SUB [GRID WORDS]]   (GRID e.g. 8x8x8: that grid instead of the level-0 grid; WORDS full|cheap)   (NC cells sampled from the level-0 grid; SUB: subdivide each sampled cell
into SUB^3 children and evaluate those instead, to see the width at smaller cells)"""
import sys, time, json, resource, numpy as np
seed, dom, mode, Kk, NC = int(sys.argv[1]), sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
SUB = int(sys.argv[6]) if len(sys.argv) > 6 else 1
GRID = sys.argv[7] if len(sys.argv) > 7 else None
WORDS = sys.argv[8] if len(sys.argv) > 8 else 'full'
sys.argv = ['bnbk3.py', str(seed), dom, mode, str(Kk), '8' if dom == 'A' else '16', '16', '16', '0.01', '0', '--coarse', 'none']
src = open('bnbk3.py').read()
exec(compile(src[:src.index('CNAMES = ')], 'bnbk3_head', 'exec'))
import letters as LT, k3b as KB
NT_, NS_, NX_ = ((8 if dom == 'A' else 16), 16, 16) if GRID is None else tuple(int(v) for v in GRID.split('x'))
tI, sI, xI = ivals(T_START, t_end, NT_), ivals(-1.0, 1.0, NS_), ivals(-1.0, 1.0, NX_)
boxes = np.array([[tI[i], sI[j], xI[k]] for i in range(NT_) for j in range(NS_) for k in range(NX_)])
may, sure = flags(boxes)
boxes = boxes[may]
rng = np.random.default_rng(11)
pick = boxes[rng.choice(len(boxes), size=min(NC, len(boxes)), replace=False)]
if SUB > 1:
    kids = []
    for b in pick:
        e = [np.linspace(b[a, 0], b[a, 1], SUB + 1) for a in range(3)]
        e = [CL.snap(v) for v in e]
        for i in range(SUB):
            for j in range(SUB):
                for k in range(SUB):
                    kids.append([[e[0][i], e[0][i + 1]], [e[1][j], e[1][j + 1]], [e[2][k], e[2][k + 1]]])
    pick = np.array(kids)
print('level-0 cells in D^kappa filter: %d; evaluating %d cells (sub %d), mode %s K %d' % (len(boxes), len(pick), SUB, mode, Kk), flush=True)
T0 = time.time()
lt, tm = LT.cell_letters(bg, pick, 5 if WORDS == 'full' else 3, MODE, words=WORDS)
T1 = time.time() - T0
up, terms, cs = KB.k3(lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'], SB, NU)
mu = KB.case_mu(seed, dom)
kp = KB.k3psi(lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'], SB, mu)[0]
kq = KB.k3psi(lt['L'][0], lt['L'][1], lt['L'][2], lt['LR'], lt['H'], SB, NU)[0]
print('time %.1fs (%.2f s/cell); timing %s; maxrss %d MB' % (T1, T1 / len(pick), json.dumps(tm), resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024), flush=True)
for i in np.argsort(-up)[:8]:
    print(pick[i].round(4).tolist(), 'k3 %.1f psi %.3f psinu %.2f' % (up[i], kp[i], kq[i]), 'L', [round(float(a[i]), 3) for a in lt['L']],
          'LR', [round(float(a[i]), 2) for a in lt['LR']], 'H', [round(float(a[i]), 3) for a in lt['H']], flush=True)
print('max k3 upper over the sample %.2f; median %.2f; letters max %s' % (up.max(), np.median(up),
      {k: [round(float(v.max()), 3) for v in lt[k]] for k in ('L', 'LR', 'H')}), flush=True)
np.savez('tim_%d%s_%s_K%d_n%d_s%d_%s_%s.npz' % (seed, dom, mode, Kk, NC, SUB, GRID, WORDS), cells=pick, k3=up, psi=kp, psinu=kq,
         **{'%s%d' % (k, i): v for k in ('L', 'LR', 'H') for i, v in enumerate(lt[k])})
