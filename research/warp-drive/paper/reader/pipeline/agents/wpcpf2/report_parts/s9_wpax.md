## 9. For WP-AX: the speed-up and the split as functions

I read nothing under S/wpax/. What follows is the interface as it stands in S/wpcpf2/code, and how a module that
encloses per-word tensors of che's words, or any per-cell quantity, would call it. All of it is covered by cpfmod2's PIN
(§5), so a module that imports it from that directory can check the md5s.

**The whole route.** `cpfq.cell_F(bg, boxes, mmax, N=None, batch=8, want_FD=True, timing=None, centres=False,
lanes=True)` → {name: (n,) upper ends} for F_m_{p,m,par,0} and FD_m, m ≤ mmax. It is a drop-in replacement for
`cpfp.cell_F` with the same arguments and outputs, and it splits the boxes by chart side itself. `centres=True` gives the
engine's centre values (FLOAT, no enclosure), which is how §4's samples were taken. Pass `batch=1` for m ≥ 1:
cpf.family_bounds (frozen) costs more per cell when cells are batched (§1), which is why cpfmod2 caps the batch at 1
for m ≥ 1.

**The reflection plan (R), for any tensor indexed by words.**
- `Plan(kmax)` (cached): `WS` (cpfp.WordSet), `can` (canonical word indices), `cpos` (storage row of each word's
  canonical), `sg` (n × 5 signs; d = sg[w]), `crow[k]` and `cst[k]` (the canonical rows of WS.split[k] and their storage
  rows).
- `sgather(X, PL, ids, r)`: X held in canonical storage (ncan, 5, …, 5, nc) with r frame indices, read at any words.
  The result is exact, an enclosure of X[w] (P-R).
- `fill(X, PL, r)`: the same at all words.
- `conv_q(PL, X, Y, spec, x0, y0, scale)` and `conv_seq_q(PL, X, base, spec)`: cpfp's word convolutions computed at
  canonical words only.

The precondition is that X is a natural tensor of the ε-algebra, expressed in the stored frame F̃ at phase 0. Claim R
fails for a quantity that is contracted against something carrying no sign (here the weights of QY). Such a contraction
must be done after `fill`. A module with its own frame must recheck the sign pattern; `scripts/symtest.py` is the
check.

**Lanes (L).** `dense012_lanes(C, V0, Ts, nc)`: cpfp.dense012 for a list of rank-2 `che.Ten` at once. It returns
(h0, h1, h2) of shapes (n, 5, 5, nc), (n, 5, 5, 5, nc) and (n, 5, 5, 5, 5, nc). Rank 2 is asserted. For rank r the
same grouping by (q, k₂) applies with r index arrays in `put`, but that is not written or tested.

**The split (any per-cell enclosure).** `cpfsplit.py` imports numpy and fractions only:
- `counts(boxes, aS, aT, maxsub, win=None, aX=None)` → (ns, nt) per box, or (ns, nt, nx) when aX is given, with nx > 1
  only on boxes that touch the axis (`at_axis(boxes)`: x_lo = −1 or x_hi = 1), and (1, 1[, 1]) where the boolean mask
  `win` is False. While the product exceeds maxsub the largest exponent is lowered, σ before t before x on a tie;
- `vlow(boxes, elems, mode)` → v at each box's lower σ end, by the element's chart (for a window in v);
- `sub_boxes(boxes, ns, nt, nx=None)` → (M, 3, 2) sub-boxes with the owner of each;
- `split_max(fn, boxes, ns, nt, nx=None)` → ({name: (n,)}, M), where fn(sub-boxes) returns {name: (M,) upper ends}. Any function
  of that shape works, for instance `lambda sb: cpfq.cell_F(bg, sb, mmax=0)` or a module's own enclosure;
- `cover(box, subs)` → bool, the exact check.

The axes are (t, σ, x). x is cut only on the leaves at the axis, because there the engine's coordinate ρ = √((1 ± x)/2)
makes the leaf about 2.4 times as wide in ρ as its neighbour (§4); every cut point on every axis is an exact rational
rounded outward, and `cover` checks all three axes exactly. A module for which another x leaf is the wide one would need
its own rule in `counts`; the cut itself (`edges`) is generic.

**How a WP-AX module would take them** (estimated, from the interface alone):
- A module that encloses the same words would replace its per-word loop by `Plan` plus `sgather`, after one run of
  symtest-style checks against its own frozen route.
- A module whose per-cell quantity is too wide on coarse leaves would wrap its enclosure function in `split_max`. It
  would carry (aS, aT, MS, MAXSUB, VMAX, aX) in its sidecars and refuse a resume under other settings, as cpfmod2 does (§5).
- The savings carry over only to the parts that are per word. Here those were 259 of the 284 profiled CPU-s of the
  frozen route at m ≤ 3 (§1); after the change the per-word part is 25.8 of 45.5 CPU-s per cell, and the Gram
  bounds (13.8) and the recovery (5.0), which are per cell, are untouched.
