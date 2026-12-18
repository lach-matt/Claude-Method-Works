# W-NS04: repair of N-S04-M1

N-S04-M1 says that hypothesis (B) of thm:ii-a1-5-4 is cited in a weaker form than it is stated. (B) asks for
𝖧𝗌 ≤ 0 on a phase-space neighbourhood of the backward segments. The sites in s06, s07 and s09 hold the sign only on the
characteristic set.

## Verdict

**The gap is real, at grade M.** R2-AF confirms it independently, and its grade agrees.

- **The proof uses the neighbourhood.** In prop:ii-a1-5-3, the last term of Q_ε is 2(𝖧_f𝗄) log ρ_∞. It must be
  nonnegative on the set W. W is a phase-space neighbourhood of the box, and the box is not inside Char(L).
- **The cited sources give the sign only on ∂Σ^± or Σ:**
  - s05 prop:ii-c-5-1 (2);
  - the slab orders of s07 (668, 1255);
  - s09 lem:ii-f-7-3 (b).
- **s19's (C3) does not help.** It is the only proof of a sign off Σ, and it does not cover these sites.
- **Positive rescaling does not help.** It preserves monotonicity on Char(L) but not off it, because
  H_(aℓ) = aH_ℓ + ℓH_a (c05 E2).

So at s06, s07 and s09 the theorem is cited under a hypothesis it does not state.

## Route and why

**Route (b): a second form of (B).** It asks for 𝖧𝗌 ≤ 0 only at the points of Char(L) in a neighbourhood of the
segments. The second form is proved inside prop:ii-a1-5-3 by a Hadamard split.

- **Correctness first.** The second form is the standard hypothesis, and the device that proves it is the standard one.
  It is the same pattern as RW12-s01-2 in s01. Every computation it rests on is checked below, with controls.
- **Least change to the statements used later.**
  - Route (b) only weakens hypotheses: (B) of thm:ii-a1-5-4, the sign hypothesis of prop:ii-a1-5-3, and (L4) and (O).
    So every conclusion that later chapters use stands as written.
  - The later chapters change only where they quote (B).
  - No definition changes. That includes s07:668 and 1255, def:ii-c-2-4 and prop:ii-c-5-1.
  - No statement of lem:ii-a1-4-1 or lem:ii-a1-4-2 changes. The extra term is handled inside the new paragraph of the
    proof.
- **Route (a) was rejected.** It would strengthen prop:ii-c-5-1 (2) to a neighbourhood sign. That changes a statement
  used in s08, s10, s18, s19 and Ch 65, and it changes s07's definitions. Each site would also need a margin that
  survives its rescaling and its perturbation ball (R2-AF §7).
- **lem:ii-d-2-1 (s06) is not cited.**
  - It is the same device, but it needs its J_ε exactly in S̃^(2𝗌−m), and the logarithm here loses δ.
  - Citing it from s04 would also be a forward reference.
  - The factored form Υ_ε = Ǎ_ε^*Op(υ)Ǎ_εL avoids both problems.

## The argument

The following is inserted after the uniformity paragraph of prop:ii-a1-5-3 as W-NS04-2, and the statement names the
second form (W-NS04-1). Notation was checked against s04 for clashes:

| New symbol | Replaces, to avoid a clash |
|---|---|
| 𝒩 | N, which is the Sobolev order |
| C_ρ | C_ℓ, used at s04:1795 |
| ψ_ℓ | θ, which is close to θ_ε |
| Υ_ε | T_ε, which would read as T_t of lem:ii-a1-4-1 |

d_ℓ, K_3, 𝖵, υ, f_− and g̃ are unused in s04.

1. **The characteristic set is regular near γ.**
   - Put ℓ_∞ := ρ_∞^mℓ, which is homogeneous of degree 0, and F := 𝖧_f𝗄 = 𝖧_f𝗌.
   - Then 𝖧 = ρ_∞⁻¹H_(ℓ_∞) − mℓ_∞ρ_∞⁻²H_(ρ_∞), so the coefficients of 𝖧 in the ρℬ charts are at most
     C_ρ(|dℓ_∞| + |ℓ_∞|) (c03 A1, A2, B1). C_ρ depends only on ρ_∞ and the charts, so it is uniform in L.
   - The chart coordinate fields are uniformly bounded combinations of b-vector fields (proof of lem:ii-a1-5-1). 𝖧 is
     continuous and nonzero on γ, so it has a b-frame coefficient bounded away from 0.
   - So the largest chart coefficient of 𝖧 is at least 2C_ρc_ℓ near γ. Hence |dℓ_∞| ≥ c_ℓ wherever |ℓ_∞| ≤ c_ℓ,
     uniformly up to the faces. This is R2-AF item 4.
   - The control c03 C1 shows why 𝖧 ≠ 0 is needed: at a radial point 𝖧 = 0 while dℓ_∞ ≠ 0, so 𝖧 ≠ 0 is what gives
     the lower bound, not dℓ_∞ alone.
2. **Retraction.**
   - Take δ and δ_1 so that the box with 4δ and 4δ_1 lies in O, in 𝒩 and in the neighbourhood of step 1. Work on
     K_3, the box with 3δ and 3δ_1.
   - 𝖵 is the chart gradient of ℓ_∞ divided by its squared length, patched together. So 𝖵ℓ_∞ = 1, |𝖵| ≤ C/c_ℓ, and 𝖵
     has d_0 − 1 derivatives.
   - z and y are uniformly Lipschitz (lem:ii-a1-5-2). So a curve of length less than d_ℓ that starts in K_3 stays in
     the 4-box.
   - With Cη_ℓ < c_ℓd_ℓ, the curve exp(−sℓ_∞(p)𝖵)p, s ∈ [0, 1], ends in Char(L) ∩ 𝒩, where F ≤ 0.
3. **The split.**
   - Put f_− := ψ_ℓF(exp(−ℓ_∞𝖵)·) and g̃ := ψ_ℓ∫_0^1(𝖵F)(exp(−sℓ_∞𝖵)·)ds + (1 − ψ_ℓ)F/ℓ_∞.
   - Hadamard's lemma gives F = f_− + g̃ℓ_∞ with f_− ≤ 0 on K_3 (c02 A, B).
   - f_− has d_0 − 1 derivatives and g̃ has d_0 − 2, as the commutant symbols do. The retraction is built by a flow,
     not by a closest-point map, so nothing depends on compactness or continuity at the faces.
4. **Commutant.**
   - f_− replaces 𝖧_f𝗄 in Q_ε and in λ, and W becomes the set over the interior of K_3 with ρ_∞ < 1.
   - Then ςH_ℓ(ǎ_ε²) = −b_ε² − b_(e,ε)² + e_ε² + q_εℓ modulo order −∞, with q_ε := ǎ_ε²υ and
     υ := 2ζg̃ρ_∞ log ρ_∞⁻¹, using μρ_∞^m = ρ_∞ (c01 B1).
   - υ does not depend on ε and has order −1 + δ. q_ε has order **2𝗌 − m + δ** (c01 B2, B3; c04). The controls are
     c01 B4–B6: a power ρ^m in υ, or a dropped μ, fails except at m = 1.
   - Υ_ε := Ǎ_ε^*Op(υ)Ǎ_εL has order 2𝗌 + δ.
   - Op(q_εℓ) − Υ_ε has order 2𝗌 − 1 + δ, by prop:ii-a1-2-4 (b), (c) with φ_0ǎ_ε = ǎ_ε.
   - The inequality gains the term Re⟨Op(υ)Ǎ_εLw, Ǎ_εw⟩.
5. **lem:ii-a1-4-1 (iii) with the term (R2-AF item 1).**
   - Step 1 is weak × strong: Ǎ_εLw_t ⇀ Ǎ_εLv in H^((1−m)/2), Ǎ_εw_t → Ǎ_εv in H^((m−1)/2), and Op(υ)^* has order
     ≤ 0.
   - Step 2: by eq:ii-a1-4-4,
     |⟨Op(υ)Ǎ_εLv, Ǎ_εv⟩| ≤ C(‖GLu‖_(𝗌−m+1) + ‖χu‖_(−N))‖v‖_(𝗌−1+δ). For δ ≤ ½ this is absorbed by (c) of Step 2
     (c04: absorption for δ ≤ ½; the controls δ = 1 and a q one order higher fail).
   - lem:ii-a1-4-2 uses lem:ii-a1-4-1 only through eq:ii-a1-4-3, at 𝗌_j with 𝖧_f𝗌_j = 𝖧_f𝗌. s06:194 says the same of
     the analogous lem:ii-d-2-1.
6. **Perturbations (R2-AF item 2).**
   - For L′ near L, the largest coefficient of 𝖧′ on the 4-box is at least C_ρc_ℓ. So the construction runs with
     c_ℓ/2 and η_ℓ/2, the same d_ℓ, K_3, W, ζ, C_z and localisers.
   - If Char(L′) misses the 4-box, then |ℓ′_∞| ≥ η_ℓ/2 on K_3, f′_− = 0 and g̃′ = F′/ℓ′_∞.
   - The perturbed curve need not be characteristic.

**Why it is correct off Char(L).** If the neighbourhood misses Char(L), the second form asks nothing, and the
proposition still holds. f_− = 0 and the whole of F is absorbed through ‖GLu‖, which is consistent with the elliptic
estimate there.

**The family that the first form cannot reach (c05 E1).** Take 𝗌_k = s_0 + k t ℓ_∞ in a model with 𝖧 = ∂_t, so that 𝖧𝗌_k = kℓ_∞. The
first form fails on every neighbourhood, and the second form holds, with f_− = 0 and g̃ = k. The rem example
(c05 E3) fails both forms, as it should.

## The patches

There are 17 patches, all with chkpatch 0 bad. All lines are at most 120 characters, and no wrapped line has a
forbidden start.

| Id | Chapter, line | Change |
|---|---|---|
| W-NS04-1 | s04:2076, prop:ii-a1-5-3 statement | adds "or, in the second form, with 𝖧_f𝗌 ≤ 0 at the points of Char(L) in such a neighbourhood" |
| W-NS04-2 | s04:2222 | adds the paragraph *The second form.*, the argument above, ending ∎ |
| W-NS04-3 | s04:2236–2237, (B) | adds "; or, the second form of (B), 𝖧𝗌 ≤ 0 at the points of Char(L) in such a neighbourhood." |
| W-NS04-4 | s04:2273, thm proof | "Under the second form of (B), [[prop:ii-a1-5-3]] is used in its second form, for L and for L′." |
| W-NS04-5 | s04:2281, *The index* | g̃ has d_0 − 2; the orders of υ, q_ε and q_εℓ join those for M′; the count is unchanged |
| W-NS04-6 | s04:2289, rem | see the note below |
| W-NS04-7 | s04:2333, (O) | "When 𝖧𝗌 ≤ 0 on U, or at the points of Char(L) in U, …" |
| W-NS04-8 | s04:2369–2370, (L4) hypothesis | adds ", or, in the second form, at the points of Char(L) in such a neighbourhood." |
| W-NS04-9 | s04:2375, (L4) uniformity | adds ", or, in the second form, at the points of Char(L′) in it" |
| W-NS04-10 | s06:1047, (P1) | "provided 𝖧𝗍 ≤ 0 at the points of the characteristic set near it (the second form of (B))" |
| W-NS04-11 | s06:1113, *Uniformity* | adds "whose (B) holds for each such P in its second form, by [[prop:ii-c-5-1]] (2), which is stated for every g in its ball" |
| W-NS04-12 | s06:1641, (P1_k) | "provided 𝖧𝗍 ≤ 0 at the points of the characteristic set near it" |
| W-NS04-13 | s07:1287 | "with ±𝖧𝗌 ≤ 0 on ∂Σ^±, the second form of its (B)", in the wording of N-S04-n1 |
| W-NS04-14 | Ch 71:1109, (D5) symbols | "in the second form of [[prop:ii-a1-5-3]] υ (−1 + δ), q_ε = ǎ²υ (2𝗌_j − m + δ) and q_εℓ (2𝗌_j + δ)" |
| W-NS04-15 | Ch 71:1110, (D5) Sobolev orders | adds 𝗌_j − 1 + δ |
| W-NS04-16 | Ch 71:1227, increment sentence | names g̃, which has d_0 − 2; the increment stays 2 |
| W-NS04-17 | Ch 71:1129, proof of the lists | adds "with its paragraph on the second form" |

**W-NS04-6, the remark (rem:ii-a1-hypotheses).** It adds four points:
- the second form;
- what fails in [Hin26c] is the localisation near WF′(B), not the restriction to Char(L);
- the uses in s06, s07 and s09 rest on the second form;
- a positive rescaling preserves the second form only.

It also says that the remark's example fails both forms.

## Later uses and their status

| Site | Status |
|---|---|
| s04:27, 489, 1421, 1563, 2345, 2380, 2498 | Structural citations. They cite the theorem's existence, d_0 or the hypotheses by reference. Unaffected (R2-AF agrees). |
| s04:2255–2273 (thm proof) | Covered by W-NS04-3 and W-NS04-4. "As the neighbourhood in (B) is open, …" holds verbatim for either form. |
| s04 (O) 2333, (L4) 2357–2377, prop:ii-a-9-2 (2433–2498) | Patched (W-NS04-7 to -9). prop:ii-a-9-2 takes "the hypotheses for L" of (L4). The commuted system has principal symbol ℓ Id, so Char is the same, and the second form carries over. |
| s06:212 | Cites the commutator paragraph, which is unchanged. |
| s06:303 | Cites ψ of sec:ii-a1-5-2, which is unchanged. |
| s06:1045 (P1) | Patched (W-NS04-10). The sign comes from prop:ii-c-5-1 (2) on ∂Σ⁺, which is the second form. |
| s06:1113 (uniformity) | Patched (W-NS04-11). prop:ii-c-5-1 (2) holds for every g in the ball, which gives the theorem's perturbation clause in the second form. |
| s06:1638–1641 (P1_k) | Patched (W-NS04-12). Follows from (L4) through prop:ii-a-9-2. |
| s07:722 | N-S04-n1 (confirmed, applied before mine). With the second form, its wording is now exactly the hypothesis. |
| s07:1287 | Patched (W-NS04-13). |
| s07:668, 1255 (definitions) | Unchanged. Slab orders satisfy the second form. |
| s09:543, 615 | **No patch.** Both cite lem:ii-f-7-3 (b), "non-increasing along the future null-bicharacteristic flow", which is on Σ and so is exactly the second form. (b) is stated for every k small in the norm of prop:ii-c-5-1 (2), which covers the uniformity in ε at 615. This is why R2-AF item 5's s09 entry needs no wording. |
| Ch 71:1106–1115 (D5) | Patched (W-NS04-14, -15). The orders lie in the existing ranges (below). |
| Ch 71:1129–1130 | Patched (W-NS04-17). |
| Ch 71:1140 | Smooth P_+, P^ε_+, P_0. Unaffected. |
| Ch 71:1192 | No new (e) or (f) expression. The new term uses prop:ii-a1-2-4 (a)–(c) only. |
| Ch 71:1227 | Patched (W-NS04-16). The increment stays 2. |

There is no use in the front matter, in 03-theorems or in 90-scope.

## Ch 71 (Ch 49) count

**The increment stays 2.** g̃ has d_0 − 2 derivatives, as the commutant symbols do. Even a conservative increment of 3
would leave D_0 = 𝔐(100) + 4 = 20,104 (attained at (Γ)) and d = 20,180. The c04 control: an increment of 5 would give
20,105 and 20,181.

The new orders were checked at all 13 parameter sets of lem:fwd-box (c04):

| Quantity | Range checked | Box |
|---|---|---|
| υ | −1 + δ | — |
| q_ε | 2𝗌_j − m + δ, in [−70, 22] + δ at the largest site | [−71, 71] |
| q_εℓ and Υ_ε | 2𝗌_j + δ, in [−68, 24] + δ | [−71, 71] |
| New Sobolev order 𝗌_j − 1 + δ | — | [−51, 38] |

The c04 controls σ_* = 36 and N = −4 fail.

The Sobolev lower bound tacitly needs N ≥ −m − 1. This holds at every parameter set (N ≥ 0), and the listed
𝗌_j − ½ + δ_0 rests on the same condition. As an observation only: 𝗌_j − 1 + 2δ (Step 2 (a)) is used but not listed.

**The coordinator's points.**
- The (D5) list names q_ε and its symbol q_εℓ.
- Υ_ε (R2-AF's T_ε) is an operator. The (D5) list names symbols, so its order appears as that of q_εℓ.
- The increment sentence names g̃.

## R2-AF's six items

| Item | How it is covered |
|---|---|
| 1. lem:ii-a1-4-1 (iii) | Step 1 and Step 2 additions, inside the new paragraph. The lemma's statement is not edited. |
| 2. Perturbations | c_ℓ/2 and η_ℓ/2. f′_− = 0 when Char(L′) misses the box. The curve need not be characteristic. |
| 3. Order of q_ε | 2𝗌 − m + δ. Υ_ε has order 2𝗌 + δ, and the bound is ‖Ǎ_εLv‖‖v‖_(𝗌−1+δ). |
| 4. dℓ_∞ ≠ 0 at the faces | Step 1 of the argument, via b-frames. |
| 5. Wording at the sites | s06 (P1), (P1_k) and uniformity; s07:1287; s07:722 by n1. s09 needs none (see above). |
| 6. Restatements | (O), (L4) ×2, the uniformity paragraph (inside W-NS04-2) and the rem. |

## R2-AF's tentative n (r2-a), judged

**It is real, at grade n, pre-existing and independent of the route.**

- **s06.** Backward segments near {t^♭_* = 1} can pass into Ω ∖ Ω_*. prop:ii-c-5-1 (2) states the sign over Ω_*. Its
  proof works over Ω_I ∪ Ω_ι ⊂ Ω (s05:1175 says lem:ii-c-4-1 (a) holds over Ω).
- **Why "over Ω" may not be enough.** Ω_* may meet ∂Ω, since F can equal 1, for example at ρ = 0 where t^♭ = t_*. So
  "over Ω" may not give a full neighbourhood of a segment that ends at the initial face.
- **s07.** The r-slab curves that reach {r > b} have the same shape. R2-AF notes the constructed r-slab orders equal
  s_in there, so that site is vacuous for them.
- **Not patched.** It is not within N-S04-M1, and a patch would edit prop:ii-c-5-1 (2) or s07's definitions, which is
  route (a)'s cost.
- **Recommended direction.** State (2) "over Ω", or "near Ω_*", after checking the proof's reach. Alternatively, note at
  s06 (P1) that the segments are taken inside Ω_* before their entry into {t^♭ < 1}, where u = 0 and control is free
  (P2).

## Checks

All checks are in W-NS04/checks/. They were run with python3 -I (3.13), sympy 1.14 and mpmath.

| Script | md5 | Result | What it checks |
|---|---|---|---|
| c01_identity.py | b289509214a0e642dd80c758e6586825 | 11 PASS, 0 FAIL | the commutant identity with f_− and the υℓ term; orders; sign of λ; controls (log sign, ρ^m, dropped μ) |
| c02_hadamard.py | 50bd111a819436d9d8c62072b662b69d | 12 PASS, 0 FAIL | retraction, Hadamard split and f_− ≤ 0, in an exact model and by RK4/Simpson; the first form fails off Char; controls dℓ = 0 and F > 0 on Char |
| c03_char_bound.py | 2a532ffc467c47fc35a1bbc6d5abbd16 | 5 PASS, 0 FAIL | 𝖧 = ρ⁻¹H_ℓ∞ − mℓ_∞ρ⁻²H_ρ; the coefficient bound (worst ratio 1.9999 over 2000 points); controls wrong sign and radial point |
| c04_orders.py | 1b2e4eb15fa400947ff5dae80b112a2f | 20 PASS, 0 FAIL | orders, absorption for δ ≤ ½, the Ch 71 ranges at all 13 sets, D_0 and d; controls |
| c05_examples.py | bfee104b396d580c652d53a7259d49ec | 9 PASS, 0 FAIL | the family 𝖧𝗌 = kℓ_∞; rescaling; the rem example fails both forms |
| c06_apply.py | b749419bd997d02cad605680c31bdc46 | 10 PASS, 0 FAIL | applies the other sets, then mine: each old string is unique, longest line 120, no bad starts; controls for a duplicate old string and a long line |

## Texts written against

The patches were written against these chapter texts:

| Chapter | md5 |
|---|---|
| 23-s04-compactified.md | 498bf0726d3a50379d0ffb38d01b3489 |
| 25-s06-regularity.md | 2583b69b691c637050f806298336d81e |
| 26-s07-energy.md | 2a1fb9ba24ca49141801283b0550ea60 |
| 71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c |

The following were read and not patched: 24-s05-dynamics.md (abecb1c6d11d31d3ab4355fc1457ef14) and 28-s09-forward.md
(745e5d3b1ba705eb2fbbaf8b89d56265).

My patches apply after these sets, and every old string of mine still occurs exactly once after them (c06). There are
no line overlaps.

| Patch set | md5 |
|---|---|
| C-C/patches.final.json | 2776014e97f285305a5af900dcdab76b |
| RR07/patches.final.json (tested as an alternative to C-C) | 432bd4ac7c44f1aafe229d2a43856727 |
| RR08/patches.final.json | 044717c7728839cd0254f05631628abe |
| RR10/patches.json | 5aff0423e6784e13a579adbb2d8f1a6d |
| RR11/patches.final.json | 18bcca0feb26a02cb4609011bd2049a6 |
| RR14/patches.final.json | d27e56763c53a9af93491e79b4b53792 |
| N-S04/patches.final.json | 7049e9be74f1aaa357f8d1dfa0ad5aa5 |
| RR39/patches.final.json | 3b82bb412e46913b2c446d76f6a502c4 |
| RR42/patches.final.json | 89a5e12b1769ea7263579e5a9c7ddf19 |

R2-AF/REVIEW.md (d46cc41ab045e6b59d259bb75597e0a4) was folded in.

## The Ch 11 device (R-W-RR12, 4e61ea1dce0f1fc7144f0d04f206e397)

**No statement of it is used.** The construction here stands alone in s04. RW12-s01-2 is cited only as the same
pattern: retraction, f_− := F ∘ π, and an added q_εp term absorbed through the equation.

There are two deliberate differences:
- dℓ_∞ ≠ 0 is derived from 𝖧 ≠ 0, where RW12 assumes d(w⁻¹p)|_F ≠ 0;
- the added operator is the factored Υ_ε, not ½(Op(q_ε)P + adjoint).

Neither change affects RW12.

## Confidence

**About 85%.**

- The algebra and orders are machine-checked.
- The residual risk is in prose-level steps:
  - the b-frame lower bound at a face where 𝖧 is only continuous;
  - the uniform Lipschitz bound for z and y up to the faces, which lem:ii-a1-5-2 states on the interior with uniform
    constants;
  - the reading of "length" across overlapping ρℬ charts, which is standard for bounded geometry.
- None of these touches the counts in Ch 71.

## Files

| File | md5 |
|---|---|
| W-NS04/patches.json | 973cbfd0d4c1cbb400ca93d17188d822 (17 patches) |
| W-NS04/build/make_patches.py | the generator for patches.json |
| W-NS04/checks/c01–c06 | md5s as in the Checks table |
