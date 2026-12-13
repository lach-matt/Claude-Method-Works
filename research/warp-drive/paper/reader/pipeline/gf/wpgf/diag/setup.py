"""common set-up: a read-only view of p1A's case and the element cells, from WP-GF's copy of the code (orig/ or fix/)"""
import sys, os, json
S = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad'
RUN = S + '/wpdp/runs/p1A'
TREE = os.environ.get('WPGF_TREE', S + '/wpgf/orig')
for p in (TREE + '/code/eng', TREE + '/code', TREE):
    if p not in sys.path: sys.path.insert(0, p)
import numpy as np
CFG = json.load(open(RUN + '/config.json'))

_case = None
def case():
    global _case
    if _case is None:
        import prodbg as PB
        c = CFG
        assert os.path.exists(RUN + '/case_cache.npz')   # so Case reads it and writes nothing
        _case = PB.Case(os.path.join(c['case_dir'], 'case.txt'), c['cfg'], c['layout'],
                        digests=os.path.join(c['case_dir'], 'digests.txt'), npz=RUN + '/case_cache.npz', store=RUN + '/blocks')
        assert 'prod:' + _case.case_sha == c['background']
    return _case

def gcells(i, j):
    import prodbg as PB, phic as PH
    bg = case().bg(i, j)
    grid = PB.elem_grid(bg, chart='global')
    cells = PB.elem_cells(bg, *grid)
    sides = PH.side_of(cells)
    batches = [ids[b0:b0 + 8] for sd in ('A', 'B') for ids in [np.nonzero(sides == sd)[0]] for b0 in range(0, len(ids), 8)]
    return bg, grid, cells, batches
