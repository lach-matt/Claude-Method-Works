RR39 (Ch 49, 71-explicit-constants.md lines 1–1845, md5 d20a4a1cdd862000326dafc2955ba20c). I read every line of the unit. I did not touch the repository.

**Counts:** 0 M, 1 m, 1 n.

- **RR39-m1 (m), line 305.** The closed form for the loss (eq:ec-iota-loss) is only true when δ_ι < ½. The statement doesn't say so, but the proof relies on it at line 353. Step 5 of the cited theorem only chooses "δ > 0". For δ_ι > ½ the stated loss is one less than what the proof gives (for example 21 against 22). Every use in the unit has δ_ι < ½, so no result breaks. Repair: "with δ_ι > 0" becomes "with δ_ι ∈ (0, ½)".
- **RR39-n1 (n), lines 1039, 1041 and 1052.** Brackets that are meant to give values at T = 100 print 3,431 and 5,815. The expressions they follow give 3,432 and 5,816. The printed numbers are the exact counts, not the values of the linear bounds; the bounds themselves are right.

All other computations check out, including every count in the forward calculus and the final loss of 20,180.

**Written to /tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/fullread/RR39/:**
- patches.json: 4 entries. Each old string occurs once, and new lines are at most 120 characters.
- checks/: c1_lb_ind.py, c2_gap_sums.py, c3_fwd_counts.py, c4_misc.py, c5_iota_loss.py, c6_brackets.py. All run and pass.

**FINDINGS.md is not on disk.** The harness refused to let me write a report .md file and told me to put the content in this message, so it is below. Please save it as RR39/FINDINGS.md.

=== FINDINGS.md ===

# RR39 — Ch 49 (explicit constants), lines 1–1845
Brief: BRIEF-RR.md (md5 f7625599).

Times: start Sun Dec 13 08:03:47 UTC 2026, end Sun Dec 13 08:21:20 UTC 2026.

## Files read (md5, lines)

| File | md5 | Lines |
|---|---|---|
| chapters/71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c | 1–1845 in full; also 2811, 3521, 3611, 5614, 5816, 6442, 6663, 6711, to check figures the introduction quotes |
| STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | — |
| 33-s14-constraint-damping.md | 8c40a5e302ab2a442d800e2765028360 | 100–200, 870–898, 4008–4060, 4144ff, 4511ff |
| 32-s13-gauge-potential.md | b45d98ea75680b7a1b484a9bf4fabf87 | 927 |
| 46-s27-nonlinear.md | 35edc8bbf16111bb0d3603cd38e71582 | 1717–1770 |
| 34-s15-linearised.md | 86555dcd5b63c36b3c3266b8c7e14a3d | 85–140, ~800–830 |
| 35-s16-iota-plus.md | bfd248965b938c68023768592a952d6c | 1304–1325 |
| 36-s17-null-infinity.md | d0a0f00b2ac0277e80e68380d2ab373f | 330–400 |
| 20-s01-spectral-bounded.md | 37499aa40d743710c92a3076922886c2 | 125–185 |
| 23-s04-compactified.md | 498bf0726d3a50379d0ffb38d01b3489 | 2563–2620 |
| 24-s05-dynamics.md | abecb1c6d11d31d3ab4355fc1457ef14 | 1245–1310 |
| 28-s09-forward.md | 745e5d3b1ba705eb2fbbaf8b89d56265 | 1194, 1705 |
| 40-s21-parameters.md | 5d16c47e351684da58bfcbf1174e9a54 | 151, 1313–1318 |
| 41-s22-kerr-face.md | 2b7a7be9fae684d7c26199b8c7fbeebf | 140, 234 |

## What was checked by computation

Tools: Python 3.13.18, sympy 1.14.0 (exact rationals), python-flint 0.9.0 (arb at 400 bits), mpmath 1.3.0, Fractions.

- **c1_lb_ind.py — lem:ec-lb-ind.**
  - Rebuilt the polynomial of eq:s14-nl and checked the f_j of eq:s14-f-two.
  - p_1…p_9 agree exactly, and their bounds hold.
  - Remainder ϱ < 0.0017.
  - p₂(40/13) < −54.9, p₂(38/13) > −55.07, the margin of 3.5, and p₂′ > 0.69 all hold.
  - The root (ι−2)/h lies in (38/13, 40/13) at h = 10⁻⁶, 10⁻⁸ and 10⁻¹⁰, and tends to 40/13.
- **c2_gap_sums.py — prop:gap-sums and lem:ec-gauge-gap.**
  - The enclosures of 𝔡₀, 𝔡₁, δ₂, δ′₁, w₂ and B₂ hold.
  - The y/𝔡₁ table holds.
  - Least positive s−k = 5.0191362e-8, found by brute force; the next value is 1.3888859e-7.
  - All 18 gauge-gap rows hold.
  - 𝔡_ℳ = 2.92425806e-10 lies inside the stated interval.
  - The script prints "ceiling not decided" for the three triples with y = 0. That is an artefact of the script (it takes n = 0 there), not a fault in the text.
- **c3_fwd_counts.py — the forward calculus.** For T = 1…400: all counts and bounds of prop:fwd-calculus (a)–(f) and lem:ii-a-8-5 (b). Also lem:fwd-box, lem:fwd-tame, thm:fwd-loss (20,180) and rem:fwd-sharpness (15,858 and 15,934).
- **c4_misc.py — the remaining numbers.**
  - s_C = 499995.1171875 and Λ_tf < 1.0111e-4.
  - prop:ec-rounds: R > 4.6775e19.
  - lem:ec-lb-rounds, thm:ec-lb-proved and cor:ec-lb-delta.
  - rem:ec-lb-conditions and rem:ec-lb-unbounded.
  - thm:loss-d (ii) and prop:ec-delta-cap (2¹⁹⁶ > 10⁵⁹).
  - lem:ec-lb-gauge (b)–(d) on a grid of z with arb.
  - The thresholds of lem:fwd-orders.
- **c5_iota_loss.py — for RR39-m1.** Compares the proof's loss with eq:ec-iota-loss, and confirms sup d_ι = 12 and l′ = 30.
- **c6_brackets.py — for RR39-n1.** Checks every "aT + b [n]" in lines 1–1845 against its value at T = 100.

**Checked by hand:** every proof step of the unit, and the introduction's quoted figures against the later statements of the chapter (thm:uc-integer, prop:uc-data-order, thm:is-gap, cor:is-lower, thm:tr-transfer, prop:tr-mu-small, thm:tr-flat, prop:tr-flat-lower).

## Counts

| Grade | Count |
|---|---|
| M | 0 |
| m | 1 |
| n | 1 |

## Findings

### RR39-m1 (m) — 71-explicit-constants.md:305

**Text:** "with δ_ι > 0 the small number δ of Step 5 of its proof," followed by eq:ec-iota-loss at line 308.

**What is wrong:** eq:ec-iota-loss is only true for δ_ι < ½. The proof at line 353 says "max(0, −s) = max(0, Re ϰ − 2 + δ_ι) for δ_ι < ½". Step 5 of thm:iii-g1-3-1 (35-s16-iota-plus.md:1311) says only "Choose δ > 0", so "small" sets no bound. For δ_ι > ½ and Re ϰ < 2 − δ_ι, the stated loss is one less than the proof's 6 + ⌈max(0,−s)⌉ + ⌈½−s⌉ + 2⌈ℓ_I − Re ϰ⌉.

**Evidence:** c5_iota_loss.py finds no disagreement for δ_ι < ½ and 3,837 disagreeing grid points for δ_ι in {0.51, 0.7, 0.9}. One example: ℓ_I = 3.01, δ_ι = 0.51, Re ϰ = −3.09 gives 22 from the proof and 21 from the formula.

**Why no result breaks:**
- In (e) second half and (f), δ_ι < 3.5 − ℓ_I < ½.
- lem:ec-round-loss (b) requires λ_♯ ≤ Re ϰ_0 < 2 − δ_ι, which forces δ_ι < 0.4901. It is also a lower bound, so an understated loss could not hurt it.

**Repair (in patches.json):** "with δ_ι > 0 the small number δ of Step 5 of" → "with δ_ι ∈ (0, ½) the small number δ of Step 5 of". The line becomes 120 characters.

### RR39-n1 (n) — 71-explicit-constants.md:1039, 1041, 1052

**Text:**
- line 1039: "= 34T + 32 [3,431]"
- line 1041: "So (d) holds with 34T + 32 [3,431] ≤ M + 1 derivatives."
- line 1052: "≤ 58T + 16 [5,815]."

**What is wrong:** Line 988 says "The integers in brackets are those for T = 100", and every other bracket in the unit is the value of the expression before it at T = 100. Here 34·100 + 32 = 3,432 and 58·100 + 16 = 5,816. The printed 3,431 and 5,815 are the exact counts; the linear bounds are only attained at odd T. No conclusion changes: at T = 101 the count in (e) is exactly 5,874.

**Evidence:** c6_brackets.py finds these three as the only mismatches in the unit. c3_fwd_counts.py gives the exact counts of 3,431 and 5,815.

**Repair (three entries in patches.json):** [3,431] → [3,432] at lines 1039 and 1041, and [5,815] → [5,816] at line 1052.

## Hardest steps checked and found right

- **lem:ec-lb-ind:** the nine-coefficient expansion and where the root lies.
- **prop:gap-sums:** the offsets, the 30-triple case analysis, and the least positive value, confirmed by brute force.
- **lem:ec-gauge-gap:** all 18 rows and the value of 𝔡_ℳ.
- **lem:ec-lb-gauge and thm:ec-lb-proved:** g(z), Θ_g and the constants.
- **prop:ec-rounds with lem:ec-level-sum:** the rounds count. Also thm:loss-d and prop:ec-delta-cap.
- **lem:ec-theta-in:** the adjoints for ρ⁻⁵dρdω, p_in, and kernel dimension at least 5.
- **lem:fwd-orders:** the Π exchange, and the conditions of 24-s05:1304–1305.
- **The forward calculus:** all counts for T ≤ 400, lem:fwd-local, lem:fwd-expansion, lem:fwd-box, lem:fwd-tame, and d = 20,180.
- **The introduction's figures:** 7.12778e37, 1.42556e38, 2.99367e39, K < 3.13622e39, 1.2250e27, 2.5725e28, and 2.0517e10/μ(h) with its count.

**Looked at and not reported**, since none changes the meaning:
- rem:ec-point-outside writes "e_Υ = γ_Υ = 1/100 < ¼", where (AP0) asks e_Υ < 1 and γ_Υ < ¼. Both hold.
- lem:fwd-tame (iii)(B) chooses its outgoing orders differently from the incoming ones; either choice gives d̃ = 32.
- The introduction's L_P ≤ 43 is the bound for the class of eq:vii-0-1, which is the one the theorem uses.

**Lines not reached:** none.
