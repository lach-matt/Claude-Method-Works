"""RIG-AUD2: is the broadcast case of TMK.einsum reached on the pilot's path?  Wraps tmk.einsum and records every call
in which a letter's stored size differs from the contraction's size (size-1 broadcast), and every call that took the
term list.  Pilot box (bnb_demo.py's arguments), a 4 x 4 x 4 corner of its level-0 grid.  Usage: python3 t_bcast_reach.py CODEDIR"""
import sys, os, math
CODE = os.path.abspath(sys.argv[1]); sys.path.insert(0, os.path.join(CODE, '..', 'g0')); sys.path.insert(0, CODE)
import numpy as np
import cells as CL, rhat as RH, tmk as TK, ball as BL
TK.set_order(3)
calls = [0]; bc = []; spec_seen = set()
orig = TK.einsum
def einsum(spec, *ops):
    calls[0] += 1
    o2 = [TK.coerce(o) for o in ops]
    ins = spec.split('->')[0].split(',')
    sizes = {}
    for s, o in zip(ins, o2):
        for ch, d in zip(s, o.shape): sizes[ch] = max(sizes.get(ch, 1), d)
    for s, o in zip(ins, o2):
        if any(d != sizes[ch] for ch, d in zip(s, o.shape)): bc.append((spec, [x.shape for x in o2]))
    spec_seen.add(spec)
    return orig(spec, *ops)
TK.einsum = einsum
bg = CL.Background(2)
w = BL.asball(1.0) / CL.CHART.a
xi = -((w + (w * w + 1.0).sqrt()).log())
t_end = math.ceil(float(((xi - CL.CHART.xa) / CL.CHART.h - 1.0).upper()) / CL.SNAP) * CL.SNAP
H0 = 2.0 ** -7; s0 = CL.snap(-0.043619990348815918); x0 = CL.snap(0.8660249710083008)
tI = [(t_end - (i + 1) * H0, t_end - i * H0) for i in range(4)]
sI = [(s0 + i * H0, s0 + (i + 1) * H0) for i in range(4)]; xI = [(x0 + i * H0, x0 + (i + 1) * H0) for i in range(4)]
F, (Ut, Vt, Xt) = CL.cell_jets_tmk_tp(bg, tI, sI, xI, 2)
up, lw = RH.rnorm(F, Xt, Ut, chunk=128)
print('TMK.einsum calls %d over %d specs; calls with a broadcast (size-1) letter: %d; term-list plans cached: %d'
      % (calls[0], len(spec_seen), len(bc), sum(1 for v in TK._PLAN.values() if v is not False)))
