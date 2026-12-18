"""WP-CPF2 (A): the fast route on production cells, against the frozen route's stored values.
Computes every cell of CHUNK (or the first NCELL) at m <= MMAX with cpfq.cell_F (batch BATCH), CPU per cell and VmHWM, and
compares each upper end with the frozen value stored in the chunk's sidecar REFNAME (its *_raw entries: cpfmod 58dc59e4's
cpfp.cell_F): equal, tighter or looser, and by how much.
usage: prodtime.py RUN CHUNKFILE MMAX BATCH OUT.json [REFNAME|-] [NCELL] [lanes|nolanes|frozen]"""
import sys, os, json, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pbg
import numpy as np
import memguard, cpfq, cpfp, tmk as TK
run, chunk, mmax, batch, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
ref = sys.argv[6] if len(sys.argv) > 6 and sys.argv[6] != '-' else None
ncell = int(sys.argv[7]) if len(sys.argv) > 7 else None
mode = sys.argv[8] if len(sys.argv) > 8 else 'lanes'
Z = np.load(chunk)
bg, cfg = pbg.store_bg(run, Z['elem'][0])
TK.set_order(cfg['K'])
boxes = Z['box'][:ncell] if ncell else Z['box']
tm = {}
c0 = time.process_time()
if mode == 'frozen':
    U = cpfp.cell_F(bg, boxes, mmax=mmax, batch=batch, want_FD=True, timing=tm)
else:
    U = cpfq.cell_F(bg, boxes, mmax=mmax, batch=batch, want_FD=True, timing=tm, lanes=(mode == 'lanes'))
cpu = time.process_time() - c0
hw = int([l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0])
res = dict(run=run, chunk=chunk, mmax=mmax, batch=batch, mode=mode, ncell=len(boxes), cpu=cpu, cpu_per_cell=cpu / len(boxes),
           vmhwm_kB=hw, timing=tm, U={k: v.tolist() for k, v in U.items()})
if ref:
    E = np.load(chunk[:-4] + '.' + ref + '.npz')
    cmp = {}
    for k, v in U.items():
        rk = k + '_raw'
        if rk not in E.files:
            continue
        r = np.asarray(E[rk][:len(boxes)], float)
        rel = v / r - 1
        cmp[k] = dict(frozen=r.tolist(), new=v.tolist(), rel=rel.tolist(),
                      verdict=['equal' if a == b else ('tighter' if a < b else 'looser') for a, b in zip(v, r)])
    res['cmp'] = cmp
    res['frozen_cpu_per_cell'] = float(np.mean(E['cpf_cpu'])) if 'cpf_cpu' in E.files else None
    allrel = [x for c in cmp.values() for x in c['rel']]
    res['rel_range'] = [min(allrel), max(allrel)] if allrel else None
json.dump(res, open(out, 'w'), indent=1)
print('mode %s mmax %d batch %d cells %d cpu %.1f (%.2f per cell) VmHWM %d kB' % (mode, mmax, batch, len(boxes), cpu, cpu / len(boxes), hw))
print(json.dumps(tm))
if ref:
    print('relative to the frozen values: %s' % res['rel_range'])
