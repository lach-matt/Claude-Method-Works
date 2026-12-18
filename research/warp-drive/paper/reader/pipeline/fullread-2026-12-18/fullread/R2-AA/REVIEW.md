# R2-AA — second reading of RR53 (Ch 55, 85-equality-edge.md, lines 1–2160)

**RR53: CONFIRMED WITH CHANGES.**
- Both of the referee's findings stand, and both patches are kept unchanged.
- Three entries are added to patches.final.json:
  - RR53-r2-1 (n), my own finding;
  - RR53-r2-2 (n), the dips value the referee recomputed but did not patch;
  - RR53-x1 (n), the coordinator's added item, with which I agree.
- No M is open.

## What I read and ran

**Hashes.** Read against the md5s the referee recorded. They are unchanged:
- 85-equality-edge.md 8e28ca86409286827f7d17805feda083;
- 84-equality-layer.md f4307748848ad0a5cfe05d050d67b1f3;
- STYLE.md 991a0b238a9ae05b937fe81a2a2d67a4;
- the brief aa9d85e7…, FINDINGS.md a782c0bd…, patches.json b9b41275….

**Read in full.** Lines 1–210 (setting, lem:edge-kappa, lem:edge-kernel, lem:edge-sinv with its proof) and 674–1360
(lem:edge-characteristic through thm:very-edge and rem:edge-very-edge-numbers).

**Read in part.**
- Lines 330–336, 434–444 and 586–598.
- Lines 1974–2052 (prop:edge-dips and its remarks).
- 07-data.md lines 88–96, 184–190, 193 and 198–243.
- 95-standard-results.md lines 634–642.

**Times.** Started 07:48 UTC and ended 08:15 UTC, Fri Dec 18 2026.

**Tools.** Python 3.13.18, sympy 1.14, mpmath 1.3 and python-flint 0.9. Every job ran under the brief's prefix at
nice 19, one at a time.

## Per-finding verdicts

### RR53-m1 (m), lines 848–849 — CONFIRMED, grade m. Patch kept as is.

**The error.** At c_N = 1 the bracket is −(i/λ) s⁻¹ env^(N−1), of size env^(N−1)/|T + i|. The printed size of the
next family, env^(N−1)(λ + 1/κ_(N−2)), gives a relative size λ|T + i| ≥ λT from its λ part, and λT is unbounded as
v ↓ v_s at fixed λ. So "O(λ + 1/κ) relative for every T" does not follow as written. It is a gap that one phrase
closes, so m is the right grade by the referee brief's definition.

**lem:edge-sinv (a) gives the sharper size here (lines 150–187).**
- It holds "for every λ > 0" on (v_s, v_s + x_g], with x_g independent of λ.
- The second half of its proof (177–187) bounds |ρ_g| by ∫ψ′g(v − u)/g(v) du, which contains no λ. That gives
  |ρ_g| ≤ Cκ^(α−1) = Cϵ′ whenever λκ > 1/4, so the bound holds at every T.
- Its hypotheses for g = env^(N−1) are verified in the text itself at 838–841 from (H_N). I rechecked j ≤ 3:
  env^(N+2) is within the range j ≤ N + 2 of (H_N).
- So s⁻¹env^(N−1) = env^(N−1)(κ_(N−1) + i/λ)⁻¹(1 + ρ_g), and |κ_(N−1) + i/λ| = |T + i|/λ.

**The φ_1 term.** s⁻¹(φ_1 g) = φ_1 s⁻¹g − s⁻¹(φ_1′ s⁻¹g).
- For T ≥ 1 the commutator is at most C|s̃_g(v)|⁻¹∫g ≤ C g/(|s̃_g| κ) relative to g/|s̃_g|. This uses three facts:
  κ_g is nonincreasing, so |s̃_g| is smallest at v; lem:edge-kappa (d) for g; and 1/κ ≤ λ there.
- For T ≤ 1, one integration by parts gives O(λ).
- Either way the φ_1 term is env^(N−1)λ/|T + i|·(1 + O(ϵ′ + λ)), and its ratio to the bracket is O(λ).
- The φ_2 term is env^(N−2) after s⁻¹s. Its ratio to the bracket is |T + i|/κ_(N−2) ≤ (2λκ + 1)·2/κ = 4λ + 2/κ, as
  printed.

**The patched sentence is complete.** The ratio is (λ/|T + i| + 1/κ_(N−2))|T + i| ≤ 5λ + 2/κ. The clause
"as |κ_(N−1) + i/λ| = |T + i|/λ" ties the size to the formula displayed at 838.

**The rest of the paragraph.**
- "The commutator with c_N′ is O(λ) relative" is right. The term is s⁻¹(c_N′ env^(N−1)) ≈ c_N′ s⁻¹env^(N−1), which
  is λc_N′ times the bracket.
- The argument is not special to c_N = 1. Since |Ξ| ≥ c_N(1 + T²)^(−1/2) for every c_N (eq:edge-xi, used again at
  1294), the same comparison covers c_N(r0) near 1, the case of rem:edge-carried (1350–1352).

**Model check (r2_m1_sizes.py).** On the edge exp(−1/x) with φ_1 = 1 + x, at λ = 10⁻² and 10⁻³ and T = 0.1 to
10⁴:
- the actual |s⁻¹(φ_1 g)|/bracket is λ(1.00–1.3);
- the printed size against the bracket grows like λT, reaching 100.2 at λ = 10⁻², T = 10⁴;
- the patched size against the bracket stays at λ(1.00–1.02);
- |ρ_g| ≤ 0.11 and falls like κ^(−1/2) = κ^(α−1).

**Downstream uses.** Every use of lem:edge-constraint is in Ch 55; a grep of all chapters finds no use elsewhere.
- Line 263 and 1584 use only (i).
- Line 902 (prop:edge-horizon-value) uses statement (iv), which the patch does not change.
- Line 939 (prop:l-26 step (1)) uses the proof's "lower families of F_ρ" as O((1/κ + λ)|B_s|). There T0 → 0, so
  either form suffices, and the patched form is still true.
- Lines 1294–1296 (thm:very-edge Case 1, T0 > 1, "also where c_N = 1") and 1352 (rem:edge-carried) use exactly the
  large-T, c_N = 1 regime. The patched proof supports them, and nothing is weakened.

### RR53-n1 (n), line 938 — CONFIRMED. Patch kept as is.

Every ê in Ch 55, and which meaning each one has:
- **The eq:edge-sigma meaning:**
  - lines 915–919, where it is defined;
  - thm:very-edge, which declares it at 1278 ("Use σ, Λ, ê of [[eq:edge-sigma]]"), with uses at 1291, 1294–1295, 1303,
    1312, 1315, 1323 and 1325.
- **The prop:l-26 meaning:**
  - prop:l-26 at 934 (in the sentence that defines it at 938), 949, 958 and 965;
  - lem:edge-rho-star at 1202–1204, 1208 and 1213.

At 1208 (R3) the step "|ê| ≤ C(1/κ + λ)Mλ ≪ 𝔱" holds only with the prop:l-26 meaning. The eq:edge-sigma ê carries
λ𝟙_(T0≤1), which is ≫ 𝔱 = c_tδ_*λκ^(α−1)/16. So the parenthetical names the right lemma, and it is needed.

ê_0 (1401–1430, lem:edge-a) is a different, subscripted symbol, defined where it is used. prop:l-26, lem:edge-rho-star
and eq:edge-sigma are cited only inside Ch 55. The ê of other chapters (63-own-data: a Fourier transform; 87: frame
vectors; 34 and 70: a unit covector) is local notation unrelated to these. The patch changes nothing else, and its labels
resolve.

### rem:edge-dips-numbers (line 2047) — not a correct rounding. Graded n and patched (RR53-r2-2).

**The recomputed values.** I recomputed the values independently of c06 (r2_dips.py):
- sup|ϕ^(k)| is taken exactly at the critical points, which are the real roots in [0, 1) of the exact integer
  polynomials Q_(k+1), where ϕ^(k) = Q_k(1 − t²)^(−2k)ϕ. The root counts were checked against Sturm's theorem.
- I_ϕ was computed by two quadratures.
- The results are log10 B_26 = 66.8366403 and I_ϕ = 0.133086120845, both agreeing with c06 to every digit shown.
- The ten values, unrounded, are 221.45, −85.96, −6543.58, **−82949.48**, −877515.16 at δ = 1/10, and 286.35,
  334.69, −2577.85, −42399.02, −476460.53 at δ = 1/2.

**The precision of the remark.** It prints every other value to the unit, for instance −42399, −476461 and −877515,
and all nine of them are correct roundings. So −82950 is wrong in the last digit. It is not a rounding difference.

The offsets of log10(27B_26/I_ϕ) that reproduce all ten printed values form [68.9562, 69.1276), against the computed
69.1439. The printed list therefore corresponds to a B_26 that is 3.8 % to 35 % low, which a coarse grid for the sup
would give.

**Nothing uses the value.** The remark says that no proof uses these figures. Its label is cited nowhere; I grepped
the chapters and PAPER.md. Its conclusion ("the decay λ^(0.1) wins only from λ about 10^(−10⁴) on") is unaffected.

**Patch.** "−82950" → "−82949".

### RR53-x1 (n), line 593 — the coordinator's added item. AGREED, patch added.

**The two theorems.**
- thm:std-bh-embedding (95-standard-results.md:634) covers only a bounded Lipschitz Ω ⊂ ℝⁿ, or ℝⁿ itself. It does
  not cover S³ without a chart argument that the text does not give.
- thm:std-bh-manifold (638) states W^(s,p)(M, E) ↪ L^∞(M, E) for a compact smooth Mⁿ, a vector bundle with a fibre
  metric, p ∈ (1, ∞) and sp > n.
- With s = p = 2 and n = 3 (4 > 3) this is H²(S³) ⊂ L^∞. It holds also for the tensor e_M, through the bundle form
  or componentwise, and Σ_(|β|≤2)‖Ω^β·‖_(L²(S³)) controls the H² norm because the rotations span TS³.
- So the substitution is right. It matches RR52-n5 (R2-Y), which keeps "as in [[lem:layer-null-pointwise]]"
  consistent.

**Other sphere embeddings in Ch 55.** A grep for std-bh, ⊂ L^∞, ↪ and Sobolev finds:
- **Lines 437 and 443:** "H²(S³) ⊂ L^∞ with the rotations, as in the proof of [[lem:layer-null-pointwise]]" and "as
  before". No theorem is cited, so after RR52-n5 they inherit the correct citation. No change.
- **Line 333:** "Sobolev's inequality on the slices (step 7 of [[lem:layer-remainder]])". The slices are
  four-dimensional (r ∈ [a, r] times S³), not the sphere, and the citation is to Ch 54's lemma. It is not an instance
  of this item. No change.
- No other thm:std-bh-embedding occurs in Ch 55.

## My own findings

### RR53-r2-1 (n), lines 830–835: a is both the unknown a^(1) and the inner radius.

The text is: "The solution from zero at r = a with this oscillating forcing term is a = −(p s)⁻¹ F_ρ" and "[[lem:linear-evolution]] on
[a, r]".

In step (iv), a abbreviates a^(1), without the declaration that step (v) gives ("Write a for a^(1) in this step",
852). The same sentence also uses a for the inner radius of Ω, which 07-data.md:193 fixes ("a stays the inner radius
of Ω").

**Patch.** "from zero at the inner sphere" and "[[lem:linear-evolution]], outward from that sphere,", reflowed over
lines 832–835 (now 832–836). No word of the mathematics changes.

### RR53-r2-2 (n), line 2047.

The dips value, as above.

### Looked at and found right, near the m site (828–881)

- **The (iii) bracket bound** "at least c_N env^(N−1)/λ" holds: the real part (1 − c_N)env^(N) and the imaginary part
  c_N env^(N−1)/λ are orthogonal.
- **The bracket identity** env^(N−1)[(1 − c_N) − i/(T + i)] = Ξ env^(N−1) holds, and so do |Ξ|², its lower bound and
  Ξ = −c_N − iT + O(T²): dΞ/dT = i/(T + i)², which is −i at T = 0.
- **|T + i|/κ_(N−2) ≤ 2/κ + 4λ** holds.
- **The (τ, r) to (v, r) component change in (v)** and the shift b = m/(1 + m) hold; c01 also confirms them.
- **|s⁻¹h| ≤ λ|h| + λ∫|h′|** follows from eq:edge-sinv-parts.
- **"ϖ is of order (F_J,r + 2r⁻²∂_ϑq)/(6s̃)"** (834) has the sign of F_J,r opposite to J_r = 6∂_rϖ − (2/r²)∂_ϑq + …
  if F_J enters as −F_J. As a statement of order this is immaterial, and it is not graded.

## Patches (RR53/patches.final.json, 5 entries)

**Entries.**
- RR53-m1: the referee's, unchanged.
- RR53-n1: the referee's, unchanged.
- RR53-r2-1: mine (n).
- RR53-x1: the coordinator's item (n).
- RR53-r2-2: mine (n).

**Each patch.**
- Its old text occurs exactly once.
- Every touched line is at most 120 characters, measured as whole lines by the coordinator's checker: 0 bad.
- No file names, program names or code appear.
- Every [[…]] in the new texts resolves: lem:edge-rho-star, eq:edge-sigma, lem:edge-constraint,
  prop:edge-horizon-value, lem:edge-ingoing, lem:linear-evolution and thm:std-bh-manifold.

**Overlap.** The other patch files naming 85-equality-edge.md are R2-B/combined.final.json, RR01/patches.final.json
and RR01/patches.json. All three hold only RR01-n1, at lines 2099 and 2125.
- My old strings lie at lines 593, 832–835, 848–850, 938–940 and 2047, with no character overlap.
- After my five patches are applied, both RR01-n1 old strings still occur exactly once.

**Assembly and lint.** I applied all five patches to a copy of the edition (assemble.py, lint.py, OUTLINE.md, STYLE.md
and chapters/ copied to R2-AA/tmpP; patched md5 db7777d5fc480d9681dbc020508aae89).
- assemble.py --check: 5511 labels, 0 problems, exit 0.
- lint.py --chapters: 62 files, 0 hits, exit 0.

## The referee's checks

**How they were run.** I re-ran them from a copy in R2-AA/rr53-checks, because c02 writes next to itself; c02 ran
before c03. Every output is identical to the referee's saved output, apart from timings, and every job exited 0.
- **c01** (21 s): every difference printed is 0.
  - It prints differences rather than asserting them, but a nonzero value would show.
  - The "null c" line is compared by eye; it agrees.
  - The "(u,r) metric" line is vacuous: it prints −F and compares nothing.
- **c02** (1 m 14 s): the seven printed rows agree. It also asserts the structural properties (θ-independence and
  vanishing Y′ coefficients), and these can fail. The rows Q_r, Q_P and q_v are derived but not compared with any
  printed text.
- **c03** (1 m 40 s): 36 comparisons agree, including the rows' θ-independence, which it asserts. It uses c02's rows,
  so it is not independent of c02, but c02 itself is checked against the text.
- **c04**: 78 claims OK, in arb balls and fractions, each able to fail. lem:edge-disc's sup over n is checked for
  n < 200; the expression decreases in n, so this is adequate.
- **c05**: the identities hold symbolically, and the inequality eq:l-24-margin-bounds holds at 2000 random admissible
  points. The second is sampling, not a proof; the text proves it.
- **c06**: it reproduces nine of the ten values. Its sup is a grid lower bound with local refinement, but my
  exact-critical-point computation agrees with it to ten digits, so the check is sound.

None of these checks bears on m1 or n1, which are proof-reading findings. My r2_m1_sizes.py illustrates m1 on a model
edge.

## Files

- R2-AA/REVIEW.md (this file).
- RR53/patches.final.json, md5 9fc21a483d1e594df7c2ef0c84397703.
- R2-AA/checks/:
  - r2_dips.py, a733dcaf8f97d4571e162c22889c418a;
  - r2_dips_output.txt, 3bcaa884d202e2aecd3f78aa3eda843f;
  - r2_m1_sizes.py, bba0a7e77de87d38e12952ad8e5fabb9;
  - r2_m1_sizes_output.txt, a29fa44b034c0e31f2865056b0c9976e.
- R2-AA/rr53-checks/: the referee's scripts with my re-run outputs (r2_c0*.txt).
- R2-AA/tmpP/: the patched copy.
