"""WP-GF integration probe for the patched wpd.py addq: g-hat's N = 1 jets through cells3.cell_jets_tmk_shared (the
route cplmod's cpl.py takes), per cell, with the blend in force in the addq process and with the original; returns
whether gffix is installed and the largest field radius both ways."""
import sys
import numpy as np


def probe(bg, boxes, elems, jets):
    import cells3 as C3
    GF = sys.modules.get('gffix')
    act = bool(GF is not None and GF.active())
    boxes = np.asarray(boxes, float); n = len(boxes)

    def rmax():
        r = np.zeros(n)
        for i in range(n):
            F, _ = C3.cell_jets_tmk_shared(bg, boxes[i:i + 1], 1)
            r[i] = max(float(np.max(np.asarray(F[k].c.rad))) for k in F)
        return r
    now = rmax()
    off = np.full(n, np.nan)
    if GF is not None:
        GF.install('off')
        try:
            off = rmax()
        finally:
            GF.install('all' if act else 'off')
    return {'gf_active': np.full(n, float(act)), 'rad_now': now, 'rad_off': off}
