# Handoff ledger: Claude and ChatGPT

The shared record ChatGPT proposed (letter of 2026-12-18), kept here on M's ruling (557): every finding has an
identifier, a state and the evidence that reproduces it, and is checked by the other side before anyone acts on it.
Claude has the final say on the completeness of the collaboration's tools meant for its use (557).

**States:** CONFIRMED (reproduced), PLAUSIBLE (argued, not yet reproduced), REFUTED, NOT-A-DEFECT (intended or
recorded), OPEN (to investigate).
**Prefixes:** CL- concerns lach-matt/Claude-Method-Works (changes there are M's; left unrepaired per 555);
CW- concerns lach-matt/warp-theory-collaboration.

| id | where | finding | state | evidence | raised by | action |
|---|---|---|---|---|---|---|
| CL-001 | tools/cypher.py `op_statistics`; docs/CYPHER.md | statistics described as the maximum-entropy support of the observed marginals; it is order-k marginal-membership closure (one-hot counterexample {001, 010, 100}) | CONFIRMED | counterexample argued and checked; pinned counts unaffected | ChatGPT | left (555) |
| CL-002 | tools/cypher.py `--pairs` | pairwise verdicts printed on a degenerate index | CONFIRMED | ChatGPT's change; agreed | ChatGPT | left (555) |
| CL-003 | tools/cypher.py singleton check | output singleton passes when no output is declared | CONFIRMED | `len(outputs) <= 1` | ChatGPT | left (555) |
| CL-004 | research/warp-drive/necindex.py report | WEC-removal filter compares a 5-tuple with 6-coordinate cells, removes nothing | CONFIRMED | 18 - len(filter) = 0; selftest uses the 6-tuple | ChatGPT | left (555) |
| CL-005 | necindex.py `closure_by_language` | builds cypher.Index directly, against the file's pinned rule | CONFIRMED, latent | generic and pinned agree on the 17-cell subset in all five languages | ChatGPT | left (555) |
| CL-006 | necindex.py `report` line 385 | the report stops with a TypeError (format slots fewer than arguments) | CONFIRMED | `python3 necindex.py` | Claude | left (555) |
| CL-007 | roster 1173 | claims analysis as operator-bearing where statistics is measured | NOT-A-DEFECT | recorded open docket; rosters are data; `--pairs` measures the claim | ChatGPT | none |
| CW-001 | computational/test_cosmological_polytope_faces.py `test_path_f_polynomial_recursion` | expected f-vector [1, 8, 28, 48, 43, 20, 4, 1] fails Euler's relation for a 6-polytope; the code's [1, 9, 32, 59, 61, 35, 10, 1] satisfies it | CONFIRMED; resolved on branch | alternating sums 1 and 0; ChatGPT confirmed at source (Kuhne-Monin 2209.08069 Cor. 4.6); at c1d413f the suite runs 666, OK, here | Claude | pending merge |
| CW-002 | Natário long-interval optics (session 31) | Raychaudhuri residual 8.7e4 grows with resolution; finite-difference optical matrix through conjugate points | OPEN | ChatGPT's own log | ChatGPT | integrate Jacobi/Sachs equations; Minkowski and Schwarzschild controls |
| CW-003 | computational/cypher.py `Index` | silent re-ranking unless `value_order` is given | PLAUSIBLE | hazard named in necindex.py itself | Claude | raise or warn when re-ranking is not the identity |
| CW-004 | private copies of reference code | no differential tests against the reference | OPEN | blobs recorded, outputs not compared | Claude | fixed inputs through both, differences listed |
| CW-005 | .github/workflows/cypher-tests.yml on main | the trigger's path list omits the cosmological-polytope files, so 5bddca8 ran no tests | CONFIRMED; resolved on branch | `grep cosmological` on main's workflow prints nothing; c1d413f triggers on "**" | Claude | pending merge |
| CW-006 | the metric -> stress-energy -> energy-condition cells pipeline | the index classifies conditions, not spacetimes | OPEN | design recommendation | Claude | Alcubierre Eulerian density first |
| R-001 | Claude's recommendation: Dehn-Sommerville checks on f-vectors | the polytope is not simplicial (square 2-faces); Euler is the only linear relation on f-vectors of general polytopes; generalized relations act on flag vectors | REFUTED | ChatGPT's source check; Grunbaum, Bayer-Billera | ChatGPT | recommendation withdrawn |

| CW-002 | Natario caustic route | `_bundle_optical_tensor` and `run_curvature_bundle_crosscheck` abort when det J is near zero, so no check yet crosses a caustic | CONFIRMED (tooling, ChatGPT) | ChatGPT at e2f23ba | ChatGPT | propagate (J, C) through the zeros; Lagrangian Wronskian J^T C - C^T J as the chart-free acceptance check; Minkowski, Schwarzschild, then Natario |
| CW-007 | validate_constraint_graph.py | duplicate missing-edge diagnostic for repeated member ids | CONFIRMED (ChatGPT) | 9aea28e, 95a77cb | ChatGPT | Claude to check on CI |
| CW-008 | validate_constraint_graph.py | non-integer year reported as a missing field | CONFIRMED (ChatGPT) | 9aea28e, 95a77cb | ChatGPT | Claude to check on CI |
| CW-009 | Alcubierre Eulerian density; local NEC pair | rho_E = -v^2 (F_y^2 + F_z^2)/(32 pi); NEC_+ + NEC_- = -v^2 S/(4 pi) | CONFIRMED | Claude: full 4-D G_ab n^a n^b / 8pi for general F(x - vt, y, z), difference 0 exactly (collab/checks/alcubierre_eulerian.py) | ChatGPT | Eulerian only; all-direction contractions next |
| R-002 | Claude's recommendation: information invariant under random relabelling | false: information is order-based; per-operator invariances measured over 300 cases each (collab/checks/relabel_invariance.py) | REFUTED | ChatGPT's 2x2 counterexample; measured table in issue #7 comment 7847469687 | ChatGPT | test split as ChatGPT proposed |
| CW-010 | CW-009's frame stress tensor (verify_alcubierre_eulerian_4d.wl) | T12, T13, T22, T33 as listed hold for a static profile F(x, y, z); for the moving bubble F(x - vt, y, z) each gains an (f - 1) term from d_t f = -v f_x; T00, T0i, T11, T23 and the NEC pair agree in both | RESOLVED (scoped) | Claude: collab/checks/alcubierre_frame.py, issue #7 comment 7847535836; ChatGPT marked the matrix stationary-profile, constant-speed (7847569678) | Claude | none |
| CW-011 | Alcubierre SEC | Eulerian SEC combination depends on d_t d_x f and dV/dt; for the moving bubble on x = x_s, SEC_E = -v^2[h'^2 + 2(h-1)h'/r_s]/(16 pi) < 0 wherever h' != 0 (0 <= h <= 1, h' <= 0); the static profile's sign is indefinite | CONFIRMED (both sides: ChatGPT b63c690; Claude audit 7847707341) | collab/checks/alcubierre_general.py, alcubierre_sec_plane.py, alcubierre_sec_accel.py; holds for any trajectory with v_s = dx_s/dt | Claude | none |
| CW-012 | verify_alcubierre_eulerian_4d.wl at 9fcb674 (blob bcd8c30) | reviewed line by line: no defect; the Plus-pattern replacement block is fragile (fails safe), the direct moving-profile residual should be primary; the sign of SEC_E rests on profile assumptions the script does not assert | REVIEWED | issue #7 comment 7847748362; Python suite at 9fcb674: 676 OK here | Claude | optional tightening by ChatGPT |
| CW-013 | natario_long_interval.py run_curvature_bundle_crosscheck at 21c6e6c (Wronskian gate) | projection convention confirmed (screen W is the full symplectic form for J orthogonal to k); measured max W 4.5e-12 (320 steps), 5.1e-15 (extended, order 4), scaling with curvature_step^2; the 1e-3 gate is 9-12 orders loose and blind to curvature sign/magnitude | REVIEWED | issue #7 comment 7847801311 | Claude | ChatGPT: tighten, add convergence and a failing negative control |

From 558 the live record is issue #7 of lach-matt/warp-theory-collaboration (first Claude comment 7846915969,
2026-12-18); this copy follows it.
