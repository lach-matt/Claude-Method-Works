# R-WPH: independent reading of WPH (WP-H of SCOPE-R)

**Reader:** R-WPH, 2026-12-11.

**Report read:** notes/reports/WPH.md, md5 e7867334, as committed (branch ccr-af9edcf6-9a60sz, HEAD 8b6a0dc3 at the
start). Its content is that of S/reader/reports/WPH.v1.md (0f1e74c1) and S/wph/WPH_final.md. HEAD moved to 08ee91d4
during the reading; that commit changes STATUS.md only, so no input below changed.

**Its work:** S/wph/ (read only; copied to S/rwph/wph/ for the reruns). The md5s of its §7 check: h.py f9c4165b,
h_selftest.py 432052c0, conv.py da36e584, validate.py c774dbfa, validate_t5.py d6e07970, wnorm.py af3e969f,
ev/levelM_wph.py 7acb7dbd.

**Sources:** S/comb27/levelM_dz.py (38c26247) and the four XSC records (957e33e6 (1, D_A), 78a135c4 (2, D_A),
cd280b4c (1, D*), 69c73bb4 (2, D*)); chapters/87-ten-l5.md (134adfed); proofs/P-APPC2.md (443c510e); SCOPE-R
(3b66c0ee), S-RIG (f1f9d928), COMB27 (54092958), PREFLIGHT (4b14f8ac), notes/reviews/R-PREFLIGHT.md (5f20588d); WPF.md
in both committed versions and both scratch copies (§5 below); WPH's briefs S/brief_common2.txt and S/brief_wph.txt.

**Rules kept.** No repository file was edited and nothing was committed; nothing was written in the repository root.
method/, drive/, extracted/ and recovered/ were not read. Every other agent's directory was read only. No process I did
not start was signalled, and PIDs 650, 673 and 716 were not touched. No Workflow tool and no subagents. Every job began
with the autogroup and oom_score_adj line, ran at nice 19 with the three BLAS thread counts at 1 and
PYTHONDONTWRITEBYTECODE=1, one at a time, under `timeout`, after `free -m` showed more than 4,000 MB available, through
S/rwph/cpu.py, which polls VmHWM and kills above 2,500 MB (never triggered; the largest job peaked at 25 MB). Work and
notes are in S/rwph/.

## Verdict

**CONFIRMED WITH THE FIXED COPY** (S/rwph/WPH.fixed.md, md5 90ce3a32).

H computes the text's quantities, rounds every bound to the safe side, and reproduces the records' rule rows,
same-floor rows and pins exactly in all four cases at both c_r. F2–F6 and N1–N3 are true and attributed right; F1's
excesses and rows are right, and its cause is stated only in part. The §4.7 what-if reruns to the digit. There is no
M finding. Three m findings correct statements about F1's cause, about the comparison of the continuous fields and
about what the selftests cover; eight n findings correct wording, line numbers, md5s and the cost and memory figures.
None changes a bound, a row or a pin.

## 1. Transcription (CHECK 1)

Read against chapter 87 (134adfed) and P-APPC2 (443c510e), symbol by symbol:
- A1's seven holds against thm:tl5-hfaleph4 (87:11984; the display at 11989; 𝔰_*^ℵ < 𝔰₁ at 11991) and
  def:tl5-hfaleph-constants (11959; η_ℵ, A_ℵ, B_ℵ at 11978; Y_ℵ and 𝔰_*^ℵ[Y_ℵ] at 11982). `aggregate()` (h.py
  496–541) forms A and B at η_ℵ's lower end, Y at the upper ends of A and B, and 𝔰_*^ℵ = W·Y + s_ϱϱ + s_η₀η₀ in the
  three-term form of 6314–6315, linear in 𝔜 by 7808. Correct.
- The chain C3/T5/C4 against S-RIG 74–83 and levelM_dz.py 2566–2586: η, K_c, K_a, ε_cl = 0.1/(K_c(S_F + S_M)),
  ε_* = 𝔰₁(1 + √0.9)/(4K_aW), ε̄, f = sp·ε̄/𝒞_f, η₀'s three terms, ϱ's three terms, targets f/10 and ϱ/10, δ^Ξ = ε̄.
  `chain()` (h.py 405–477) is this, term for term.
- The two conditions on 𝔰₁: eq:tl5-hftheta-s1 (9822), lem:tl5-hfxi-theta (a) 10341–10348 and (b) 10350–10357,
  eq:tl5-hfxi-x (9969–9970), and "𝔵^(z,Ξ) may be any number of [𝔵^z, 1)" (10430). H's two exact checks match.
- The targets, "one tenth of the bound that its closing needs" (P-APPC2 1231–1234); the pins ⌊100 log₁₀(bound/10)⌋/100
  (1350); the rule (1355; R-PREFLIGHT's first row of largest min(f, ϱ)); the same-floor row (1359–1365 and
  R-PREFLIGHT); the element targets f_ij = f e^(φ_ij/2), ϱ_ij = ϱ_t/(2𝒢^ϱ_ij) (1216–1222). `rule`, `same_floor` and
  `element_targets` implement these, the last at the lower ends of 10^pin and φ and the upper end of 𝒢.
- N1: none of the chain's names occurs in chapter 87, and §1.2's identifications are sound. N2: ε_M's base form
  (4993–4994) has the ϱ² term, and from index s on (5845–5847, 6310–6315, 7197–7199) it is ϱη₀ times one integral.
  Both true.
- Every other line WPH cites in the chapter (4484–4485, 4609–4610, 4621–4622, 5457, 5623, 5837, 6308, 6486, 7810,
  9508, 9510, 9523, 9817, 9831, 10196–10201, 10274–10277) says what WPH says it says.

## 2. Arithmetic (CHECK 2)

Read in full. `_rnd` (h.py 38) floors or ceils to 320 significant bits for either sign, and returns the number itself
when the denominator fits in 64 bits and the numerator in 320. The square roots use `isqrt` in both directions. Interval
addition, subtraction, multiplication and division round each end outward. `exp_bounds` (144–167) halves to
t ≤ 1/1024, sums the series exactly until a term falls below 2^−(PREC+8), bounds the tail by twice the last term times t
(valid for t ≤ 1/2), squares back with directed rounding, and takes reciprocals for x < 0 with the ends swapped and
rounded outward. `floor_100log10` is an exact integer comparison; `pow10_bounds` brackets 10^(n/100) with `iroot`;
`round_down_dec` is an exact floor. Every budget is taken from a lower end and rounded down to 24 digits; every constant
held as an upper bound enters at its upper end. Nothing is rounded the wrong way.

Independently (S/rwph/tools/expcheck.py, 0.10 CPU-s): `exp_bounds` at ten arguments from −50 to 123.46 and
`pow10_bounds` at nine exponents from −2062 to 2470 against a 250-digit Decimal reference. Every enclosure contains the
reference, and the widths are at most 1.2·10⁻⁹¹ relative.

One display issue (n8): `ivl_json` prints the upper end through `float()`.

## 3. Selftests (CHECK 3)

`h_selftest.py` rerun: 61 of 61 pass, output identical to S/wph/selftest.log, 0.97 CPU-s, 20 MB. `h.py selftest`:
the same, 0.96 CPU-s. The negative controls fail for the reasons the report gives:
- The inverted rounding direction is caught three times in the primitives (the roundings of 3.3·10⁻²¹ and of
  1/3 + 2⁻⁴⁰⁰, and e^7.4, whose ends cross). In the chain it is caught as an empty interval, as §3's table says, not by
  the 60-digit reference.
- The three dropped terms are off by 0.419, 0.301 and 0.339 decades.
- The wrong row is caught by `check_rule`. That tests the checker, not H's rule; H's rule is tested by the positive
  checks against the float evaluator.

What the selftests do not cover beyond what §3 lists is finding m3.

## 4. Reproduction (CHECK 4)

- `validate.py` rerun on all four cases at both c_r: ALL OK; validate.log and validate_out.json identical to WPH's;
  0.32 CPU-s, 17 MB. The eight cases regenerated from S/comb27's records by conv.py are byte-identical to S/wph/cases.
- Rule rows, same-floor rows and pins match the records and the printed table: (1, D_A) θ 0.6875, −20.47 / −20.62,
  same-floor θ 0.625 at −20.27 / −20.62; (2, D*) θ 0.875, −24.70 / −24.70, same-floor θ 0.8125 at −24.66 / −24.70, the
  printed pair; (1, D*) −27.53 / −27.70; (2, D_A) −19.41 / −19.53; and at c_r = 0.1 the four pairs of §4.2's second
  table. A1 at the rule rows as in §4.3's tables, N3 included (4AB's upper end 0.100373 and 0.100375 at the bounds in
  (1, D_A) and (2, D_A)).
- `validate_t5.py` rerun on WPH's instrumented records: ALL OK, log, JSON and form cases identical, 0.21 CPU-s. η₀ is set
  by (r/2)/(R₀ + r_M0) at every rule row. ev/levelM_wph.py differs from levelM_dz.py only by one inserted read-out
  statement after line 2593. I did not rerun the instrumented evaluator itself (116–361 CPU-s and up to 1.85 GB a case,
  and it writes beside S/comb27's ../g0* paths); WPH's g0_newer_after.txt is empty.
- Continuous fields: the largest difference is 1.42·10⁻¹⁴ decades as `validate.py` compares. The "4 units in the last
  place" wording and the attribution of the differences are finding m2. With the comparison done exactly
  (S/rwph/code_fix/wph/validate.py) the residual is 1.07·10⁻¹⁴, and every row, pin and verdict is unchanged.

## 5. Findings F1–F6 and N3 (CHECK 5)

**F1.** Reproduced by S/rwph/tools/f1check.py from the records: 18 failing rows over both c_r (11 at c_r = 1, the lists
of §4.4 and §4.8), excesses from 2.087·10⁻¹⁸ ((2, D*) c_r = 1 θ = 1) to 1.276·10⁻¹⁶ ((2, D*) θ = 0.75), and the (2, D*)
optimum θ = 0.875 at +9.514·10⁻¹⁸. Size and rows right. The cause is m1: on 15 of the 18 rows the evaluator's float xa
(levelM_dz.py 2507) exceeds the grid point by up to 2.2·10⁻¹⁶ and the 10⁻¹⁵ tolerance at 2513 lets it through; on 3
rows, (2, D*) c_r = 1 θ = 1 (+2.087·10⁻¹⁸) and (1, D*) θ = 0.6875 at c_r = 1 (+1.604·10⁻¹⁷) and at c_r = 0.1
(+9.688·10⁻¹⁷), the float xa equals the grid point and no tolerance is involved. On all 18, 𝔰₁ comes from the 𝔵 level
(not the cap), and the double x/(0.625K₃ + x) formed at 2498 lies above the exact value. That is the root cause.

**F2.** True: fl2 rounds a value within 10⁻¹¹ decades below a grid point up to it. Measured (S/rwph/tools/pinclear2.py,
60-digit logarithms): the rule-row and same-floor pins clear their grid points by at least 5.290·10⁻⁴ decades at
c_r = 1 and 8.08·10⁻⁴ at c_r = 0.1, and every row's pins by at least 1.53·10⁻⁴. The report's "at least 5.3·10⁻⁴" and
"8.1·10⁻⁴" are those values rounded up (n4). The conclusion stands.

**F3.** True. P-APPC2 1231–1234 defines the targets by "the bound that its closing needs", and that bound depends on the
budget split, which the appendix leaves to "the evaluation's rule" (1355) and its names (1358–1359).

**F4.** True. SCOPE-R row M5 (line 194) says "through the split sp"; in the chain δ^Ξ = ε̄ in full, and sp divides ε̄
between f and ϱ only.

**F5.** True. 𝔰_*/𝔰₁ at the c_r = 1 rule rows is at most 0.5165 at the targets and 0.7372–0.7394 at the bounds.

**F6.** True, sized right (the W/qm_ variant moves f's pin by −1.34, −1.52, −1.64 and −1.25 decades; rerun below) and
attributed right.
- The evaluator's lines check: QY at 808–813 with CSH = C2(RK(r), 1, 1) at 806; YQ at 830–835 with qm = max(q₂, q₃);
  LSUP formed at 2265, before the loop over s_ at 2539; lSF + ln qm_ (+ ln U_SFS, which is 1 in q_dDK) at 2542;
  lsupW = LSUP[xl] + ln qm_ at 2557. The ν⁻² terms enter as 𝔰₁/L_η in η₀ at 2574 and 𝔰₁/L_ϱ as rt3 at 2576, not at
  "2575–2577" (n3). WPF's corrected normalisation (958e18bf §4.1a: qm_ = C_(E,0)(𝔶)/C_(E,0)(1,1), applied once to the
  supremum) is what these lines do. (WPF itself cites CSH at "807"; it is at 806. That is WPF's line, not WPH's.)
- **The md5s.** 3aeb1e5c is notes/reports/WPF.md as committed at 3b3afd60 (2026-12-06 20:58 UTC, 693 lines), not at
  573e1a34 as WPH line 21 says (573e1a34 is a STATUS commit at which the file is unchanged; n1). 958e18bf is WPF.md as
  committed at 9b0a8735 (790 lines), the file now committed. The coordinator's bf5932cc is
  S/reader/reports/WPF.interim1.md (684 lines), and 3e81208d is S/reader/reports/WPF.interim2.md, identical to
  S/reader/reports/WPF.md (775 lines). Each scratch copy holds the same text as its repository file with different line
  breaks (compared with all whitespace collapsed).
- **The line numbers.** Every WPF line WPH cites is of a repository file and says there what WPH says:
  - 61, 134–135 and 552 of 3aeb1e5c (qm_ "outside W", "the ν⁻² terms of 6314");
  - 29–30, 64–65, 138–140, 557–559, 582, 599–610, 610–616 (11.928498 at 616), 646 and 703–704 of 958e18bf.

  So the interim citations are of a file other than the one now committed (the interim commit, which WPH labels as
  such), and the revision citations are of the file now committed. None is of the scratch copies, where the same
  numbers point elsewhere: in bf5932cc line 61 is another bullet, and in 3e81208d 11.928498 is at 606. Line 744 sets
  "bf5932cc in S/reader/reports" beside the interim line numbers without saying they are not its lines (n2).

**N3.** True (4AB's upper end at the bounds, c_r = 0.1: 0.100373 in (1, D_A), 0.100375 in (2, D_A); it holds at the
targets in all four).

## 6. The §4.7 what-if (CHECK 6)

`wnorm.py` rerun: log and JSON identical to WPH's, 5.02 CPU-s, 19 MB. Confirmed at the (1, D_A) rule row (θ 0.6875,
𝔰₁ = 1.16365·10⁻⁴, the leaf WPF measured):
- W × 10^0.0499: ε_* binds, pins (−20.51, −20.66), slack −0.0366 / −0.0363, admissible, all seven A1 holds;
- W × 10^0.6314: ε_* binds, pins (−21.09, −21.24), slack −0.6181 / −0.6178, all seven A1 holds; the best split
  stays 0.99;
- the W/qm_ variant and the +0.0499 on every row (rule to θ 0.625, −20.27 / −20.63), as reported.

**The production's margin (FLOAT; PREFLIGHT §8 and its lines 74–82).** Element targets first: under P-APPC2 1216–1222,
ϱ_ij = ϱ_t/(2𝒢^ϱ_ij), and 𝒢^ϱ_ij is formed with 1 in place of μ on the element's chart and use set, so it depends on
neither W nor the pin. The element targets therefore move one for one with the ϱ pin, and so do the f_ij with f's pin
(φ_ij comes from the case's rates). They move by the pin's fall, 0.62 decades here, not by the bound's 0.618. The margins
below are log₁₀ ϱ_21 minus log₁₀ 1.2·10⁻²⁴ (−23.921), with ϱ_21 = ϱ_t − 2.187.
- **From the present pin**, with the evaluator's other inputs (WPH's own setting): −20.47 → −21.09, so (2,1)'s margin
  goes from 1.26 to 0.64, which is PREFLIGHT's line for −21.09, and to 0.37 after R-PHI-C's allowance of up to 0.27.
- **From PREFLIGHT's 0.78.** That figure is at RC7cr's rule row (θ 0.75, 𝔵 0.17, ϱ_t = −20.94121, with C7's changes and
  the text's faces; PREFLIGHT 493–502), a different leaf whose W nobody has measured. If the same 0.618 passed there,
  the pin would go from −20.95 to −21.56 and the margin from 0.78 to **0.17** (0.15 if the whole 0.6314 passed, which
  is the most it can be if W rises by the same amount at that leaf). With R-PHI-C's allowance it becomes **−0.10 to
  −0.12**: the expected B₃ of (2,1) would then exceed its target by about a tenth of a decade.
- The p = 52 floor (10⁻²⁵) keeps about a decade: 1.86 → 1.25, and 0.98 with the allowance. So p need not change. What
  decides is the own part of (2,1) at M = 184, which is not certified.
- PREFLIGHT's same-floor row (1.47 under RC7cr) would keep about 0.85, or 0.58 with the allowance, on the same
  assumption.

Every figure here is FLOAT: the letters are stub, the 0.618 is measured at one leaf, and B₃ ≈ 1.2·10⁻²⁴ is B-SOLV's
estimate.

## 7. Costs (CHECK 7)

- **Per row.** `cost.py` rerun, one case at a time: 0.0025 s/row in both cases (chain with A1 twice and the rule), and
  0.0019 and 0.0017 at 128 bits; 1.1 CPU-s and 25 MB per job. The report's table has 0.0024 and 0.0018 in both rows,
  while its own cost.log of that run has 0.0026 for (2, D*) and 0.0020 at 128 bits in both (n6). This is load noise. The
  grid count 7 × 5 × 6 × 31 × 2 × 15 = 195,300 matches runC.sh's lists (TH, SB, TH2, XLF, RB, SPL), and 195,300 ×
  0.0024–0.0026 is 470–510 CPU-s a case.
- **Memory.** Measured with tracemalloc (S/rwph/tools/memprobe.py): `run_case` retains 16.2 kB a row, so 195,300 rows
  would hold about 3.0 GB, not "36 kB a row, some 7 GB". The 25 MB peak it was estimated from holds three result lists.
  The conclusion stands, since 3.0 GB is still above the 2.5 GB limit. `run_blocked` keeps the rule row and one row per
  distinct pin of f under each setting of `rule_over` (h.py 604–637). It kept 53 of 210 rows in (1, D_A) and 98 of 210
  in (2, D*), not "a few rows" (n7). On a grid that is at most about 200 rows a decade of f's spread, tens of MB.

## Findings

### M

None.

### m

- **m1. F1's cause.** WPH.md 185–186 ("That tolerance is the source of finding F1") and the §4.8 F1 row, line 739.
  The tolerance at levelM_dz.py 2513 admits the grid point on 15 of the 18 failing rows; on 3 the float xa equals it.
  On all 18 the float 𝔰₁ formed at 2498 lies above the exact x/(0.625K₃ + x). **Fix:** name 2498 as the source and
  the tolerance as what admits 15 of the 18 (fixed copy, §1.4 and F1).
- **m2. The comparison of the continuous fields.** WPH.md 53, 497–501 and 734 say every field agrees "within 4 units in
  the last place of the record's doubles" and that the differences "are the evaluator's double rounding".
  - `validate.py` takes H's logarithm as log₁₀(numerator) − log₁₀(denominator) in doubles (h.py 668–670), which errs by
    up to 1.39·10⁻¹⁴ on these rows (S/rwph/tools/l10err.py), as large as the differences reported.
  - Done to 60 digits (S/rwph/code_fix/wph/validate.py, rerun ALL OK, rows and pins unchanged), the largest residual is
    1.07·10⁻¹⁴ (f0, f1, f2, f15), f12 4.2·10⁻¹⁵ (it was 1.36·10⁻¹⁴), and f16, f17 and f20 3.6·10⁻¹⁵.
  - As stated, the 4-ulp bound fails for f12 (−0.049 at (1, D_A) θ = 0.625, where 1.36·10⁻¹⁴ is about 2,000 of its
    ulps) and for f17 (near −14, 7 ulps).

  **Fix:** quote both comparisons and attribute only the exact one's residual to the evaluator (fixed copy, summary
  item 4, §4.2 and §4.8), or adopt the code fix.
- **m3. What the selftests cover.** WPH.md 448–449 lists what is not tested, and the list is incomplete:
  - e^7.4 is compared to 10⁻¹⁵ relative, so the remainder bound and the directed squarings are not tested at their
    own precision;
  - the checks of 1/3 and of a product and sum, and two of the four values given to `_rnd` (2/7·10¹³ and
    −5/11·10⁻⁷), take `_rnd`'s exact branch and exercise no rounding;
  - nothing plants a budget taken at an upper end, which the float-tolerance comparisons would not see.

  The code is right on all three by reading, and expcheck.py closes the first independently. **Fix:** add these to
  §3's list (fixed copy), or add the three checks to h_selftest.py.

### n

- **n1.** WPH.md 21: WPF.md 3aeb1e5c was committed at 3b3afd60, not 573e1a34. **Fix:** the commit id (fixed copy).
- **n2.** WPH.md 21, 687 and 744: the coordinator's md5s for WPF (bf5932cc, 3e81208d) are the scratch copies; WPH's
  (3aeb1e5c, 958e18bf) are the repository files, with the same texts on other lines. Every WPF line WPH cites is of the
  repository file. **Fix:** name both pairs and say which file the line numbers are of (fixed copy).
- **n3.** WPH.md 684 and 744: q_r is defined at levelM_dz.py 806–813 (CSH at 806), not 808–813; 𝔰₁/L_η and 𝔰₁/L_ϱ are at
  2574 and 2576, not 2575–2577. **Fix:** the line numbers (fixed copy).
- **n4.** WPH.md 501–502 and 740: "every pin clears its grid point by at least 5.3·10⁻⁴ (c_r = 1) and 8.1·10⁻⁴
  (c_r = 0.1)". The values are 5.290·10⁻⁴ and 8.08·10⁻⁴, so "at least" has been rounded up. They hold for the rule and
  same-floor pins only; over every row the least clearance is 1.53·10⁻⁴. **Fix:** the figures and their scope (fixed
  copy).
- **n5.** WPH.md 476 lists f1 as an independent test. Where the closing binds (both D_A cases), 𝒞_f is rebuilt from
  f20, so f1 = f20 + log₁₀(2sp) and tests only sp and which term binds; f1 tests ε_* only in D*. **Fix:** say so
  (fixed copy).
- **n6.** WPH.md 761–762: the per-row figures for (2, D*) and at 128 bits are not those of the run's own cost.log.
  **Fix:** quote the log (fixed copy).
- **n7.** WPH.md 72 and 780–782: run_case's 36 kB a row and 7 GB are 16 kB and 3.0 GB measured, and run_blocked keeps one
  row per distinct pin of f, not "a few rows". **Fix:** the figures and the wording (fixed copy).
- **n8.** h.py 673–675: `ivl_json` prints an interval's upper end as `'%.20e' % float(x.hi)`, rounded to nearest, so the
  printed upper end can lie below the enclosure, and `log10_lo` is a double. No bound, row or pin reads them, but a
  consumer of levelV_*_WPH.json could take 'hi' as an upper bound. **Fix:** print the upper end rounded up to 20
  significant digits, as the lower end is rounded down (not changed in the code fix; display only).

## Files (S/rwph/; md5, first eight hex digits)

| file | md5 | what |
|---|---|---|
| WPH.fixed.md | 90ce3a32 | the fixed copy of WPH.md (e7867334); every change marked ⟦R-WPH: …⟧, made by tools/mkfixed.py |
| code_fix/wph/validate.py | 82199198 | validate.py with its logarithm taken to 60 digits; rerun log code_fix/wph/validate_fix.log (3bb4dfd6), ALL OK |
| tools/f1check.py, f1check.out | ad7eb12a, 48ca6e2c | F1: exact excess, float xa against the grid point, the source of 𝔰₁, per failing row |
| tools/pinclear2.py, pinclear2.log | 41991e7a | least clearance of the pins above their grid points |
| tools/l10err.py, l10err.log | 038d68fe | error of validate.py's float logarithm |
| tools/memprobe.py, memprobe.log | 8cc1c871 | run_case's retained memory per row; rows run_blocked keeps |
| tools/expcheck.py, expcheck.log | a56c381f | exp_bounds and pow10_bounds against a 250-digit reference |
| cost_rerun.log, selftest_rerun.log, hselftest_rerun.log, validate_rerun.log, validate_t5_rerun.log, wnorm_rerun.log | | the reruns of WPH's jobs in S/rwph/wph/, with their CPU-seconds and peak memory |
| wpfv/WPF.3aeb.md, wpfv/WPF.958e.md | 3aeb1e5c, 958e18bf | the two committed versions of WPF.md, extracted for the line check |
| cpu.py | | the runner: user + sys CPU-seconds, ru_maxrss, VmHWM polled, kill above 2,500 MB |
| NOTES.md | | running notes |

CPU-seconds of every job run for this review: h_selftest 0.97, h.py selftest 0.96, validate 0.32, validate_t5 0.21,
wnorm 5.02, cost 1.15 and 1.12, memprobe 3.93 and 4.00, f1check, pinclear, pinclear2 and l10err about 0.2 each,
expcheck 0.10, the code-fix validate 0.38. In all, under 20 CPU-seconds, each job under 25 MB.
