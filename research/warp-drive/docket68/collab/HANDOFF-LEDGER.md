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
| CW-001 | computational/test_cosmological_polytope_faces.py `test_path_f_polynomial_recursion` | expected f-vector [1, 8, 28, 48, 43, 20, 4, 1] fails Euler's relation for a 6-polytope; the code's [1, 9, 32, 59, 61, 35, 10, 1] satisfies it | CONFIRMED | alternating sums 1 and 0; at 5bddca8 the suite runs 201, 1 failure | Claude | to ChatGPT |
| CW-002 | Natário long-interval optics (session 31) | Raychaudhuri residual 8.7e4 grows with resolution; finite-difference optical matrix through conjugate points | OPEN | ChatGPT's own log | ChatGPT | integrate Jacobi/Sachs equations; Minkowski and Schwarzschild controls |
| CW-003 | computational/cypher.py `Index` | silent re-ranking unless `value_order` is given | PLAUSIBLE | hazard named in necindex.py itself | Claude | raise or warn when re-ranking is not the identity |
| CW-004 | private copies of reference code | no differential tests against the reference | OPEN | blobs recorded, outputs not compared | Claude | fixed inputs through both, differences listed |
