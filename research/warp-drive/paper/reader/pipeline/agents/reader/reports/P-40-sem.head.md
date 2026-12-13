# P-40-sem: the fixed seminorms of sec:iii-i8-1 and prop:iii-i8-4-1 (i)

Tree read at HEAD 6a65bbad. I edited three chapters: 40 (the gap itself), and 41 and 44, where a use of
prop:iii-i8-4-1 (i) had to change to stay consistent. I did not touch the crosswalks, because no label was added or
removed. Nothing in chapters 43, 46 or 71 was edited, and neither was proofs/P-U71-small.md. No commit was made.
Line numbers below are those of the edited files.

## 1. Verdict on point 3: it is a real gap

The proof of (i) at α″ used one fixed seminorm on both sides, and no finite regularity can satisfy that. The same gap
is in (ii) at α″, which the report did not mention. A closely related form of it is in two uses outside chapter 40:
the end of the proof of thm:iii-i11-4-1 (ch. 41) and step (4) of prop:iii-i15-2-5 (ch. 44).

**Notation.** At the level α_i write Y_i := ‖·‖_(𝒴(α_i)), with regularity y_i, and N_i := ‖·‖_(α_i), with regularity
n_i. Before the repair, sec:iii-i8-1 (old 40:737–742) chose Y_i so that the maps of lem:iii-i8-3-2 *and those of
prop:iii-i8-4-1 (i)* are bounded in it. The proof of (i) at α″ (old 40:1187–1193) wrote ‖F‖ := ‖F‖_(𝒴(α″)) = Y_(i+1)(F).

**The requirements.**

- **(R1) Step 0 of lem:iii-i8-3-2 at (α_i, α_(i+1)).** The proof needs ‖(L − L_b)u‖_(Y_(i+1)) ≤ C(‖h‖ + |p⃗|)N_i(u).
  L − L_b is a b-differential operator of order 2 whose coefficients are small but generic, so this needs
  n_i ≥ y_(i+1) + 2. The proof of prop:iii-i8-4-1 uses the same count for v(S⃗) (40:1183–1185) and in (ii) (40:1228).
- **(R2) The bound of the solution at α_i.** Old (i) at α_i says N_i(u) ≤ C Y_i(F), and the same holds for the
  remainder bound of lem:iii-i8-3-2 that proves it. The map F ↦ u is a right inverse of the wave operator L, cut down
  to forward solutions. Such an inverse gains at most one derivative. To see this, take a wave packet u of frequency λ
  along a null geodesic, supported in the interior of Ω_* and vanishing near {t^♭_* = 1}, so that u is its own forward
  solution. Its amplitude must be cut off along the geodesic, so ‖Lu‖_(H^k_b) ~ λ^(k+1) while ‖u‖_(H^(k+2)_b) ~ λ^(k+2).
  Hence n_i ≤ y_i + 1. In the paper the bound is in fact a loss: the forward solution operator loses d_T (ch. 43,
  lem:iii-j2-2-1 (a)), and chapter 71 charges a level step below 3 at most 497 plus its iterations. So y_i ≥ n_i − 1,
  and in the paper y_i ≥ n_i + (a positive loss).
- **(R3) Old (i) at α″.** It applies (i) at α′ = α_i to F ∈ 𝒴(α_(i+1)): both |p⃗′_(α′)(F)| ≤ C Y_i(F) and
  N_i(u(0)) ≤ C Y_i(F). It then needs Y_i(F) ≤ C Y_(i+1)(F) on 𝒴(α_(i+1)). On that space a seminorm of higher
  regularity is not bounded by one of lower regularity (oscillating sections supported in the interior show this). So
  this needs y_(i+1) ≥ y_i, and also ε_(i+1) ≤ ε_i.

**The cycle.** y_(i+1) ≥ y_i (R3) ≥ n_i − 1 (R2) ≥ y_(i+1) + 1 (R1). This is a contradiction. So no choice of finite
regularities satisfies the text as written, even if F ↦ u gained a whole derivative.

**The other places with the same gap.**

- **(ii) at α″.** Old 40:1220–1225 obtains only ‖(L_j − L_0)w_j‖_(𝒴(α″)) → 0, which is R1 with the w_j bounded only
  in N_i. It then uses (i) at α′ as ‖w_j − w‖_(α′) ≤ C‖R_j‖_(𝒴(α′)). This needs R_j → 0 in Y_i, which is the same
  comparison as R3.
- **The end of the proof of thm:iii-i11-4-1 (41:1033–1043).** The old text writes ‖F‖ := ‖F‖_(𝒴⁰(α)). It needs
  ‖F‖_(𝒴(α′)) ≤ C‖F‖, and also ‖u_0(0)‖_(w_0) ≤ C‖F‖. But ‖·‖_(w_0) lies two orders above ‖·‖_(𝒴⁰(α)) (Step 0 of
  lem:iii-i11-3-2), and the old text routes it through (i) at α′. That closes the same cycle.
- **Step (4) of prop:iii-i15-2-5 (44:330).** It reads (i) at α_1 as |p⃗′_(α_1)(Ψ)| ≤ C‖Ψ‖_(𝒴(α_1)), in the fixed
  seminorm, and that seminorm is the forcing seminorm of the level step that ends at α_1.

**What was never wrong.** The statements themselves were not wrong. "Linear, with bounds uniform", read as continuity
of linear maps between Fréchet spaces, is true. Only the bookkeeping inside the proofs was wrong, as the report said.
prop:iii-i15-2-5 states its own induction bound with "‖F‖ … of large enough regularity", and that is the form that
works.

## 2. The repair

The repair keeps lem:iii-i8-3-2, lem:iii-i8-3-3 and lem:s21-motions-at-b exactly as stated, and states the bound of
(i) in a second seminorm ‖·‖^+_(𝒴(α)). This is the quotient norm of sec:iii-i8-1 at a larger regularity and a smaller
ε, depending on the seminorm bounded.

- **Ch. 40, sec:iii-i8-1 (40:737–746).**
  - The maps of (i) are removed from the list of maps bounded in ‖·‖_(𝒴(α)).
  - ‖·‖_(α′) is said to have regularity at least that of ‖·‖_(𝒴(α)) plus 2, because of Step 0.
  - ‖·‖^+_(𝒴(α)) is introduced, with the reason for it.
  - The demand on d is widened: the bounds by ‖h‖ must hold in these seminorms, namely those of lem:iii-i8-2-6 (b),
    lem:s21-motions-at-b and the count of Step 0.
- **Ch. 40, prop:iii-i8-4-1 (i) (40:1131–1133).** "Linear, with bounds uniform …: for each fixed seminorm ‖·‖_(α) of
  the space of eq:iii-i8-4-2 there are a seminorm ‖·‖^+_(𝒴(α)) of 𝒴(α) … and C with
  |p⃗′_(h,p⃗)(F)| + ‖u‖_(α) ≤ C‖F‖^+_(𝒴(α))". Part (ii) and the rest of the statement are unchanged.
- **Ch. 40, the base (40:1141–1142).** The maps of cor:iii-i7-4-6 are continuous on 𝒴(α_0), so each fixed seminorm of
  their values is bounded by some ‖·‖^+_(𝒴(α_0)). This is (i) at α_0.
- **Ch. 40, the new paragraph "The seminorms" in the step (40:1150–1155).**
  - Fix the target ‖·‖_(α″).
  - Take ‖·‖_(𝒴(α″)) and ‖·‖_(α′) for lem:iii-i8-3-2 with the remainder in ‖·‖_(α″).
  - Let ‖·‖^+_(𝒴(α′)) be the seminorm of (i) at α′ for ‖·‖_(α′).
  - Let ‖·‖^+_(𝒴(α″)) be the quotient norm at a regularity at least those of ‖·‖_(𝒴(α″)) and ‖·‖^+_(𝒴(α′)), and at an
    ε at most theirs. On 𝒴(α″) ⊂ 𝒴(α′) it bounds both, the second up to a constant. The reason is that each defining
    space at α″ lies in the one at α′, with its norm bounding the norm at lower regularity and larger ε, because the
    K⁺-weight α″ exceeds α′. The quotient norm takes the infimum over more splittings at α′.
  - The induction is then over i with "(i) for every target". So the regularities need no global ordering.
- **Ch. 40, the level map (40:1177–1182).**
  - lem:s21-motions-at-b is used in ‖·‖_(𝒴(α″)) and in ‖·‖^+_(𝒴(α′)), so (i) at α′ bounds p⃗′_(α′)(Σe^ν).
  - lem:iii-i8-2-6 (b) is used in ‖·‖^+_(𝒴(α′)) for ‖v(S⃗)‖_(α′) ≤ C|S⃗|.
- **Ch. 40, (i) at α″ (40:1202–1211).** The proof writes ‖F‖ := ‖F‖^+_(𝒴(α″)) and proceeds as follows:
  - ‖G(0)‖_(𝒴(α″)) ≤ C‖F‖;
  - ‖u(0)‖_(α′) ≤ C‖F‖^+_(𝒴(α′)) ≤ C‖F‖;
  - |C(0)| ≤ C‖F‖ by lem:iii-i8-3-2, with the fixed pair;
  - |S⃗| ≤ C‖F‖;
  - ‖F(S⃗)‖_(𝒴(α″)) + ‖F(S⃗)‖^+_(𝒴(α′)) ≤ C‖F‖;
  - the rest as before.
- **Ch. 40, (ii) at α″ (40:1225–1232).**
  - The Φ_j converge in 𝒴(α″) ⊂ 𝒴(α′). So by (i) at α′, used for every target seminorm, the w_j are bounded in a
    seminorm two orders above ‖·‖^+_(𝒴(α′)).
  - The count of Step 0 in ‖·‖^+_(𝒴(α′)) gives R_j → 0 there.
  - Then ‖w_j − w‖_(α′) ≤ C‖R_j‖^+_(𝒴(α′)) → 0.
- **Ch. 41, the end of the proof of thm:iii-i11-4-1 (41:1033–1043). This changed for consistency.**
  - ‖·‖^+_(𝒴(α′)) is the seminorm of (i) at α′ for the ‖·‖_(α′) already chosen there.
  - ‖F‖ is "a seminorm of 𝒴⁰(α) of large enough regularity", bounding ‖F‖_(𝒴⁰(α)) and ‖F‖^+_(𝒴(α′)).
  - F(W⃗) is measured in ‖·‖^+_(𝒴(α′)).
  - The statement of the theorem is unchanged. So is the later use at 41:1459, which already reads these seminorms
    "for every choice of the seminorms of large enough regularity".
- **Ch. 44, step (4) of prop:iii-i15-2-5 (44:330–331, 44:359–361, 44:378). This changed for consistency.**
  - The bound is now |p⃗′_(α_1)(Ψ)| ≤ C‖Ψ‖^+_(𝒴(α_1)).
  - (2) bounds e_rows in that seminorm, which needs h and q small at a large enough order.
  - The display of (2) carries ^+.
  - The statement of prop:iii-i15-2-5 and eq:s25-motions-small are unchanged.

**Every proof is complete.** Every constant is as uniform as before, since the comparison constant of "The seminorms"
depends only on the regularities. No statement of 41–44 changes in substance.

**Explicit orders.** The text gives no explicit regularity for any of these seminorms, before or after the repair. So
no order was invented. The repair says only how the seminorms are related to each other (≥ +2, ≥ the one below) and
that d must cover them.

**The diff** (also saved as P-40-sem.diff beside this report):

```diff
