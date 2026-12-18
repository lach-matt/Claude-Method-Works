"""WP-CPF2 (A): profile of the frozen route (cpfp.cell_F, cpfmod 58dc59e4's computation) on one production cell.
usage: prof_m3.py RUN CHUNKFILE CELLINDEX MMAX OUT.json [noprof]
Writes the stage timing dict, the values, and cProfile's top functions by own time and cumulative time."""
import sys, os, json, time, cProfile, pstats, io
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import pbg
import numpy as np
run, chunk, ci, mmax, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
prof = not (len(sys.argv) > 6 and sys.argv[6] == 'noprof')
import tmk as TK, cpfp
Z = np.load(chunk)
bg, cfg = pbg.store_bg(run, Z['elem'][ci])
TK.set_order(cfg['K'])
boxes = Z['box'][ci:ci + 1]
tm = {}
c0 = time.process_time()
pr = cProfile.Profile() if prof else None
if pr: pr.enable()
res = cpfp.cell_F(bg, boxes, mmax=mmax, batch=1, want_FD=True, timing=tm)
if pr: pr.disable()
cpu = time.process_time() - c0
rep = {}
if pr:
    for key in ('tottime', 'cumulative'):
        s = io.StringIO(); pstats.Stats(pr, stream=s).sort_stats(key).print_stats(45); rep[key] = s.getvalue()
hw = [l.split()[1] for l in open('/proc/self/status') if l.startswith('VmHWM')][0]
json.dump(dict(cpu=cpu, timing=tm, vals={k: v.tolist() for k, v in res.items()}, box=boxes.tolist(), vmhwm_kB=int(hw),
               prof=rep), open(out, 'w'), indent=1)
print('cpu %.1f  vmhwm %s kB' % (cpu, hw)); print(json.dumps(tm))
if pr:
    print(rep['tottime'][:6000])
