# R2-X — second reading of RR45

**Unit.** RR45: Ch 51, chapters/81-class-system.md, lines 1292–2536 (the file has 2536 lines).

**Verdict: CONFIRMED WITH CHANGES.** Every finding stands, at the grade the referee gave. The repair of RR45-M1 is
right in substance and closes the step. It is kept with four additions:

- the partition region of Step 6;
- the smallness of ε;
- the arc-closure argument, written out;
- a wording that avoids S_A as a function.

Three other patches are rewrapped (RR45-m2, the 121-character line; RR45-M1, the line opening with "="; RR45-n1). One
patch of my own, in Ch 53, keeps a remark consistent with the repaired Step 10.

**Files read (md5).**

| file | md5 |
|---|---|
| chapters/81-class-system.md | 71e1dd94224011717ea238b377a534eb |
| chapters/83-localised-data.md | 68354adc351ffbe441295f0a5c702c6d |
| chapters/82-vlasov.md | c37740b883dd126f45868d525e5ff208 |

- **81-class-system.md:** 1–480, 1100–2536.
- **83-localised-data.md:** 2440–2452, 3028–3040, 3236–3285, 3744–3756 and 4500–4545.
- **82-vlasov.md:** 1300–1306 and 2190–2232.

Nothing was read under notes/, proofs/, pipeline/, STATUS.md or OPEN-WORK.md.

**Times.** Start Fri Dec 18 07:36:51 UTC 2026; end Fri Dec 18 07:55 UTC 2026 (date -u).

---

## Per-finding verdicts

### RR45-M1 (M), Step 10 of the proof of thm:class-stability, 2478–2486 — CONFIRMED; patch MODIFIED

**The gap is real.** Near an axis, (Aug3) has the form

    P_A(Θ_A) = ζ_A (partition of S_A^ax and the off-axes right side) + (1 − ζ_A) S̊_A

(Step 6, 2362–2376; 278). Subtract the Raychaudhuri equation for □_g u_A. Where ζ_A < 1 the defect equation then
carries the term (1 − ζ_A)(S̊_A − S_A(U′)), which does not vanish with (D, Δ_A).

Step 6 makes ζ_(A′) vanish in two places:

- on 𝒰_(r_B) about each point where an adapted boundary B of another family meets an axis (2369–2371);
- near the points where a component that is not adapted meets an axis (2372–2373).

The base {ρ2 ≤ δ1} ∩ Σ_τ0 ∩ Ω_U at 2482 is a full neighbourhood of the axis in the first slice, so it contains such
points. Example: cor:class-two-dust, the outgoing family at the inner sphere {R = a} (2491–2499). So the Gronwall
argument does not close on 𝒯′_A as written.

The cited bound does not help either. lem:class-leaf-differences (b) (1797, proved at 1825 with D := Σ) needs Δ_A on all
of 𝒰_(2δ). That is why the original set had to contain a full neighbourhood of the axis.

**The grade.** M is right. Step 10 gives Δ_A = 0, which is what makes the solution a solution of the class system. The
uniqueness paragraph (2454–2455) and later chapters use it: 82-vlasov.md:2213, and 83-localised-data.md:3033, 3749
and 4540.

**The replacement, tested.** The referee's set is the P_A-tube of T_(τ0,U)(S_A) ∪ L_A, with L_A the leaves of u_A over
the disc {|y| ≤ δ1} that come within δ1 of T_(τ0,U)(S_A). It works:

- **(i) The set lies in {ζ_A = 1}.**
  - Each leaf over the disc has size at most C δ1 (|h(y) − h(0)| ≤ C_L |y|², 2236). So L_A lies within C δ1 of
    T_(τ0,U)(S_A), and that set lies within C ε of S_A (2358).
  - By comparison of ordinary differential equations (|P_A − P̊_A| ≤ C ε), the tube lies within C (δ1 + ε) of 𝒯̊_A.
  - (H2′) keeps 𝒯̊_A at positive distance from every point where ζ_A must vanish. So {ζ_A = 1} contains a uniform
    neighbourhood of 𝒯̊_A, and the tube lies in it for δ1 and ε small.
- **(ii) The slices D_τ are closed under the arcs of U′ near the axis.**
  - U′ has p_A = du_A and Θ_A = □_g u_A on Ω_U. Its arcs are pieces of the level sets of u_A (last statement of
    lem:class-leaf-differences, 1804–1808).
  - P_A(u_A) = 0, and the flow commutes with G. So the backward flow maps the arc of x ∈ D_τ ∩ 𝒰_δ to a connected curve
    in the meridian half-plane, in a level set of u_A in Σ_τ0, from the axis (invariant, as [P_A, K2] = 0) to x0. That
    curve has ρ2 ≤ 2δ e^(L (τ1 − τ0)) ≤ δ1.
  - The level set is a graph over the disc there, since ∂_z u_A ≠ 0 near the axis. So the curve is the arc of x0.
  - x0 lies in the base with |y| ≤ δ1. Its whole leaf is then in L_A: either x0 is on a leaf of L_A, or x0 is in
    T_(τ0,U)(S_A) and its leaf meets that set.
  - Every point of the arc therefore lies in the tube. The arcs stay in Ω_U, as in Step 6: near an adapted boundary of
    the same family that boundary is itself a leaf, and the other boundary points are at positive distance.
- **(iii) The cited lemma gives what is used.** lem:class-leaf-states (c) (1632–1637) with U′ in the first slot needs
  four things, and all hold:
  - bounds (M, c) for both states (U′ ∈ 𝔅′, 1789–1791);
  - δ ≤ r_1/2 (4δ_0 ≤ r_1);
  - a measurable G-invariant D;
  - arcs of U′ in D.

  It gives ‖σ[U′] − σ[U]‖ on D ∩ 𝒰_δ by C ‖Δ_A‖ on D ∩ 𝒰_(2δ), with C independent of D and δ. The factor
  σ[U] + σ[U′] is bounded by (b) of lem:class-leaf-differences. Finitely many 𝒰_δ(p) cover the part of D_τ within
  δ_* (≤ δ) of the axes where S_A^ax is used.
- **(iv) Flux, covering and data.**
  - The tube's lateral boundary is ruled by integral curves of P_A. Where the tube meets a lateral boundary of Ω_U,
    the flux has the good sign (lem:class-transport).
  - 𝒯′_A contains the tube 𝒯_A ⊃ supp q_A. So B_g T = Σ Δ_A q_A p_A is controlled, and Δ_A = 0 on 𝒯_A follows.
  - Δ_A = 0 on Σ_τ0 ∩ Ω_U.
  - The first paragraph of the off-axes Step 10 holds on Ω_U: it is simply connected, and (c) of
    def:class-admissible follows from (a) and (b), which def:class-adapted establishes for Ω_U.

The later chapters already argue this way. Ch 53 estimates defects on arc-closed sets with lem:class-leaf-states (c)
(83:3744–3756), and at 83:4540–4543 it writes the partition combination explicitly. Confidence that the modified
replacement closes the step: about 90 %.

**Changes to the referee's text (in patches.final.json).**

1. **The partition region.** "The equation above holds where ζ_A = 1" is incomplete. Where Step 6's partition also uses
   the off-axes right side, P_A(Δ_A) is the weighted combination of the display and eq:class-defect. Both are linear in
   Δ_A, with a bounded coefficient there; the referee listed this only as a point to confirm. I added one sentence.
2. **The smallness of ε.** "δ1 > 0 is so small" became "δ1 > 0 and ε are so small", since the C ε term needs it.
3. **The arc-closure step.** It was only implied ("carries level sets into level sets"). It is now written out: the flow
   carries the arc into the leaf of a base point with |y| ≤ δ1, a leaf of L_A. The text also says the arc lies in Ω_U,
   as in Step 6.
4. **S_A.** "S_A" as a function is avoided ("the off-axes right side"): the same paragraph uses S_A for the support
   sets (see the S_A note below).
5. **Line breaks.** The text was rewrapped. No line starts with "=" (the coordinator's lint hit at 2489), and every line
   is ≤ 120 characters.

**Downstream.** Every use of the label and of "Step 10 of the proof of thm:class-stability" was checked:

| site | what it uses | effect of the repair |
|---|---|---|
| 82-vlasov.md:2194–2213 | the pair's defects "on the sets of Step 10" | holds with the new sets |
| 83:3033, 3749 | U′ ∈ 𝔅′ | kept by the patch |
| 83:4540 | the display | unchanged |
| 03-theorems.md:374, 90-scope.md:195 | the statement | unchanged |
| 83-localised-data.md:3258–3261 (rem:loc-axis-scope (ii)) | the Step 10 set, described as "a whole neighbourhood of the axis" | stale; see RR45-r2-1 |

The repair weakens no statement.

### RR45-m1 (m), lem:class-leaf-reference (o) Step 1, 2068–2070 — CONFIRMED; patch kept as written

The statement of lem:class-volterra (1488–1490) asks for second derivatives of C3 = γ3(∂_z, ∂_(y1))/r and
D3 = (γ_11 − B3)/r². Those need the C³ and C⁴ norms of γ3. The claimed dependence on C² norms (2030, 2067–2069) therefore
does not follow from the citation.

It is true by the route the patch names. Step 2 of the proof of lem:class-leaf-states writes G through
γ_zz, γ_z1, γ_11, γ_22 and their first derivatives (eq:class-leaf-g, 1664), with C3 = ∂_(y2) γ3(∂_z, ∂_(y2)) (1655). So:

- G and ∂_q G need the 1-jet of the metric;
- ∂_z G needs its 2-jet and ∂_z H;
- and these are all that the proof of lem:class-volterra uses of G (C_0, C_1, C_2; 1499–1500).

Grade m: wrong as written, nothing broken. (b′) needs C³ norms for ∂_r ∂_z E_L (2114) and assumes them, so it is not
affected.

### RR45-m2 (m), lem:class-leaf-tame (ii), 2201–2202 — CONFIRMED; patch kept, rewrapped

With ‖W − W̊‖_(C^5) ≤ r, W = (g, ∂g, p_A, Θ_A), the metric g is in C^6 but p_A and Θ_A only in C^5.

- Six (t, z0)-derivatives of g_X ∘ Λ_X contain (∂_z g_X) ∘ Λ_X times a sixth derivative of h_X. That needs ∂_(z0)^6 s_X,
  hence six derivatives of W_X (∂_z^6 p_A), which are not bounded.
- **Five is right and proved:** h_X is bounded to order five (2201), and g_X is in C^6. The claim is even redundant,
  g being a component of W_X ∘ Λ_X.
- **Nothing uses the sixth order.** (iii) needs pointwise bounds only for factors with a ≤ 4 derivatives; factors with
  a ≥ 5 go through H³ ⊂ L^∞. The ω_g ∘ Λ_U bound at order five follows from ‖ω_g‖_(C^5) ≤ r.

The new line was 121 characters. Lines 2201–2204 are now refilled (max 119), with "∂_y² η" kept on one line.

### RR45-n1 (n), 2065 — CONFIRMED; patch reworded

lem:class-phase-axis concerns gradients of invariant functions. Its argument (rotations fixing the point) applies to the
invariant covector p_V; p_V(K1) = 0 by the reflection φ1 ↦ −φ1. The fact is right and nothing else changes.

New wording: "the spatial part of the invariant covector p_V is p_V(∂_z) dz (the argument of [[lem:class-phase-axis]])".
This reads more directly than the referee's parenthesis, and lines 2065–2066 are refilled.

### RR45-n2 (n), 1681 — CONFIRMED; patch kept as written

eq:class-leaf-g-bounds gives |∂_z G| ≤ C_1 (r + |q|) ≤ (1 + r_2) C_1 on R, and r_2 ≤ ρ1(p)/16 need not be ≤ 1.

- The map 𝒯 runs only over r ≤ r_0 ≤ 1 and |q| ≤ δ_p ≤ 1, where 2C_1 holds.
- The Lipschitz constant (2C_1) r_0/2 + C_2 (r_0 + δ_p) ≤ 1/4 + 1/4 matches the text at 1682.

The patch changes nothing else.

---

## Own findings

**RR45-r2-1 (n), 83-localised-data.md:3259–3261 (rem:loc-axis-scope (ii)).** The remark says a further family with
density at an axis inside F "would need its expansion defect to be estimated on a region that contains a whole
neighbourhood of the axis on which its cut-off ζ_A equals 1, as in Step 10 of the proof of [[thm:class-stability]]".

After RR45-M1, Step 10 no longer uses a whole neighbourhood: it uses a set inside {ζ_A = 1} that is closed under the
arcs from the axis. Step 6 already announced that set (2373–2374), and sec:loc-t5 uses it (83:3279–3281). The patch
replaces the description: "a region on which its cut-off ζ_A equals 1 and which contains, with each of its points near
the axis, the arc of the leaf through that point from the axis".

- The remark's conclusion ("Neither case is treated here") and its "while ζ_A must vanish near the points where the
  cones meet the axes" are unchanged.
- It is a scope remark; no proof uses it.
- The patch lies in RR48's range. No patch in any RR*/patches*.json touches it (checked by script).
- Confidence in the wording: about 80 %. If the coordinator prefers to leave Ch 53 to RR48's second reader, drop this
  entry; RR45-M1 does not depend on it.

**The rest of the local look found nothing to grade.** Read in the twenty lines around each site and in the statements
cited:

- (o) Steps 2–3 of lem:class-leaf-reference: the constants 4C_1, 3/4, r_V/32 and 3r_V/4 are correct;
- (i)–(iii) of lem:class-leaf-tame;
- Steps 3–5 of lem:class-leaf-states;
- the display of Step 10;
- cor:class-two-dust;
- lem:class-volterra and the last statement of lem:class-leaf-differences.

**Ungraded observation, outside the twenty-line window.** In the uniqueness paragraph (2453–2455), "a solution U′ of
the augmented system there as in that Step 9" asks for Θ_A solving (Aug3). Near the axes (Aug3) is no longer an
ordinary differential equation along P_A: σ_A[Θ_A] is non-local in the slice. Existence of such a Θ_A for the given
development follows from [[thm:class-kato]] (a) applied to the Θ-rows alone, with (F2) from lem:class-leaf-differences
(b), and a Gronwall bound. The text does not say so. Logged for the coordinator; not patched.

## Coordinator notes addressed

1. **Lint hit at 2489** (a line opening "= 0, …" in RR45-M1). Rewrapped. No new line starts with =, |, -, +, *, >, # or
   digits followed by a full stop; checked by script.
2. **The 121-character line of RR45-m2.** Refilled; every new line of every patch is ≤ 120 characters.
3. **RR43-r2-1 (thm:vlasov-n-approximant, N ≥ 1 → N ≥ 2).** Ch 51 never cites that theorem. Its only references into
   Ch 52 are lem:vlasov-symmetrizer, prop:vlasov-scaled-correction (1276–1277) and ch:vlasov in rem:class-scope (2533).
   The "N ≥ 1" at 81:899 is the Kato extension and is unrelated. Nothing to change.
4. **R2-S on Step 9's U (off-axes Step 9 at 1215 defines U as the differences).** In this unit U denotes the solution
   or state in four places:
   - def:class-adapted;
   - Steps 3 and 10;
   - "U a solution … on its own adapted domain" (2403);
   - "U′ := U with Θ_A replaced" (2478).

   It denotes Step 9's difference vector in three places:
   - 2395, "the unknowns U of that Step 9", bridged by "the states of 𝒟_ρ";
   - 2400, ‖U(τ)‖_(H^k) ≤ η_ρ ρ;
   - Smoothness, 2439–2441, ‖U‖_(H^σ).

   At 2438–2439 both meet in one line: σ_A[U] and U ∈ 𝔅 (a state) beside ‖U‖_(H^σ) (the difference). The norm of the
   difference is what lem:class-leaf-differences (a) uses (𝒩_σ(U) ≤ C ‖U‖_(H^σ)), so the reading is forced. No real
   ambiguity; no patch.
5. **R2-S on S_A (sets and function).** In this unit S_A is the function at 2367 ("S_A of thm:class-stability-off-axes")
   and 2392 ("ζ_A S_A"). It is the support sets in the statement (2340, 2345–2348), Step 3 (2357–2358), Step 10 (2481)
   and cor:class-two-dust (2498–2501). Context decides each case.

   The only place where the two would meet in one paragraph is the repaired Step 10. My text therefore says "the
   off-axes right side" and keeps S_A for the sets. Not renamed.
6. **Overlap.** RR44's final patches end at line 1165; RR45's begin at 1681. Script check against every
   RR*/patches*.json present: no overlap.

## Checks run

**Tools.** python3 3.13.18, run at nice 19 under the brief's limits.

**The referee's scripts.** All four print ALL OK.

| script | what it shows | can it fail? |
|---|---|---|
| flat_model.py, hardy_constants.py | items the referee found right; they test what they claim | yes |
| leaf_algebra.py | eq:class-leaf-g in the 1-jet form behind RR45-m1, and the Step 10 display | yes, a real test |
| m2_chain.py | the term g′(h) h^(6) of RR45-m2 exists | no: a chain-rule identity. It illustrates the term, it does not show that the bound fails. RR45-m2 rests on the argument, which I checked by hand. |
| build_patches.py | old strings, overlaps, new lines ≤ 120 | yes, but it measures only the new text's own lines, not the source line it lands in, and it has no line-start rule. That is how the 121-character line and the "=" start slipped through. |

No script tests RR45-M1, which is a logical gap. I checked it by hand (above).

**My builder.** R2-X/checks/build_final_RR45.py builds RR45/patches.final.json from the exact chapter text and checks
five things. All pass.

- Each old string occurs once.
- New lines are ≤ 120 characters.
- No new line starts with a Markdown marker.
- Labels resolve.
- There is no overlap within the set or with any RR*/patches*.json.

**Scratch copies of P** (chapters, assemble.py, lint.py, OUTLINE.md, STYLE.md):

| copy | patches applied | assemble.py --check | lint.py --chapters |
|---|---|---|---|
| (a) | the six final patches | problems 0 | 0 hits |
| (b) | RR44/patches.final.json (13), RR48/patches.json (5) and RR45/patches.final.json (6), all applying uniquely | problems 0 | 0 hits |

## Files

- **This review:** R2-X/REVIEW.md
- **RR45/patches.final.json:** 6 entries — RR45-M1 (modified), RR45-m1, RR45-m2 (rewrapped), RR45-n1 (reworded),
  RR45-n2, RR45-r2-1 (own, 83-localised-data.md); md5 8ab997d68f15365ee5e061ea680d1c20
- **R2-X/checks/build_final_RR45.py:** md5 5438d2015e34e08a90222b9e9d9e78c0
