"""R-WPP: builds the fixed copy WPP.fixed.md from notes/reports/WPP.md (c8f71f41).  Every replacement must match exactly
once; every changed passage carries [R-WPP].  usage: python3 fixcopy.py SRC DST"""
import sys, hashlib

src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
assert hashlib.md5(s.encode('utf-8')).hexdigest().startswith('c8f71f41'), 'source is not WPP.md c8f71f41'

E = []
E.append(("""# WPP: the products of level four (P1–P4) and the point functions of M4, in Ball arithmetic on provider inputs
""", """# WPP: the products of level four (P1–P4) and the point functions of M4, in Ball arithmetic on provider inputs

> [R-WPP] Fixed copy by reader R-WPP (2026-12-11) of `notes/reports/WPP.md` (md5 c8f71f41). Every changed passage is
> marked [R-WPP]; the review is `S/reader/reviews/R-WPP.md` and the code fix `S/rwpp/code_fix/wpp.py`.
"""))
E.append(("""     base's label (FLOAT in, FLOAT out).
""", """     base's label (FLOAT in, FLOAT out). [R-WPP] In WPP's `wpp.py` the per-request path (names not kept) can answer a
     cell set with the values of a dropped one that had its address; `S/rwpp/code_fix/wpp.py` fixes it (§2.3). No figure
     here is affected.
"""))
E.append(("""     and the 𝔟 coefficients, which are built here.
""", """     and the 𝔟 coefficients, which are built here. The C_∞'s SCOPE-R lists under M4 enter at N = 4 as the C_P's inside
     𝔞 and 𝔟, built here, and as C_∞^(N−4) in 𝔰_* (rows F9 and A1) [R-WPP].
"""))
E.append(("""in (a) and (b) the evaluator is above the
     text, and (c) is bounded:""", """in (a) and (b) the evaluator is above the
     text, and in (c) it is above the value at the choice by a bounded amount [R-WPP]:"""))
E.append(("""     - (b) 𝔵^ψ as the maximum over the run's (𝔰_♭, θ): 𝔨_A""",
          """     - (b) 𝔵^ψ as the maximum over the run's (𝔰_♭, θ), a value the text admits [R-WPP]:
       𝔨_A"""))
E.append(("""     - (c) 𝔵^ψ_q, whose ratio the record keeps only as its maximum over the run: not measurable per choice, and at
       most 0.0050 to 0.0097 decades on every product it multiplies.""",
          """     - (c) 𝔵^ψ_q, whose ratio the record keeps only as its maximum over the run's grid of (𝔰_♭, θ), of which the
       choice is a point: the evaluator is above the value at the choice, by an amount not measurable per choice and
       at most 0.0050 to 0.0097 decades on every product it multiplies [R-WPP]."""))
E.append(("""   - Projected (estimated): 0.3 to 0.7 CPU hours a case for S_F at K = 200 and 1.1 to 3.6 at K = 800.
""", """   - Projected (estimated): 0.3 to 0.7 CPU hours a case for S_F at K = 200 and 1.1 to 3.6 at K = 800.
     [R-WPP] Scaled by the cells SLAB-G's S_F makes rather than by its refinements, 0.3 to 1.4 CPU hours at K = 800
     (estimated); the store would then hold 0.2 to 0.8 GB, 0.3 to 1.1 GB with its doubling (estimated, §5.3).
"""))
E.append(("""I read 𝔨_B there as max(𝔷, 𝔤₁), the
  form 𝔨_B has at every index after v. lem:tl5-hfaleph-kinds needs only 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B (11861), which this form
  meets, and the evaluator uses it too (`kB` at 2108 in `KKp_` and `KDn_`). This is a reading, not a quotation.
  max(𝔷, 2) would be larger.""", """I read 𝔨_B there as max(𝔷, 𝔤₁), the
  form def:tl5-hfv-constants puts in 𝔎, 𝔎_ϱ and 𝔎₀ (6433); 𝔨_B itself stays max(𝔷, 2) (5770) [R-WPP].
  lem:tl5-hfaleph-kinds takes 𝔨_B as the factor f₂ for H (11861), so it needs 𝔨_B ≥ 𝔤₁, the bound |H| ≤ 𝔤₁|h| (6455,
  7853), besides 1 ≤ 𝔨_B and 𝔷 ≤ 𝔨_B; this form meets all three [R-WPP], and the evaluator uses it too (`kB` at 2108
  in `KKp_` and `KDn_`). This is a reading, not a quotation. max(𝔷, 2) would be larger. [R-WPP] In the four cases the
  dumped 𝔷 is at least 2.83 at every node, so max(𝔷, 𝔤₁) = max(𝔷, 2) = 𝔷 there and the reading decides no value. One
  sentence in def:tl5-hfaleph-constants after 11967 would make it a quotation: "In 𝔎′ and 𝔎^ℵ, 𝔨_B is max(𝔷, 𝔤₁), as
  in def:tl5-hfv-constants.\""""))
E.append(("""  its `Q11` as ℋ_m.
""", """  its `Q11` as ℋ_m. [R-WPP] Every constant formed with the 𝔮's (𝔎^D, 𝔎^D_ϱ, 𝔎^D₀, 𝔎^ℵ, the 𝔤's) is nondecreasing in
  them, with nonnegative coefficients, so forming it with 𝔮^Ξ gives an upper bound of the text's. (a) says so only for
  s_N[𝔤] (10088); a clause at its end would make the substitution a quotation: "and so is every constant formed with
  the 𝔮_(jj′), each being nondecreasing in them."
"""))
E.append(("""The middle coefficient of 𝔰_P⁰ is 0.
""", """The middle coefficient of 𝔰_P⁰ is 0.
  [R-WPP] The proof bounds 𝔰_P⁰ twice, by (C_P⁰, 0, C_(P,0)⁰) (12010) and by (C_P⁰, 0, 𝔎₀) (12013), the second being
  the one its sum uses; the first is built. Both are valid, and only the coefficient of e^(φ/2)Y_s, C_P⁰ in both,
  enters 𝔎^ℵ.
"""))
E.append(("""  stub were 𝔞_o and 𝔞_i (and the coefficients of 𝔟_o and 𝔟_i), and those are built here (row M4).
""", """  stub were 𝔞_o and 𝔞_i (and the coefficients of 𝔟_o and 𝔟_i), and those are built here (row M4).
- **The C_∞'s of M4** [R-WPP]. SCOPE-R's row M4 lists C_∞, C_(∞,ϱ) and C_(∞,0) beside 𝔞_o and 𝔞_i. At N = 4 they
  enter as C_P^v, C_(P,ϱ)^v and C_(P,0)^v inside 𝔞 and 𝔟 (C_P := C_∞^(m_P), 5449; 6433), which are built here, and as
  C_∞^(N−4) in 𝔰_* (5852), which is rows F9 and A1.
"""))
E.append(("""By §2.1 this encloses the output on the cell.
""", """By §2.1 this encloses the output on the cell.
  [R-WPP] Not on the per-request path of WPP's `wpp.py` (lines 283–296, 393–404): it caches each build under id(C) and
  a hash of the ids and keeps neither, so a later cell set given the address of a dropped one is answered with the
  dropped one's values (in R-WPP's test 43 of 60 short-lived cell sets, 1,055 cells with an upper end below the true
  one). `S/rwpp/code_fix/wpp.py` keys on the ids themselves and keeps C in the entry; with it the test finds no wrong
  answer and the selftest is unchanged. The store path keeps C and is unaffected, and no figure of this report used the
  per-request path on more than one cell set.
"""))
E.append(("β₂'s inner range 8 in place of its own", "the constant 7 inside β₂^♮ (5629) read as 8 [R-WPP]"))
E.append(("""the Ball recursion encloses the evaluator's float recursion (levelM_dz 147–162, transcribed);""",
          """the Ball recursion encloses the evaluator's float recursion (levelM_dz 147–162, transcribed; the test asserts containment or a relative deviation within 10⁻¹⁴, and counted strictly no entry of the 60,000 is outside [R-WPP]);"""))
E.append(("""differ by at most 1.7 × 10⁻¹⁴ (𝔠^Mq₁) and 3.0 × 10⁻¹⁶ (𝔠^Mq₂)""",
          """differ by at most 1.7 × 10⁻¹⁴ (𝔠^Mq₁) and 3.0 × 10⁻¹⁶ (𝔠^Mq₂), absolutely, within half an ulp [R-WPP]"""))
E.append(("""largest deviation 9.3 × 10⁻¹⁵ relative;""",
          """largest deviation 9.3 × 10⁻¹⁵ relative (asserted as containment or within 10⁻¹² relative; counted strictly, every value is inside [R-WPP]);"""))
E.append(("""𝔨_A = 𝔨_B = 10⁻³ (< 1) gives 𝔎^ℵ > 𝔎^D at 1,267 of 3,000""",
          """𝔨_A = 𝔨_B = 10⁻³ (< 1) gives 𝔎^ℵ > 𝔎^D at 1,267 of 3,000 (formed by hand through `P1.Kaleph` and `KDf`, as `products` cannot give 𝔨_B < 1 [R-WPP])"""))
E.append(("""The three reading points of §1.2 are of that kind and are stated as readings.
""", """The three reading points of §1.2 are of that kind and are stated as readings.

[R-WPP] Further: 𝔤^l_(ϱ,t), 𝔤_(ϱ,q), 𝔤^l_(ϱ,q) and 𝔤_ϱ^l have no second transcription (T1–T2 check 𝔮^Ξ and 𝔤_(𝒥,s)
exactly, T6 samples 𝔤_ϱ^l, and §4 compares all four with the evaluator); the scalar path of `cA` and `cB` is not
exercised; the per-request cache is asked of one cell set only (§2.3); and T5's controls are formed by hand beside
`products`. No fill in T7 spans more than one chunk: R-WPP's `rw_chunk.py` fills 1,200 cells in chunks of 500, regrows
the arrays and adds 158 children, and every value equals the per-request path exactly.
"""))
E.append(("""  μ. The choice is one point of that grid, so x·R22 is at least x times the ratio at the choice.
""", """  μ. The choice is one point of that grid, so x·R22 is at least x times the ratio at the choice.
- [R-WPP] The text admits it: lem:tl5-hfxi-thresholds (a) (9969–9973) lets 𝔵^ψ be any number in [0, 1) at or above the
  right side of eq:tl5-hfxi-x. What mode R puts in its place is the smallest such value at the choice.
"""))
E.append(("""**(c) 𝔵^ψ_q in the factor (1 − 𝔵^ψ_q)⁻¹. Bounded, not measured.**""",
          """**(c) 𝔵^ψ_q in the factor (1 − 𝔵^ψ_q)⁻¹. The evaluator is above the value at the choice; the size is bounded, not measured. [R-WPP]**"""))
E.append(("""- Attributed to the evaluator if the value at the choice is smaller, which (b) makes likely but does not prove.
""", """- [R-WPP] Attributed to the evaluator, and the sign is certain: R22Q is the maximum of the ratio over the run's grid of
  (𝔰_♭, θ) at the case's μ (levelM_dz 958–967), the grid of (b), and the choice is one of its points, so x·R22Q is at
  least x times the ratio at the choice. The bound above is a bound of the size. The text admits x·R22Q as well
  (lem:tl5-hfxi-thresholds (a), 9969–9973).
"""))
E.append(("""    so WPP's reading is the smaller there.
""", """    so WPP's reading is the smaller there. [R-WPP] Where they move apart the product lies above its chord, so the
    effect has both signs. Measured at the centre of every grid rectangle and x node (R-WPP's `rw_effects.py`), WPP's
    𝔞_o is below the stub's at 50 % of the points at (2, D_A) and 61 % at (2, D*), and 𝔞_i at 25 % and 32 %; the mean
    is lower (−0.20 % for 𝔞_o, −0.06 % and −0.05 % for 𝔞_i) because the lower excursions (to −16 % and −8 %) are
    larger than the higher ones (+1.7 % to +4.4 %).
"""))
E.append(("""    the remaining slack is larger.
""", """    the remaining slack is larger. [R-WPP] Measured on the base cells, WPP's upper end exceeds the stub's corner
    maximum at every rectangle and x node (but 18 of 25,380 for 𝔞_o at (2, D*), where the two are equal), by a median
    of 4.5 % to 5.1 % for 𝔞_o and 8.2 % to 10.3 % for 𝔞_i, and by up to 47 %.
"""))
E.append(("""  Which one wins depends on the leaf. Both are properties of the stub base and of the refinement limits, attributed to
  neither the text nor the evaluator, and both go away with proved per-cell inputs and a converged refinement. This is
  an explanation; it is checked only by the signs and the refinement counts in the table.""",
          """  Which one wins depends on the leaf. [R-WPP] The first is a property of the stub base and goes away with proved
  per-cell inputs. The second is a property of the provider's own enclosure, which takes every input at its own maximum
  over the cell; it stays with proved inputs and shrinks only with the cells. Neither is attributed to the text or the
  evaluator, and neither can put a proved S_F below the text's: with base cells that enclose the true inputs, the
  provider's upper end is above the true 𝔞_o on every cell (§2.1). This is an explanation; it is checked by the signs,
  the refinement counts in the table and R-WPP's measurement above at two cases."""))
E.append(("""refinement at K = 50 hold at larger K. Both are assumptions.""",
          """refinement at K = 50 hold at larger K. Both are assumptions. [R-WPP] The second is doubtful. A build is paid only when
  new cells are asked for (6,614 of 8,442 calls at (2, D_A) were served from the store), and SLAB-G's S_F with its stub
  makes 2.4 to 3.5 cells a refinement at K = 50 (the reference runs above) but 0.83 to 1.33 at K = 800 (SLAB-G §5.1,
  the K = 800 step running S_F alone).
  Scaled by cells instead (WPP's builds per stub cell at K = 50 times SLAB-G's cells at K = 800), the K = 800 step takes
  about 2,700, 1,130, 2,380 and 4,970 CPU s, 0.3 to 1.4 hours (estimated); SLAB-G's table does not separate the S_F
  cells at K = 200. Memory: the store keeps six names × (15 + 15 + 60) doubles, 4.3 kB a cell, in arrays grown by
  doubling and kept while the provider lives. At K = 50's ratio of WPP's cells to the stub's, the K = 800 store holds
  about 43,000 to 187,000 cells, 0.2 to 0.8 GB, 0.3 to 1.1 GB with the doubling (estimated), beside the 290 to 484 MB
  the K = 50 jobs peaked at: under 2.5 GB, with (2, D*) the case to watch.
 """))
E.append(("""   of (c) into a measurement.
""", """   of (c) into a measurement. [R-WPP] The sign is already known (the evaluator is above, §4.4 (c)); the record would
   give the size.
"""))

for old, new in E:
    n = s.count(old)
    assert n == 1, (n, old[:80])
    s = s.replace(old, new)
assert s.count('[R-WPP]') >= len(E)
open(dst, 'w', encoding='utf-8').write(s)
print(len(E), 'edits;', s.count('[R-WPP]'), 'marks;', hashlib.md5(s.encode('utf-8')).hexdigest()[:8])
