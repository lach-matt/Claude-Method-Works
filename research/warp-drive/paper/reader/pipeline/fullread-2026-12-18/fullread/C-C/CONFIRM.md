# C-C: confirming reading of RR07-r2-1 (Ch 14, prop:ii-a-7-4, the onto direction)

Written 2026-12-18, about 07:05 UTC. Nothing in the repository was edited. All line numbers refer to
P/chapters/ as it stands (P = research/warp-drive/paper/reader):

| Input | md5 |
| --- | --- |
| 23-s04-compactified.md | 498bf072 (the file RR07 and R2-C worked from) |
| 37-s18-augmented.md | f803ece3 |
| RR07/FINDINGS.md | 020fda84 |
| R2-C/REVIEW.md | a417c2ec |
| RR07/patches.final.json | 432bd4ac |

I read lem:ii-a-7-1 (933–966), def:ii-a-7-2 and the paragraph on property (D) (968–976), lem:ii-a-7-3 (978–997),
lem:ii-a-7-d (999–1016), the sentence after it (1018–1020), prop:ii-a-7-4 and its proof (1022–1035) and the
"Hence" line (1037). I also read (S3), (S8) and (S9) (328–335, 393–422), sec:ii-a-5 with lem:ii-a-5-1 and
lem:ii-a-5-2 (721–813), and lem:ii-a-5-3 (817–840). For the uses, I read 37-s18 650–700 (the spaces) and
760–1000 (lem:iii-h1-2-1 to lem:iii-h1-5-1).

## Verdict on RR07-r2-1: CONFIRMED WITH CHANGES

The closure by duality is correct in both cases. It also needs neither property (D) nor any measurability of the
minimal extension. As written, however, the patch drops three justifications that R2-C's own closure (REVIEW.md,
steps 1 and 4) contains, and one of them is needed for "almost every σ" to be literally true. The corrected text
restores all three in two short insertions and changes nothing else. One small consistency patch is added (C-C-1).
Every other patch stands byte for byte.

## RR07-r2-1, step by step (with the corrected text)

Setting: M = ℝ_t × X with the product structure of (S9), Ω ⊂ X open, and ℱ = ∫ e^(iσt) · dt. The target is
L²(ℝ_σ; ⟨τσ⟩^(−𝗌) H̄^𝗌_(𝒱̂_σ)(Ω)) (resp. Ḣ). The pairing ⟨·, ·⟩ of sec:ii-a-7 is the sesquilinear L² pairing. Lem
7-1 obtains its 𝗌 = 0 case from the Riesz theorem and uses Hilbert adjoints B^*, R_2^*. The proof already writes
the pairing on ℝ × Ω as ∫ ⟨û(σ), v̂(σ)⟩ dσ.

**1. Supported case.** For g in the target, each g(σ) lies in the closed subspace Ḣ^𝗌_σ(Ω̄) ⊂ H^𝗌_σ(X), with the
same norm, so g lies in the target of (S9), and ℱ⁻¹g ∈ H^𝗌_𝒱(ℝ × X) with ‖ℱ⁻¹g‖ ∼ ‖g‖. Let v ∈ C_c^∞(ℝ × (X ∖ Ω̄)).
Then each v̂(σ) is supported in X ∖ Ω̄, and g(σ) is supported in Ω̄. So ⟨v̂(σ), g(σ)⟩ = 0, and by Plancherel
⟨v, ℱ⁻¹g⟩ = 0. Hence supp ℱ⁻¹g ⊂ ℝ × Ω̄, and ℱ⁻¹g ∈ Ḣ^𝗌(ℝ × Ω̄) is a preimage. **Right.** The patch's sentence
states the conclusion and "pairs to 0", but gives no reason; the corrected text adds "by Plancherel" and the
support reason.

**2. Extendible case: measurability of σ ↦ ⟨v̂(σ), f(σ)⟩.** Let v ∈ C_c^∞(ℝ × Ω), with supp v ⊂ ℝ × K, K ⊂ Ω compact.
Then σ ↦ v̂(σ) is continuous, indeed entire, into the Fréchet space C_c^∞(K). The chapter does not define the
target's measure structure. Whatever reading is taken ((S9) realises its variable-order target inside a fixed L²
space of distributions), f is at least weakly measurable: σ ↦ ⟨ψ, f(σ)⟩ is measurable for each fixed
ψ ∈ C_c^∞(Ω). Replace v̂ by step functions in σ, which converge in C_c^∞(K) at every σ. Each f(σ) is continuous on
C_c^∞(K), so the integrand is a pointwise limit of measurable functions, hence measurable. It also does not depend
on which extension of f(σ) is used, since v̂(σ) ∈ C_c^∞(Ω) (def:ii-a-7-2, the paragraph after it).
- RR07 left exactly this measurability open, for the minimal extension.
- The patch as written says "each f(σ) paired through its minimal extension". That wording invites the doubt,
  and the patch does not answer it.
- The corrected text says that the integrand pairs v̂(σ), continuous in σ, with the distribution f(σ). So it is
  measurable and needs no extension. The minimal extension then enters only in the bound.

**3. Boundedness.** At each σ, the first bound of lem:ii-a-7-3 (1), applied with the minimal extension of f(σ),
gives |⟨v̂(σ), f(σ)⟩| ≤ C‖v̂(σ)‖_(⟨τσ⟩^𝗌H^(−𝗌)_σ)‖f(σ)‖, where ‖f(σ)‖ is the H̄-norm, with C uniform in σ (as
lem:ii-a-7-3 states). v̂(σ) ∈ C_c^∞(Ω) ⊂ Ḣ^(−𝗌)_σ(Ω̄), as that lemma asks. The Cauchy–Schwarz inequality in σ and
(S9) for −𝗌 (translation-invariant with 𝗌) give |λ(v)| ≤ C‖f‖‖v‖_(H^(−𝗌)(ℝ×X)). The integrand is dominated by a
product of two L² functions, so the integral converges absolutely; upper integrals suffice if the measurability of
σ ↦ ‖f(σ)‖ is in doubt. λ is linear in v, since the pairing is linear in its first slot. **Right.** No property (D)
is used.

**4. Extension and representation.** λ extends by continuity to the closure of C_c^∞(ℝ × Ω) in
H^(−𝗌)_𝒱(ℝ × X), and then, with the same norm, to the whole space: by Hahn–Banach, or by 0 on the orthogonal
complement as in the proof of lem:ii-a-7-3 (3). lem:ii-a-7-1 (2) applies to the single structure on ℝ × X,
because sec:ii-a-7 admits "possibly a single σ", and C_c^∞ is dense there by (S8). It gives ũ ∈ H^𝗌_𝒱(ℝ × X) with
λ = ⟨·, ũ⟩ and ‖ũ‖ ≤ C‖f‖. **Legitimate, including the parameter-free use.** The patch writes "λ is ⟨·, ũ⟩",
matching lem:ii-a-7-1 (2)'s form λ(v) = ⟨v, u⟩.

**5. Plancherel.** ⟨v, ũ⟩ = (2π)⁻¹∫ ⟨v̂(σ), (ℱũ)(σ)⟩ dσ. This holds for ũ ∈ C_c^∞ by Parseval with the chapter's
ℱ: the constant is (2π)⁻¹ and there is no reflection σ ↦ −σ (checked exactly; with a bilinear pairing the reflection
would be needed, as R2-C noted). It extends to ũ ∈ H^𝗌 by density, both sides being continuous in ũ by lem:ii-a-7-1
(1) and by (S9) for ±𝗌. Subtracting λ(v) gives ∫ ⟨v̂(σ), (ℱũ)(σ) − f(σ)⟩ dσ = 0 for all v ∈ C_c^∞(ℝ × Ω).
**Right.** This is the same identification the original proof uses.

**6. Testing with v = φ(t)ψ(x).** Put g(σ) := (ℱũ)(σ)|_Ω − f(σ) and h_ψ(σ) := ⟨ψ, g(σ)⟩. Then
v̂(σ) = φ̂(σ)ψ, and step 5 says ∫ φ̂ h_ψ dσ = 0 for every φ ∈ C_c^∞(ℝ). By step 3, φ̂ h_ψ ∈ L¹ for each such φ. This
determines h_ψ = 0 almost everywhere:
1. Fix φ_0 ∈ C_c^∞(ℝ), φ_0 ≠ 0. Then φ ∗ φ_0 ∈ C_c^∞ has transform φ̂φ̂_0 (checked exactly for the chapter's ℱ).
   So F := φ̂_0 h_ψ ∈ L¹ satisfies ∫ φ̂ F = ∫ φ(t) F̂(t) dt = 0 for all φ ∈ C_c^∞(ℝ).
2. Hence the continuous function F̂ vanishes, and F = 0 a.e. by uniqueness for L¹.
3. φ̂_0 is entire and not identically 0, so its real zeros are countable. So h_ψ = 0 a.e.

The null set depends on ψ. A single null set off which g(σ) = 0 on Ω needs ψ to range over a countable set. C_c^∞(Ω)
is separable, and a distribution on Ω that vanishes on a dense subset of C_c^∞(Ω) is 0. **Right, but the patch
omits the countable family**, which R2-C's step 4 had and which R2-C named as the step a careful reader would want.
The corrected text says "φ ∈ C_c^∞(ℝ) and ψ in a countable dense subset of C_c^∞(Ω)". The rest (step 6, items 1–3)
is standard and left to the reader.

**7. Conclusion.** u := ũ|_(ℝ×Ω) ∈ H̄^𝗌_𝒱(ℝ × Ω), with ‖u‖ ≤ ‖ũ‖ ≤ C‖f‖. Also û(σ) = (ℱũ)(σ)|_Ω, because ℱ acts in t
alone and commutes with the restriction to ℝ × Ω, so û = f a.e. Both maps are therefore onto. **Right.**

**Observation (no change proposed).** Steps 2–7 use only test functions in ℝ × Ω. So for every f in the target they
give a preimage u with ‖u‖ ≤ C‖f‖. Moreover ℱ is injective on H̄^𝗌(ℝ × Ω): if û = 0 a.e., then u pairs to 0 with
C_c^∞(ℝ × Ω) by step 5. Together these give ‖u‖ ≤ C‖û‖ for every u ∈ H̄^𝗌, so in the extendible case the
proposition holds without property (D). The hypothesis is still satisfied wherever the chapter uses the
proposition, so I leave the statement as it is.

**The later uses.** At 37-s18 841–843 (u_hi), 916–931 (u_reg) and 994–997 (∂_(t_*)v_ġ, ∂²_(t_*)v_h), Ch 18 defines a
distribution on ℝ_(t_*) × X° by an inverse transform, with X = {r ≥ r_0}. It then takes the H^((𝗌;k))_(3b;b)(M_0)
norm from the transform side through lem:ii-a-5-2, in the version for spaces extendible at r = r_0.
- For k = 0, this is exactly the onto direction plus injectivity: the distribution and the preimage have the same
  transform.
- For k ≥ 1, apply the k = 0 result to each derivative ∂_t^(j_1)(t∂_t)^(j_2)(⟨x⟩∂_x)^α u. Its transform is the
  σ-side expression that lem:ii-a-5-2's right side controls. This is under Ch 18's own reading of the spaces
  (37-s18 662: "tested with up to k of ∂_(t_*), t_*∂_(t_*), ⟨x⟩∂_x").
- So the patched proposition supplies what these uses need. R2-C's correction of RR07's impact statement stands:
  the onto direction is used, and restating the proposition as a two-sided norm bound would not do.
- prop:ii-a-7-4 is cited by label nowhere else; I did not audit other inverse-transform constructions in later
  chapters.

**What the patch inherits from the existing proof** (none of it is new, and none of it was changed):
- The pairing on ℝ × X is the product of |dt| and the X-density. It differs from a uniformly positive 𝒱-density
  by an x-dependent weight (the factor τ), which is carried consistently on both sides by the weights left
  implicit in "the setting of (S9)".
- Lemma 7-1/7-3 is applied at each σ with the restricted orders and the ⟨τσ⟩ weights.
- The measure structure of the σ-dependent target is not defined explicitly.

## The corrected RR07-r2-1 (C-C/patches.final.json)

The old string is unchanged. The new text differs from R2-C's in three places only:
- **Supported case:** "as it pairs to 0 with every test function supported off ℝ × Ω̄" becomes "by Plancherel it
  pairs to 0 with every test function v supported off ℝ × Ω̄, as v̂(σ) is supported off Ω̄ and g(σ) in Ω̄".
- **Integrand:** "each f(σ) paired through its minimal extension; as v̂(σ) ∈ C_c^∞(Ω), the first bound …" becomes
  "The integrand pairs v̂(σ) ∈ C_c^∞(Ω), continuous in σ, with the distribution f(σ) on Ω, so it is measurable and
  needs no extension; with the minimal extension of f(σ), the first bound …".
- **Testing:** "testing with v = φ(t)ψ(x) gives" becomes "testing with v = φ(t)ψ(x), φ ∈ C_c^∞(ℝ) and ψ in a
  countable dense subset of C_c^∞(Ω), gives".

The patch is now 10 lines, the longest 114 characters. The line "give |λ(v)| ≤ …" was rewrapped so that no line
starts with "|", which the edition's lint reads as a table marker.

## The other patches

All were re-read against the chapter with the whole set applied (temporary copy C-C/tmp-final, removed afterwards).
- **RR07-M1a (M).** Confirmed. "Ω lying locally on one side of it" excludes the slit domain. With ∂Ω = {x_1 = 0}
  in a small box U, Ω ∩ U is a union of components of U ∖ {x_1 = 0}, and one-sidedness makes it exactly one. That
  is the patch Ω = {x_1 > 0} that the proof takes at 1009. The slit counterexample was re-derived exactly: the H¹(ℝ)
  reproducing kernel e^(−|x|)/2 has norm² ½, so the distance² of e^(−x²) from {w(0) = 0} is 2.
- **RR07-M1b (n-level edit within the M).** Confirmed. It reads "for instance Ω on one side of a compact smooth
  boundary".
- **RR07-n1.** Confirmed. With t_* = t − r, t_*∂_(t_*) = (t − r)∂_t, which is (1 − ρ_K)t∂_t for t > 0 and
  (1 + ρ_K)t∂_t for t < 0, with ρ_K = r/|t|. V − t∂_t = −r∂_t = ∓ρ_K t∂_t ∈ ρ_K𝒱_b at both cones, so lem:ii-a-2-2
  applies (checked exactly).
- **RR07-n2.** Confirmed, with the model defining functions ρ_scf = ρ/(ρ + ς), ρ_tf = ρ + ς and ρ_zf = ς/(ρ + ς),
  where ρ = ⟨x⟩⁻¹:
  - ρ_tf ρ_zf = ς and ρ_scf ρ_tf = ρ;
  - ρ_zf = r̂/(1 + r̂), the ztf function on tf;
  - ρ_tf^l ρ_zf^q = ς^l ρ_zf^(q−l);
  - the old reason fails: ρ_tf/ς = (1 + r̂)/r̂ → ∞, and (ρ_zf/ρ_tf)/ρ_ztf = 1/(ρ + ς) is unbounded.

  All of this was checked exactly.
- **RR07-r2-2 (n).** Confirmed, and it does what it says. ψv = Σ_i ψ_iv with ψ_i ∈ C_c^∞ of the patches needs a
  partition of unity on supp ψ subordinate to the patches, hence supp ψ inside their union. The patches do not
  depend on ψ, so the forward reference ("chosen below") is harmless. The rest of the proof is unaffected:
  - θ := 1 − ψ′ on Ω, 0 off Ω, is smooth.
  - θ = 1 on supp (1 − ψ)v, because supp ψ′ ⊂ int{ψ = 1}.
  - supp θ ⊂ Ω̄ ∖ int{ψ′ = 1} ⊂ Ω, so θφ_j ∈ C_c^∞(Ω).
- **C-C-1 (n, new).** After M1a, lem:ii-a-7-d asks Ω to lie on one side of its boundary. The sentence at 1018–1019
  ("{r > r_0} ⊂ X̃ has a compact smooth boundary in the interior of X̃, so it has property (D) for every order")
  still gives the old reason. The patch adds "on one side of which it lies" and the label "by [[lem:ii-a-7-d]]",
  as M1b does for the proposition. The fact is obvious, so this is a consistency edit; it can be dropped without
  harm.

## Mechanical checks

| Check | Result |
| --- | --- |
| chkpatch.py on C-C/patches.final.json | 7 patches, 0 bad |
| old occurs exactly once (in P), and again at application time | all 7 |
| longest changed line | 114 characters |
| file or program names, code | none |
| [[labels]] | all resolve (lem:ii-a-7-1, lem:ii-a-7-3, lem:ii-a-7-d) |
| assemble.py --check on the patched copy | exit 0, "labels 5511, computations cited 0, problems 0" |
| lint.py --chapters on the patched copy | exit 0, "62 file(s), 5511 label(s) defined, 0 hit(s)" |
| R2-C's set, applied the same way (baseline) | 0 bad, lint 0 hits |
| checks/cc_exact.py (sympy 1.14.0, Python 3.13.18) | 20 checks, ALL OK |

cc_exact.py has six parts:
1. Parseval for the chapter's ℱ: sesquilinear, constant (2π)⁻¹, no reflection. A bilinear pairing needs the
   reflection, and a non-even test pair shows that it fails without it. (A first run used an even test function,
   which cannot detect the reflection; it was replaced.)
2. The convolution theorem.
3. n1 at both cones.
4. n2's identities and the failure of the old reason.
5. M1's H¹ kernel and the distance 2.
6. A one-σ model of the extendible space: the minimal extension f(0)e^(⟨σ⟩x) is orthogonal to the kernel of the
   restriction, with norm² ⟨σ⟩|f(0)|². It is continuous in σ, so in that model RR07's own route would also close;
   the duality route does not need this.

applycheck_cc.py is R2-C's applycheck_c.py (md5 be1d5814) with the logic unchanged, copied and run with
TMPDIR under C-C/. Nothing was run in P.

## Confidence

- About 95 % that the duality closure, with the three restored justifications, is correct and complete for
  prop:ii-a-7-4 as stated, in both cases.
- About 90 % that it covers the Ch 18 uses through lem:ii-a-5-2. The residual doubt is the reading of the
  extendible (𝗌;k) spaces as "tested", which Ch 18 states. The sentence at 1037 extends lemmas 5-1, 5-2 and 6-2 to
  extendible distributions without saying which reading it means. Under the restriction reading, the k ≥ 1 case
  also needs the standard identification of the two readings near a compact smooth boundary where the order is
  constant ((C2) of def:iii-h1-1-1 makes 𝗌 constant near r = r_0). That is outside RR07-r2-1, and I did not patch
  it.

## Files

Under S/fullread/C-C/:
- CONFIRM.md (this file).
- patches.final.json, md5 2776014e: M1a, M1b, n1, n2 and r2-2 byte for byte as in RR07/patches.final.json; r2-1
  with the corrected new text; C-C-1 added.
- checks/:
  - make_final.py (builds the final set from RR07/patches.final.json);
  - cc_exact.py and cc_exact.out;
  - applycheck_cc.py, with applycheck_final.out and applycheck_r2c.out;
  - assemble_final.out, lint_final.out, chkpatch.out and make_final.out.
