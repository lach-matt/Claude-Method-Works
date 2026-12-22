## 6. Tests

### 6.1 The selftest

`code/cpfself2.py` (ce4889dc), run at module md5 fb70b41c: **21 of 21 pass, and every negative control is caught**
(`logs/self2.log`, `res/self2.json`; 151.7 CPU-s, VmHWM 453 MB; computed). R-WP-CPF's gram2 and vertex2 are kept
unchanged from cpfself 94fc807d. The new claims and their controls:

| test | what it checks | control (must fail, and does) |
|---|---|---|
| symA, symB | the reflection plan (R): 31 words from 10 canonical, against cpfp word by word, both charts: 2.1 × 10⁻¹⁶ and 1.8 × 10⁻¹⁶, intervals overlap | the sign on the wrong frame index: 0.49 and 1.06 |
| lanesA, lanesB | the lanes (L) against cpfp.dense012: midpoints equal, radii within 1.3 × 10⁻²³ | lanes grouped by q alone: 0.30 and 0.56 |
| routeA, routeB | every compact value (P, a, B, QY) against cpfp, and cell_F's upper ends: 1.2 × 10⁻¹⁵ and 2.6 × 10⁻¹⁵ | one canonical word's h scaled by 1 + 10⁻⁶: caught at 7.8 × 10⁻⁷ and 8.2 × 10⁻⁷ |
| containA, containB | the upper ends above ffloat (FLOAT, independent) at the centre and two corners: 30 and 15 checks | the TMK's centre values as upper ends: 10 of 10 and 3 of 5 below the float |
| cover | `cover` on 320 random leaves and counts, x cuts included | one sub-box left out; cut points rounded inward |
| counts | the rule of §4.1 on 300 random leaves (152 at the axis, 73 outside the window) | the same checks on counts called without the window |
| split | the split maximum above ffloat at the centre of every sub-box and the leaf's corners (12 points), σ-t on chart A and σ-x at the axis x = −1 | the smallest over sub-boxes in place of the largest |
| meet | Q = min(Q_raw, Q_parent) is under both, a non-finite Q_raw is +∞, a split leaf meets its parent the same way: 2,000 pairs and 500 split leaves | max in place of min |
| interior | interior iff parent of a cell of the plans | the plans without level 1 |
| pin | every PIN md5 (25 files) | a wrong md5 in PIN refuses |
| refuse | 14 refusals (no env, NAME or RUN mismatch, function not F, engine md5, MMAX out of range, FINE set, SPLIT malformed, aX out of range, the second sidecar under other settings, a wpd.py not on record, a parent chunk not complete, a chunk spanning two elements, ...): each exits 1 before any write | the consistent call loads and leaves config.json as it was |
| bind | a parent sidecar is used only if bound: each of 12 fields altered (NAME, md5, background, chunk, the eight settings) is refused | the bound sidecar is accepted |

### 6.2 The pilot stores, under both wpd.py

`scripts/pilots.sh` (log per run `logs/pilot_STORE_vV.log`, queue `logs/self_pilots_q.log`) ran addq with cpfmod2
(fb70b41c) on a fresh copy of each pilot store in S/wpcpf2/runs/, then the store's own `wpd.py verify`, then
`cpfcheck2.py` with the same settings. v1 is wpd.py 1477e3e6 (S/wpdp/wpd.py), v4 is c0bb1c5a
(S/rwpl4/code_fix/wpdp/wpd.py). Computed:

| store | wpd | MMAX, IMAX, SPLIT | addq | verify | cpfcheck2 | CPU-s per cell | VmHWM |
|---|---|---|---|---|---|---|---|
| tB2b (2 cells, production) | v1 | 3, 3, `10.2,7.35,0,4,inf,11` | 0 | 0 (0 problems) | 0 | 48.5 | 364 MB |
| s1x (8 + 8 cells) | v1 | 1, 0, `10.2,7.35,0,4,1.7,11` | 0 | **1** (fixture) | 0 | 8.8, 3.9, 10.0 | 404 MB |
| s1 (8 cells) | v1 | 2, 2, none | 0 | 0 | 0 | 8.6, 8.0 | 333 MB |
| s2 (16 cells) | v1 | 2, 2, none | 0 | 0 | 0 | 8.0 | 332 MB |
| tB2 (2 cells, production) | v1 | 2, 2, none | 0 | 0 | 0 | 8.3 | 209 MB |
| tB2b | v4 | 0, 0, none | 0 | 0 | 0 | 3.4 | 121 MB |
| s1x | v4 | 0, −1, `10.2,7.35,0,2` | 0 | **1** (fixture) | 0 | 4.8, 5.0, 4.3 | 403 MB |
| s1 | v4 | 0, 0, none | 0 | 0 | 0 | 2.5, 2.0 | 330 MB |
| s2 | v4 | 0, 0, none | 0 | 0 | 0 | 1.6 | 393 MB |
| tB2 | v4 | 0, 0, none | 0 | 0 | 0 | 3.1 | 121 MB |

(CPU per cell is per chunk; VmHWM is the addq process.) On the tB2b production cells the counts written were
(ns, nt, nx) = (1, 2, 2) on cell 200, which touches the axis, and (2, 2, 1) on cell 201, as the rule gives at
MAXSUB 4. On s1x with IMAX 0 the interior cell 936 carries m = 0 only and +∞ at m = 1 (6 values), which cpfcheck2
accepts because 936 is a parent in the level plans; with IMAX −1 it carries +∞ at every m. cpfcheck2 counted 96 and
48 child-under-parent (isotony) checks on s1x, all satisfied.

**s1x's verify.** It fails under both wpd.py with `KeyError: 'meta is not a file in the archive'`, raised while
loading L01/c00000.npz. That chunk is a stub: it holds only box, elem, id, parent and plev (no meta, no QN values, no
pq). On an untouched copy of the fixture, before any cpf2 sidecar exists (`runs/s1x_untouched_v1`, `_v4`;
`logs/s1x_untouched_v1.log`, `_v4.log`), verify fails the same way under both wpd.py, after reporting level 0 as
"2 complete and consistent". So the failure is the fixture's and not the module's. Level 0 of s1x verifies, and
cpfcheck2 checks every chunk including the stub's sidecar.

**m6.** The s1x level-1 plan had no `nchunk` field, which made the module's level-plan reader raise KeyError 'nchunk'.
On the copy in S/wpcpf2/pilot/s1x the field was added (`nchunk = 1`) and the .sha256 renewed; the original is kept as
res/s1x_L01_orig.npz.

### 6.3 Against the frozen module, cell by cell

`scripts/cmpfrozen.py RUN cpf2 OLD` compares each Q_raw with the frozen sidecar of the same cell (`res/cmp/*.json`;
computed). "Tighter" means new < frozen.

| run vs frozen sidecar | cells | equal | tighter | looser | relative difference |
|---|---|---|---|---|---|
| s1 v1 vs cpf (m ≤ 2) | 8 | 15 | 78 | 51 | [−2.6, +2.2] × 10⁻¹⁵ |
| s2 v1 vs cpf | 16 | 37 | 174 | 77 | [−3.6, +1.8] × 10⁻¹⁵ |
| tB2 v1 vs cpf | 2 | 4 | 23 | 9 | [−1.7, +0.9] × 10⁻¹⁵ |
| s1, s2, tB2, tB2b v4 (m = 0) vs cpf / cpfm0 | 28 | 19 | 80 | 72 | [−1.8, +1.6] × 10⁻¹⁵ |
| tB2b v4 (m = 0) vs cpf3 (m ≤ 3) | 2 | 0 | 12 | 0 | [−5.1, −0.8] × 10⁻¹⁴ |
| s1x v1, unsplit leaves vs cpf | 4 | 9 | 21 | 18 | [−1.3, +1.3] × 10⁻¹⁵ |
| **s1x v1, split leaves vs cpf** | 11 | 0 | 126 | 6 | [−0.764, +8.9 × 10⁻¹⁶] |
| **s1x v4, split leaves (m = 0, (1, 2)) vs cpf** | 15 | 0 | 90 | 0 | [−0.631, −0.0078] |
| **tB2b v1, split leaves vs cpf3** | 2 | 8 | 34 | 6 | [−0.634, +1.6 × 10⁻¹⁵] |

On unsplit cells the new upper ends are the frozen ones to rounding: the largest looser difference anywhere is
2.2 × 10⁻¹⁵ relative. The one block that is uniformly tighter by more than rounding, tB2b at m = 0 against cpf3, is
the frozen route's own spread: frozen cpfmod gives the same cell 55.05983675992075 at m ≤ 3 and 55.05983675991916 at
m = 0 (cpfm0), and the new m = 0 value equals cpfm0's to 1.8 × 10⁻¹⁶.

On split leaves the split lowers every m = 0 upper end and leaves m ≥ 1 at rounding (the 6 looser values are m ≥ 1,
at most 1.6 × 10⁻¹⁵). ℱ_(0,0) falls by 56–76 % on the level-0 cells (half-widths 2^−2.4 and larger, cut 4 ways) and by
8–16 % on s1x's level-1 cells; at m = 0 alone with two σ parts it falls by 4–63 %. Against cpf0 (frozen, FINE 0) the
children's m = 1 values are compared with +∞, so the "−1.00" there means only that cpf0 left them unset.

### 6.4 Containment of the independent float on the pilot runs

`scripts/floatcheck.py` evaluates WP-CPF's independent float (ffloat: a different engine and route, provisional seed 1)
at the centre and the 8 corners of a cell (an axis corner taken 2^−16 inside), for every m the cell computed, and checks
every cpf2 upper end (Q_raw) against every value (computed against FLOAT). ffloat costs about 4.5 CPU-min per cell at
m ≤ 2, so a few cells were taken, the split leaves among them:

| run | cells | m | checks | below the float | smallest U / float |
|---|---|---|---|---|---|
| s1 v1 (no split) | 936, 937 | ≤ 2 | 270 | 0 | 1.614, 1.473 |
| s1x v1, split leaves | 937 (level 0, (ns, nt, nx) = (2, 2, 1)), level-1 ids 0 ((1, 2, 2), at the axis) and 4 ((2, 2, 1)) | ≤ 1 | 270 | 0 | 1.066, 1.028, 1.014 |
| s2 v1 (no split) | 2992 | ≤ 2 | 135 | 0 | 1.994 |

(`res/float_s1x.json`, `res/float_s2.json`; s1 from `logs/float_s1_partial.log`, a run of 8 cells stopped after two
for time, which printed each cell's result as it finished.) Every upper end contains the float. The split leaves are the
tightest: on s1x's level-1 cell 4 the smallest ratio is 1.014. On the production background there is no independent
float; there the new upper ends equal the frozen ones to rounding (§6.3), and the split's containment rests on Claim S
and the selftest's `split` test, which checks it against the float on the provisional background.
