## 3. The tests re-run (check 3)

**My own build of rule.** I built `reader/rule/` into `S/rphig/build/` and ran tB2 myself (`rule run` for the three
segments, then `rule assemble`, into `code_fix/tB2/`). The case sha256 is 7e303156…, as PHI-G's. elem_00 to elem_02,
handoff_00 and digests.txt are byte-identical to PHI-G's, and `rule params` gives the parameter digest 1d280788…. Every test
below reads that directory.

**PHI-G's tests on the final module** (`prodbg.py` a55e57a0; logs `code_fix/t_*_r.log`):

| test | result | against PHI-G's log |
|---|---|---|
| (a) `t_a.py` | PASS: a1 worst 0.093 of the rounding bound; a2 0 failures at 192 nodes (100 on strips); a3 spot values and all 60 corner sums inside | identical to `t_a3.log` apart from the CPU lines |
| (b) `t_b.py` | PASS: b1 and b2 2,000 comparisons each, 0 outside, worst 0.186 and 0.005 | identical to `t_b3.log` |
| (b) with `PRODBG_MUTANT=noblend` | FAIL: b1 1,200 and b2 1,194 of 2,000 outside, every strip point, no interior point | identical to `t_b_mutant.log` |
| (c) `t_c.py` | PASS: P1 and P2 ratios 1.0000, 1.0316/1.0669, 1.0625/1.1053, 1.0835/1.1846 and 1.0000, 1.0316/1.0656, 1.0625/1.1025, 1.0835/1.1782; phic 62.1 and 69.3 CPU-s; 0.84 GB | the same four decimals as the report's table (lines 214–219) |

So the caveat of line 223 (t_c not rerun after the memory changes) can go (n4).

**Do they test what they say?** (a) and (c) do. (b) does as §3 states it (line 206: prodfl's float jets use the
definition's sum over all elements, not prodbg's overlap form), but the Summary's "an independent float evaluation"
(line 26) and §8's (line 354) overstate it: prodfl imports prodbg's layout table, its v-layout and its case parser
(`prodfl.py` 23, 29–32, 55–64, 169–174), and so does a2's "full ĝ in mpmath". A wrong c, d, c′ or d′ in `LAYOUTS` would
move prodbg and prodfl together and pass a2, b1 and b2; a1 is chart-free and does not see it either (m4). I closed this
by measurement with an evaluator that shares nothing with either:

- **(i) `t_mine.py`** against `myghat.py` (its own case parser, its own layout table typed from def:appc-layouts, its own
  partition and Chebyshev sums, and the seed in lem:tl5-seed's original form e^(2W) = (R + 1)²u²e^(v−2u−2R)/(2R²(u − 1)²),
  not f/(2g); mpmath at 90 digits). On thin cells: 800 values at 160 points (89 of them on strips or corners) and 3,200
  jet coefficients (|α| ≤ 3, five fields) at 32 points, by central differences at h = 10⁻¹⁸ and 2 × 10⁻¹⁸ with
  tolerance 2|D_h − D_2h| + 10⁻³⁰: 0 outside, worst ratio 0.186. prodbg's m, h, m′, h′ equal mine exactly. **Negative
  control** (`noblend`): 299 of 800 values and 2,397 of 3,200 coefficients outside, all of them on the 24 strip and corner
  points, none on the 8 interior points. 42 CPU-s.
- **(w) `t_wide.py`** on the production's own cover cells. PHI-G's tests use thin cells; the run uses cells at PHI-C's
  widths, which in the element chart are 0.21 wide in t and σ and whose partition argument runs across 0 and 1 (so χψ comes
  from the constant-coefficient branch of `phi_coef_bounds`, not the closed form). For each of the four tB2 elements I took
  the cover (`elem_grid(chart='global')`, 1,296 cells), three cells meeting the corner, two meeting only the ξ-strip, two
  only the v-strip and two interior cells, and at each cell's centre and three random points compared myghat's values and
  all 20 jet coefficients × 5 fields with the Taylor model's range over the cell. **PASS**: 720 values at 144 points in 36 cover cells and 14,400 jet coefficients, 0 outside; the worst |mine − centre| / (half-width + tol) is 0.939, so the ranges are close to tight somewhere, as a range over a wide cell should be. 105 CPU-s. **Negative control** (`noblend`): FAIL, 302 of the 14,400 coefficients outside (worst ratio 341), in 22 of the 28 strip and corner cells (10 of 12 corner, 5 of 8 ξ-strip, 7 of 8 v-strip) and none of the 8 interior cells; no value falls outside, because on a cell this wide the value ranges are wider than G′ − G_ij on tB2. So on the production's own cells the blend is checked through the jets, less sharply than on thin cells, where (i) catches it at every strip point.

**Segment 0's element file** (`t_elem_mine.py`, my own reader written from rule.cpp 470–478 and `put_int` 167–170;
nothing of `elemfile.py` or `t_elem.py`; the file memory-mapped read only and never copied). Results:

- **sha256** 34cf8d16443ad2cd… of the 1,124,559,907 bytes, streamed through the map, equals `elem_00.bin.sha256`.
- **Header** `RULEEL2` / `case e725aa99f65f83b33d2b6c4a37959f6fbbbc1eb420905c6a7e4b46acfb963d13 seg 0 records 30414`; that digest is what my build's `rule params S/prodprep/run_s1A/s1A.cfg` prints.
- **Ownership**, computed from rule.cpp's setup_elements in mpmath at 100 digits (node ξ_a = m − h cos(πa/N_t) belongs to the first column i with ξ_a ≤ XB[i+1]; segment 0 is columns 0–15): (1, 1) and (1, 2) own a = 0–86, (2, 1) and (2, 2) a = 0–23. The file holds 30,414 records, 11,919, 11,919, 3,288 and 3,288 by element, with exactly those (a, b) sets; NXe = 185 throughout; (e, a, b) strictly increasing; no trailing bytes; the longest value 40 bytes. The only boundary decisions are exact ties, a = 104 of (2, ·) at XB[32] (n2); every other comparison is clear by at least 2.9 × 10⁻⁴.
- **Values (float)**, at 12 nodes of my own choosing (seeded, three per element): Γ against (F_prov − F_seed)/(v − ½)⁴ of PHI-C's provisional table. At 9 nodes max_k|ΔΓ|/max_k|Γ| is 3 × 10⁻⁷ to 3.6 × 10⁻⁴ over the fields, which matches the report's 1.6 × 10⁻⁶ to 3.6 × 10⁻⁴. At three nodes of (1, 1) near v = ½ (v − ½ = 0.13, 0.31, 0.036) Γ_R and Γ_W differ by 10⁻³ to 2 × 10⁴ relative (Γ_s by up to 4 × 10⁻³); there Γ_R is as small as 10⁻⁷ and (v − ½)⁴ as small as 1.7 × 10⁻⁶, and the fields themselves agree to 4.5 × 10⁻⁹ absolute (`t_elem_diag.py`), so it is the quotient that is ill-conditioned, not the file that disagrees. The report's six nodes (`t_elem.log`, all at v ≥ 1.31) avoid that region; its conclusion stands, and its "4–6 digits" is 3.4–5.8 (n1).
- 8.6 CPU-s; resident 1.14 GB, of mapped file pages, as PHI-G's.
