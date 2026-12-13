"""RIG-LIE2: thin-ball samples of every word at the 27 points {lo, mid, hi}^3 of each cell (ptwords.py).
usage: mvtruth.py SEED CELLS.json|tn OUT.npz [NPT=3]"""
import sys, time, json, resource, numpy as np
import cells as CL, ptwords as PW

seed, spec, outf = int(sys.argv[1]), sys.argv[2], sys.argv[3]
npt = int(sys.argv[4]) if len(sys.argv) > 4 else 3
cells = np.array(json.load(open('../rig4l/timnode_s2_S_K3_e4.json'))['cells']) if spec == 'tn' else np.array(json.load(open(spec)))
P, cid, cen = [], [], []
for c, cl in enumerate(cells):
    axes = [np.linspace(lo, hi, npt) for lo, hi in cl]
    for a in range(3):
        axes[a][npt // 2] = 0.5 * (cl[a][0] + cl[a][1]); axes[a][0] = cl[a][0]; axes[a][-1] = cl[a][1]
    for i in range(npt):
        for j in range(npt):
            for k in range(npt):
                P.append([axes[0][i], axes[1][j], axes[2][k]]); cid.append(c)
                cen.append(i == j == k == npt // 2)
P = np.array(P); cid = np.array(cid); cen = np.array(cen)
T0 = time.time()
bg = CL.Background(seed)
out = PW.point_words(bg, P)
flat = {}
for lab, d in out.items():
    sel = d['sel']
    for f, v in d.items():
        if f == 'sel': continue
        if f == 'q':
            flat[repr(lab) + '|q'] = np.array(v); continue
        a = np.zeros(len(P)); a[sel] = v; flat[repr(lab) + '|' + f] = a
np.savez(outf, P=P, cid=cid, centre=cen, cells=cells, **flat)
print('%d points: %.1f s (%.2f s/point), maxrss %d MB' % (len(P), time.time() - T0, (time.time() - T0) / len(P),
      resource.getrusage(resource.RUSAGE_SELF).ru_maxrss // 1024), flush=True)
