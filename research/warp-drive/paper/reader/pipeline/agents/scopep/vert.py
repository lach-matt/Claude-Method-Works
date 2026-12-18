"""SCOPE-P: what a vertex bound (WP-CPF's P-F7b carried to cpl's bulk blocks) would give, FLOAT, against cpl's own
centre-eigenvector bound (sym_top).  For a symmetric TMK matrix A(delta) = A0 + sum_i delta_i A_i + R(delta) on the cell
(delta in [-1, 1]^3), lambda_max(A(delta)) <= max over the 8 vertices s of lambda_max(A0 + sum s_i A_i) + ||R||_2, since
lambda_max of an affine family is convex in delta and Weyl's inequality bounds the rest; ||R(delta)||_2 <= the Perron root
of sum_(|alpha| >= 2) |A_alpha| + rad (entrywise nonnegative majorant).  The off-diagonal blocks go through cpl's own
dilation.  Eigenvalues in binary64 without outward rounding: a measurement of the excess, not an enclosure.
Same boxes as aniso.py (read from its output), want = ('B',) only.
usage: vert.py ANISO.json OUT.json"""
import sys, json, time, itertools
sys.dont_write_bytecode = True
HERE = '/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopep/cpl'
sys.path.insert(0, HERE)
import numpy as np
import cpl, tmk as TK, cells as CL
TK.set_order(3)

S3 = np.array(list(itertools.product((-1.0, 1.0), repeat=3)))      # (8, 3)


def sym_top_vertex(A):
    c = np.asarray(A.c, float); rad = np.asarray(A.rad, float)
    n = c.shape[1]
    c = 0.5 * (c + c.transpose(0, 2, 1, 3))
    A0 = c[0].transpose(2, 0, 1); L = c[1:4].transpose(3, 0, 1, 2)            # (nc, n, n), (nc, 3, n, n)
    V = A0[:, None] + np.einsum('si,pijk->psjk', S3, L)                      # (nc, 8, n, n)
    vmax = np.linalg.eigvalsh(V)[..., -1].max(axis=1)
    Rm = (np.abs(c[4:]).sum(axis=0) + rad).transpose(2, 0, 1)
    Rm = 0.5 * (Rm + Rm.transpose(0, 2, 1))
    rn = np.linalg.eigvalsh(Rm)[..., -1]
    return vmax + rn


_std = cpl.sym_top
REC = []


def both(A):
    s = _std(A); v = sym_top_vertex(A)
    REC.append((np.asarray(s, float), np.asarray(v, float)))
    return v


cpl.sym_top = both

d = json.load(open(sys.argv[1]))
tags = d['tags']; boxes = np.array(d['boxes'])
sel = [i for i, t in enumerate(tags) if not t.startswith('p')]
t0 = time.process_time()
r = cpl.cell_quantities(CL.Background(1), boxes[sel], ['1A'], N=4, mmax=3, want=('B',), batch=16)
cpu = time.process_time() - t0
out = dict(tags=[tags[i] for i in sel], cpu=cpu,
           vertex={k: v.tolist() for k, v in r.items() if k.startswith('B_')},
           std_check={k: [d['vals'][k][i] for i in sel] for k in r if k.startswith('B_')},
           vmhwm=int([l for l in open('/proc/self/status') if l.startswith('VmHWM')][0].split()[1]) // 1024)
json.dump(out, open(sys.argv[2], 'w'), indent=1)
print('cpu %.1f VmHWM %d MB' % (cpu, out['vmhwm']), flush=True)
