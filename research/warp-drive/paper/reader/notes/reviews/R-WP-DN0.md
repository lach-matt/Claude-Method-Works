# R-WP-DN0: review of WP-DN0 (N₀ data checks for lem:appc-closing) — PARTIAL

Written 2026-12-13, 07:36–07:50 UTC, by R-WP-DN0. **PARTIAL.** The coordinator stopped the work at 07:35 UTC: the author
concluded the paper at its merged text at 07:34, and the N₀ check is closed as open work. No job was running at the stop.
The table-regeneration job was written but never started. Nothing was written into the repository.

Object of review: notes/reports/WP-DN0.md (md5 ed190402ecb181dea3e6d230eb017129, identical to S/reader/reports/WP-DN0.md)
and S/wpdn0/. S = the session scratchpad. My work directory is S/rwpdn0/, with notes in S/rwpdn0/NOTES.md. Per
notes/DECISIONS.md (2026-12-13), the D* preparation was not checked.

## Verdict

**No verdict (PARTIAL).** The reproduction is unfinished, so CONFIRMED cannot be given. What was reached:

- I found no M finding against WP-DN0's figures or code.
- Every figure checked agrees with its log, and the labels are right.
- WP-DN0's findings (1) and (2) are confirmed (settled below).
- Grades so far: no M against WP-DN0, 4 m, 4 n. One M stands against S-DATA and R-S-DATA (finding (1)), not against
  WP-DN0.

To settle the review, these were not done:

- regenerate gen_n0/gen_k/gen_u from scratch and compare md5s (about 5 CPU-min);
- rerun the (1, D_A) pipeline and B9 bit for bit (about 110 CPU-s), and BINDING;
- do the three small checks listed under "Not reached".

## One incident of mine (a hazard to another agent's directory, now undone)

At 07:24:33 UTC my scan script loaded gen_n0.py, gen_k.py and gen_u.py from S/wpdn0/code by the module loader. Python
then wrote S/wpdn0/code/\_\_pycache\_\_/ (three .pyc files).

- I removed that directory at 07:30.
- `md5sum -c code.md5` in S/wpdn0/code reports every file OK, and no other file under S/wpdn0 is newer than my notes.
- Only the directory's mtime changed.
- Every later run used PYTHONDONTWRITEBYTECODE=1 on copies.

## What was read and checked

**Read in full and checked against chapter 87, P-APPC2 (by grep and line range), LEMMAS and S-DATA:**

- seed.py, tm.py, b2.py, b3.py, b5.py, caseio.py, bind.py, derive.py, derive2.py, derive3.py and b9.py;
- BINDING.tsv;
- the logs of derive, derive2, derive3, b2 (both cases), b3 (both), b5 (both), b9 (pilot), diag3 (1DA and pilot) and
  diag4;
- the report in full, WP-DN0's NOTES and its brief;
- B-SOLV's report (S/reader/reports/B-SOLV.md, 657160a9) l.123–126 and l.223–225;
- B-SOLV's jetcheck_p30.out (f87eda98) and jetcheck_raw.out (b1bc94bb), read only;
- the S-DATA, LEMMAS and R-S-DATA lines cited below.

**Not reached:**

- prepcheck.py, diag5.py and the gen tables line by line (only scanned, see item 2);
- 1DA_caseio.log against digests.txt;
- a numeric spot check of NABLA2's angular entries against NABLA2U;
- the dyadic_up(ξ\*) check (finding m4);
- the digest spot value of R_s(ξ₀, ½) (finding m1);
- every rerun except the seed selftest.

### CHECK items

1. **B1 (seed.py fbed6588).**
   - Every coefficient was checked against the chapter and LEMMAS: R_s from G(R) = H(u, ½) with a monotone arb bracket,
     Ω̂² = f/(2g), ∂_uR = −f/g, ∂_vR = f/2, λ, c = g/2, c′ = u⁻³, a = 3Ω̂²/R, 𝔗₀'s coefficient 3f/(4Ω̂²R) against
     LEMMAS (3.2) l.176 and l.206–207, the frame (0.1), the k-norm, and D̂T (‖D̂T‖ = R⁻³).
   - Rounding is outward throughout, in arb. mpmath only seeds brackets, which arb then verifies.
   - The selftest was rerun in a copy (S/rwpdn0/repro/out/seed_selftest.log): 36 PASS, identical line for line to
     seed_selftest3.log, 5.9 CPU-s.
   - **The series fix holds.** Every arb_series is built with an explicit length (prec=n): seed.py:383, 391, 394 and
     tm.py:89–90. ctx.cap is raised to 256 at import and in set_prec. n ≤ cap is asserted where series are built, and
     every coefficient series that enters a Taylor model has its length asserted (tm.coef_tm, max_abs_coeffs). The
     interval Picard iteration gives valid enclosures for thick centres.
   - **Broken copies** (S/rwpdn0/broken/, log runall.log, 23.7 CPU-s):
     - cap not raised → AssertionError, exit 1;
     - cap not raised and the asserts removed → 3 FAIL (the series checks);
     - c′ with its sign flipped → 3 FAIL;
     - 𝔗₀'s coefficient doubled → **SELFTEST PASS** (finding m2).
2. **derive, derive2, derive3.** The formulas match:
   - S₃ and S₄ = 2∂_v³Ric + 3c∂_uS₃ + 3c′n_uS₃, verified as (D + A)³ at v = ½ for X = O((v − ½)²);
   - the (3.6) checks, LAP, RIEMP and CVU;
   - the Z route of derive2 (|∇̸ℒ_KΠ| ≤ R|∇̸Z| + 3(1 + 2√cΩ)|Z|);
   - derive3's exact divisions into U2 and U3.

   The generated DV4N and MDV4N rows were checked by hand against LEMMAS (1.3): normalised xx and 11 rows, and the trace
   4En_xx + 2En_11 + 2En_22 = 144R_s𝒢^R. Max x-power is 4 in every table (S4N 2, NABLA2 and NABLA2U 4), within MX = M +
   8. Jet orders are v ≤ 1, u ≤ 1 and x ≤ 2.

   **Not reached:** regenerating the tables and comparing md5s. The job is prepared in S/rwpdn0/regen/ and was never run.
3. **B3′.**
   - The Taylor models are valid: the Lagrange remainder from thick seed series over 16 pieces covering each sub-box, the
     exact tail of the data's τ-expansion, and the product truncation bounded.
   - Window boxes use max(A, B) + sup Φ′/(2d)·L_b, with sup Φ′ ≤ 2.0009785 rigorous.
   - The bounds are sups over sub-box × [−1, 1], not grid values. The l1 bounds of 𝒢 are over whole elements.
   - The cover's cut list runs from xlo to ξ\* in pieces of width ≤ 2w_max, each asserted inside its element (but see
     m4).
   - The first-row integers are read with a = t-degree, b = σ-degree, k = x-mode and 10^(−p), collapsed at σ₀ = −1 by
     T_b(−1) = (−1)^b (caseio).
   - diag3 explains the size: on (1, D_A) the enclosures (about 1e-28 per sub-box) are the m and n jets' τ-truncation
     remainders times seed coefficients of order 10², against a cancelled polynomial part of 1e-40 to 1e-44. Window
     boxes are narrower, w ≈ 0.055 against 0.095, hence about 1e-31.
4. **B2 and B5.** Term by term against D2, D4, D5 and (4.1) with (3.5):
   - the corner Φ₄(S) = 𝔐(E₄) − 3c(−10)Ω̂²S₃(S) and the check Ψ_TTTT = 𝔐(E₄) − 4cΩ̂²S₃(S);
   - h(x) by Chebyshev interpolation with Trefethen's bound (M = √2/(1 − b) on E_ρ is valid) and a valid derivative
     bound by aliasing and tail;
   - the Π transport as a cumulative sum, and ∆̸Π in Φ₄ through LAPN/LAPU;
   - the e1–e5 entries, the sup over u ≤ u\* (cumulative), and the D5 sum with vol = 2π²R³·len;
   - 4Σ_K taken as 16·max.

   A + zB is right if z is read as sup_{N₀} z (finding n4). No bound needs z's range beyond z ≥ 0.
5. **B9.** The code was read and its log checked against jetcheck_p30.out: all ten order-4 and order-5 entries agree to
   the printed digits. It was not rerun. Finding (1) is settled below.
6. **Reproduce.** Only the seed selftest was rerun (bit for bit apart from timing). The pipeline, B9 and BINDING were not
   rerun. BINDING.tsv was read: 0 STALE, all checked rows MATCH (but see m3).
7. **Route to PROVED.** See below.
8. **Labels.** "computed" is used only for enclosures over whole sets, which they are. B9's figures are labelled FLOAT.
   Its 𝒢 levels are arb point values of the carried polynomial at FLOAT node positions, so they are lower bounds of the
   sup and not enclosures; the report does not call them enclosures. Nothing is called PROVED. No mislabel found.
9. **Facts in the report.**
   - All 20 code md5s in the §1 table match the files.
   - The §3 table matches 1DA_b5.log, pilot_b5.log and the b2 logs.
   - √(6.505e-71) = 8.07e-36 and √(1.528e-43) = 3.91e-22.
   - η₀^♯/η₀ = 2.12617e-18/3.02403e-27 = 7.03·10⁸.
   - §4 matches pilot_b9.log, and §5's costs match the logs.
   - The one exception is m1.

## Findings

### M

None against WP-DN0. The M of finding (1) lies against S-DATA and R-S-DATA (see below), and WP-DN0 found it.

### m

- **m1. WP-DN0.md l.48–49.**
  - What is wrong: the report puts "the digest's spot value of R_s(ξ₀, ½), in units of 2⁻³²⁰, lies inside seed.py's
    bracket" under the B1 selftest (out/seed_selftest3.log). That log does not contain it. The only record is
    S/wpdn0/NOTES.md 06:35 ("10.24756039016491688190697330094030831 lies inside seed.py's bracket"). The value is
    digests.txt l.33 (a23a7597…), and I did not recompute it.
  - Fix: cite NOTES 06:35 as a separate check, or add the check to the selftest with digests.txt's md5.
- **m2. seed.py:191 (s.T0) and the selftest.**
  - What is wrong: 𝔗₀'s D̂_ê₃ coefficient 3f/(4Ω̂²R) is tested nowhere. Doubled in a copy, the selftest still passes all
    36 checks. B9 does not compare Φ₄ along N₀ (report §4 says so). By hand the coefficient is right (LEMMAS (3.2) l.176,
    = 3∂_vR_s/(2Ω̂²R_s) by l.206–207 with ∂_vR = f/2), so no figure changes.
  - Fix: add a selftest line checking s.T0 against 3·dRv/(2·Om2·R), or derive it symbolically in derive.py from F3.
- **m3. bind.py:58–64 and the outputs.**
  - What is wrong:
    - `bad` counts only STALE and absolute-path SOURCE-CHANGED. A hierarchy SOURCE-CHANGED or a CODE-CHANGED row is
      printed but not counted in "STALE or changed bindings".
    - b2, b5 and b9 record no md5 of their own code (b2.py, b5.py, b9.py, seed.py, caseio.py), and the case pickles do
      not record caseio.py's.
    - b9 does not record jetcheck_p30.out's md5, although it hard-codes that file's ten values (b9.py:228–229).
    - Rows with source "(production)" are left unchecked.
    - So report l.34–37 ("Each pickle records the md5s of its inputs … 0 stale bindings") is true only of the inputs
      recorded.
  - Fix: count every status other than MATCH and an explicit "unchecked", record the code md5s in each output, and
    record jetcheck_p30.out's md5 in b9.
- **m4. tm.py subboxes().**
  - What is wrong: xs = dyadic_up(ξ\*) is formed from float(ξ\*.upper()), with no assertion that the cover reaches ξ\*.
    A float rounding could in principle stop the cover about 1e-16 short of u\*. Not checked numerically, so I cannot
    say whether any figure changes. b3's log shows the last box ending at ξ = −6.9078 and u = −2.0000.
  - Fix: assert A(xs) ≥ ξ\*.upper() (and likewise ξ(−10).lower() ≥ xlo, which is already asserted).

### n

- **n1. b9.py:16–17 (docstring item 6)** says route R's |Φ₄|_k enclosures are checked against FLOAT values. The code
  checks |Π|_k only (b9.py:440–454). The report is accurate. Fix the docstring.
- **n2. b2.py apply()/applyU()** read only the field of each jet (parse_jet(jet)[0]) and ignore its derivative orders.
  That is valid because every DV4N, MDV4N, DV4U and MDV4U entry is J_F_v0_u0_x0, which I checked, but nothing asserts
  it. Add an assert.
- **n3. tm.py xmul_matrix** drops T_(k+1) beyond MX = M + 8 without warning. The largest x-power in every table is 4,
  which I checked, so nothing is lost. Add an assert q ≤ 8.
- **n4. WP-DN0.md l.81** says "The weight z of (F6) is fixed in no source". z and z̲ are smooth positive functions of
  (u, v) (def:tl5-hf-current, 87:3753), free and entered with the targets (P-APPC2 pending:computational-appc-targets,
  l.1279–1280). The A + zB form holds with z read as sup_{N₀} z. Fix the wording.

## Finding (1), settled

**WP-DN0 is right.** "About 10⁻³¹" for 𝒢^R and 𝒢^s is B-SOLV's unquantized figure: B-SOLV l.123–126 and
jetcheck_raw.out give order 4 R 2.22e-31, W 5.57e-32 and s 4.11e-31. 𝒢^F as S-DATA defines it (l.30, the first-row sum
of the printed integers) is what jetcheck_p30.out and b9 measure:

- jetcheck_p30.out: order 4 R 1.18e-28, W 1.91e-28, s 1.79e-28. B-SOLV l.223–225 names R and W only.
- b9 on N₀ (u ∈ [−10, −2], all side-0 nodes): max |𝒢^R| = 1.605e-28 and max |𝒢^s| = 1.788e-28.

So **1.2e-28 to 1.8e-28 is right for the pilot's printed integers**, as point values. These are lower bounds of the sup.
The rigorous upper bounds are b3's l1 bounds: 𝒢^R ≤ 2.4e-27 and 𝒢^s ≤ 2.6e-27 on the pilot (computed). The hierarchy's
own order-4 jets are 8.0e-33 (R), 3.8e-33 (W) and 0 (s).

Figures built on the 10⁻³¹, and what changes:

- **S-DATA l.33 and l.93** ("about 10⁻³¹ on the pilot", citing B-SOLV l.123–124): read 1.2–1.8·10⁻²⁸ for the printed
  p = 30 integers (FLOAT point values; ≤ 2.6·10⁻²⁷ computed). 10⁻³¹ is the unrounded solver.
- **S-DATA l.337** ("near the quantum (about 10⁻³¹ on the pilot, FLOAT), so the exact route passes with many decades to
  spare (estimated)"):
  - On the pilot's integers the estimate does not carry. The pilot's computed η₀ ≤ 5.52·10⁻¹⁷ is driven by S₄ up to
    1.5·10⁻¹⁷ (∂ₓ, first sub-box; the m and n quantization through the large S₄ coefficients). Its own η₀^♯ is not in
    the record.
  - For (1, D_A) the conclusion now stands as computed, not estimated: η₀ ≤ 3.02·10⁻²⁷ against η₀^♯ = 2.1·10⁻¹⁸ FLOAT,
    with 𝒢 ≤ 1.6·10⁻⁴⁸.
- **R-S-DATA l.88**: as S-DATA l.93.
- **R-S-DATA l.99** ("B-SOLV's ~10⁻³¹ suggests the order-4 term is of the same size (FLOAT)"): **false for the pilot by
  many decades.** The carried jets' S₄ at the nodes reaches 1.95·10⁻²³ (b9 (5), FLOAT), and b3's pilot enclosures reach
  1.5·10⁻¹⁷. S₄ is not of 𝒢's size, because the m and n order-4 and order-5 quantization enters with coefficients of
  order 10². For (1, D_A): S₄'s polynomial part is 1e-40 to 1e-44 (diag3) and its enclosure ≤ 6.6·10⁻²⁸ (computed).
- **R-S-DATA l.288**: replace "about 10⁻³¹ … many decades (estimated)" with the (1, D_A) computed margin of 8.8 decades.
- **R-S-DATA l.407 (B9 row)**: the expected value is 1.2e-28 (R) to 1.8e-28 (s), matching jetcheck_p30.out, not ~10⁻³¹.
- **LEMMAS l.126** ("~10⁻³¹ for R, W, s" in the pilot's hierarchy) is about the hierarchy's own order-4 jets. Those are
  ≤ 8·10⁻³³, so the sentence is true as an upper bound and needs no change.

The thresholds (η₀^♯, ε^♯) do not depend on the 10⁻³¹, so no threshold moves. The grade is M against S-DATA and
R-S-DATA, as a false figure (l.99 most of all), but it changes nothing for (1, D_A).

## Finding (2), settled

**WP-DN0 is right.** NABLA2 (gen_n0.py) has non-polynomial coefficients exactly for the inputs xx, 11 and 22 (derive.log;
5 None entries). Bounds of |X_c| and |∂ₓX_c| alone therefore do not bound |∇̸X| at x = ±1, and D5's remark list
(LEMMAS l.325–331: ∂ₓ𝔐(E₄), ∂ₓS₃(S), ∂ₓS₄, ∂ₓ³S₃) does not suffice for ∇̸Φ₄ near the poles.

The fix uses U2 = (X₁₁ − 2X_xx)/(1+x) and U3 = (X₂₂ − 2X_xx)/(1−x):

- S₄, 𝔐(E₄), E₄ and ∆̸ divide into them exactly (derive3, asserted per input symbol).
- NABLA2U is polynomial (121 entries) and agrees with NABLA2 on the 27 regular pairs.

D3″'s own statement covers "S₄, and every derivative of S₃ and S₄ along N₀" as linear in the integers, so **this is a
fix the lemma already allows**. It is an **m** against D5's remark (an incomplete list of inputs), not an M: no
enclosure fails and no figure changes.

Caveat: NABLA2U's angular entries are cross-checked only through derive3's independent Christoffel construction. My
numeric spot check of the angular entries was not reached.

## Route to PROVED on N₀, with its cost

What separates "computed" from PROVED:

1. **Rigour of the arithmetic.** It is in place. The seed brackets are arb-verified, the Taylor-model remainders are
   valid Lagrange bounds over thick covers, the data tails are exact, and the l1 and window bounds are rigorous. The only
   float step found in the enclosure path is subboxes()' dyadic_up(ξ\*) (m4): one assert, minutes.
2. **The generated formulas.** S₄ by D3″, LAP, RIEMP, CVU, NABLA2/NABLA2U and the Z route rest on sympy, checked by
   identities ((3.6), Ricci = 0, the Killing field, D1 (1.3), the 27-pair cross-check) and FLOAT-validated on vacuum jets
   by B9. Closing this needs:
   - a reader's regeneration and md5 comparison (prepared; about 5 CPU-min);
   - an independent second derivation of S₄ and of the angular NABLA2U block (another CAS or by hand; on the order of a
     reader-day);
   - a test of 𝔗₀ (m2).
3. **Provenance.** Fix bind.py (m3) and record the code md5s (an hour).
4. **The statement.** A PROVED label needs the computation stated in the paper as a certified lemma with its numbers and
   reviewed. With the paper concluded at its merged text, that is now open work.

Tightening (larger K or smaller w) is not needed:

- η₀ ≤ 3.02·10⁻²⁷ (computed) sits 8.8 decades below η₀^♯ = 2.1·10⁻¹⁸ (FLOAT, S-DATA §1.6).
- η₀^♯ moves with K₃ only once 𝔰₁/(4c_𝔰^η) falls below the 𝔯 term. The largest fall I found in the record, read before
  the stop (R-SCOPE-W M2, 𝔰₁ up to about 5,040 times smaller), is about 3.7 decades.
- If it were ever wanted, diag3 and diag4 show that raising K towards 26, with the seed remainder held near 1e-31
  relative, would cut the remainder-dominated enclosures by many decades at a few times the 80 CPU-s of b3.

## Files

- This review: S/reader/reviews/R-WP-DN0.md.
- **No fixed copy of the report and no fixed code were made.**
- Work files, all under S/rwpdn0/: NOTES.md; repro/ (a copy of the code, md5-checked against code.md5;
  repro/out/seed_selftest.log); broken/ (four broken seed.py copies, runall.sh, runall.log); regen/ (a prepared,
  never-run table regeneration); scripts/maxq.py; myrun.sh.
