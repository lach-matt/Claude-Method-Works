"""R-PHI-G: where phic's own CPU goes, PHI-C's provisional background against prodbg's synthetic production-size one,
in ONE process under the same load (paired), so that machine load cannot explain a difference between the two.
 A. phic.gphi_cells with cells.Background(1) (PHI-C's provisional table) on one rectangle of A(0,0) (global chart,
    PHI-C's widths): side A (8 cells), then side B (8 cells);
 B. the same on prodbg's ProdBackground with t_prof.py's synthetic blocks (105 x 137 x 185), one rectangle of (1,1) at
    the global widths, side A, then side B.
 C. (argument C) the recipe's own batch of 12 side-A cells that meets the corner rectangle of (1,1) (the xi- and the
    v-strip: three neighbours' polynomials), on the same synthetic blocks: CPU and peak memory of the worst batch kind.
CPU-s (process_time) per stage, the background's own calls (cell_jets_tmk_shared, whatever background) timed apart, and
the stage functions of phic timed by wrappers (exclusive of the background calls they make).  Watchdog at 2,400 MB.
usage: t_trace.py [AB | C | Csmall | Creal]   (Csmall: synthetic amplitudes x 1e-6; Creal: tB2's own blocks)"""
import sys, os, time, threading, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import PH, TK, C3, CL


def rss_mb():
    with open('/proc/self/status') as f:
        for ln in f:
            if ln.startswith('VmRSS:'):
                return int(ln.split()[1]) / 1024.0
    return -1.0


PEAK = [0.0]


def watchdog():
    while True:
        r = rss_mb(); PEAK[0] = max(PEAK[0], r)
        if r > 2400:
            print('WATCHDOG: RSS %.0f MB > 2400 MB, exiting' % r, flush=True)
            os._exit(3)
        time.sleep(0.25)


threading.Thread(target=watchdog, daemon=True).start()
ACC = collections.defaultdict(float)
STACK = []


def timed(name, fn):
    def w(*a, **k):
        t0 = time.process_time()
        STACK.append(0.0)
        try:
            return fn(*a, **k)
        finally:
            dt = time.process_time() - t0
            inner = STACK.pop()
            ACC[name] += dt - inner                      # exclusive of timed calls made inside
            if STACK:
                STACK[-1] += dt
    return w


C3.cell_jets_tmk_shared = timed('background', C3.cell_jets_tmk_shared)
for nm in ('stage1', 'stage2t', 'p_tables', 'n_sup', 'p_sup'):
    setattr(PH, nm, timed(nm, getattr(PH, nm)))
PH.Side = timed('Side', PH.Side)


def run(label, bg, cells, h, hv, sides=('A', 'B')):
    for sd in sides:
        sel = np.nonzero(PH.side_of(cells) == sd)[0]
        ACC.clear()
        T0 = time.process_time()
        res, tm = PH.gphi_cells(bg, cells[sel], h, hv, 1.0, 3, 0, K=3, method='tm', nb=4)
        cpu = time.process_time() - T0
        own = cpu - ACC['background']
        print('%s side %s: %d cells, gphi_cells %.1f CPU-s (%.2f per cell); background %.1f; phic own %.1f (%.2f per cell); '
              'stages (exclusive) %s; Gmax k3 %.4g; peak RSS %.0f MB' % (label, sd, len(sel), cpu, cpu / len(sel), ACC['background'], own,
              own / len(sel), {k: round(v, 1) for k, v in ACC.items() if k != 'background'}, float(np.max(res[3]['Gmax'])), PEAK[0]),
              flush=True)


TK.set_order(3)
PART = sys.argv[1] if len(sys.argv) > 1 else 'AB'
print('part', PART, flush=True)
if PART == 'AB':
    # A: PHI-C's provisional background, layout A element (0, 0)
    bgA = CL.Background(1)
    nt, ns, nxh = PH.element_grid('A', 0, 0)
    cellsA = PH.element_cells('A', 0, 0, nt, ns, nxh)
    r0 = (4 * ns + 3) * 2 * nxh
    rect = np.arange(r0, r0 + 2 * nxh)
    run('A provisional (PHI-C), A(0,0) rect %d' % (4 * ns + 3), bgA, cellsA[rect], PH.LAY['A']['h'][0], PH.HV[0])
    del bgA
# B: prodbg, synthetic production-size blocks (t_prof's construction)
HERE = PB.HERE
case = PB.Case(HERE + '/tB2/case.txt', HERE + '/tB2.cfg', '1A', digests=HERE + '/tB2/digests.txt')
NT, NS, ME = 104, 136, 184
AMP = dict(R=1e-3, m=1e-2, n=1e-2, W=1e-3, s=1e-3)
# R-PHI-G: 'Csmall' scales the synthetic amplitudes by 1e-6, so that neighbouring elements' random polynomials differ by
# about as little as real interpolants of one function do on the strips; 'Creal' keeps tB2's own (rule's) blocks
SCALE = 1e-6 if PART == 'Csmall' else 1.0
if PART != 'Creal':
    rng = np.random.default_rng(20261206)
    a = np.arange(NT + 1)[:, None, None]; b = np.arange(NS + 1)[None, :, None]; k = np.arange(ME + 1)[None, None, :]
    env = 10.0 ** (-(0.30 * a + 0.40 * b + 0.30 * k))
    for key, blk in case.blocks.items():
        mid = SCALE * AMP[key[2]] * rng.uniform(-1, 1, env.shape) * env
        mid[np.abs(mid) < 1e-52] = 0.0
        blk['mid'] = mid; blk['Nt'], blk['Ns'], blk['Me'] = NT, NS, ME
        blk['shape'] = mid.shape
    del env
    for E in case.el.values():
        E['Nt'], E['Ns'], E['Me'] = NT, NS, ME
print('blocks:', 'tB2 as rule wrote them' if PART == 'Creal' else 'synthetic 105 x 137 x 185, amplitude x %g' % SCALE, flush=True)
bg11 = case.bg(1, 1)
nt, ns, nxh = PB.elem_grid(bg11, chart='global')
cells11 = PB.elem_cells(bg11, nt, ns, nxh)
if PART == 'AB':
    r0 = (4 * ns + 3) * 2 * nxh
    rect = np.arange(r0, r0 + 2 * nxh)
    run('B prodbg synthetic, (1,1) rect %d' % (4 * ns + 3), bg11, cells11[rect], bg11.h_down, bg11.hv_down)
else:
    E = bg11.E
    xi_lo = float(E['m']) + float(E['h']) * cells11[:, 0, 0]; xi_hi = float(E['m']) + float(E['h']) * cells11[:, 0, 1]
    v_lo = float(E['mv']) + float(E['hv']) * cells11[:, 1, 0]; v_hi = float(E['mv']) + float(E['hv']) * cells11[:, 1, 1]
    c1, d, cv, dv = -8.01, 11 / 200, 2.0, 3 / 80
    corner = (xi_hi > c1 - d) & (xi_lo < c1 + d) & (v_hi > cv - dv) & (v_lo < cv + dv)
    sides = PH.side_of(cells11)
    idsA = np.nonzero(sides == 'A')[0]
    bats = [idsA[b0:b0 + 12] for b0 in range(0, len(idsA), 12)]
    best = max(range(len(bats)), key=lambda q: int(corner[bats[q]].sum()))
    sel = bats[best]
    ACC.clear(); T0 = time.process_time()
    res, tm = PH.gphi_cells(bg11, cells11[sel], bg11.h_down, bg11.hv_down, 1.0, 3, 0, K=3, method='tm', nb=4)
    cpu = time.process_time() - T0
    print('C prodbg synthetic, (1,1): the recipe batch %d of side A (%d cells, %d of them in corner rectangles, %d (t, sigma) '
          'boxes): gphi_cells %.1f CPU-s (%.2f per cell); background %.1f; phic own %.1f; stages %s; last cell_jets diag %s; '
          'Gmax k3 %.4g; peak RSS %.0f MB' % (best, len(sel), int(corner[sel].sum()), len(PH.ts_box_ids(cells11[sel])[0]), cpu,
          cpu / len(sel), ACC['background'], cpu - ACC['background'], {k: round(v, 1) for k, v in ACC.items() if k != 'background'},
          {k: v for k, v in bg11.diag.items() if k != 'seed'}, float(np.max(res[3]['Gmax'])), PEAK[0]), flush=True)
print('peak RSS %.0f MB' % PEAK[0])
