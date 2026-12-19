# Audit instruments for the collaboration's `computational/cypher.py` (2026-12-19)

These are the board's instruments for the full audit of `lach-matt/warp-theory-collaboration`'s `cypher.py`, its tests
and the `necindex` adaptation (M items 566, 567). The findings are on that repository's issue #7:
- Gate B, parts 1 and 2: comments 7869913116 and 7869913732.
- Full audit: 7870535930.
- Recommendations for completing Gates A–E: 7870536552.

Each script is stdlib-only. Run it from the root of a clean checkout of that repository, at the head being audited,
with `PYTHONDONTWRITEBYTECODE=1`. Nothing here writes to that repository, except that `mutation_battery.py` and
`necindex_row_mutants.py` edit one file in the checkout and restore it.

| script | what it measures | result at PR #21 `6c8df05` |
|---|---|---|
| `reference_checks.py` | all six operators against independent implementations on 1,500 random indexes, plus closure laws | 0 mismatches, 0 violations |
| `information_exhaustive.py` | `op_information` on every subset of 3×3, 2×2×3 and 4×3 (≤ 7 cells) | 7,907 cases exact; the seed counts the bottom (4,569 cases) |
| `mutation_battery.py` | 41 mutants of `cypher.py` against `test_cypher`, `test_necindex_metadata` and both selftests | 38 apply: 23 killed, 5 equivalent, 10 survive (8 gaps) |
| `necindex_row_mutants.py` | every family row moved by one step in each coordinate | 114 of 114 killed |
| `adapter_battery.py` | six adapters × three probes (native field, dependency or schema binding, validator bypass), at PR #21 `bbc33e0` | 16 of 18 detected; equation `dimensional_checks[].equation` and cosmological `expected_dimension` survive (issue #7 comment 7871671570); at `6d33733` 18 of 18 (7873298958) |

The audit was not run through Graphify, and these instruments are not part of the corpus.
