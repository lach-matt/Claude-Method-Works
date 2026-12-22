"""SCOPE-P: which direction carries the coupling enclosures' excess at E's tightest (1, D_A) cell?  Provisional background
(the frozen coupling module cplmod 2d86d7dd / cpl.py a0a5a88b, copied); FLOAT as a measurement of excess.
Boxes around c = (-0.300516, 0.232, -0.5) in WP-D's (t, sigma, x) chart (WP-CPL's 1A tightest cell, x = -0.5):
  A (2^-10, 2^-10, 2^-10)   B (2^-10, 2^-10, 2^-7)   C (2^-10, 2^-10, 2^-4)
  D (2^-7, 2^-7, 2^-10)     E (2^-4, 2^-4, 2^-10)     F (2^-4, 2^-4, 2^-4)  (level 0's size)
  G (2^-6, 2^-6, 2^-10)     I (2^-6, 2^-6, 2^-6)      J (2^-8, 2^-8, 2^-8)  K (2^-8, 2^-8, 2^-4)
and near-points (half-width 2^-20) at c + (0, 0, +-2^-4), c + (+-2^-4, +-2^-4, 0), c + (0, 0, +-2^-7), c + (+-2^-7, +-2^-7, 0)
for the true variation across C, E, B, D.  Prints every quantity's upper (lower) end per box.
usage: aniso.py OUT.json"""
import sys, os, json, time
sys.dont_write_bytecode = True
HERE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/cpl'
sys.path.insert(0, HERE)
import numpy as np
import cpl, tmk as TK, cells as CL
TK.set_order(3)
g = 2.0 ** -24
c = np.round(np.array([-0.300516, 0.232, -0.5]) / g) * g
H = {'A': (10, 10, 10), 'B': (10, 10, 7), 'C': (10, 10, 4), 'D': (7, 7, 10), 'E': (4, 4, 10), 'F': (4, 4, 4),
     'G': (6, 6, 10), 'I': (6, 6, 6), 'J': (8, 8, 8), 'K': (8, 8, 4)}
boxes, tags = [], []
for t, (a, b, d) in H.items():
    h = np.array([2.0 ** -a, 2.0 ** -b, 2.0 ** -d]); boxes.append(np.stack([c - h, c + h], 1)); tags.append(t)
for k in (4, 7):
    e = 2.0 ** -k
    offs = [(0, 0, e), (0, 0, -e), (e, e, 0), (e, -e, 0), (-e, e, 0), (-e, -e, 0)]
    for o in offs:
        p = c + np.array(o); h = 2.0 ** -20
        boxes.append(np.stack([p - h, p + h], 1)); tags.append('p%d_%s' % (k, ''.join('+' if v > 0 else '-' if v < 0 else '0' for v in o)))
boxes = np.array(boxes)
t0 = time.process_time()
r = cpl.cell_quantities(CL.Background(1), boxes, ['1A'], N=4, mmax=3, want=('M', 'B'), batch=8)
cpu = time.process_time() - t0
out = dict(centre=c.tolist(), tags=tags, boxes=boxes.tolist(), cpu=cpu, vals={k: v.tolist() for k, v in r.items()},
           vmhwm=int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024)
json.dump(out, open(sys.argv[1], 'w'), indent=1)
print('cpu %.1f VmHWM %d MB, %d quantities' % (cpu, out['vmhwm'], len(r)), flush=True)
