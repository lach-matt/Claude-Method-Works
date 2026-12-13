"""R-WP-GF: read-only set-up over my own copy of the engine (TREE) and my scratch run (srun, whose case_cache.npz is a
copy: Case reads it and writes nothing; its block paths point at p1A/blocks, which are only read)."""
import sys, os, json
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
R = S + '/rwpgf'
SRUN = R + '/srun'
LIVE = S + '/wpdp/runs/p1A'
TREE = os.environ.get('RWPGF_TREE', R + '/tree')
for p in (TREE + '/code/eng', TREE + '/code', TREE, TREE + '/gf'):
    if p not in sys.path: sys.path.insert(0, p)
if R + '/tree_gf/gf' not in sys.path: sys.path.append(R + '/tree_gf/gf')
import numpy as np
CFG = json.load(open(SRUN + '/config.json'))
_case = None
def case():
    global _case
    if _case is None:
        import prodbg as PB
        c = CFG
        assert os.path.exists(SRUN + '/case_cache.npz')
        _case = PB.Case(os.path.join(c['case_dir'], 'case.txt'), c['cfg'], c['layout'],
                        digests=os.path.join(c['case_dir'], 'digests.txt'), npz=SRUN + '/case_cache.npz', store=SRUN + '/blocks_unused')
        assert 'prod:' + _case.case_sha == c['background']
    return _case
def gcover(i, j):
    import prodbg as PB, phic as PH
    bg = case().bg(i, j)
    grid = PB.elem_grid(bg, chart='global')
    cells = PB.elem_cells(bg, *grid)
    sides = PH.side_of(cells)
    batches = [ids[b0:b0 + 8] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), 8)]
    return bg, grid, cells, batches
def hull(t):
    rho, lo, hi = t._hull3()
    return float(np.ravel(lo)[0]), float(np.ravel(hi)[0])
