"""R-WPP: the per-cell-id store across several chunks and a regrowth of its arrays, which T7 (30 + 24 cells, chunk 2,000)
does not reach.  1,200 base cells on SLAB-G's Cells with chunk = 500 (three chunks; the arrays grow from 1,024 to 2,048
with the old rows copied), then children added; every cell, lower end, upper end and corners of the six kept names is
compared with the per-request path (idcache=False).  usage: python3 rw_chunk.py"""
import json
from fractions import Fraction as Fr
import numpy as np
import wpp as W
import wpp_tests as T
import slabg as SG

fp = T._t6_base()
C = SG.Cells(SG.Domain(Fr(-2)))
ue = np.linspace(-10, -2, 41); ve = np.linspace(0.5, 3.5, 31)
for i in range(40):
    for j in range(30):
        C.add(ue[i], ue[i + 1], ve[j], ve[j + 1])
w1 = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875, idcache=True, chunk=500)
w0 = W.WPPProvider(fp, '3e-4', '1e-5', 0.6875, idcache=False)
worst = 0.0


def cmp(ids):
    global worst
    for k in W.WPPProvider.KEEP:
        a, b = w1.cell(k, C, ids), w0.cell(k, C, ids)
        ca, cb = w1.corners(k, C, ids), w0.corners(k, C, ids)
        for x, y in ((a.lo, b.lo), (a.hi, b.hi), (ca, cb)):
            worst = max(worst, float(np.max(np.abs(np.asarray(x) - np.asarray(y)))))


cmp(np.array([1199]))                 # the first request fills all 1,200 in three chunks
s1 = dict(w1.stats)
cmp(np.arange(1200))
kids = []
rng = np.random.default_rng(3)
for i in rng.choice(1200, 40, replace=False):
    if C.splittable(int(i)):
        kids += list(C.children(int(i)))
cmp(np.array(kids))
cmp(np.arange(len(C)))
st = w1._ic[id(C)]
print(json.dumps(dict(cells=len(C), builds_first_fill=s1['builds'], stats=w1.stats, capacity=int(st['cap']),
                      max_abs_diff=worst)))
