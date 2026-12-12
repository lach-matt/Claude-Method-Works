# R-WPP: review of WPP (the products of level four and the point functions of M4, in Ball arithmetic)

Reader R-WPP, 2026-12-11, branch ccr-af9edcf6-9a60sz at HEAD ccfc1d0f. Report under review: `notes/reports/WPP.md`
(md5 c8f71f41, 755 lines), with WPP's code, dumps, records and outputs in `S/wpp/` (every md5 of its §7 measured and
equal), COMB27's evaluator `S/comb27/levelM_dz.py` (38c26247), SLAB-G's report (§5.1) and code, SCOPE-R §5 rows P and
M, and `chapters/87-ten-l5.md` (134adfed). No repository file was edited and nothing was committed. All my work is in
`S/rwpp/`; WPP's directory and every other agent's were only read.

## Verdict

**CONFIRMED WITH THE FIXED COPY.**

Every figure I reran reproduces. The selftest's output equals WPP's key by key (cost keys aside). The validation in all
four cases equals WPP's likewise: 119 of 119 quantities contain the evaluator's value at every node, strictly, with the
worst differences and the three attributed differences as reported. The end-to-end S_F at (2, D_A), K = 50, equals
WPP's to the last digit in both sums, both refinement counts, the cells, the builds and the store's hits. The
transcription matches the chapter through the replacement lists, the outward rounding, the exact rationals and the
monotone-ends enclosure are as described, and nothing FLOAT is labelled PROVED. The three readings of §1.2 are sound;
two of them want one sentence each in the text. Neither effect named in §5.3 can put a proved S_F below the text's.

One finding is graded M. The provider's per-request path, which serves every name the store does not keep, caches its
builds under the address of the cell set and a hash of the ids, and keeps neither. A later cell set that gets the
address of a dropped one is answered with the dropped one's values: of 60 short-lived cell sets asked in turn, 43 were
given a reused address and all 43 answers were wrong, with 1,055 cells whose upper end lies below the true one. No
figure of the report used that path on more than one cell set, so none moves. `S/rwpp/code_fix/wpp.py` fixes it (no
wrong answer in the same test), and the selftest rerun with the fix is unchanged. Beside it, three findings are graded
m: the sign of (c) is certain, not likely; the justification of the 𝔨_B reading leaves out the condition it rests on;
and the cost projection scales by refinements where builds follow cells, and gives no memory figure. Eight points are
graded n. The fixed copy `S/rwpp/WPP.fixed.md` (md5 f448a7b9) corrects all of them.

## Findings

**M1 (the per-request path can answer one cell set with another's values).** `S/wpp/wpp.py` lines 283–296 (`_key`,
`_eval`) and 393–404 (`corners`). The cache key is `(id(C), end, ids.shape, hash(ids.tobytes()))`, and the entry holds
neither C nor the ids. So (i) once a cell set is dropped, a later one that CPython places at the same address, asked for
ids of the same shape and values, gets the dropped set's enclosures for boxes they need not contain; and (ii) two id
arrays of one shape with equal 64-bit hashes share an entry. The report states without qualification that `cell`
"encloses the output on the cell" (line 233, and line 26 of the summary), and line 249 sends every name not kept through
this path. Measured (`S/rwpp/rw_idreuse.py`, one provider asked for 𝔎^ℵ on 60 cell sets made, asked and dropped in turn,
as a sequence of steps would): with WPP's code 43 of the 60 sets were given an address already used, all 43 answers
differ from a fresh provider's, and 1,055 of their 2,150 cells have an upper end below the fresh one, so these are not
enclosures. The store path is not affected: it keeps C and checks `st['C'] is not C` (lines 332–334, 369–371). Nothing
reported reached the fault: the end-to-end runs ask only the six kept names, T6 and T7 use one cell set each, and the
validation uses no provider. Fix (`S/rwpp/code_fix/wpp.py`, md5 616559af, marked [R-WPP m2], its working name): key on
the ids' bytes and dtype, keep C in the entry, and return it only when the entry's C is the cell set asked. With the fix
the same test gives 30 reused addresses and no wrong answer; the selftest with the fix (`out/selftest_fix.json`) equals
WPP's key by key. Graded M because the report's enclosure is not one on this path; no figure of the report is affected.

**m1 (the sign of (c) is certain).** Report lines 39–40 ("(c) is bounded"), 44–45, 492–498 (498: "which (b) makes likely
but does not prove") and 626–627 (§6 item 4). In the evaluator R22Q[μ] is the maximum of the ratio over the run's grid
of (𝔰_♭, θ) at the case's μ (levelM_dz 958–967), the grid of (b), and COMB27's choice is a point of that grid (the
record carries its key). So x·R22Q is at least x times the ratio at the choice in every case, by the argument the report
itself makes in (b): the evaluator is above, and 0.00505 to 0.00971 decades bound the size. Moreover
lem:tl5-hfxi-thresholds (a) (9969–9973) takes 𝔵^ψ_q as any number in [0, 1) at or above the right side of eq:tl5-hfxi-x,
so x·R22Q is a value the text admits. Fix: (c) states the sign; §6 item 4 says the record would give the size (fixed
copy). Graded m: an argument at hand was not made; no bound changes.

**m2 (the 𝔨_B reading rests on a condition the report does not name).** Report lines 137–141. lem:tl5-hfaleph-kinds takes
𝔨_B as the factor f₂ for H (11861), so it needs 𝔨_B ≥ 𝔤₁, the bound |H| ≤ 𝔤₁|h| of the proof of thm:tl5-hfv (6455), "the
bound already used for 𝔨_B" (7853), besides the 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B the report cites as all it needs. And "the form 𝔨_B
has at every index after v" overstates 6433, which replaces 𝔨_B by max(𝔷, 𝔤₁) in 𝔎, 𝔎_ϱ and 𝔎₀ only; 𝔨_B itself stays
max(𝔷, 2) (5770). The reading is right, since max(𝔷, 𝔤₁) meets all three conditions, and in the four cases it decides
nothing: the dumped 𝔷 is at least 2.83 at every node (`S/rwpp/code/rw_zfr.py`), so max(𝔷, 𝔤₁) = max(𝔷, 2) = 𝔷
everywhere. The text needs a sentence in def:tl5-hfaleph-constants after 11967: "In 𝔎′ and 𝔎^ℵ, 𝔨_B is max(𝔷, 𝔤₁), as
in def:tl5-hfv-constants." Fix: the justification and both facts (fixed copy). Graded m: a gap in the stated argument;
no value changes.

**m3 (the cost projection).** Report line 52 and §5.3 lines 569–583 and 603–607. (i) WPP's builds per stub refinement at
K = 50 are carried to K = 200 and 800. A build is paid only when new cells are asked for (6,614 of 8,442 calls at
(2, D_A) were served from the store), and SLAB-G's S_F with its stub makes 2.4 to 3.5 cells a refinement at K = 50
(the reference runs of WPP's `wpp_e2e.py`) but 0.83 to 1.33 at K = 800 (SLAB-G §5.1, where the K = 800 step runs S_F
alone). Scaled by cells instead, the
K = 800 step takes about 2,700, 1,130, 2,380 and 4,970 CPU s (0.3 to 1.4 hours, estimated) against the report's 8,330,
3,790, 6,910 and 13,050 (1.1 to 3.6 hours). The report states its assumption, so the figures are not false; the data at
hand argue against it. SLAB-G's table does not separate the S_F cells at K = 200, so no cell-based figure is given there.
(ii) There is no memory line. The store keeps six names × (15 + 15 + 60) doubles, 4.3 kB a cell, in arrays grown by
doubling and never released while the provider lives; at K = 50's ratio of WPP's cells to the stub's, the K = 800 store
holds about 43,000 to 187,000 cells, 0.2 to 0.8 GB, or 0.3 to 1.1 GB with the doubling (estimated), on top of the 290 to
484 MB the K = 50 jobs peaked at. That is under 2.5 GB, with (2, D*) the case to watch. Fix: both estimates and the
memory line (fixed copy). Graded m: estimates, no bound.

**n1 (the q's).** Report lines 142–144. The text gives 𝔮_(jj′) ≤ 𝔮^Ξ_(jj′) ((a), 10087), and every constant formed with
the 𝔮's (𝔎^D, 𝔎^D_ϱ, 𝔎^D₀, 𝔎^ℵ, the 𝔤's) is nondecreasing in them with nonnegative coefficients, so forming it with
𝔮^Ξ gives an upper bound of the text's. The report says the first and not the second. The text says the second only for
s_N[𝔤] (10088) and, in passing, in rem:tl5-hfxi-what (10512–10513). A clause at the end of (a) would make the
substitution a quotation: "and so is every constant formed with the 𝔮_(jj′), each being nondecreasing in them."

**n2 ((b) is also admitted by the text).** Report lines 46, 478–483. lem:tl5-hfxi-thresholds (a) (9969–9973) lets 𝔵^ψ be
any number in [0, 1) at or above the right side of eq:tl5-hfxi-x, so x·R22 is a value the text admits; it is above the
smallest such value at the choice, which is what mode R puts in its place. "Attributed to the evaluator" should say so.
The numbers and signs are right.

**n3 (selftest wording against the assertions).** Report lines 280–282. T3 and T5 assert containment or a relative
deviation within 10⁻¹⁴ (`wpp_tests.py` line 310) and 10⁻¹² (line 426), while the report says the Ball "encloses" the
float. Counted strictly (`S/rwpp/code/rw_strict.py`, the tests' seeds), no value is outside: 0 of 60,000 entries in T3,
0 of 2 × 3,000 × 19 in T5. So the report is right for these runs; the assertions should be strict to guarantee it. T4's
"differ by at most 1.7 × 10⁻¹⁴ and 3.0 × 10⁻¹⁶" are absolute differences, within half an ulp of 𝔠^Mq₁ ≈ 480 and
𝔠^Mq₂ ≈ 4, against an assertion of 10⁻¹² relative.

**n4 (T1's β₂ control).** Report line 279: "β₂'s inner range 8 in place of its own". The control (`wpp_tests.py` lines
266–276) replaces the constant 7 inside β₂^♮ (5629) by 8.

**n5 (the two effects of §5.3).** Report lines 588–602. Measured at the centre of every grid rectangle and x node
(`S/rwpp/code/rw_effects.py`, (2, D_A) and (2, D*)). (1) The reading between nodes has both signs: WPP's 𝔞_o is below
the stub's at 50 % and 61 % of the points, and 𝔞_i at 25 % and 32 %; the mean is lower (−0.20 % for 𝔞_o, −0.06 % and
−0.05 % for 𝔞_i) because the lower excursions (to −16 % and −8 %) are larger than the higher ones (+1.7 % to +4.4 %).
The convexity argument covers only inputs that rise together, as the report says, but the heading "(WPP lower)" holds on
average only. (2) On the base cells WPP's upper end exceeds the stub's corner maximum at every rectangle and x node (but
18 of 25,380 for 𝔞_o at (2, D*), where the two are equal), by a median of 4.5 % to 5.1 % for 𝔞_o and 8.2 % to 10.3 % for
𝔞_i, and by up to 47 %. This effect is a property of the provider's own enclosure (every input at its own maximum over
the cell), not of the stub base: it stays with proved inputs and shrinks only with the cells. Neither effect can put a
proved S_F below the text's: with base cells that enclose the true inputs the provider's upper end is above the true 𝔞_o
on every cell (§2.1), and effect (1) is a difference between two FLOAT readings.

**n6 (𝔰_P⁰ has two bounds in the proof).** Report lines 145–146 and the P3 row (line 120). The proof of thm:tl5-hfaleph4
bounds 𝔰_P⁰ by (C_P⁰, 0, C_(P,0)⁰) (12010) and again by (C_P⁰, 0, 𝔎₀) (12013), the second being the one its sum uses.
WPP builds the first (`wpp.py` line 241), and for 𝔨_B𝔰_P⁰ and 𝔨_B𝔰_P′ the text's (𝔨_BC_P⁰, 0, 𝔎₀) and (𝔨_BC_P′, 𝔎_ϱ,
𝔎₀) (lines 245–246). Both bounds are valid, and only the coefficient of e^(φ/2)Y_s, C_P⁰ in both, enters 𝔎^ℵ.

**n7 (what the selftests do not check, continued).** Report lines 290–292. Further: 𝔤^l_(ϱ,t), 𝔤_(ϱ,q), 𝔤^l_(ϱ,q) and
𝔤_ϱ^l have no second transcription (T1–T2 check 𝔮^Ξ and 𝔤_(𝒥,s) exactly, T6 samples 𝔤_ϱ^l; §4 compares all four with
the evaluator); the scalar path of `cA` and `cB` is not exercised; no fill spans more than one chunk of 2,000 cells; the
per-request cache is asked of one cell set only (M1); and T5's two controls are formed by hand beside `products`, which
refuses 𝔵^ψ_q < 0 and cannot give 𝔨_B < 1. I ran the chunked fill (`S/rwpp/code/rw_chunk.py`): 1,200 base cells in
chunks of 500, the arrays regrown from 1,024 to 2,048 rows, then 158 children added; every lower end, upper end and
corner of the six kept names equals the per-request path exactly.

**n8 (the C_∞'s of M4).** Report line 28 and §1.3 lines 160–162. SCOPE-R's row M4 lists C_∞, C_(∞,ϱ) and C_(∞,0)
beside 𝔞_o and 𝔞_i. At N = 4 they enter as C_P^v, C_(P,ϱ)^v and C_(P,0)^v inside 𝔞 and 𝔟 (C_P := C_∞^(m_P), 5449; 6433),
which are built, and as C_∞^(N−4) in 𝔰_* (5852), which is rows F9 and A1. So nothing is missing, but the report should
say where they went.

## 1. Transcription (check 1)

I read the chapter at every line §1.1 and §1.2 cite, among them 5622–5660 (the bounds, with β₂^♮ at 5629), 5765–5840
(the products and constants of level four), 6205–6215 (𝔠^Mq), 6296–6310 (𝔤_(ϱ,q)), 6394–6436 (𝔣₂, the recovery and the
replacement list of index v), 6565–6582 (the absorption), 7356–7420 (the words and 𝔎^D), 7548–7560 and 7624–7642
(index l), 7761–7790 (lem:tl5-hfc-h, index c), 7962–7976 (index f), 9455–9570 (index ψ), 9814–9832 (index Θ),
9962–10000 (the thresholds), 10060–10090 (𝔮^Ξ), 10296–10380 (the choices), 11790–12077 (index ℵ, the kinds and the
proof of thm:tl5-hfaleph4), and checked each row of §1.2's table against them and against `wpp.py`. Every row matches:
χ(0,0,2,2) = 0 at N = 4 in 𝔠^(D,7) (7360–7363); 𝔠^Mq₁ = 480 + 96𝔤₁(2√5 + 1/4)𝔰_♭ = (480 + 24𝔤₁𝔰_♭) + 192𝔤₁𝔰_♭√5 and
𝔠^Mq₂ = 4 + 4𝔤₁𝔰_♭(2 + 𝔤₁𝔰_♭) (6214); the factor (1 − 𝔵^ψ_q)⁻¹ in front of the three C_P's (6415–6416 → 6582 →
9566–9567); C_P⁰ = max(𝔤₁C_S^h, C_S^f) with 𝔤₁ := 1 + 2𝔰_♭ (7968–7969, 5623); 𝔎′ and C_P′ (11966–11967); 𝔎^ℵ
(11969–11972) in place of 𝔎^D in 𝔞_o and 𝔞_i, with 𝔎^D_ϱ and 𝔎^D₀ kept (11974); and 𝔞_o, 𝔞_i and the four 𝔟
coefficients along 5832–5834 → 7409–7411 → 6432–6434 → 11966.

**The three readings.**
- *𝔨_B in 𝔎′ and 𝔎^ℵ as max(𝔷, 𝔤₁).* Supported in substance, not in words. 6433 makes the replacement in 𝔎, 𝔎_ϱ and 𝔎₀
  only, and 11974 ("every number in its form with index ℵ") leaves 𝔨_B's own form, max(𝔷, 2) of 5770. The kinds proof
  needs 𝔨_B ≥ 𝔤₁, 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B (11861 with 6455 and 7853), which max(𝔷, 𝔤₁) meets, so the theorem holds with it.
  The text needs the sentence of m2. With 𝔷 ≥ 2.83 at every node of the four dumps, the two forms give the same value.
- *𝔮 formed as 𝔮^Ξ.* Supported: (a) gives the inequality (10087) and every constant is nondecreasing in the 𝔮's. The
  text states the consequence for s_N only; the clause of n1 would cover the constants.
- *The P3 "products" as coefficient triples.* Supported (12010–12015). 𝔰_P⁰, 𝔰_P′, 𝔓′ and 𝔓 are quantities of the
  solution and the proof bounds them by the triples built. The one difference is n6.

**Nothing else of M1–M4 is missing.** SLAB-G's `integrals.py` forms the 𝔛's and 𝔜's of M1 and M2 from point functions of
its provider, and M3's S_M takes 𝔠^Mq₁ and 𝔠^Mq₂, which are built (P1, P4). What SLAB-G's stub took whole were 𝔞_o, 𝔞_i
and the 𝔟 coefficients, built here. M4's C_∞'s are n8.

## 2. Arithmetic (check 2)

- **Outward rounding.** Every Ball comes from RIG-FAST's `lib/ball.py` (379625b6, equal to PORT-B's and SLAB-G's).
  Rationals enter through `fball`, the nearest double with a radius at least its distance from the rational; θ is
  asserted binary64, so ν = μ^θ is `Ball.pow` of an exact Ball; `sqrt0` is used where 𝔎^D and 𝔎^ℵ may be 0.
- **Exactness.** The counts are polynomials in the letters with coefficients in ℚ(√5, √7), and T1–T2 check them exactly
  there; 𝔠^Mq₁ ∈ ℚ(√5) and 𝔠^Mq₂ ∈ ℚ are exact for every 𝔰_♭ (T4, at the five 𝔰_♭ of the grid).
- **Monotonicity.** The argument of §2.1 holds: each "− 1" and "− 𝔤₀" cancels against the constant term of its own sum;
  𝔠^♮ − 𝔠^D + 1 is the five kinds plus 1 by the add-up identity (11823–11824); 𝔮^Ξ has nonnegative coefficients in ℋ_m;
  (k + 2x)/(1 − x) and (1 − x)⁻¹ increase on [0, 1); the one minimum (𝔤_ϱ^l) is of nondecreasing terms. So the form at
  the lower ends (clipped at 0) and at the upper ends brackets every value on a cell. The provider refuses 𝔵^ψ or 𝔵^ψ_q
  outside [0, 1).
- **Labels.** Every output carries the base's label (`OUT` gets `base.label`); 𝔠^Mq₁ and 𝔠^Mq₂ are PROVED, being exact;
  `cA` and `cB` carry the label of the q3u and q4u they are formed from, or the base's own; corners are midpoints for
  refinement only, as SLAB-G's contract says (`lib/provider.py` lines 10–11); the end-to-end S_F is labelled FLOAT. No
  FLOAT value is labelled PROVED.
- **The per-request path** is M1.

## 3. Selftests (check 3)

Rerun with WPP's code (`S/rwpp/code`, md5s as report §7): rc 0, 23.07 CPU s, 55 MB. The output equals WPP's
`out/selftest.json` in every key but the cost keys. Every negative control fires, and for the right reason:
- T1–T2: χ ignored changes 𝔠^(D,7)_4 and leaves n = 3 alone (χ acts at n = 4 only); the constant 7 of β₂^♮ read as 8
  moves 𝔠^♮_2 out of its Ball (n4); 𝔠^(β) counted with k₄ ≤ 1 breaks the add-up identity.
- T3: C(j, m) for C(j, m + 1) puts 36,000 of the 40,000 entries outside; the other 4,000 are 𝔮_10, where C(1, 0) =
  C(1, 1).
- T4: 𝔤₀ for 𝔤₀ + √5 in 𝔠^Mq₁ falls outside the Ball.
- T5: 𝔵^ψ_q < 0 is refused by the assertion of `products` (message "x^psi_q must lie"), and the factor 1/1.9 is then
  applied by hand; 𝔨_A = 𝔨_B = 10⁻³ is formed by hand through `P1.Kaleph` and `KDf` (n7).
- T6: the reading at the cell's centre in place of the enclosure is exceeded at 627 of 1,200 samples.
- T7: a store indexed by position in the request differs on all six kept names.

T3 and T5 pass strictly as well (n3). What the tests do not reach is listed in n7; the chunked fill now has a check of
its own, and the per-request cache under a reused address has M1's.

## 4. Validation (check 4)

All four cases rerun (`python3 wpp.py validate`, 3.3 to 7.5 CPU s, 134 to 233 MB); each output equals WPP's in every key
but cost. Mode E: 119 of 119 contained at every node in every case, strictly (the fraction is 1.0, no tolerance used).
Worst signed relative differences: (1, D_A) −2.49 × 10⁻¹⁴ / +2.64 × 10⁻¹⁴ (b^D_3), widths at most 1.35 × 10⁻¹²;
(2, D_A) −3.75 × 10⁻¹⁴ / +2.63 × 10⁻¹⁴ (b^D_2), 2.07 × 10⁻¹²; (1, D*) −1.68 × 10⁻¹⁴ / +1.54 × 10⁻¹⁴ (b^D_3),
7.85 × 10⁻¹³; (2, D*) −3.61 × 10⁻¹⁴ / +2.79 × 10⁻¹⁴ (b^D_3), 2.07 × 10⁻¹². These are the report's figures.

**(a) G1X against 𝔤₁.** levelM_dz line 1378 forms G1X = 1 + 2·max(SBLIST) = 1.02 once per μ, and line 1732 uses it in
`CP0v` and `CP00v`; 𝔨_B at line 2108 uses the loop's 𝔤₁. In mode T the relative difference of C_P⁰ and C_(P,0)⁰ is the
same at every node of every case, +1.9388 %, +1.9796 %, +1.7964 % and +1.9796 %, which is G1X/𝔤₁ − 1: the 𝔤₁C_S^h branch
is the larger everywhere. The proved run's factor 𝔤₁/G1X is 0.98098, 0.98059, 0.98235 and 0.98059 (the "0.981" of the
brief). The suprema move as reported: 𝔎^ℵ by +0.00664, +0.00475, +0.00571 and +0.00558 decades, C_P⁰ by +0.00834,
+0.00851, +0.00773 and +0.00851, 𝔎′ by +0.00834 at (1, D_A) only, and 𝔰_P⁰'s two entries by the factor 𝔤₁/G1X, 𝔓′'s first
entry at (1, D_A) only.

**(b) 𝔵^ψ.** Mode R reproduces the report: 𝔨_A moves by +0.056 to +0.060 %, +0.19 to +0.21 %, +0.058 to +0.076 % and
+0.086 to +0.113 %, its supremum by +0.00024, +0.00082, +0.00025 and +0.00037 decades; no product supremum moves; in D*
𝔎₀, 𝔎^D₀ and the η₀ coefficients move at some nodes by up to 6.4 × 10⁻⁴ and 1.0 × 10⁻³ relative. The ratios at the
choice and x·R22 are those of the report's table. The run's value is the maximum over (𝔰_♭, θ) and the choice is one of
its points, and the text admits it (n2).

**(c) 𝔵^ψ_q.** The bound log₁₀(1/(1 − x·R22Q)) is 0.00505, 0.00842, 0.00971 and 0.00872 decades, and it is a bound of
every product the factor multiplies: each is nondecreasing in the factor and of degree at most one in it. Lines 958–967
of the evaluator settle the sign (m1).

## 5. End to end (check 5)

Rerun: (2, D_A), K = 50, S_F only (`WPP_RW=0`), the cheapest case. Stub: S_F 13.499562260420376 / 13.747965892044576,
refinements 890 + 583, 4,516 cells. WPP: 13.49503969384531 / 13.7462710757049, refinements 1,694 + 1,020, 7,889 cells,
1,828 builds of 7,889 cells, 8,442 calls of which 6,614 served from the store. Difference −0.004523 / −0.001695 decades.
Every one of these equals WPP's `out/e2e_s2_-2.0_K50.json`. The WPP part took 219.9 CPU s (WPP's 209.7); the job
220.2 + 1.1 CPU s, 966 s wall, 290 MB.

**The explanation of the two signs.** Measured in n5. The reading between nodes is lower on average and has both
signs; the cell bound is higher at all but 18 of the points measured, by 4.5 % to 10 % at the median. The report's
account is right in direction, but the second effect belongs to the provider's enclosure, not to the stub base.

**Could either effect make a proved S_F lower than the text's?** No. In a proved run the base's cells enclose the true
inputs, the provider's upper end on a cell is above the true 𝔞_o and 𝔞_i on it by monotonicity, and SLAB-G's bracket
takes the upper ends. Effect (1) compares two FLOAT readings of the evaluator's nodes, neither of which is the true
value between them; it exists only because the base is a stub. Effect (2) can only raise a bound.

## 6. Costs (check 6)

- **The store fits.** Refitted from the recorded means of `wpp_validate.costs`, a and b reproduce exactly (lean a = 0.080
  to 0.083 s, b = 0.30 to 0.35 ms; full 0.125 to 0.138 s and 0.50 to 0.54 ms), and so do the per-request costs (0.37 to
  0.41 s a call for 1 to 8 cells, 0.65 to 0.74 s for 512) and the per-node assembly (108 to 131 µs).
- **Per build.** CPU / builds is 0.1086, 0.1147, 0.1134 and 0.1146 s; built cells / builds 4.15, 4.32, 4.39 and 4.32.
  WPP's refinements are 2.05, 1.84, 1.58 and 3.19 times the stub's (the report's "1.6 to 3.2").
- **The projection.** Re-derived exactly (`S/rwpp/rw_costs.py`): SLAB-G's refinements 12,026 / 50,639, 6,561 / 26,603,
  14,929 / 63,094 and 8,862 / 43,703 at K = 200 / 800, times 1.515, 1.241, 0.966 and 2.604 builds per stub refinement,
  times the CPU per build, give 1,979 / 8,333, 934 / 3,788, 1,635 / 6,911 and 2,646 / 13,047 s, the report's figures
  rounded. The alternative by cells and the memory estimate are m3.

My reruns, in CPU-s: selftest 23.07; validation 3.27, 3.44, 7.27, 7.46; end to end 221.31; with the fix: selftest 23.69,
`rw_idreuse` 24.60; checks: `rw_idreuse` with WPP's code 16.27 (and 1.95 in three earlier attempts, two with WPP's code
and one with the fix, that found no reused address), `rw_effects` 2.68 + 2.62 + 5.47, `rw_chunk` 3.97, `rw_strict` 0.98,
`rw_zfr` 0.09, `rw_costs` 0.02, two failed starts 0.05. Metered total 348.2 CPU-s; one more attempt of `rw_idreuse`,
stopped by me after about 33 CPU-s as too slow, has no meter. Peak RSS 290 MB.

## 7. Files

All in `S/rwpp/` unless stated; md5 at hand-back.
- `S/reader/reviews/R-WPP.md`: this review (copy of `S/rwpp/R-WPP.md`).
- `WPP.fixed.md` (f448a7b9): the fixed copy, built from `notes/reports/WPP.md` (c8f71f41) by `fixcopy.py` (8311e0ad); 26
  passages changed, each marked [R-WPP].
- `code/`: WPP's code copied unaltered (md5s as report §7), with my checks beside it: `rw_zfr.py` (bf54007a),
  `rw_strict.py` (412affe2), `rw_effects.py` (f15db623), `rw_chunk.py` (67e34d95).
- `code_fix/`: WPP's code with `wpp.py` changed (616559af, M1); the other files equal `code/`.
- `rw_idreuse.py` (56407dd2), `rw_costs.py` (3b61c1de); `run.sh` (4b65b1d2) and `run_fix.sh` (a934b8ef), the job wrappers
  for `code/` and `code_fix/`; `cpurun.py` (copy of `S/wpp/ev/cpurun.py`); `comb27`, a link to `S/comb27` for the
  records the validation reads.
- `out/`: every output, among them `selftest.json` (2000e38c), `selftest_fix.json` (dfa8931d), `val_s1_-2.0.json`
  (797e356d), `val_s2_-2.0.json` (9732621a), `val_s1_-1.1.json` (8b8dda00), `val_s2_-1.1.json` (b5434a0f),
  `e2e_s2_-2.0_K50_SF.json` (75636762), `idreuse_code.json` (4193a4a1), `idreuse_fix.json` (e9a02683),
  `effects_s2_-2.0.json` (b4e72d5f), `effects_s2_-1.1.json` (84047f23), `chunk.json` (c8e7501d), `strict.json`
  (82e5246b), `zfr.json` (0fcb77a5), `costs_rw.json` (fe51b5b1), and the `time_*.txt` meters; `runs.log`.
- `NOTES.md`: the working notes.
