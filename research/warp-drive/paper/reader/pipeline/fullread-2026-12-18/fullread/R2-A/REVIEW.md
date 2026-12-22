# R2-A: second reading of RR39 and RR47

Brief: BRIEF-RR2.md (md5 aa9d85e7). Batch A, units RR39 and RR47.
Started Fri Dec 18 06:03 UTC 2026; written Fri Dec 18 06:17 UTC 2026.

## Verdicts

| Unit | Verdict | Findings |
|---|---|---|
| RR39 | **CONFIRMED** | m1 CONFIRMED (m); n1 CONFIRMED (n) |
| RR47 | **CONFIRMED WITH CHANGES** | m1 CONFIRMED (m); n1 CONFIRMED (n), patch corrected; n2 CONFIRMED (n) |

- My own findings: none graded M, m or n in either unit.
- What changed in RR47's patch set:
  - n1's new text also cites the lemma that puts region III's points on Σ_τ0 at R < R_*.
  - Each entry's file is given as the bare chapter file name, without the "chapters/" prefix.

## Files

All files are unchanged since the referees read them (same md5s as in their FINDINGS).

| File | md5 | Read |
|---|---|---|
| chapters/71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c | 265–420, 880–1065, 1318–1350, 2022–2036, 2066–2076, and the lines of every use of lem:ec-closed-forms and δ_ι |
| chapters/83-localised-data.md | 68354adc351ffbe441295f0a5c702c6d | 1–420, 6884–6960, 7173–7182, 7268–7276, 7326–7400, 7502–7515, 7555–7580, 7590–7610, 7792–7805 |
| chapters/35-s16-iota-plus.md | bfd248965b938c68023768592a952d6c | 345–362, 1110–1150, 1179–1200, 1240–1330 |
| chapters/81-class-system.md | 71e1dd94224011717ea238b377a534eb | 1146–1170, 2337–2360, 2488–2536 |
| chapters/80-two-dusts.md | e5151c0c2863857cf900e2a2768a0e59 | 325–400 |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | line rules |
| assemble.py, lint.py | d959d1a0…, 1700b950… | read, then run only on temporary copies |

**Tools.**
- Python 3.13.18 and Fractions, for exact rationals.
- sympy 1.14.0.
- mpmath 1.3.0 and python-flint 0.9.0, which the referees' scripts use.
- Every job ran at nice 19, one at a time, under the limits the brief sets.

**Earlier work reused.** The second reader stopped on 2026-12-13 had left one script,
R2-A/checks/rr39_brackets_all.py. I read it, ran it and reused it.

---

## RR39 (Ch 49, 71-explicit-constants.md 1–1845): CONFIRMED

### RR39-m1 (m), 71:305 — CONFIRMED

**The finding is right.**
- **Statement and proof.**
  - The statement (e) admits any δ_ι > 0, calling it "the small number δ of Step 5" (71:305).
  - The proof sets s := min(½, 2 − Re ϰ) − δ_ι (71:347).
  - It reduces ⌈max(0, −s)⌉ to ⌈max(0, Re ϰ − 2 + δ_ι)⌉ only "for δ_ι < ½" (71:353).
- **Nothing in the cited theorem bounds δ.**
  - Step 5 says only "Choose δ > 0" (35:1311).
  - An admissible pair needs only s < 2 − Re ϰ (35:349–351), which sets no lower bound on s.
  - So "small" fixes nothing.
- **What happens for δ_ι > ½.**
  - Where Re ϰ < 3/2, max(0, −s) = δ_ι − ½ > 0.
  - Where moreover Re ϰ < 2 − δ_ι, the printed eq:ec-iota-loss is smaller than the proof's loss by ⌈δ_ι − ½⌉ ≥ 1.
  - My check confirms this, and confirms that the formula is never larger than the proof's loss.

**The grade m stands.**
- Read literally, (e) claims more than its proof gives, for δ_ι > ½. That is the RR brief's wording for an M.
- I keep m for four reasons:
  - the proof states the restriction itself, at 71:353;
  - the statement calls δ_ι small;
  - one parameter range closes the gap;
  - no use reaches the range where the formula fails.

**Every use was checked.**
- **71:310–315 and (f).** These assume δ_ι < 3.5 − ℓ_I < ½.
- **lem:ec-round-loss (b), 71:1335–1345.**
  - Re ϰ_0 ≥ λ_♯ = 3/2 + (1 − e_Υ)γ_Υ > 3/2 (36:625), and Re ϰ_0 < 2 − δ_ι, so δ_ι < ½ in general.
  - The referee's bound δ_ι < 0.4901 is this inequality evaluated at e_Υ = γ_Υ = 1/100.
  - The bound there is also a lower bound, so an understated loss could not hurt it.
- **The window lemma, 71:2029–2032 and 71:2073.**
  - The window lemma uses the formula on λ_♯ ≤ Re ϰ < 2.
  - In that range Re ϰ > 3/2, where the formula agrees with the proof for every δ_ι > 0 (my check).
  - Its bound d^max_ι ≤ 12 also assumes δ_ι < 3.5 − ℓ_I.
- **71:2564, 2574, 2632, 2661, 2686 and 4804.** All assume δ_ι < 3.5 − ℓ_I.
- No other chapter cites (e) or eq:ec-iota-loss.

**The repair is correct and complete.**
- The new text is "with δ_ι ∈ (0, ½) the small number δ of Step 5".
- It weakens nothing a later use relies on, since every use has δ_ι < ½.
- The formula also holds at δ_ι = ½, so (0, ½] would do; (0, ½) is enough.

### RR39-n1 (n), 71:1039, 1041, 1052 — CONFIRMED

**The exact counts, redone by hand.**
- The chart dimension is n = 5, fixed by 2L′ = 𝔢(6T + 7) at 71:796. 𝔢(x) is the least even integer above x (71:570).
- **(d).**
  - K(T, 2T + 2) = 6T + 11 + 𝔢(9T + 13).
  - At T = 100, 913 is odd, so K = 1,525.
  - Adding J_C − 1 and 2(J_R − 1) gives 1,525 + 702 + 1,204 = 3,431, against 34·100 + 32 = 3,432.
- **(e).** 39T + 7 + 𝔢(19T + 7) = 5,815 at T = 100, against 58·100 + 16 = 5,816.
- Both linear bounds are attained exactly at odd T. My check confirms this at T = 99, 100, 101 and 102.

**The bracket convention.**
- 71:988 says the bracketed integers are the values for T = 100.
- In lines 1–1845 there are 54 brackets, each after a linear form, and only these three differ from the form's value at
  T = 100.
- The referee's script only matches "aT + b [n]" on one line, so I also ran the broader script, which follows forms
  across line breaks and forms with a minus.

**The patch changes nothing else.**
- "≤ M + 1" still holds with 3,432, since M + 1 = 200T + 99 (71:956).
- No chapter quotes 3,431 or 5,815.

### Own look, RR39

I found nothing to grade. These were checked and found right:
- **lem:ec-closed-forms, around the m1 site (71:285–325).**
  - (a)–(d): ½(−1 + ϑ_in) + 7/2 = ϑ_in/2 + 3; 𝗋_in − 𝗋_out = (ϑ_in/2 + 5/2 + ε/2 − β_scf)_+; ℓ̃ = 0 for s_c ≥ 0;
    ℓ_tf = ℓ + ℓ̃.
  - (e): the case analysis, including 2 − δ_ι ≤ Re ϰ < 2, and that 12 is attained at Re ϰ = 2.
  - (g)(1): the larger of l₀ and n_I + (1 + n_ι + 2⌊B⌋) + n_I.
  - (h): the max reduces to β_K + 1, since β_ι + 1 − β_scf ≤ 0 < β_K + 1.
- **The end of lem:ec-theta-in.** The common kernel of two maps from a 15-dimensional fibre to a 5-dimensional one has
  dimension at least 5.
- **The cited m(s).** It is m(s) = 2 + ⌈max(0, −s)⌉ + j (35:1147), with j = ⌈½ − s⌉ because s − ½ ∉ ℤ.
- **The step count.** At most ⌈ℓ_I − Re ϰ⌉ + 2 steps (35:1319–1320).
- **The choice of δ.** Keeping s − ½ ∉ ℤ may force a different δ at some ϰ. This is harmless, since every bound in (e)
  and (f) holds for every δ_ι in the range.

---

## RR47 (Ch 53, 83-localised-data.md 1–1694): CONFIRMED WITH CHANGES

### RR47-m1 (m), 83:178–179 — CONFIRMED

**The finding is right.**
- **What (b) asks.** It asks each further phase to be an eikonal, smooth with nonzero differential, on a neighbourhood of
  "the part of Σ′ ∪ Σ_τ0 with R ≤ 6".
- **What the proof of (c) needs.**
  - It applies thm:class-stability on Ω_L (83:290).
  - That theorem's (H1) asks every ů_A to be smooth with dů_A ≠ 0 on all of Ω (81:1152).
  - It also asks for a class solution on a neighbourhood of Ω (81:1150).
- **Why "once δ1 is small" falls short.**
  - Ω_L contains the lens (83:279–281, 83:333).
  - The lens's τ-depth reaches 0.0011596 (83:170–171, 83:7591), whatever δ1 is.
  - So the proof's "by (b), once δ1 is small" (83:299–301) does not cover the interior of the lens.
- **A caustic there is not excluded.** An eikonal smooth near Σ′ and near Σ_τ0 need not be defined, or free of
  caustics, between them.

**The grade m stands,** for the same reasons as RR39-m1.
- By the letter of the RR definitions this could be an M: (c) applies a theorem outside (H1) for data that (b) admits.
- I keep m because:
  - the repair is a phrase in a hypothesis;
  - the class corollary already asks for "eikonals of ů without caustics on Ω₂" (81:2500);
  - no statement of the paper uses further families with only the weaker property. The uses are 83:23, 83:352–353,
    83:7351 and 90:217, and none mentions the phases' domain.

**The repair is correct and complete.**
- Let K be the set of points with R ≤ 6 between Σ′ and Σ_τ0, both included. K is compact.
- Ω_L ⊂ {R ≤ 6} (83:290–295), and Ω_L lies within τ-distance δ1 of K.
- So a neighbourhood of K contains Ω_L, and a neighbourhood of Ω_L, once δ1 is small.
- The sentence of the proof at 83:299–301 is then right as it stands.

### RR47-n1 (n), 83:48–49 — CONFIRMED, patch corrected

**The finding is right.**
- lem:bg-reduction (e) gives ψ = ψ_III and μ = μ3 only on {u ≥ u2} ∩ ℛ, with ℛ = {v < 3} (83:6884, 83:6909).
- On the other side of v = 3, (S1) gives μ_v = −(2/3)𝒜e^(−2σ)R_u (83:7368), with R_u < 0 (83:7371). So μ_v > 0 wherever
  𝒜 > 0.
- Region III, defined at line 48 as {u ≥ u2}, is not limited to v < 3.
- No use of μ3 or ψ_III leaves ℛ. I checked every line of the chapter that uses either:
  - 83:53–54 defines μ0 := μ3 and l5;
  - 83:1820 is on 𝒞_in = {v = 0};
  - 83:58–68 and 6819–6842 are on Σ_τ0, where region III lies in ℛ;
  - 83:6909–7342 is the background section, which works on ℛ from lem:bg-reduction on.
- No other chapter uses either symbol, apart from Appendix B's tables, whose enclosures come from the rays of ℛ.

**The grade.**
- n is reasonable.
- The sentence is a false statement of fact, so the R2 brief's "wrong as written" could make it m. No conclusion
  changes either way.

**The correction to the patch.**
- The referee's new text supports "which contains its points on Σ_τ0" by lem:bg-reduction (f) alone.
- (f) covers only R ≤ R_*. That region III has no point of Σ_τ0 with R ≥ R_* is lem:margins-region-one (c)
  (83:7569–7570). prop:bg-region-three-end makes the same two-step argument (83:7269–7270).
- patches.final.json adds that reference and rewraps the three new lines (83, 93 and 101 characters).

### RR47-n2 (n), 83:150–151 — CONFIRMED

- **The claim at issue.** "Hyperbolic exactly where N_κ < 0" includes a claim at N_κ = 0. There κ = 0, and the
  symmetrizer of thm:std-racz-hyperbolic has κ in its denominators (83:234), so the cited theorem says nothing there.
- **The case occurs.** N_κ = 0 at a point of each of the two intervals beside the band (thm:margins-hyperbolic,
  83:7797–7801).
- **The patch.**
  - It keeps "hyperbolic where N_κ < 0" (κ > 0 and K^l_l < 0 by 83:102–105).
  - It replaces the rest by "not hyperbolic where N_κ > 0". This is the argument at the start of sec:margins
    (83:7373–7389), with κ < 0 and K^l_l < 0.
  - It changes nothing else.

### Own look, RR47

I found nothing to grade. These were checked and found right, in 83:158–199 and in the statements the findings cite:
- **(a)'s margins.** They agree with thm:margins-hyperbolic (a) and thm:bg-margins (c).
- **The domain-of-influence argument in (b).**
  - The part of Ω_* with R ≥ R3 is {R ≥ max(R3, R′ − max(0, ϑ_c − ϑ)/c_*)}.
  - The conormal dϑ + c_* dt meets the condition with c = c_*.
  - The choice of R′, ϑ_c and R_b gives the stated cone.
- **(c)'s edge cases.**
  - The edge cases α ≤ 3.3 × 10⁻⁴ and β ≥ π/2 − 3.3 × 10⁻⁴, against lem:loc-lens-dependence, are vacuous.
  - The summary's choice α := max(0, ϑ1 − d), β := min(π/2, π/2 − ϑ1 + d) meets (c)'s conditions α < π/2, β > 0.
- **The causal-cone bound at 83:311–312, redone.** (1 + x)((2 − qf)x − qf) = (2 − qf)x² + 2(1 − qf)x − qf. Its roots are
  −1 and qf/(2 − qf), and qf/(2 − qf) < 1 exactly when qf < 1.
- **S_in.** It lies in R ∈ [3.8253 − η, 5.3724 + 0.0012 + η] ⊂ (3.7, 5.5).
- **(b)'s "has a unique solution".** It is stated without qualification. The proof gives uniqueness near ū, and the
  unqualified form follows by the usual continuity argument, so I do not report it.
- **The introduction's wording at 83:19–20** ("except one band …, where no foliation of Σ_τ0 is hyperbolic") is looser
  than prop:loc-band. It changes no meaning, so I do not report it.

---

## Checks

Every script and its output is in R2-A/checks/.

### The referees' scripts, rerun

**RR39: c1–c6 all exit 0**, with the outputs the FINDINGS describe. Outputs: rerun_RR39_*.out.
- **c5 (m1)** asserts both directions: agreement for δ < ½ and disagreement for δ > ½. It would fail if either broke,
  so it is real evidence.
- **c6 (n1)** asserts nothing; it prints the mismatches.
  - Its pattern only matches "aT + b [n]" on one line.
  - rr39_brackets_all.py, left by the stopped reader, follows forms across line breaks and forms with a minus.
  - It finds 54 brackets, all after a linear form, with the same three mismatches. Output: rr39_brackets_all.out.
- **c3** prints the exact counts (3,431 and 5,815 at T = 100) and an empty violation list.

**RR47: all four scripts give output byte-identical to the referee's .out files.** Outputs: rerun_*.out.
- None tests a finding, since the three findings are logical.
- They test the unit's identities: the double-null Ricci and frame formulas, the Bianchi identity, the Rácz round-slice
  formulas, and the setting and lens numbers.
- The numbers are checked in mpmath at 40 digits, not in intervals. The margins are wide and none bears on a finding.
- **One reporting slip.** The hand-back says every script reports ALL OK, but dn_ricci.out has one "MISMATCH" line, for
  √|det g| = 2Ω²V. It comes from sympy not simplifying √(e^(2x)) for complex x. rr47_detg_artifact.py shows the
  difference is exactly 0 for real functions.

### My own scripts

**rr39_m1_n1.py** (exact rationals; ALL OK)
- m1, over 2,547,683 admissible grid points:
  - no disagreement for δ_ι ≤ ½;
  - the printed formula is never above the proof's loss;
  - for δ_ι > ½ it is below the proof's loss by ⌈δ_ι − ½⌉ at every Re ϰ < 2 − δ_ι;
  - no disagreement at Re ϰ ≥ 3/2 for any δ_ι.
- n1: the exact counts of (d) and (e) at T = 99–102, and that the linear bounds are attained exactly at odd T.

**r2a_patchcheck.py**, run on each unit's referee patches and on its final patches. For every patch it checks:
- the old text occurs once in the original file, and once when the patch is applied in order;
- every line the patch changes is at most 120 characters;
- every [[…]] label in the new text resolves;
- the guard's forbidden patterns, file and program names among them, do not occur in the new text.

It then applied all of a unit's patches to a temporary copy of P (chapters, assemble.py, lint.py, OUTLINE.md and
STYLE.md, under R2-A/tmp) and ran assemble.py --check and lint.py --chapters there.
- All four runs: 0 problems and 0 hits, identical to an unpatched copy.
- The temporary copies were removed afterwards.

**rr47_detg_artifact.py** (sympy), described above.

## Final patch sets

**RR39/patches.final.json: the referee's four entries, unchanged.**
- RR39-m1 at 71:305.
- RR39-n1 at 71:1039, 71:1041 and 71:1052.

**RR47/patches.final.json: three entries.**
- RR47-m1 at 83:177–179, as the referee wrote it.
- RR47-n1 at 83:48–49, with the corrected citation.
- RR47-n2 at 83:150–152, as the referee wrote it.
- File names: every entry gives the bare chapter file name. The referee wrote "chapters/83-localised-data.md". RR39 and
  the brief give the name alone, and a tool that joins the field onto the chapters directory would not find the file
  with the prefix.

No REPAIR NEEDED in either unit.
