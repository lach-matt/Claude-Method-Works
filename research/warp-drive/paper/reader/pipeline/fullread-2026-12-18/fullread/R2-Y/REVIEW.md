# R2-Y — second reading of batch Y

Second reader's review under BRIEF-RR2 (md5 aa9d85e7). Batch Y holds one unit, RR52.

Written Fri Dec 18 07:55 UTC 2026 (`date -u`). Started at 07:40 UTC.

## RR52 (Ch 54, 84-equality-layer.md, md5 f4307748848ad0a5cfe05d050d67b1f3): CONFIRMED WITH CHANGES

All seven findings stand, with their grades. Six patches are kept unchanged. One, RR52-n2, is corrected to take in
my own slip RR52-r2-1, because the two patches would cover the same text. No patch is refuted, and no M is open.

| Finding | Grade | Verdict | Patch |
|---|---|---|---|
| RR52-m1 | m | CONFIRMED | kept |
| RR52-m2 | m | CONFIRMED | kept |
| RR52-n1 | n | CONFIRMED | kept |
| RR52-n2 | n | CONFIRMED | corrected (takes in RR52-r2-1) |
| RR52-n3 | n | CONFIRMED | kept |
| RR52-n4 | n | CONFIRMED | kept |
| RR52-n5 | n | CONFIRMED | kept (one note for RR53 below) |
| RR52-r2-1 (mine) | n | new | merged into RR52-n2 |

### RR52-m1 (lem:layer-flat (b), 668–669): CONFIRMED, m

**The bound for 𝒮_m.** I read eq:stage-m and lem:stage-system (04-approximant.md:311–314, 419–426) and redid the count.

- 𝒮_m = −⟨𝒴_m⟩, and 𝒴_m holds every order-m term that has no stage-m unknown.
- The principal term −(1/2) ḡ^(ab) ∂_a ∂_b ḡ, with ḡ⁻¹ ∋ −λ m_1^♯, gives at order λ^m the term
  +(1/2) m_1^(ab) ∂_a ∂_b m_(m−1) when m ≥ 2. I checked this sign and coefficient symbolically.
- Both factors are θ-independent, so the term survives the mean. Only the Q-terms of Ric^H could cancel it, and they
  are first order, so they cannot.
- By (b) at stage m − 1, ∂^(i+2) m_(m−1) costs (i + 2) + 2(m − 1) + 1 = i + 2m + 1.
- The second derivatives of φ_(m−1) cost the same, i + 2m + 1.
- The oscillating factors ĝ_l (l ≤ m) cost at most i + 2m with two derivatives.
- q_m costs i + 2m (for example m_1(ℓ, dφ_(m−1))). So the claim "ε_(i+2m)" for 𝒮_m does not follow from the stated
  inputs.

**The bound for ⟨T̂ ĝ_(m+1)⟩.** ℳ is of first order in θ (04-approximant.md:352, 372–373). So ⟨(T̂ − T̂_0) ĝ_(m+1)⟩
contains ⟨(B − B_0)·(dv ⊗ ∂_θ ĝ_(m+1))⟩, where B − B_0 carries W and χ.

- With (a) as stated, which counts θ-derivatives in i, this term costs i + 2m + 1.
- The proof of (a) bounds Z = ∂_θ ĝ_(m+1) itself at cost i + 2m, so this term could stay at i + 2m. The patch's
  weaker bound is still true.

**The conclusion stands.** The data enter the energy at order i + 1, at cost i + 1 + 2m. With forcing of cost
i + 2m + 1, lem:layer-energy-null, the transport for ∂φ_m and Gronwall's inequality give ε_(i+2m+1)², as stated.
The grade is right.

**Later uses.** None changes, because the statement of (b) and the count are unchanged:

- 84:737 and 84:740;
- lem:layer-flat-past (84:1111–1157);
- 85-equality-edge.md:279, :360 and :2008;
- the count at 84:716–718, where the largest cost is still 2N + 6 ≤ M*.

**Step (e) (84:653), in the window.** The constraint forcing S_m lives on Σ_τ0 and uses the stage data of (e), at
cost i + 2j. Its worst terms, two radial derivatives of α_(m−1) and two derivatives of ĝ_m, cost 2m, so "ε_(2m)" is
right there.

The patch is correct. It is kept unchanged.

### RR52-m2 (prop:eq-horizon (a), 212–213 and 225): CONFIRMED, m

**The bound the patch uses is proved where it says.**

- The bound |θ⁻(g_λ) + 3/r| ≤ C3 λ is stated right after eq:theta-plus-close (08-horizon-mass.md:253–254), with "C3
  enlarged if necessary". So C_θ = C3 covers θ⁻.
- Step (iv) of that proof needs only K ≥ 6, and it holds for every μ0 ≥ √72 l5².
- The columns lie in Ω (08:256), and λ_H satisfies C3 λ_H < 3/r_max, with r_max the largest r on Ω (08:262).
- So for λ ≤ λ_H, θ⁻_λ ≤ −3/r + C_θ λ ≤ −3/r_max + C3 λ_H < 0 at every point r ≥ r_q of the columns. That includes
  the spheres r_q ≤ r ≤ √μ − C_h λ.
- At equality only δ changes (08:283–285), and λ_H is chosen by the same condition.

**No other "trapped" depends on this proposition.**

- prop:eq-horizon is cited nowhere outside this chapter.
- Every other "trapped" claim concerns μ0 > √72 l5² only. These are the front matter (00-front.md:21), item 6 of
  thm:main (03-theorems.md:34–37) and prop:one-zero (03-theorems.md:80–87).
- Chapter 58 (90-scope.md:31–45) says nothing about trapped spheres at equality.
- The summary at 84:234–236 counts zeros and does not say "trapped".

The grade is m: the statement is true, and the proof omits a step it cites from elsewhere. The patch is correct and
complete. It is kept unchanged.

### n findings

- **RR52-n1: CONFIRMED.** For r ≠ √μ, |θ⁺_0| > c_θ |r − √μ| strictly: (r + √μ)/r > 1 and
  1/(r² + μ) ≥ 1/(R_max² + μ(v_end)). The endpoint signs follow. The proof of (c) uses "θ⁺_λ > 0 at √μ + C_h λ"
  (84:232), and n1 supplies it. The patch changes nothing else.
- **RR52-n2: CONFIRMED, patch corrected.** (c) needs the column to reach across √μ + C_h λ.
  - My own slip RR52-r2-1 is in the same sentence. The condition √μ(v) − r_q(v) ≥ C′λ fails on all of {v ≤ v_s},
    where d_h = 0. So "fails only on a set of v whose width tends to 0" is true only for v > v_s.
  - For v > v_s, d_h is continuous, nondecreasing in v (as in 08:256–259) and positive (lem:eq-seed (b)). The failure
    set there is an interval (v_s, v_s + η′_λ), with η′_λ → 0.
  - The corrected patch reads "the latter a condition that fails for v > v_s only on a set of v whose width tends to 0
    with λ".
- **RR52-n3: CONFIRMED.** prop:exact-correction assumes N ≥ K + 3 (07-data.md:430–431). The proof of (e) uses N ≥ 4.
  Every use is at N = K + 3 or at N_P = K + 4 + ⌈4β0⌉ ≥ K + 12. The patch is right.
- **RR52-n4: CONFIRMED.** The (F1) and (F2) of lem:gauge-hierarchy (07-data.md:104–108) are hypotheses on D^(m), and
  they weight nothing. What step 5 needs is one factor ε per profile of D^(N−1), which holds because D(g0) = 0. The
  patch's "weighted as in the structural fact (F2)" reads correctly as that argument.
- **RR52-n5: CONFIRMED.** thm:std-bh-embedding (95-standard-results.md:634) covers domains of ℝⁿ.
  thm:std-bh-manifold (:638) is the compact-manifold result, with s = p = 2 and sp = 4 > 3.
  - **Note for RR53, not patched here:** 85-equality-edge.md:593 cites thm:std-bh-embedding for H²(S³) "as in
    lem:layer-null-pointwise". Once n5 is applied, the two citations disagree. RR53 should make the same change there.

### My own findings

- **RR52-r2-1 (n), 84:235–236:** the width claim holds only for v > v_s. It is merged into RR52-n2 (above).
- No M and no m beyond the referee's.
- Lines 192–236 and 648–688 and the statements they cite were read, with nothing further found. These are
  prop:one-zero and its proof, lem:first-stage-operator, lem:stage-system, eq:stage-m, lem:stage-data,
  lem:gauge-hierarchy and prop:exact-correction.

### Patches (patches.final.json)

**Each patch, against the base file:**

- its old text occurs exactly once;
- its new lines are at most 118 characters;
- it names no file or program and contains no code;
- every [[...]] in it resolves;
- no two patches overlap.

**Other patch files.** No other patch file under fullread/ names 84-equality-layer.md (all .json files were
searched). No other unit's patch overlaps.

**Applied to temporary copies of P under R2-Y/.** The referee's set and the final set were each applied to a separate
copy of chapters/, assemble.py, lint.py and OUTLINE.md.

- `assemble.py --check`: labels 5511, problems 0, for base, referee and final.
- `lint.py --chapters`: 0 hits for all three.
- The 42 pre-existing lines of 121 characters are unchanged.

### Checks run, and the tools

**The referee's scripts.** Run with Python 3.13.18, sympy 1.14.0 and mpmath 1.3.0, at nice 19 under the brief's
prefix. All pass.

- check_seed_algebra.py: 80 PASS lines.
- check_threshold_size.py: ALL PASS.
- probe_divT.py: agrees at the sample points.

**What they test.** They test the computations the FINDINGS list under "checked by computation". They do not test
RR52-m1 or RR52-m2, which the referee argued by hand.

- Each check asserts that a simplified difference is zero or that an exact rational is equal. So a wrong identity
  would fail.
- A mutated identity of prop:eq-horizon (c) does fail, as it should.
- A few checks in the threshold script are trivial arithmetic, for example 16/25 · 3/40 = 6/125. They can fail, but
  they carry little weight.

**My own check.** R2-Y/checks/r2_rr52_controls.py (sympy) does three things:

- the negative controls above;
- the order-λ³ principal-part term +(1/2) m_1^(ab) ∂_a ∂_b m_2, with exact coefficient;
- the stage cost count for m = 2, …, 7 and i ≤ 4: the forcing costs i + 2m + 1, and (b) is unchanged.
