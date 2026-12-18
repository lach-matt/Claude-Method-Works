# Second reading, batch E: RR08 and RR13

Brief: S/fullread/BRIEF-RR2.md, md5 aa9d85e75675496d48db9b5e0c1b4ddc. Started 06:37 UTC, written 06:55 UTC,
18 December 2026. Chapter files read as the referees read them: 23-s04-compactified.md (Ch 14) md5
498bf0726d3a50379d0ffb38d01b3489, 28-s09-forward.md (Ch 19) md5 745e5d3b1ba705eb2fbbaf8b89d56265. Line numbers below
are in the unpatched files unless marked "patched".

| Unit | Verdict | patches.final.json |
|---|---|---|
| RR08 | CONFIRMED WITH CHANGES | the referee's seven patches unchanged, plus one of mine (RR08-r2-1, an n) |
| RR13 | CONFIRMED | byte-identical to patches.json |

## RR08 (Ch 14, file 23-s04-compactified.md)

### RR08-M1: lem:ii-a1-4-2 is false as stated. CONFIRMED, grade M, repair correct and complete.

The statement (23:1965-1970) puts K_1, supp φ_0 and supp φ_E inside U and asks b_0 to be elliptic on U′, but nothing
puts b_ε, hence b_0, inside K_1. Neither does lem:ii-a1-4-1 (ii): it carries ǎ_ε = z_ε b_ε with ǎ_ε supported in K_1
(hypothesis (i)), which constrains b_ε only where z_ε ≠ 0. The proof's parametrix step (23:1985) needs
"φ_0 = 1 on supp b" to make qbφ_0 = χ̃a exact, and without it the step fails. The lemma is a stated result that is
false, so the grade is M even though, as below, no later result is hurt.

The referee's counterexample has a gap. It takes K_E^* to meet the bicharacteristic only in the past of α. But the
lemma only asserts that some closed K_E^* missing Γ exists, and that set may contain points to the future of α. With
the referee's order 𝗌 = s_0 + t, the estimate then holds by backward propagation (prop:ii-a1-5-3 with ς = −1,
𝖧𝗌 = 1 ≥ 0 read backwards). Also, their u = χ_η(t)v(x) has Eu ∉ H^𝗌 at forward points. A counterexample that closes
this gap:
- take degenerate data that meet every hypothesis: ǎ_ε = e_ε = z_ε = 0, K_1 = ∅, φ_0 = 0, φ_E = 0, and any b_ε elliptic
  of order 𝗌′;
- take L = D_t near a ray, with 𝗌 = s_0 − t², so that α is a strict maximum of 𝗌 along the line;
- given any closed K_E^* missing α, take η so small that the segment |t| < η lies in a neighbourhood of α which
  WF′(E) misses;
- take u = χ(t)v(x), where χ ∈ C_c^∞((−η, η)) equals 1 on [−η/2, η/2] and v ∈ H^(s_0−η²/8) ∖ H^(s_0) microlocally on
  the ray.

Then every term on the right of eq:ii-a1-4-5 is finite:
- GLu = G(D_tχ)v lies in H^𝗌, as 𝗌 ≤ s_0 − η²/4 on supp χ′;
- Eu is smooth;
- Gu lies in H^(𝗌−τ) for τ = 1 and η < 1.

But Bu ∉ H^(s_0) for B elliptic at α. So the M stands on a sound counterexample.

The repair is correct. The added clause "with b_ε supported in K_1 for every ε" gives supp b_0 ⊂ K_1, because b_ε → b_0
pointwise and K_1 is closed. Near fibre infinity the proof then has
U′_j ⊂ supp b_0^((j)) ⊂ K_1 ⊂ {φ_0 = 1}°. The parametrix of thm:ii-a1-3-1 (23:1779-1796) uses χ̃ only near fibre
infinity, inside the set where the symbol is invertible (here U′_j), so the patched chain
"φ_0 = 1 near K_1 ⊃ supp b ⊃ U′_j ⊃ supp χ̃" (patched 23:1987) is what the step needs.

The referee claimed that the added hypothesis affects no later use, but checked only one line, in "Ch 25" (file
25-s06, which is Ch 16). I tested the claim at every use of the lemma, found by searching all chapters for
lem:ii-a1-4-2 and lem:ii-d-2-2. The claim holds at every use.

| Site | Use | Added clause holds because |
|---|---|---|
| 23:2202 (Ch 14) | prop:ii-a1-5-3, Conclusion | 23:2138: "ǎ_ε, b_ε and b_(e,ε) are supported in the closed set K_1" |
| 23:2267-2271 (Ch 14) | perturbation in thm:ii-a1-5-4 | the primed b_ε are supported in the primed box, and φ_0 = 1 near the box with 2δ, 2δ_1, which contains it (23:2217-2220) |
| 23:2277 (Ch 14) | the index paragraph | indices only |
| 25:14, 25:194, 25:272, 25:279-280 (Ch 16) | descriptive, or the order bookkeeping of the iteration | no new hypothesis enters |
| 25:189 (Ch 16) | lem:ii-d-2-2 = lem:ii-a1-4-2 with lem:ii-d-2-1/2-3 for lem:ii-a1-4-1 | lem:ii-d-2-3 itself requires b_ε, b′_(j,ε), e_(i,ε) and f_ε "all supported in K_1", with φ_0 = 1 near K_1 (25:202-204). So every application of lem:ii-d-2-2 already meets the clause |
| 25:311, 345, 436, 560 (Ch 16) | the radial-point propositions (pattern of sec:ii-d-3, b_ε := ρ^(−s)φ_εΨQ_ε^(1/2)) | through lem:ii-d-2-3, as above |
| 25:719, 25:805-806 (Ch 16) | half steps; step (1a) at the trapped set (b_ε := ρ^(−𝗍)φ_εΨ_(ε′)Q′_ε^(1/2), φ_0 = 1 near supp Ψ_(ε′)) | through lem:ii-d-2-3; supp b_ε ⊂ supp Ψ_(ε′) |
| 26:595, 636, 640, 660 (Ch 17) | prop:ii-e-3-2 | through lem:ii-d-2-3 and the pattern |
| 71:1106, 71:1128 (Ch 49) | (D5), explicit constants | indices and orders only |

No other chapter cites either lemma. The restatement at 25:189 ("Its hypotheses include the localisers ...") does not
repeat the new clause, but it says "include", and lem:ii-d-2-3 imposes the clause anyway, so no patch is needed there.

### RR08-m1: Step 1 shows the [L, Φ]u part bounded uniformly in t, not convergent. CONFIRMED, grade m, patch correct.

At 23:1923-1926 the text proves a uniform bound but needs convergence. prop:ii-a1-2-4 (e) bounds such expressions
multilinearly in the symbol norms. Applied to T_t − I = Op(τ_t − 1) and (T_t − I)L, it bounds the differences by
‖τ_t − 1‖ in S̃^δ, and that norm tends to 0 by the proof of lem:ii-a1-2-3 (b) (23:1622). Weak convergence would also
suffice for the pairing, so this is m, not M. The bare "(e)" in the patch refers to the prop:ii-a1-2-4 (e) cited one
line earlier, which is unambiguous.

### RR08-m2: the stationary-point sentence at 23:2249-2250 does not cover α ∈ Ell(E) ∩ Char(L) with 𝖧(α) = 0. CONFIRMED, grade m, patch correct.

prop:ii-a1-5-3 needs an injective curve with 𝖧_f ≠ 0. At a stationary α already in Ell(E), the text's reason ("would
never reach it") does not apply. The patch treats that case by the elliptic estimate lem:ii-a-8-4 (c) with A = E:
WF′(B_α) ⊂ Ell(E), with Eχ = E and B_αχ = B_α. That holds in the strong sense, through B_α = QE + R from (b).

### n findings

- **RR08-n1 (23:1997): CONFIRMED.** δ_0 is given data in (0, 1/4], not chosen. As κ < 1/4,
  𝗌_j − 1/2 + δ_0 ≤ 𝗌_(j−1) holds anyway. The referee's grid (check c3 (2a)) shows pairs that are admissible but break
  the printed "δ_0 ≤ 1/4 − κ". The patch changes nothing else.
- **RR08-n2 (23:2593): CONFIRMED.** The proof has already replaced u by χu, so the inequality is true. The patch states
  this and gives the right reason, lem:ii-a-8-4 (a) for multiplication by χ with k = 0, after eq:ii-a-8-1. Nothing
  else changes.
- **RR08-n3 (23:2198): CONFIRMED.** δ_0 := δ reuses δ, the size of the box, as the loss in order. The patch separates
  the two meanings. Nothing else changes.

### My own findings in RR08

- **RR08-r2-1, grade n, patched.** The perturbation paragraph of thm:ii-a1-5-4 (23:2267-2268) sends every
  α_i ∈ Char(L) to prop:ii-a1-5-3. After RR08-m2, the α_i in Char(L) ∩ Ell(E) are handled by the elliptic estimate,
  which needs the curve argument for none of them. The paragraph should say that their bound does not involve L and so
  serves for L′ unchanged. Before RR08-m2 this was the same gap as m2, seen from the perturbation side. One sentence
  closes it.
- **Note, no patch.** The referee's text says "Ch 25" where it means Ch 16 (file 25-s06). This is a slip in the
  referee's file, not in the paper.

No M or m was found within twenty lines of the M1, m1 or m2 sites. None was found in the statements those findings
cite either: lem:ii-a1-4-1, thm:ii-a1-3-1, lem:ii-a1-2-3, prop:ii-a1-2-4 (a), (b), (d) and (e), lem:ii-a-8-4 (a)-(c),
prop:ii-a1-5-3 and its localiser paragraph.

## RR13 (Ch 19, file 28-s09-forward.md)

### RR13-m1: the bound max(τ_−^(Im σ), τ_1^(−γ_+)) at 28:233-236 does not decay on Im σ = γ → ∞. CONFIRMED, grade m, patch correct.

The printed bound is true, but it is too weak for the contour shift at 28:250-251, which needs (τ_−/τ)^γ → 0. The
sharp bound τ^(Im σ) ≤ (τ_−/τ_1)^(max(γ_+,0)) τ_−^(Im σ) holds on supp ⊂ [τ_1, τ_−]:
- for Im σ ≥ 0 because τ_−/τ_1 ≥ 1;
- for −γ_+ ≤ Im σ < 0 because τ^(Im σ) ≤ τ_1^(Im σ) = (τ_−/τ_1)^(−Im σ) τ_−^(Im σ).

The constant is uniform in σ, so the patched display gives C(τ_−/τ)^γ. The result (supp u ⊂ {τ ≤ τ_−}) stands, which
makes this m.

### RR13-m2: for m < 0 the decomposition v = Σ V^α v_α widens the τ-support, so eq:ii-f-6-7 does not hold with τ_1, τ_2 as printed. CONFIRMED, grade m, patches correct.

The three-part patch states eq:ii-f-6-7 for m ≥ 0. For m < 0 it gives the version with τ_1/λ, λτ_2 and C_λ, for every
λ > 1, and carries that into lem:ii-f-6-4. There F has order m − 1, so the λ-version is needed for m ≤ 0, which is
what patched 28:307 says. The resulting support {t_* ≥ T/λ} for every λ > 1 intersects to {t_* ≥ T}, so the lemma
holds as stated. Its uses (28:333, with m = s″; 28:345; 28:469) are unaffected.

A residue, grade n, not patched: the strip bound for W at 28:296-298 (patched) also uses eq:ii-f-6-7 at order m, so
for m < 0 it should read (λτ_2)^(Im σ). Over the bounded strip that factor is still "bounded above and below", so no
conclusion changes and a reader supplies it.

### RR13-m3: the existence clause of prop:ii-f-7-4 at 28:487 asks u to live on {τ_0⁻¹ ≤ t_*} and vanish near t_* = τ_0⁻¹. CONFIRMED, grade m, patch correct.

Read literally, the clause is not what is proved. The proof and every use (the iteration at 28:659-662 and 28:670)
use the version with support in {t_* ≥ τ_0⁻¹} on a larger domain. The patched domain {τ_1⁻¹ < t_*} is admissible,
since τ_1 < T_+⁻¹ and τ_0⁻¹ > τ_1⁻¹. As no use relies on the printed form, m is right.

### RR13-m4: f_2 at 28:552 drops (1 − χ_(t_*)) f_1. CONFIRMED, grade m, patch correct.

P_+ u_mid = P_+(χ u_aux) = χ f_1 + [P_+, χ] u_aux on the region where P_+ u_aux = f_1, so
f_2 = (1 − χ) f_1 − [P_+, χ] u_aux. The support and norm claims made for f_2 just after hold for the corrected
expression, because (1 − χ) f_1 is supported where the next step needs it and is bounded by the same norm of f_1.

### RR13-m5: the causality argument at 28:633 for P^ε_+ quotes lem:ii-f-7-2 (c), which is about P_+, and χ_0 at 28:600 has no bound. CONFIRMED, grade m, patches correct.

The principal symbol of P^ε_+ is the dual metric G_θ = θḠ + (1 − θ)G_0, with θ = 1 − (1 − χ)(1 − χ_0(τ/ε)). Then
G_θ(dt_*) = (1 − θ)G_0(dt_*) ≤ 0 needs 1 − θ ≥ 0, which is 0 ≤ χ_0 ≤ 1, and that is what the l.600 patch adds. Where
1 − θ ≠ 0, R ≥ 1, so r ≥ T_+ and G_0(dt_*) < 0. The Lorentzian property is the convex combination of lem:ii-f-1-4
(27:283, θ ∈ [0, 1]). The l.600 patch also covers lem:ii-f-7-5's use of P^ε_+ inside P_aux.

A note, no change: "G_θ" is not defined in Ch 19, which writes G_χ in lem:ii-f-7-2 (c) (28:365). The patch's formula
makes the meaning plain and Ch 19 itself cites "the metrics G_θ of lem:ii-f-1-4" at 28:1831, so I left the patch as
it is.

### n findings

- **RR13-n1 (28:152): CONFIRMED.** The rescaled solution needs the factor Λ²; the patch changes nothing else.
- **RR13-n2 (28:154, 28:503): CONFIRMED.** [0, 1]-valued cut-offs are needed for θ ∈ [0, 1] in lem:ii-f-1-4 and for
  "a ∈ [0, 1]" at 28:520. Nothing else changes.
- **RR13-n3 (28:294-295): CONFIRMED.** For γ_+ ≥ 0 the strip is the real line, which is already covered, not empty.
  The patch says so. Nothing else changes.
- **RR13-n4 (28:670): CONFIRMED.** 1 − χ_0(2τ/ε) and the commutator term reach t_* = 2ε⁻¹, so the solution is needed
  beyond it. 4ε⁻¹ suffices and is ≥ τ_0⁻¹. Nothing else changes.

### My own findings in RR13

- **Grade n, not patched:** the strip residue under RR13-m2.

No M or m was found within twenty lines of the five m sites. None was found in the statements they cite either:
eq:ii-f-6-7, lem:ii-f-6-4, thm:std-paley-wiener, def:ii-f-7-1, lem:ii-f-7-2, lem:ii-f-7-3, prop:ii-f-7-4,
lem:ii-f-7-5, lem:ii-f-7-7, lem:ii-f-1-4.

## Checks run, and with what

All jobs ran with the brief's prefix (autogroup, oom_score_adj, ulimit -v 2500000), at nice 19, one at a time, with
OMP/OPENBLAS/MKL_NUM_THREADS=1 and PYTHONDONTWRITEBYTECODE=1, under python3 3.13.18.

### The referees' checks, run and read

**RR08:**
- **c1_operator_identities.py** (sympy, non-commutative algebra and explicit matrices): ALL PASS. It is a real test
  of the operator identities behind m1 and Step 0, and it includes a deliberate failure case with A².
- **c2_symbol_identities.py:** ALL PASS. Items (4h) and (4i) are tautologies and cannot fail; the rest are real.
- **c3_margins_and_indices.py** (exact fractions): ALL PASS. Item (2a) is real evidence for n1.
- None of the four scripts tests M1 itself. M1 is a logical counterexample that cannot be computed, and I give a
  corrected one above.

**RR13:**
- **check_pw_bound.py** (mpmath, 30 digits): 0 failures. A real test for m1: the printed bound times τ^(−γ) grows to
  about 2·10^27 at γ = 40, while the sharp bound decays like (τ_−/τ)^γ.
- **check_identities.py** (sympy): 0 failures.
  - The generic symbolic identities are real.
  - Its "explicit example" line is a tautology and cannot fail.
  - Two items are mislabelled: "m3" is m4 and "n4" is m5.
  - It does not test θ ∈ [0, 1], the point of m5; it tests only the identity for θ.
- **check_seeley.py** (python-flint arb): 0 failures, c_Σ = sinh(π/2).
- **check_algebra.py:** 0 failures. Its Neumann-series item is for orientation only.

### The patch generators

- I copied c4_make_patches.py and make_patches.py to R2-E/regen and ran them there, because in place they write into
  the referees' directories.
- Their output is byte-identical to the referees' patches.json: RR08 md5 3a0cb91e753ca8c5f89c95b8442a9eca, RR13 md5
  2e47be68d8b128fbde2c687b88968787.

### My own patch checks

R2-E/checks/apply_check.py applies a unit's final set, in order, to a copy of the chapters. For each patch it checks
that:
- the old text occurs exactly once, both in the pristine file and at the moment of application;
- no patch touches another patch's new text;
- every line of the patched file that the new text occupies is at most 120 characters;
- the new text matches no code or file-name pattern (file extensions, backticks, call syntax, keywords, library
  names);
- every [[kind:key]] in the new text resolves to a label defined in the patched chapters.

R2-E/checks/build_final.py builds the final sets. Results:
- RR08: 8 of 8 patches clean, longest occupied line 115 characters.
- RR13: 13 of 13 patches clean, longest occupied line 118 characters.

### assemble.py --check and lint.py --chapters

These ran on three copies of P/ (assemble.py, lint.py, OUTLINE.md, STYLE.md, chapters/) under R2-E/tmp/: base (no
patches), RR08 (its final set) and RR13 (its final set). Never on P, and plain assemble.py was never run.

| Copy | assemble.py --check | lint.py --chapters |
|---|---|---|
| base | "labels 5511, computations cited 0, problems 0" | "62 file(s), 5511 label(s) defined, 0 hit(s)" |
| RR08 | same | same |
| RR13 | same | same |

All exits were 0. P's two chapter files still have the md5s given at the top.

## Files

- S/fullread/RR08/patches.final.json: the referee's seven patches as they are, plus RR08-r2-1.
- S/fullread/RR13/patches.final.json: a byte copy of the referee's patches.json.
- R2-E/checks/, R2-E/regen/, R2-E/tmp/, R2-E/work/: the scripts and copies named above.
