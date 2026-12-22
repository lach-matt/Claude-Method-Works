# qdref: the quad-double reference of seed 1 on D_A at the end of Q1 column 15

Read-only copies, taken by `grab15.sh` the moment the reference run (`scratchpad/bsolv/s1A_r/`, PID 11454) logged its
checkpoint after Q1 column 15 (`grab.status` says when, and which column the copied checkpoint holds; `MD5` has the
digests). The run itself was not touched.

| file | content |
|---|---|
| `s1A.cfg` | the run's configuration: seed 1 (lam 1), M = 124, p_xi/p_v = 28/30, Q1 cells 30 x 30 from the corner (xi(-10), 1/2) to xi = -6.842, v = 3.5855; qd, outer floor 1e-47 (relative update of G per cell) |
| `s1A_col15.ckpt` | the solver checkpoint (format BSOLQ1, solver.cpp save_ckpt): Q1 columns 1-15 done, i.e. xi in [xi(-10), xi_15]; the line state below, the element-node samples of P-APPC layout A filled for the nodes with xi <= xi_15, the N0-jets of the first-row cells of columns 1-15 |
| `line15.npz` | the line state extracted by `solver/ckptline.py` (its docstring is the format) |
| `line15.txt` | what the extraction printed (xi_15, u_15, shapes) |

**The line.** xi_15 = (asinh(-4500) - 6.842)/2 = -7.9734899343320176092..., u_15 = -1 + sinh(xi_15)/500 = -3.9029705394736677013...
(`line15.txt` has 30 digits). The 30-column grid of xi(-10)..-6.842 has its column-15 boundary there.

**What it holds on the line.** For every row j = 0..29 (v in [1/2 + j h, 1/2 + (j + 1) h], h = 3.0855/30), at the row's
31 v-nodes (row 0: Radau nodes, without v = 1/2; rows 1-29: Chebyshev-Lobatto nodes, both ends included, so each row's
top node is the next row's bottom node) and the 125 x-nodes x_k = cos(pi k/124), k = 0..124 (x = +1 first):
G = (F - F_seed)/(v - 1/2)^4 for F = R, m, n, W (F_seed = 0 for m, n; R_seed, W_seed the Tangherlini seed of the run),
each value as four doubles whose exact sum is the value (quad-double, ~63 digits). `s` is not on the line: its equation
has no u-derivative and each column integrates it in v from N0, so the march does not carry it across columns.

**How to read it.**

    import numpy as np
    d = np.load('line15.npz')
    G = d['G']                  # (30, 4, 31, 125, 4): row, field (R, m, n, W), v-node, x-node, double part
    val = G[..., 0] + G[..., 1] # float approximation; for the full value sum the four parts exactly (mpmath/Fraction)
    v = d['v']; x = d['x']; xi = str(d['xi'])   # node coordinates as 40-digit strings

**Accuracy (computed, of the reference, not of this copy).** Each cell's outer iteration stopped at relative updates of
G below 1e-47 (worst 7.9e-48 in columns 1-3). The discretisation is sized for G to about 1e-43 relative: x-modes to
c_124 ~ 1e-44 (rate 2.3-2.5 measured in qd at u <= -6.7), and p_xi = 28 at about 1.25 decades per degree from the dd
convergence test (3.3e-26 at p_xi = 14). The residual of the finished run will be measured in qd and reported; until
then treat ~1e-42 relative in G as the reference's working accuracy on this line.
