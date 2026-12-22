"""R-PHI-G: the command line's printed line for a COMPLETE element, end to end, for prodbg.py of directory argv[1]:
fake complete checkpoints for tB2's (2,1) at batch 4 (t_ck_mine's case 1, and case 6 with a NaN at k = 3) are written
into argv[2]/ok and argv[2]/nan; then `prodbg.py grho --elements 2,1 --batch 4` is run on each (nothing is computed:
every batch is recorded).  usage: t_cli_print.py MODULE_DIR OUTDIR"""
import sys, os, json, hashlib, copy, subprocess
MOD, OUT = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)            # build the checkpoints with code_fix's module (the cover code is the same in both)
import numpy as np
import prodbg as PB
case = PB.Case(HERE + '/tB2/case.txt', HERE + '/tB2.cfg', '1A', digests=HERE + '/tB2/digests.txt')
i, j, batch = 2, 1, 4
bg = case.bg(i, j); grid = PB.elem_grid(bg, chart='global'); cells = PB.elem_cells(bg, *grid)
sides = PB.PH.side_of(cells)
batches = [ids[b0:b0 + batch] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), batch)]
meta = dict(n=len(cells), batch=batch, mu=1.0, kmax=3, K=3, nb=4, method='tm', case=case.case_sha, el=[i, j],
            cells_md5=hashlib.md5(np.ascontiguousarray(cells, dtype=float).tobytes()).hexdigest())
rng = np.random.default_rng(1); done = {}
for nbat, sel in enumerate(batches):
    rec = {str(k): dict(GJ=rng.uniform(0, 1 + k, 7 ** k).tolist(), Gw=float(1 + k), Gmax_cells=[0.0] * len(sel)) for k in range(4)}
    rec['cells'] = [int(c) for c in sel]; rec['cpu'] = 0.0; done[str(nbat)] = rec
st = dict(done=done, **meta)
st6 = copy.deepcopy(st); st6['done']['7']['3']['GJ'][3] = float('nan')
for name, s in (('ok', st), ('nan', st6)):
    d = os.path.join(OUT, name); os.makedirs(d, exist_ok=True)
    json.dump(s, open(os.path.join(d, 'el_2_1_global.json'), 'w'))
    r = subprocess.run([sys.executable, MOD + '/prodbg.py', 'grho', '--dir', HERE + '/tB2', '--cfg', HERE + '/tB2.cfg', '--layout', '1A',
                        '--elements', '2,1', '--batch', '4', '--out', d], capture_output=True, text=True)
    print('%s (%s): exit %d: %s' % (name, os.path.basename(MOD), r.returncode, [l for l in r.stdout.splitlines() if l.startswith('element')]))
