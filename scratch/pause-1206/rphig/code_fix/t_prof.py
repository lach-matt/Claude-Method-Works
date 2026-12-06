"""PHI-G (t_prof): where the CPU goes, at the production sizes on the synthetic case of t_real.py.
The rest as t_real: cost and memory of prodbg at the production's sizes, on SYNTHETIC coefficients (no real case.txt exists yet).
tB2's case is loaded for its layout (1A, the layout of s1A) and every block is replaced by a tensor of the production's
shape (N_t + 1, N_s + 1, M_e + 1) = (105, 137, 185), coefficients A_F u 10^-(0.30 a + 0.40 b + 0.30 k), u uniform in
(-1, 1), rounded to 0 below 10^-52 (the decay measured along x and sigma in t_elem 4a; along t assumed).  Measured:
cell_jets on 12 interior cells of (1,1) and 12 strip / corner cells of (2,1) at PHI-C's widths (global-chart half-widths
2^-5, 2^-4, 2^-4, in the element's chart), and phic.gphi_cells (mu = 1, k <= 3, as gphi_element_prod calls it) on the 12
interior cells.  A watchdog ends the process if its resident set passes 2,400 MB."""
import sys, os, time, json, threading, resource
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import prodbg as PB
from prodbg import PH, TK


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
HERE = PB.HERE
D = HERE + '/tB2'
case = PB.Case(D + '/case.txt', HERE + '/tB2.cfg', '1A', digests=D + '/digests.txt')
NT, NS, ME = 104, 136, 184
AMP = dict(R=1e-3, m=1e-2, n=1e-2, W=1e-3, s=1e-3)
rng = np.random.default_rng(20261206)
a = np.arange(NT + 1)[:, None, None]; b = np.arange(NS + 1)[None, :, None]; k = np.arange(ME + 1)[None, None, :]
env = 10.0 ** (-(0.30 * a + 0.40 * b + 0.30 * k))
for key, blk in case.blocks.items():
    mid = AMP[key[2]] * rng.uniform(-1, 1, env.shape) * env
    mid[np.abs(mid) < 1e-52] = 0.0
    blk['mid'] = mid; blk['Nt'], blk['Ns'], blk['Me'] = NT, NS, ME
del env
for E in case.el.values():
    E['Nt'], E['Ns'], E['Me'] = NT, NS, ME
print('synthetic blocks: %d of shape %s, %.0f MB of quotients; RSS %.0f MB' % (
    len(case.blocks), (NT + 1, NS + 1, ME + 1), sum(b_['mid'].nbytes for b_ in case.blocks.values()) / 2 ** 20, rss_mb()), flush=True)
TK.set_order(3)
out = {}


def run_jets(name, bg, cells):
    T0 = time.process_time(); r0 = rss_mb()
    F, (Ut, Vt, X) = bg.cell_jets(cells, 3)
    cpu = time.process_time() - T0
    rel = {}
    for f in PB.FIELDS:
        c0 = F[f].c[0]
        mid = np.abs(c0.c[0]); rad = c0.rad
        rel[f] = float(np.max(rad / np.maximum(mid, 1e-300)))
    radmax = {f: float(np.max(F[f].c.rad)) for f in PB.FIELDS}
    print('%s: %d cells, cell_jets %.1f CPU-s (%.2f per cell); diag %s; RSS before %.0f MB, peak so far %.0f MB' % (
        name, len(cells), cpu, cpu / len(cells), {k_: (round(v_, 2) if isinstance(v_, float) else v_) for k_, v_ in bg.diag.items() if k_ != 'seed'},
        r0, PEAK[0]), flush=True)
    print('   value remainder / |value| (worst cell) %s; largest remainder over the 20 coefficients %s' % (
        {f: '%.1e' % v for f, v in rel.items()}, {f: '%.1e' % v for f, v in radmax.items()}), flush=True)
    out[name] = dict(cells=len(cells), cpu=cpu, rel=rel, radmax=radmax, diag={k_: v_ for k_, v_ in bg.diag.items() if k_ != 'seed'})



calls = []
_orig = PB.ProdBackground.cell_jets
def wrapped(self, cells, N, M=(8, 8, 7)):
    t0 = time.process_time()
    r = _orig(self, cells, N, M)
    calls.append((len(cells), N, time.process_time() - t0, dict(self.diag)))
    return r
PB.ProdBackground.cell_jets = wrapped
bg11 = case.bg(1, 1)
nt, ns, nxh = PB.elem_grid(bg11, chart='global')
cells11 = PB.elem_cells(bg11, nt, ns, nxh)
sides = PH.side_of(cells11)
r0 = (4 * ns + 3) * 2 * nxh
rect = np.arange(r0, r0 + 2 * nxh)
for sd in ('A', 'B'):
    sel = rect[sides[rect] == sd]
    T0 = time.process_time()
    res, tm = PH.gphi_cells(bg11, cells11[sel], bg11.h_down, bg11.hv_down, 1.0, 3, 0, K=3, method='tm', nb=4)
    cpu = time.process_time() - T0
    bgc = sum(c[2] for c in calls); n_ev = sum(c[0] for c in calls)
    print('side %s: %d cells, gphi_cells %.1f CPU-s (%.1f per cell); background cell_jets: %d calls, %d cell evaluations, %.1f CPU-s; '
          'phic timing (wall) %s; Gmax k3 %.4g; peak RSS %.0f MB' % (sd, len(sel), cpu, cpu / len(sel), len(calls), n_ev, bgc,
          {k_: round(v_, 1) for k_, v_ in tm.items() if isinstance(v_, float)}, float(np.max(res[3]['Gmax'])), PEAK[0]), flush=True)
    for c in calls:
        print('   cell_jets: %d cells, N %d, %.1f CPU-s; t_poly %.1f t_blend %.1f' % (c[0], c[1], c[2], c[3]['t_poly'], c[3]['t_blend']), flush=True)
    calls.clear()
