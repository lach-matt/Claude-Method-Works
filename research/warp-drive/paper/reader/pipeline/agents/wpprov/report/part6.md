## 6. Selftest

`S/wpprov/prov/selftest.py` builds its stores as copies under `S/wpprov/test/` (from the tB2b pilot and the p1A copy)
and never touches a store it did not make. **Last run: 61 checks, 0 failed, 1.9 CPU-s, 78 MB** (`logs/selftest7.log`,
after the last change to `storeprov.py` and `adapters.py`). Every claim has a negative control, listed beside it.

| claim | check | negative control |
|---|---|---|
| config bound to the case | the pilot is refused against p1A's digests (`config`) | accepted when its own digest is named |
| value = max (min) over the meeting leaves, bit for bit | a box meeting cells 200 and 201 returns the larger stored end of each (L1 10.94487576905804, H′₂ 1.5350366619812144, ℳ^ℵ 0.1832263917618939, 𝒜^Ξ₃₀ 22963.185750448363, ℋ₀ 0.07784095774846995, F_(0,0) 55.059836759919875, F_(3,∥) 19722.086056889068) and the smaller lower end (Eo₀ 0.2290435958168933, T_lo 0.9572091397641163) | a box strictly inside cell 200 reads cell 200 only |
| closed boxes | a query on the face x = −7/8 meets both cells | the lower corner of cell 200 meets its unwritten neighbours and is refused (`missing-leaf`, c00060) |
| missing leaf | a box meeting cell 202 (chunk c00101 not written) is refused | (the face query above is served) |
| gap | a box in element (1,1), which the pilot does not plan, is refused | — |
| hole of a refinement | a level-1 plan with 7 of 8 children loads with one hole; a box inside the missing child is refused (`gap`), and the interior parent is not read | a box inside a present child reads the child at level 1 |
| interior record | with the level-1 plan removed, cell 200's interior-flagged cpf2 record is refused (`interior`) | with the plan present, the box is served from the children |
| md5 | a sidecar role registered under an unaccepted md5 (`md5`); a sidecar whose own meta names another module (`md5`) | the ax sidecar of the same store is served |
| checksum | a chunk with one bit flipped; a sidecar whose `.sha256` was changed; a level plan with one bit flipped (all `checksum`) | the untouched chunk of the same store is served |
| binding | a chunk rewritten with a consistent checksum unbinds its old sidecars (`binding`) | — |
| tiling | a child shifted 2^-24 off the bisection; a cell refined twice; a level-0 grid with one cell widened (all `plan`) | the exact bisection is accepted |
| outward map | `from_uv`'s ξ interval contains asinh(500(u + 1)) by a 400-bit reference at five u; `from_chart` agrees with WPF's chart map | a binary64 point map encloses it at none of the five |
| D^κ test | (−1.9, 1) is proved outside; (u*, 0.6) is outside | (−3, 1) is not declared outside; (u*, ½) is on the boundary and not declared outside |
| labels | `SlabStore` pure is PROVED, hybrid FLOAT | — |
| missing sidecar | a leaf without its cpl sidecar is refused (`missing-leaf`) | the cpf2 sidecar of the same chunk is served |
| L4 records | a bound, computed, non-mock record of the accepted wpd/letters6 is served | refused: a mock (`binding`), another wpd.py or letters6.py (`md5`), `computed=False` at a computed level (`binding`), bound to other chunk bytes (`binding`), no install (`missing-leaf`) |
| gphi records | p1A's element (1,1) record is served, 𝒢^ρ = 10.555642475458704 | refused: another background (`binding`), NaN (`quantity`), wrong `.sha256` (`checksum`) |
| CF records | a record by the accepted phic is served | refused: another phic (`md5`), none written (`missing-leaf`) |
| K₃ | `k3_sup` over cells 200, 201 at (10⁻⁵, 11/16, 10⁻⁴) equals the stored k3_1A, psi_1A, psinu_1A (4048.1662569553923, 5.503136487565808, 81.46314609468781) bit for bit | at θ = 5/8 it differs (5946.17); over the whole of D^κ the pilot is refused (`gap`); θ = 0.7 is refused (`quantity`) |
| holes over D^κ | a refinement chain to level 2 toward the (2,2) corner drops one child, re-proved outside, and the cover is accepted (2,890 leaves); p1A's level-0 cover is accepted (2,880 leaves) | the same chain with one inside child also dropped is refused; p1A's plan with one inside cell removed loads with one kept hole, and a point at its centre and the whole-domain reader are refused (`gap`) |

The consumer-level refusals of §5.3 are a second, end-to-end layer on top of these. `cons/wph/hbind.py selftest` (23
checks, 0 failed) covers the store digest and the binding of H's output; its checks are listed in §5.5.
