# R2-U: second reading of RR46 (Ch 52, 82-vlasov.md)

**RR46: CONFIRMED WITH CHANGES.** Every finding stands at its grade. RR46-m1 and RR46-m1b are rewritten, and one patch
of my own is added (RR46-r2-1, n). RR46-n1 to n4 are kept as the referee wrote them.

## Header

- Brief: S/fullread/BRIEF-RR2.md, md5 aa9d85e75675496d48db9b5e0c1b4ddc.
- Referee's files:
  - RR46/FINDINGS.md, md5 a62ed80b975fc7400b48bd283b7ea4cc.
  - RR46/patches.json, md5 7b49f10993d343f2f672bc1c1a810ed6, with 6 patches.
- Chapter: P/chapters/82-vlasov.md, md5 c37740b883dd126f45868d525e5ff208, 2410 lines. This is the text the referee
  read.
- My final patch set: RR46/patches.final.json, md5 d028f48a548b919b59572e32efe93ad1, with 7 patches.
- Started 07:30:52 UTC and ended about 08:06 UTC on Fri 18 Dec 2026, both times from `date -u`.
- What I read:
  - 82-vlasov.md:
    - 40–56, the conventions;
    - 150–330, def:vlasov-label, lem:vlasov-axis-stress, rem:vlasov-axis-density, lem:vlasov-axis-phases,
      prop:vlasov-axis-focus, the statement of thm:vlasov with (Ω) and (V1)–(V3), and rem:vlasov-v2;
    - 372–400;
    - 1080–1110, the datum in label form;
    - 1296–1345, thm:vlasov-n-approximant and its proof;
    - 1525–1560;
    - 1570–1790, lem:vlasov-open, prop:vlasov-cauchy, eq:vlasov-witness, prop:vlasov-nonempty and
      rem:vlasov-test-family;
    - 2118–2135, 2236–2250 and 2378–2410.
  - 07-data.md:203–236, lem:constraints-evolution (a) and eq:data-symmetrizer.
  - Every use of the labels involved, found with grep over chapters/.

## Per-finding verdicts

### RR46-m1 (m), 82:1706–1708 and 1753–1754: CONFIRMED, grade m. The repair is right in substance. It is rewritten.

**The failure is real.**

- The chapter's own sense of "smooth invariant" is smoothness in the chart X = (τ, x):
  - lem:vlasov-axis-phases differentiates u in x3 and x4 (82:216–220);
  - (V1) asks for "F and u smooth in (x, α)";
  - rem:vlasov-v2 and the approximant use u in that sense.
- On ℝ⁴, ϑ = atan2(ρ2, ρ1). The witness term k(α)(ϑ − π/4) therefore has a kink at every axis point once α ≠ 0.
- The slices of Ω are a ≤ r ≤ b(τ) = 9 − 2τ, with b(τ) ≥ 3. So {r ≥ 2} contains axis points in every slice.
- No smooth invariant u can agree with eq:vlasov-witness on {r ≥ 2} × [−0.65, 0.65]. The u of 1754 is not C¹ at the
  axis points of its neighbourhood.
- I checked this on u itself, not only on ϑ (r2_m1_witness.py (a)). Along the line (x1, 0, h, 0) with x1 = 2.5 and
  α = 0.3:
  - the one-sided slopes are +k/x1 and −k/x1 (0.3546 and −0.3546);
  - control α = 0: both slopes are 0;
  - control at a point off the axes: the two slopes agree.
- A trap a reader could fall into: line 41 says "An invariant function is a function on Q". Read with that convention,
  the witness is smooth in the coordinates (r, ϑ) of Q up to the axes. The chapter's lemmas and its definition of
  smoothness rule that reading out, so the finding stands.

**The grade is m.**

- Only the values on a neighbourhood of the tubes enter. 1708 says so.
- Restricting the two sets leaves every downstream step unchanged.
- I searched for every use of the extension and of its neighbourhood 𝒲:
  - (V1) of the reference;
  - prop:vlasov-cauchy for the reference;
  - the cut-off ζ′ of prop:vlasov-uniform-n (82:1148–1151). Its ρ_* only shrinks to a fixed positive number:
    0.6 − 0.5775 = 0.0225 in ϑ at r ≥ 2.64, 0.64 in r and 0.05 in α.
  - The later reuses at 82:2127 and 2244, and 90-scope.md:204. These use only the existence of the reference, not
    the sets.
- No statement weakens.

**The bound 0.5775 < 0.6 holds on every tube where it is used.**

- The tubes are those of S = S̃ × [−0.6, 0.6], with S̃ = {|r − 3| ≤ 0.36, |ϑ − π/4| ≤ 0.18}.
- On every ray in Ω:
  - r ≥ 2.64 + 0.56τ and τ < 2.49;
  - |ϑ − ϑ0| < (1.7/0.56)(1/2.64 − 1/4.0344) = 0.39743. This bound is uniform in |α| ≤ 0.6.
- So |ϑ − π/4| ≤ 0.18 + 0.3975 = 0.5775 on every D_α(S).
- 𝒟(S) therefore lies in {r > 2, |ϑ − π/4| < 0.6} × (−0.65, 0.65). That open set is contained in the closed set
  {r ≥ 2, |ϑ − π/4| ≤ 0.6} × [−0.65, 0.65], where u agrees with the formula, so u is an eikonal on it.
- Evidence:
  - the referee's arb interval check gives 0.3974343374 ± 3e-11;
  - my RK4 ray integration over 13 × 25 (r0, α) on S gives:
    - a largest drift of 0.2919, at r0 = 2.64 and |α| = 0.6;
    - a smallest r of 2.64;
    - a latest exit at τ = 2.319.
- The closed set stays off the axes: ρ1, ρ2 ≥ 2 sin(π/4 − 0.6) = 0.369. On it, ϑ and so the formula are smooth.
- The extension exists: multiply by a G-invariant cut-off χ1(r)χ2(ϑ)χ3(α) with χ2 supported in (0, π/2). Such a
  cut-off is smooth in x.
- The identification of the tubes with the rays of the formula is a continuity argument:
  - a ray starts in the interior of the closed set;
  - while it stays in the set, the bounds keep it strictly inside.
  The text leaves this implicit, as it already did with {r ≥ 2}. It is standard, and I do not record it as a finding.

**Why I rewrote the two patches.**

- RR46-m1b cited "|ϑ − π/4| ≤ 0.5775 by the bound on ϑ in (V2) below". Taken literally, the bound printed in (V2) is
  ϑ ∈ [0.2078, π/2 − 0.2078]. That gives |ϑ − π/4| ≤ 0.57760, which is more than 0.5775 (r2_m1_witness.py (d)). The
  0.5775 comes from the sum 0.18 + 0.3975 computed there, so the corrected text cites the sum.
- "in which" could also be read as referring to the neighbourhood, where the bound is false. The corrected text
  states the bound as a property of the tubes, before the neighbourhood it justifies.
- RR46-m1 now also says why the set avoids the axes: ϑ is not differentiable in x there. It also states, at the
  sentence that says which values enter (1708), that the tubes lie in |ϑ − π/4| ≤ 0.5775. Before, the reader learned
  only at 1754 that the tubes stay inside the agreement set.

**Final text.**

- 1707–1708: "… on {r ≥ 2, |ϑ − π/4| ≤ 0.6} × [−0.65, 0.65], which stays off the axes, where ϑ is not differentiable in
  x; only its values on a neighbourhood in Ω × S¹ of the (x, α) with x in the tubes of the set S below, in r ≥ 2.64,
  |ϑ − π/4| ≤ 0.5775 and |α| ≤ 0.6, enter."
- 1753–1754: "The tubes of S lie in r ≥ 2.64, and in |ϑ − π/4| ≤ 0.18 + 0.3975 = 0.5775 by (V2) below, so u is an
  eikonal in each label, with ℓ_α future directed, on the neighbourhood ({r > 2, |ϑ − π/4| < 0.6} × (−0.65, 0.65))
  ∩ (Ω × S¹) of 𝒟(S)."
- The (V2) bound does not depend on (V1), so the forward reference is not circular.

### RR46-n1 (n), 82:383: CONFIRMED, and the patch is kept

- Line 383 bounds the harmonics of the stage-m residual by |j|₁ ≤ m + 2. The proof bounds them by |j|₁ ≤ 2(m + 2)
  (82:1313 and 1316–1317), because the gauge part adds the second harmonic.
- At stage 0 the mixed term has |j|₁ = 4 (82:1333), so m + 2 is already wrong at m = 0.
- The patch changes only the bound.
- It does not depend on the number of stages N, so it is unaffected by R2-R's RR43-r2-1 (N ≥ 2 at 82:1304). The
  theorem is used with N = K + 10 (82:1407).

### RR46-n2 (n), 82:1550–1551: CONFIRMED, and the patch is kept

- ν_A ∂_θW_A = −2F_A sin θ_A T0 + ν_A³c_A cos 2θ_A du_A ⊗ du_A (82:1536–1537). So the cross terms carry
  e^(i(±kθ_A ± k′θ_B)) with k, k′ ∈ {1, 2}.
- Their differentials k ν_A du_A ± k′ ν_B du_B are nonzero, since du_A and du_B are null and not parallel, hence
  independent.
- The k agrees with item 2's harmonic number.
- The patch keeps the item's three-space indent and changes nothing else.

### RR46-n3 (n), 82:2397–2398: CONFIRMED, and the patch is kept

- The pair has ν_𝔨 ∂_θW_𝔨 = −2F_𝔨 sin θ_𝔨 𝒵_𝔨 + ν_𝔨³c_𝔨 cos 2θ_𝔨 dϕ_𝔨 ⊗ dϕ_𝔨 (82:2391), so the same fix applies.
- The rewrap leaves "[[prop:vlasov-radial-background]]" alone on a line before "(b)". That is harmless: the original
  already broke the line there, and lint is clean.

### RR46-n4 (n), 82:180–181: CONFIRMED, and the patch is kept

- The last step of the proof, "ρ1 = r at x0, so p ∈ span(dτ, dr)", needs (x1, x2) ≠ 0, that is r(x0) > 0.
- lem:vlasov-axis-phases already states this hypothesis.
- The lemma's only use is rem:vlasov-axis-density (82:205), on domains with r ≥ a > 0.

### Agreement with the other patch sets

- RR01-r2-2 (82:1438, from R2-B/combined.final.json, md5 3a79e7bd): untouched and not overlapped.
- RR43-r2-1 (82:1304, "N ≥ 1" → "N ≥ 2", from RR43/patches.final.json, md5 3cd058d9): R2-R has finished; its
  REVIEW.md is there, and this is its only patch to this chapter. None of my patches touch 1304. None of them uses
  the theorem's N.
- In text order, the combined set in 82-vlasov.md is: n4, r2-1, n1, RR43-r2-1, RR01-r2-2, n2, m1, m1b, n3. No two of
  them overlap.

## Own findings

### RR46-r2-1 (n), 82:212–213, lem:vlasov-axis-phases: "Let u be an invariant function" needs differentiability in x at x0

- The proof differentiates u in x3 and x4 at x0.
- By the convention of 82:41, an invariant function is a function on Q. The witness of eq:vlasov-witness is exactly an
  invariant function, smooth in (r, ϑ), for which the conclusion du(x0) ∈ span(dτ, dr) fails: it has u_ϑ = k ≠ 0.
- Every use applies the lemma to a u that is smooth in x:
  - rem:vlasov-v2 (82:303);
  - rem:vlasov-obstructions (82:314);
  - 82:1789.
  No result changes.
- Patch: "Let x0 be a point of the axis {ρ2 = 0} with r(x0) > 0 and u an invariant function differentiable at x0 in
  the chart X." The rest of the sentence is unchanged and rewrapped.

### Looked at and not recorded

- In the twenty lines around both m1 sites I re-derived these, and all are right:
  - the inverse metric of Tangherlini in the ingoing chart, with g^ττ = −1 − 1/r², g^τr = 1/r² and g^rr = f;
  - −9/16 at r = a;
  - −3 − 1/r² for d(v + τ), with v = τ + r;
  - dτ/dt = 1 + 𝔪w, ṙ and ϑ̇;
  - the coframe angle 𝔗;
  - ∂_k𝔗 ≥ f/(r(1 + 𝔪)), a weaker form of the bound with (1 + 𝔪)^(1/2);
  - the Jacobian identity;
  - 𝒮A0 = diag(6, 1/(r² + 1)), against 07-data.md:220;
  - the H^s ⊂ C^l count, 21 − 2i > 10.5 − i for i ≤ 10;
  - the C⁹ bound against d(D) at m = 6.
- The proposition says "labels u_α" where the solution's labels are the eikonals of the corrected metric with those
  data. Its proof says so, and prop:vlasov-cauchy makes the two agree near the tubes. I record no finding.
- rem:vlasov-test-family writes data with a term 3 sin α ϑ. That remark is a numerical observation used by no proof.

## Checks run

All checks ran under the brief's prefix (autogroup, oom_score_adj, ulimit -v 2.5 GB), at nice 19, with one thread per
library. They ran one at a time with Python 3.13.18, sympy 1.14.0, mpmath 1.3.0 and python-flint 0.9.0.

### The referee's checks

All pass.

- **c1_nonempty.py.** 42 checks.
  - The identities are exact (sympy).
  - Every decimal inequality is checked rigorously with arb, including the tight ones h(3.36) = 0.24918 and the drift
    0.39743.
  - These checks can fail.
  - The last check, "0.18 + 0.3975 < 0.6", compares constants, so it cannot fail. The evidence for the bound on the
    tubes is the drift interval.
- **c2_template.py.** Passes (about ten minutes under nice). It concerns lem:vlasov-radial-wave, not any finding.
- **c3_algebra.py.** Passes.
  - Part (d) multiplies two waves modelled as first plus second harmonics and finds |j|₁ = 4.
  - The arithmetic is real. The premise, that the waves carry the second harmonic, is the text's own (82:1314,
    1536–1537 and 2391), and I checked it against the text.
- **c4_witness_axis.py.** Passes.
  - Its first check, the one-sided ϑ-derivatives ±1/x1, is real evidence.
  - The other four compare constants, so they cannot fail.
- **make_patches.py.** Not run, because it writes RR46/patches.json, outside my write area. My own make_final.py does
  the same checks on the final set.

### My checks (S/fullread/R2-U/checks/)

- **r2_m1_witness.py** (md5 9fd69958). Passes. It covers:
  - (a) the slopes of u itself at an axis point, with two controls;
  - (b) the RK4 rays over S. It carries two negative controls:
    - the tubes do exceed |ϑ − π/4| = 0.45, so a tighter set would fail;
    - the worst drift is at the corner the analysis predicts;
  - (c) the distance of the restricted sets from the axes;
  - (d) the literal reading of the (V2) interval.
- **make_final.py** (md5 cc2b97b0). Writes RR46/patches.final.json and checks:
  - every old string occurs exactly once;
  - no two patches overlap within the combined set (RR46 final, R2-B combined, RR43 final and any patch file in
    R2-R/);
  - every new line is at most 120 characters;
  - no code or file name appears in the new text;
  - every [[...]] in the new text resolves.
- With the paper's own assemble.py --check and lint.py --chapters, run on copies in R2-U/tmp-*:

  | Copy | assemble.py --check | lint.py --chapters | Lines over 120 in the chapter |
  |---|---|---|---|
  | Unpatched | labels 5511, problems 0 | 62 files, 0 hits | 76 |
  | RR46 final set | labels 5511, problems 0 | 62 files, 0 hits | 76 (none added) |
  | All three sets | labels 5511, problems 0 | 62 files, 0 hits | 76 (none added) |
  | Referee's original six | problems 0 | 0 hits | |

  - The lint check is effective. An earlier wrap of my m1 text started a line with "|α|", and lint flagged it as a
    Markdown marker. The final text avoids that.
