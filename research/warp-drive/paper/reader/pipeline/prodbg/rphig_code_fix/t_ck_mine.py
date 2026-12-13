"""R-PHI-G: the checkpoint logic of gphi_element_prod on tB2, element (2,1), batch 4, without running phic: checkpoints
are written by hand with the run's own metadata and FAKE per-batch numbers, and the driver is called with
max_batches=0 (it then only checks the checkpoint and aggregates).  Cases:
 1. every batch recorded, every cell covered            -> complete True
 2. one cell dropped from one batch's record            -> complete False, ncells_done n - 1
 3. the record claims another case sha                  -> refused (ValueError)
 4. the same number of cells, one cell moved (cover)    -> refused (cells_md5)
 5. another mu / kmax / K / nb / method / element        -> refused
 6. a NaN in one batch's k = 3 numbers                   -> what G^rho reports
 7. a NaN Gw in a later batch                            -> what Gw reports
 8. no finished batch                                    -> a message
usage: t_ck_mine.py MODULE_DIR   (prodbg.py of that directory is imported)"""
import sys, os, json, hashlib, copy
MOD = os.path.abspath(sys.argv[1])
sys.path.insert(0, MOD)
import numpy as np
import prodbg as PB
print('prodbg from', PB.__file__)
HERE = os.path.dirname(os.path.abspath(__file__))
case = PB.Case(HERE + '/tB2/case.txt', HERE + '/tB2.cfg', '1A', digests=HERE + '/tB2/digests.txt')
i, j, batch, mu, kmax, K, nb, method = 2, 1, 4, 1.0, 3, 3, 4, 'tm'
bg = case.bg(i, j)
grid = PB.elem_grid(bg, chart='global')
cells = PB.elem_cells(bg, *grid)
sides = PB.PH.side_of(cells)
batches = [ids[b0:b0 + batch] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), batch)]
meta = dict(n=len(cells), batch=batch, mu=mu, kmax=kmax, K=K, nb=nb, method=method, case=case.case_sha, el=[i, j],
            cells_md5=hashlib.md5(np.ascontiguousarray(cells, dtype=float).tobytes()).hexdigest())
rng = np.random.default_rng(1)
done = {}
for nbat, sel in enumerate(batches):
    rec = {str(k): dict(GJ=rng.uniform(0, 1 + k, 7 ** k).tolist(), Gw=float(1 + k), Gmax_cells=[0.0] * len(sel)) for k in range(kmax + 1)}
    rec['cells'] = [int(c) for c in sel]; rec['cpu'] = 0.0
    done[str(nbat)] = rec
os.makedirs(HERE + '/ck', exist_ok=True)
CK = HERE + '/ck/el_2_1_test.json'


def attempt(name, st, expect, **kw):
    json.dump(st, open(CK, 'w'))
    args = dict(grid=grid, batch=batch, nb=nb, K=K, method=method, ckpt=CK, max_batches=0)
    args.update(kw.pop('args', {}))
    ii, jj = kw.pop('el', (i, j))
    try:
        r = PB.gphi_element_prod(case, ii, jj, kw.pop('mu', mu), kw.pop('kmax', kmax), **args)
        out = 'complete %s, %d of %d cells, G^rho %r, per-k Gmax %s, Gw %s' % (r['complete'], r['ncells_done'], r['ncells'], r['Grho'],
              [r[k]['Gmax'] for k in range(kmax + 1)], [r[k]['Gw'] for k in range(kmax + 1)])
    except ValueError as e:
        out = 'REFUSED: %s' % str(e).split(':')[0]
    print('%-55s %s   [expected: %s]' % (name, out, expect), flush=True)


st = dict(done=copy.deepcopy(done), **meta)
attempt('1. all batches, all cells', st, 'complete True')
st2 = copy.deepcopy(st); st2['done']['5']['cells'] = st2['done']['5']['cells'][1:]
attempt('2. one cell dropped from batch 5', st2, 'complete False, n - 1')
st3 = copy.deepcopy(st); st3['case'] = '0' * 64
attempt('3. another case sha', st3, 'refused')
cells4 = cells.copy(); cells4[[0, 1]] = cells4[[1, 0]]
attempt('4. the same cells, two swapped (cover order)', st, 'refused (cells_md5)', args=dict(grid=None, cells=cells4))
attempt('5a. mu 0.5', st, 'refused', mu=0.5)
attempt('5b. kmax 2', st, 'refused', kmax=2)
attempt('5c. K 4', st, 'refused', args=dict(K=4))
attempt('5d. nb 8', st, 'refused', args=dict(nb=8))
attempt('5e. method cover', st, 'refused', args=dict(method='cover'))
attempt('5f. element (2,2) with (2,1)\'s checkpoint', st, 'refused', el=(2, 2))
attempt('5g. batch 3', st, 'refused', args=dict(batch=3))
st6 = copy.deepcopy(st); st6['done']['7']['3']['GJ'][3] = float('nan')
attempt('6. NaN in batch 7, k = 3, J = 3', st6, 'G^rho not finite (no bound)')
st7 = copy.deepcopy(st); st7['done']['7']['3']['Gw'] = float('nan')
attempt('7. NaN Gw in batch 7, k = 3', st7, 'Gw(3) not finite')
st8 = copy.deepcopy(st); st8['done'] = {}
attempt('8. no finished batch (a pilot of 0 batches)', st8, 'refused with a message')
