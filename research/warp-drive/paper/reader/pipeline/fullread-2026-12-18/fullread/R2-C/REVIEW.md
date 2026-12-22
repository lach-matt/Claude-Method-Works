# R2-C — second reading of RR07 (Ch 14) and RR06 (Ch 13)

Written 2026-12-18, 06:48 UTC. Second reader for batch C under BRIEF-RR2 (md5 aa9d85e7). All line numbers are in
P/chapters/ as they stand: 23-s04-compactified.md md5 498bf073, 22-s03-spectral-low.md md5 2314990b, the md5s the
referees worked from.

## Verdicts

- **RR07: CONFIRMED WITH CHANGES.** The M stands and its patches are right. The m stands at grade m. Its impact
  statement is wrong, though, and the referee's alternative repair must not be taken. The onto step is closed by a
  new patch, RR07-r2-1. One own n, RR07-r2-2.
- **RR06: CONFIRMED WITH CHANGES, by the letter only.** Every finding stands, and every patch text is kept byte for
  byte. patches.final.json differs from patches.json only in its file field: "chapters/22-s03-spectral-low.md"
  becomes the bare name "22-s03-spectral-low.md", which RR07 and the earlier finals use.

## RR07 (23-s04-compactified.md, lines 1–1414)

### RR07-M1 (M): lem:ii-a-7-d false as stated. CONFIRMED, grade M.

*Statement and proof.* The statement is at 999–1000: Ω is open, ∂Ω is a compact smooth hypersurface, and then Ω has
property (D) for every 𝗌. The proof is at 1002–1016. The near-boundary step at 1009 takes patches "in which
Ω = {x_1 > 0}", which assumes that Ω lies on one side of ∂Ω.

*Counterexample.* Take Ω = M ∖ S, with S a compact smooth hypersurface, and 𝗌 ≡ −1. Then Ω̄ = M, so
Ḣ^(1)(Ω̄) = H^1(M). The closure of C_c^∞(Ω) in H^1 is the kernel of the trace on S, a proper closed subspace, so (D)
fails. The trace is bounded on H^1 in codimension 1. The referee's one-dimensional model checks this exactly, and so
does my own check below.

*Grade.* The lemma contradicts the chapter's own remark at 975–976: (D) fails for a slit domain, "[[lem:ii-a-7-d]]
gives it for the domains used". The text does not handle the case elsewhere, so the statement is false and M is
right. No proof downstream breaks. The label is used only at 976 and 1024, and the one domain the text applies it to,
{r > r_0} at 1018–1019, lies on one side of its boundary. Chapter 24 has its own lemma, lem:iv5-calc-d, and does not
cite this one.

*Repair.* M1a adds "Ω lying locally on one side of it" to the statement, and M1b puts the same words into the
parenthesis of prop:ii-a-7-4. Both are correct, and together they are complete. I re-checked the proof under the
added hypothesis:
- θ is smooth, and θ = 1 on supp (1 − ψ)v.
- ϱ_ε ∗ maps distributions supported in {x_1 ≥ 0} to functions supported in {x_1 ≥ ε}.
- The symbols ϱ̂(εξ) are bounded in S⁰ uniformly in ε ≤ 1, and the strong convergence follows.

The hypothesis weakens nothing that is used.

### RR07-m1 (m): prop:ii-a-7-4, onto not shown. MODIFIED: grade m kept, impact corrected, repair closed.

*The gap.* The statement at 1022–1026 claims an isomorphism. The proof at 1028–1035 gives the lower bound and then the
upper bound "by applying (S9) to the minimal extension". Nothing shows that every element of the target is a
transform, in the extendible case or, in so many words, in the supported case. I checked the cited paper through
alphaXiv, by its identifier only (arXiv:2606.28008v1). Proposition 3.18 there (p. 67) has the same proof and the same
gap.

*The impact statement is wrong.* The referee says that "only the norm equivalence is used afterwards", but the onto
direction is used. Line 1037 carries the proposition into [[lem:ii-a-5-2]] for extendible spaces, and Chapter 18
applies that lemma to functions that are *defined* by inverse transforms on M_0, which is extendible at r = r_0
(37-s18-augmented.md 660–664):
- u_reg, in the proof of lem:iii-h1-4-1 (37-s18 916–931). Its norm is computed from χû_(reg,1);
- u_hi (37-s18 841–843);
- v_ġ and v_h, defined by contour integrals at 37-s18 944–945, in the "Inverse transform." step at 37-s18 994–997.

For such a function, a finite transform-side norm gives membership in H̄ only if the map is onto, because the lower
bound at 1033 rests on lem:ii-a-7-3 (2), which presupposes u ∈ H̄. So the referee's alternative, restating the
proposition as a two-sided norm bound, would weaken a statement used later, and it must not be taken. The grade stays
m. Nothing in the paper is false: the gap is one of proof, and it closes in a few sentences.

*Does the referee's sketch close?* Only modulo the point the referee left open. Their sketch applies the minimal
extension at each σ, which is the orthogonal projection for the σ-dependent inner product. It then needs
σ ↦ f̃(σ) to be measurable, that is, measurable dependence of the inner products in (S3), and they did not settle
this.

*Closure (patch RR07-r2-1, 8 lines, at most 109 characters).* A duality argument needs no measurability beyond that of
f itself and no property (D):
1. For f in the target and v ∈ C_c^∞(ℝ × Ω), put λ(v) := (2π)⁻¹∫⟨v̂(σ), f(σ)⟩dσ. Since v̂(σ) ∈ C_c^∞(Ω), the
   integrand is the distributional action of f(σ), so it is measurable in σ and does not depend on the extension.
2. The first bound of lem:ii-a-7-3 (1) at each σ, the Cauchy–Schwarz inequality and (S9) for −𝗌 give
   |λ(v)| ≤ C‖f‖‖v‖.
3. Extend λ to H^(−𝗌)(ℝ × X) with the same norm (by continuity to the closure, then by 0 on its orthogonal
   complement), and represent it as ⟨·, ũ⟩ by lem:ii-a-7-1 (2).
4. By Plancherel, ∫⟨v̂(σ), (ℱũ)(σ) − f(σ)⟩dσ = 0 for every such v. Testing with v = φ(t)ψ(x), with ψ in a countable
   set dense in C_c^∞(Ω), gives (ℱũ)(σ)|_Ω = f(σ) for almost every σ. So u := ũ|_(ℝ×Ω) is the preimage, with
   ‖u‖ ≤ C‖f‖.

The patch also states the supported converse in one sentence: ℱ⁻¹g pairs to 0 with every test function supported off
ℝ × Ω̄, because each ŵ(σ) is supported off Ω̄ and each g(σ) in Ω̄.

The text follows the paper's own pairing convention, ∫⟨û(σ), v̂(σ)⟩dσ at 1033. With a bilinear pairing, Plancherel
would pair σ with −σ, and the step is unchanged up to that reflection. How sure: about 90 %. The one step a careful
reader may want spelled out is the countable testing family in step 4, which is standard.

### RR07-n1 (n): t_*∂_(t_*) near K⁻. CONFIRMED.

Line 179: "(1 − ρ_K)t∂_t" holds near K⁺ only. With t_* = t − r (line 68), near K⁻ the identity is (1 + ρ_K)t∂_t. The
referee's script checks both exactly, and I re-ran it. The patch is correct and changes nothing else.

### RR07-n2 (n): lem:ii-a-5-3, the reason for the tf weights. CONFIRMED.

Line 834. ρ_tf ∼ ρ + ς and ρ_zf ∼ ς/(ρ + ς), so ρ_tf ρ_zf ∼ ς and ρ_zf is the ztf weight, while "ρ_tf ∼ ς there" is
false near ztf. My own check confirms that the product identity does not depend on the choice of defining functions.
The patch is correct and changes nothing else.

### Own findings, RR07

- **RR07-r2-2 (n).** In the proof of lem:ii-a-7-d, ψ is chosen at 1002–1003, before the patches. At 1011 the proof
  writes ψv = Σ_i ψ_iv with ψ_i supported in the patches, which needs supp ψ inside their union. The patch adds
  "supp ψ in the union of the patches chosen below". It is correct and changes nothing else.
- I re-read lem:ii-a-7-1 (933–966) and lem:ii-a-7-3 (978–997), the statements the two findings cite. Both are correct
  as written, including (2) through (3) applied to λ(v) = ⟨v, ũ⟩. Nothing else was found within twenty lines of
  999–1037.
- The RR07-m1 impact correction above is my finding. It changes no grade, but it rules out one of the referee's two
  repairs.

## RR06 (22-s03-spectral-low.md, lines 1–1426)

### RR06-m1 (m): the cokernel in thm:i-c-3-1 (1). CONFIRMED, grade m.

*The gap.* Lines 463–465 test only with φ ∈ C_c^∞(X̄°). That gives P̂(0)^(*h)v = 0 in the interior, but 𝒳_0^* (eq.
(3-1), 358–360) asks for the supported distribution P̂(0)^(*h)v in Ḣ_b^(−s,−α). A part supported on ∂_♯X is not
excluded. My one-dimensional model shows that the test class matters: L = −∂² + 1, v = H(x)e^(−x). Then ⟨Lφ, v⟩ is 0
on interior bumps, but it is φ′(0) + φ(0) = 1 for φ = e^(−x²).

*Grade.* Nothing false follows, because the right test class is at hand, so m is right.

*Patch.* The patch tests with C_c^∞(ℝ⁴)|_X̄ ⊂ 𝒳_0 and [[lem:i-a-6-1]] (d) (20-s01 1195–1197). This is how the chapter
already argues in thm:i-c-6-4 (3) at 1226–1229, and how Chapter 11 argues at σ ≠ 0 (20-s01 1500–1520). It is
correct and complete. The converse half, by Green's formula at 459–463, is unchanged.

*Uses.* The theorem is used in cor:i-c-6-6 (1297–1298, W is "the annihilator of its range") and thm:i-c-6-4 (5). Both
need exactly the corrected statement.

### RR06-n1 (n): Lemma 5-4, "e^(2iz) not tending to a constant". CONFIRMED.

On ph z = θ ∈ (0, π), |e^(2iz)| = e^(−2|z|sin θ) → 0, so e^(2iz) tends to the constant 0. The patch "constant ≠ 0" is
what the independence argument needs, and it changes nothing else.

### RR06-n2 (n): (d1) with constant 1. CONFIRMED.

def:i-c-2-1 (126–160) sums from k ≥ ⌊t_0⌋. On support reaching r̂ = 2, that sum starts at k = −1, where lowering the
weight by η multiplies the term by e^(2η). So (d1) needs C = e^η. Every use of (d1) already carries a constant
(around 1132 and 1165). Both hunks are correct.

### Own findings, RR06

None. I read 443–483 around the m site (weights, the compactness argument, the orders in Green's formula), the cited
lem:i-a-6-1 (20-s01 1188–1214) and lem:i-c-2-9 (343–354), and 1226–1232 and 1291–1302 where the result is used. Nothing further
was found.

## Patches

Each unit was applied to its own temporary copy, and both together to a third copy.

| Check | Result |
| --- | --- |
| old occurs exactly once | all 10 entries |
| longest new line | 115 characters |
| file or program names, code | none |
| [[labels]] | all resolve |
| assemble.py --check, each copy | exit 0, "labels 5511, computations cited 0, problems 0" |
| lint.py --chapters, each copy | exit 0, "62 file(s), 5511 label(s) defined, 0 hit(s)" |

The referees' own patch sets were checked the same way first, also clean. Nothing was run on P.

Final sets:
- RR07: M1a, M1b, n1 and n2 as the referee wrote them, plus r2-1 and r2-2.
- RR06: m1, n1 and n2 (n2 has two hunks), texts unchanged.

## The referees' checks

**RR07.** Re-run: geom_identities, hamilton, transforms and rr07_more, all ALL OK. They test what they claim. Two
caveats:
- rr07_more line 132, `check_bool("dist_H1(...)^2 >= 2 > 0", True)`, is hard-coded True and cannot fail. My
  r2c_checks derives that value exactly. The H¹(ℝ) reproducing kernel e^(−|x|)/2 gives the distance² of e^(−x²) from
  {w(0) = 0} as exactly 2, so the referee's figure is right and sharp.
- The ε numerics in rr07_more only illustrate the gap and prove nothing.

make_patches.py was read but not run, because it rewrites the referee's patches.json, outside my write area.

**RR06.** Re-run: c01, c02 and c03, every line True. The two c03 lines whose labels contain "fails" are labels; their
values are True. The n1 and n2 checks test simple true facts and could fail if the facts were false. The m1 gap is
logical and has no computational check. c04_patches.py was read but not run, for the same reason as make_patches.py.

## My checks and tools

Under S/fullread/R2-C/checks/:
- applycheck_c.py (be1d5814): occurrences, line lengths, names and code, labels; it builds the temporary copy.
- make_finals.py (fb1e661e): builds the finals.
- r2c_checks.py (9ab58bc4): exact sympy checks, ALL OK:
  - the H¹ kernel and the distance 2;
  - the one-dimensional cokernel model;
  - that the n2 weight identities do not depend on the defining functions.

Tools:
- Python 3.13.18, sympy 1.14.0, mpmath 1.3.0.
- alphaXiv, for arXiv:2606.28008v1 looked up by identifier. No paper text was sent.

Every job was run under the brief's prefix, at nice 19 with single threads.
