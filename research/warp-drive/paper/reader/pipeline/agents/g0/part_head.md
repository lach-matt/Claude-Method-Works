# G0: the gate for D\*, with Lemma F written at levels 0 and 3

Report only. No chapter, crosswalk or proof file was edited, nothing was committed, and nothing under method/, drive/,
extracted/ or recovered/ was read. The research record read is docket68/n1star: the solver dnsolve5.py, imported
read-only, and data/rcert5_C3R.npz. Nothing here is proved. Every number carries one of three labels:
- **computed**: floating point, mine; scripts and outputs under `scratchpad/g0/`;
- **deduced**: an argument given in this report;
- **record**: cited where it stands, mostly S-H123 and chapter 87.

---

## 0. Decision

**Verdict.**
- **D\*:** in between by the gate's rule, at the conservative estimate; **GO with the weighted closing and a
  quad-double approximant.**
- **D_A:** GO under either closing.

**The gate's quantity on D\* (computed, provisional double-precision approximant on D\*, level 3, μ optimised).**
log₁₀F₃²G = **{{D1FG}}**, which is inside the band (25, 35].
- It has three parts: the same-level Grönwall constant (log₁₀F₃² = 20.06), the cross-level commutator coupling after
  optimising the level weight μ (+{{D1X}} decades), and G(μ = 1) = 4.7 × 10³.
- **The same-level part alone gives log₁₀F₃²G = {{D1FGs}}, below 25.** The difference between the two is the
  cross-level estimate, priced with crude term counts (§3.4, §10 item 1). This is the least certain number here.
  A careful count cannot go below the floor, and could plausibly remove 1–3 of the {{D1X}} decades.
- **On the seed over D\*, log₁₀F₃²G = 7.94.** S-H123 had 10^{35.7} for F² alone, on a crude bookkeeping.
- On the Π approximant, log₁₀F₃²G = 19.18; on D_A (the D\* approximant restricted), {{A2FG}}.

**The u\* sweep (§7).**
- The gate's line F₃²G = 10^{25} falls at **u\* ≈ {{ULINE}}** on the conservative estimate. The same-level floor stays
  below it all the way to u\* = −1.1.
- The STOP line 10^{35} is not crossed at any u\* ≤ −1.1.

**What D\* needs (computed, with the conversion ε_r ≈ 2 × 10³ f, where f is the approximant's pointwise residual in
units of the curvature scale; projected precisions as in S-H123 §4).**
- *Single domain.* Ξ₁ = 4F₃²G(δ + ε_r) has log₁₀M₁ = {{D1M1}}. It needs f ≲ 10^{−37.0}, beyond the quad-double end:
  Ξ₁ ≈ {{X1qd}} at f = 10⁻³⁰ and {{X1qd2}} at f = 10⁻³⁵.
- *Weighted norm (the coordinator's addition, §8).* Ξ_w = M_w(δ_w + 2ε_w) has log₁₀M_w = {{D1Mw}}, linear in F instead
  of quadratic. It needs f ≲ 10^{−24.8}. **A quad-double approximant at f = 10⁻³⁰ gives Ξ_w ≈ {{Xwqd}}**
  (double-double, f = 10⁻²⁰: {{Xwdd}}; double: {{Xwd}}).
- *Chains of rectangles* are never better than the weighted norm: worse by ≈ e ln F for one-directional thin chains,
  and much worse for strips (§8.3–8.4). The golden partition fails piece by piece.
- **Recommendation: write L3–L5 with the weighted norm Y (lem:tl5-continuation then applies verbatim, §8.2) and budget
  for a quad-double D\* approximant.** The paper's L6 must reach f ≲ 10^{−25} (10^{−26} for a margin of 10). With
  f ≈ 10⁻³⁰, Ξ_w ≈ 6 × 10⁻⁶; with 10⁻³⁵, ≈ 6 × 10⁻¹¹.

**What D_A needs.** log₁₀F₃²G = {{A2FG}}, log₁₀M₁ = {{A2M1}}, log₁₀M_w = {{A2Mw}}.
- *Single domain:* it needs f ≲ 10^{−24.9}. A quad-double approximant gives Ξ₁ ≈ 10^{−5.1} at f = 10⁻³⁰; double-double
  gives 10^{4.9}.
- *Weighted norm:* it needs f ≲ 10^{−18.3}, which **double-double meets**: Ξ_w ≈ 10^{−1.7} at f = 10⁻²⁰.

**What changed relative to S-H123, and why the numbers fell by 15–30 decades on the seed** (each item rigorous, §4):
- the weighted energy identity halves the exponent (F² = 2e^{A+B}, not e^{2(A+B)});
- pointwise allocation of the bulk between the two characteristic families by linear programming replaces one global
  split;
- exact operator norms of the combined curvature–commutator operators on the 8-dimensional class subspace;
- zeroth-order fluxes with integrating factors on each family;
- at level 3, commutation with the seed's own Killing fields (T and the six rotations of S³), so on the seed no
  commutator error exists at all.

**What did not move.** The decisive term is the coupling to the **wave's own curvature near u\* at the envelope's peak**
(v ≈ 1.6–2.5), where ‖𝓡‖ is about 3–4 times the seed's. It costs ≈ 9 decades at level 0 and ≈ 15 at level 3 over D\*.
- A redshift multiplier buys ≤ 0.33 decades.
- Moving the k-symmetric curvature into the energy is blocked: the antisymmetric part is a median 67 % of the operator
  (§4).

**Coordination (§9).**
- The wave-gauge route needs (F1_W)–(F4_W) for the reduced problem, on bootstrap domains whose future boundaries are
  tilted to be spacelike for g. This requirement is new here: in wave gauge relative to ĝ the coordinate cones are not
  g-null, so lem:tl5-continuation must be restated with tilted D_s.
- L9 needs only an eikonal/double-null-coordinates lemma for a given metric close to ĝ, with explicit η.
- Of the double-null (F1)–(F3) work, only the chapter's second "further fact", in that quantitative form, is on this
  route's critical path.
