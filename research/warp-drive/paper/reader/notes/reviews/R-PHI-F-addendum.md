# R-PHI-F: confirm read of PHI-F's addendum

Reader: R-PHI-F, 2026-12-11. The addendum is `S/reader/reports/PHI-F.addendum.md` (md5 515a4cf7, 178 lines), set against
the adopted report `notes/reports/PHI-F.md`, which is my fixed copy (d2287447). S =
`/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad`. I edited no repository
file and committed nothing. My scripts and outputs are in `S/rphif/` and the log is `S/rphif/NOTES.md`.

**What I ran.**
- `add_chk.py` recomputes every table of the addendum from PHI-F's raw outputs: `out/t1_e*.json` (18 sites),
  `out/c_e*.json` (4), `out/full_t4_*.json` (3), the fast t4 values in `out/t1_{u1,u2,b2}_case_r.json`, and each job's
  log. It does not use `addendum.py`. Output: `S/rphif/out/A1_add_chk.txt`.
- `add_cmp.py` compares the printed per-site rows of §§1–2 with that output number by number.
- `counts3.py` gives the cells and batches per layout from `element_grid`, `element_cells` and `side_of`.
- One batch was rerun: b2's t4 on the fast path as a single cell (`out/A2_b2t4_fast1.json`; 32.7 CPU-s, 946 MB). It ran
  under the usual rules: one job, nice 19, the autogroup/oom line, one BLAS thread, more than 4,000 MB free.

## 1. The figures

Every figure reproduces except one (a1 below).

**§1, the 18 ordinary sites at μ = 1.** All 460 numbers in the per-site rows of §§1–2 match my recomputation. The only
difference is the case-μ CPU column, which the addendum rounds: 129.5, 155.7, 148.8 and 142.3 are printed as 130, 156,
149 and 142. The summary table also matches: min / median / max and the site at each, for all seven columns. The other
§1 figures check out:
- No value has `min` above `r4`; the ratio is not even equal to 1 at any of the 288 values.
- R⁻¹ was picked at 234 of 234 cells.
- CPU: 23.6–26.2 CPU-s for the two `r4` cells and 52.6–62.8 for the thirteen `min` cells; peak memory 1,316–1,363 MB.
- σ at 2⁻³ costs 1–16 % at 15 sites (largest 1.155). The three exceptions are 1.655, 1.378 and 1.318, at the sites the
  addendum names.
- x at 2⁻³ costs 1.151–1.359.
- t4 has median 1.127 and maximum 1.811 ; 3.298 at seed 2 A(0,0).

**§2, the case μ.** All four rows reproduce, including t4 by k, the 28 of 28 R⁻¹ picks, and per-cell costs of 18.50,
22.25, 21.26 and 20.32 CPU-s. The ranges are 2–9 % ; 11–38 % for t4, 1–3 % ; 3–11 % for s3 and 10–25 % ; 32–66 % for x3.

**§3, fast against full on the 2⁻⁴ cells.** Every ratio reproduces, with maxima 1.002812 and 1.004575, both at b2, k4.
k1 is bitwise equal at all three sites, and k0 at u1 and u2. At b2, k0 differs by −1 ulp in both numbers, which are
equal at k0. The full cells cost 117.4–126.6 CPU-s, stage 1's word pass 95.2–103.9, with peak memory 951–954 MB. All 25
jobs ended with EXIT 0, each mode in one batch with no fallback to single cells, and peak memory was at most 1,363 MB.

**The one-ulp case.** My single-cell rerun of the fast t4 gives k0 = 0.1123593526698562, the full value to every bit.
Inside the three-cell batch it was 0.11235935266985618. So the cause is the batch, as the addendum says, but not
through m2. Both runs used `s2batch = 1`, and k0 is the closed form evaluated over the batch in `gphi_cells`, before
stage 2 (a2).

## 2. The costs

**The μ = 1 fits.** These reproduce from the 36 batches: A 18.71 + 2.985 n (16 batches), S1 18.95 + 2.834 n (12), S2
18.70 + 3.282 n (8). The batches per layout from `counts3.py` are:

| layout | d0 batches at 12 | d0 batches at 15 | t4 batches at 12 | t4 batches at 15 |
|---|---|---|---|---|
| A | 864 | 704 | 480 | 384 |
| S1 | 864 | 696 | 432 | 348 |
| S2 | 816 | 656 | 432 | 352 |

These sum to the report's totals. They give 39.0 / 36.4 CPU-hours at d0 and 20.6 / 19.2 at t4, the addendum's 39 / 36
and 21 / 19. The S2 fit at n = 15 is 67.9 CPU-s.

**The case μ.** At the highest per-cell rate per layout (A 21.26, S1 22.25, S2 20.32) over 10,368 / 10,368 / 9,792 cells,
the run costs 180.6 CPU-hours at d0. Over 5,760 / 5,184 / 5,184 cells it costs 95.3 at t4.

**Is "upper estimate" right?** Yes, at today's load and for batches of 12–15. Only seven-cell batches ran at the case μ
today, so the addendum's reason ("every fit has a positive intercept") has no case-μ fit of today's behind it. The
evidence is elsewhere:
- A fast cell alone cost 32.7–32.9 CPU-s today (my reruns of b2's vc and t4), against 18.5–22.2 per cell in batches of 7.
- The 2026-12-06 fit, 30.8 + 31.94 n, falls about 5 % per cell from 7 cells to 12.
- The load factor I measured (×0.56) applied to 293 gives about 165, below 181 as it should be.

The figure is upper only at today's load, and the addendum's "What remains" keeps the run beside production for that
(a7).

## 3. Consistency with the adopted report (my fixed copy)

- **"The report gave 3–24 %" (line 27).** The fixed copy still prints 3–24 %, in its summary, as t4's cost over both
  runs. At μ = 1 it gives 4–12 % at the special sites and 12 % at its one ordinary site (§1.4 and §4). Line 27 is about
  μ = 1, so it should compare with those (a3).
- **"x at 2⁻³: the report said 6–34 %".** The fixed copy still says 6–34 %, and 6–36 % over all sites is right.
- **"t4 at the case μ: the report said 17–26 %".** The fixed copy still says 17–26 % (§4) for 𝒢^Φ_(k) at k4, and "up to
  38 %" over all sites is right.
- **"t at 2⁻⁴ costs 3–81 % over all sites" (line 158).** The low end over all sites is 2.3 %, at seed 2 S2(0,1) at the
  case μ (a5).
- **"At the case μ it costs at most 9 % of 𝒢^Φ max" (line 155).** That holds at the four ordinary sites only. The fixed
  copy's u1 figure is 24 % (1.236 at k4), so over all case-μ sites the range is 2–24 % (a4).
- **The rest agrees with the fixed copy:**
  - the ×2 attributed to load (n15), and the 70 and 293 as 2026-12-06's figures;
  - the u* and chart-B min/r4 ranges quoted from §1.2 (0.994–0.999 and 0.92–0.95);
  - σ at u1;
  - the validation-cell loosening of 0.30 % / 1.31 %.

## 4. The recommendations

They follow. On every figure above the default widths are the better choice for both runs, and t4 is not a safe
halving at μ = 1 (up to ×1.81 on 𝒢^Φ max). The default widths cost about 36–39 CPU-hours at μ = 1 and at most about 180
at the case μ, at today's load, both well inside the target of about 520. Correcting a4 makes the case for d0 at the
case μ stronger, not weaker: t4 there costs up to 24 % of 𝒢^Φ max, not 9 %.

## Findings

No M.

- **a4** (m; line 155): "At the case μ it costs at most 9 % of 𝒢^Φ max" holds only at the ordinary sites. At u1 the
  report measured 24 %. Fix: "2–24 % (at most 9 % at the four ordinary sites, 24 % at u1) and 11–38 % of 𝒢^Φ_(k)".
- **a1** (n; lines 16–17): the largest of the 288 min/r4 values is 0.9986 (seed 1 S1(2,0), d04, k0, where the two
  numbers are equal), not 0.9974. 0.9974 is the largest over k ≥ 1, as `addendum_tables.txt` itself says. The conclusion
  stands.
- **a2** (n; lines 21–24): the one-ulp case comes from the batch, confirmed by a single-cell rerun. It is not m2's
  stage-2 effect, because both runs used `s2batch = 1` and k0 is computed before stage 2.
- **a3** (n; line 27): at μ = 1 the report gave 4–12 % at the special sites and 12 % at its one ordinary site. The
  3–24 % is its range over both runs.
- **a5** (n; line 158): over all sites t at 2⁻⁴ costs 2–81 %, not 3–81 %.
- **a6** (n; line 19): "the loosening the lemma allows" suggests the lemma bounds the loosening. It does not: both
  values are bounds, and fast ≥ full is measured.
- **a7** (n; lines 146–147): the "upper estimate" at the case μ rests on the single-cell costs and the 2026-12-06 fit,
  not on a case-μ fit of today's, and it holds at today's load only. State both.

All seven are fixed in `S/rphif/PHI-F.addendum.fixed.md` (md5 3dc99f760e6797720395aaa975ab13d7). No other line
changes.

**Verdict: CONFIRMED WITH THE FIXED COPY.**
