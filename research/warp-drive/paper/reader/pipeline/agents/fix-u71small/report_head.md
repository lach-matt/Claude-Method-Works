# F-P-U71-small: report

Base: proofs/P-U71-small.md as reviewed (85bcfe80, 409 lines). Final: 438 lines. Only that file was edited. Nothing was
committed by me. Note: the coordinator's snapshot commits a903f977, c60dca6c and 6fe263d9 already hold most of this
work, so `git diff` against HEAD shows only the last one-line change. The full diff against the reviewed text
(`git diff 85bcfe80 -- …/proofs/P-U71-small.md`) is at the end.

## Outcome

- **The headline bounds stand unchanged:** d_NM ≤ D_NM := D_acc < 1.57157·10⁵⁰ and N_NM ≤ 21D_acc + 6 < 3.30029·10⁵¹.
  So do D_*, D′_*, D_♭, the fine bound d_NM < 2.6193·10⁴⁹ (N_NM < 5.5005·10⁵⁰), the reading-free bound
  d_NM < 5.2386·10⁴⁹ (N_NM < 1.10009·10⁵¹) and every lower bound. No integer in the text changed.
- All 6 minors and 7 nits are applied. Five depart from the reviewer's text: m3, m5, m6, n5 and n7. Each is explained
  below.
- **Chapter 40 check.** (c) did not name the new second seminorms. It now does, with the regularity bound and the uses
  that the repaired chapters 40 and 44 add. No order moves.
- **Placement.** There are now 14 replacement texts with 20 old texts, and each old text occurs exactly once in the
  current chapter 71. Two errors in the instructions are fixed: text 2 spans four lines, not three, and text 10's first
  line becomes longer (121 characters), not shorter.

## Findings

**m1 (applied, reworded).** prop:uc-d-small now defines d_* as the largest of the orders of the smallness conditions
named in the proof of lem:iii-j2-2-3, "the fixed seminorms being those of lem:uc-small-orders (d) or those of
rem:uc-small-reading". (b) opens "for the fixed seminorms of lem:uc-small-orders (d)" and (c) opens "for those of
rem:uc-small-reading". (a), (d), the proof and the closing paragraph stand as written. Deviation: I did not use the
reviewer's "…(d) in (b) and for those of … in (c)". (a) also uses d_* and holds under both readings, so the definition
should not depend on the item.

**m2 (applied).** In (e): of the conditions of (d), one read at a reference point (0, p⃗_b) with b ≠ b₀ occurs only at a
level. The reason: Step 4′ is a step of thm:iii-i14-3-1, which is stated at b = b₀, and at a rotating b
prop:iii-i15-2-5 has no Step 4′. I verified this against chapter 42 (thm:iii-i14-3-1 "(b = b₀)") and chapter 44, and
added the pointer [[sec:s23-base-points]], whose item (2) says "Step 4′ of the proof of thm:iii-i14-3-1 is not used at
b". Step 4 at b is the bound cor:iii-i15-2-10 and makes no comparison.

**m3 (applied, with a correction to the reviewer's analysis).**
- The conventions are now treated in (e). "h small" (sec:iii-i7-1, kept in sec:iii-i8-1, in sec:iii-i9-1, and so at
  the base points of ch:s22) and "q small" (sec:iii-i14-1) each fix one order for all their uses: the largest of the
  orders those uses ask. The uses lie in the bases, at the levels and in Steps 4′ and 4, and each asks an order that
  (a)–(d) bound.
- **Correction.** The reviewer bounds the convention by max(2R_base + 16, C_lev + I_lev + 3). That is too low. The base
  points of ch:s22 are those of sec:iii-i9-2 (sec:s22-setting), where "h small" is as in sec:iii-i8-1. So the same
  convention also covers:
  - the level reads at reference points (C_lev + I_lev + R_base + 5);
  - the reads of thm:iii-i11-4-1 and thm:iii-i12-3-1 in Steps 4′ and 4, charged at most T_12 − 11, so of order at most
    T_12 + 3.
- **The bound that holds** is T_12 + 3 = D_* − 11, for both conventions; "q small" covers R_q and Δ_q in the same
  seminorms.
- So the order of each convention is at most D_*, and D_*, D′_* and the bounds on d_NM are unchanged. Under
  rem:uc-small-reading the conventions are at most D′_*. The remark now cites "the proofs of (c)–(e)".
- The proof text has no table. The writer's report table (notes/reports/P-U71-small.md) wrongly gives the rows
  "ch:s21 'h small'" and "ch:s23 'q small'" as ≤ 2R_base + 16; the right entry is ≤ T_12 + 3 < D_*. I did not edit that
  file.

**m4 (applied as text 14).** One sentence is appended to rem:uc-missing: "The bound for d_NM rests in addition on the
orders of the smallness conditions, which lem:uc-small-orders bounds for the fixed seminorms of its (d), and
rem:uc-small-reading for the larger ones that sec:iii-i8-1 describes (prop:uc-d-small)." The old line occurs once. The
Placement paragraph now mentions text 14.

**m5 (applied, last clause changed).**
- The pointer is fixed. The line now reads: at ℐ⁺ through cor:iii-i-4-2 for Φ(U) (thm:iii-j-2-4), which asks the order 3
  of h + h_rem(q) + h_tot(p⃗), and through cor:iii-c-5-3 for Ψ(U) (lem:iii-k-2-2 (c)), "whose smallness is read at an
  order at most 5 (prop:iii-c-4-4)". I checked lem:iii-k-2-2 (c): it applies cor:iii-c-5-3 near ℐ⁺ ∩ {t^♭_* ≤ T̂ + 2},
  and cor:iii-i-4-2 through cor:iii-j3-6-6 for t^♭_* > T̂ + 2.
- Deviation: I did not use "read at its order 5". This is the reviewer's observation O1, which the text depends on:
  - committed chapter 36 asks smallness in H^(k,a₀,a_I) at the order k of each membership, with ε₀ depending on k;
  - read literally, d := d_Φ + 8 in prop:uc-d-small (a) then needs the low-order form for lem:iii-k-2-2.
- Chapter 36 is being repaired in the working tree right now (uncommitted, another worker). That repair makes
  prop:iii-c-4-4 ask smallness in H^(3,a₀,a_I) only, with ε₀ independent of k. My wording is true under that repair
  (order 3 ≤ 5). Under the committed text it is an explicit reading at k = 5.
- In U the order is 5: h̃ is the tail of U, and the H^5 norm of h̃ is part of ‖U‖_(𝒟^5_ex). That is below d_Φ + 8, so
  no number moves.
- **Flag for the coordinator:** prop:uc-d-small (a) relies on O1 being resolved in the low-order form.

**m6 (applied, list completed).**
- A base is now prop:iii-i8-4-1, with its forward solution, at a level in (2, 3) reached from α_0 by one level step
  without transition face round, for a background of K⁺-order at least a♭_K. The bases used are:
  - that of Step 1 of thm:iii-i14-3-1 at α_1 (at b also in prop:iii-i15-2-5);
  - that of thm:iii-i11-4-1 at the α′ of def:cs-choices (f);
  - those of lem:iii-i11-3-3 **and lem:iii-i13-2-3**. For these, α′ is taken below 2 + ε_g − 2ε, with one level step
    from an admissible α_0 ∈ (2, α′).
- Each level is below τ_0 = 2 + ε_g − 2ε, so it has no transition face round, by (6) of Step 1 of lem:cs-rest.
- Deviations:
  - **lem:iii-i13-2-3 is added.** Its proof fixes its own admissible α′ ∈ (2, min(3, 2 + w_0)), and (d) uses its
    reference-point term. The reviewer listed only three bases.
  - α_0 is fixed explicitly for the two lemma bases, since def:cs-choices (f) fixes it only for thm:iii-i11-4-1.
  - The generic "α′" of the reviewer's text is dropped. It clashed with the specific α′ of thm:iii-i11-4-1.
- Checked: at the base point (0, p⃗_b) the background is 0, so every K⁺-order is allowed, and α_0 < α′ < 2 + ε_g < 5/2.
  So prop:iii-i8-4-1's proof allows the single step.

**n1 (applied).** (c) now says "have order 2R_base + 16", and (d) says "has order ρ + 14, or ρ + R_base + 16". The Orders
paragraph now states the upward closure the nit relies on: "a condition of order j has order j′ for every j′ ≥ j".

**n2 (applied as given).** Checked: the difference h_(b,rem)(q) − h_(b′,rem)(q′) has the part
(h_(b,rem) − h_(b′,rem))(q′) = O(|b − b′|)‖q′‖_(j+5), and ‖q′‖_(k+8) ≤ ‖β′‖_(k+14), as the final constant allows.

**n3 (applied as given).** Checked: L_(h,p⃗) − L_b = (L_(h,p⃗) − L_(b₀)) + (L_(b₀) − L_b). The first term is (F1) with
β′ = 0 (F3). The second has fixed coefficients of size O(|b − b₀|).

**n4 (applied).** I used the reviewer's text with "as" added: "is such a bound, as |p⃗| ≤ ‖β‖_0, its component
|b − b₀| being also made small by the choice of ℬ_*".

**n5 (applied, text 6 reworded).**
- Text 3 is applied as given.
- In text 6 I wrote "[[lem:uc-small-orders]] and [[prop:uc-d-small]] bound the orders at which these results ask U
  small, and with them d_NM". The reviewer had "lem:uc-small-orders bounds the orders at which these results ask U
  small". That lemma bounds the background orders (d_*); prop:uc-d-small (a) turns them into the orders in U.

**n6 (applied as given)** for texts 1, 2 and 13. Checked: the three lemmas are existential, and prop:uc-d-small (a)
fixes their d's.

**n7 (applied, final clause corrected).** m is now "the largest regularity ρ of the seminorms in which the proof of
lem:iii-j2-2-3 asks R_j → 0". The reviewer added "and those conditions have the orders ρ + 14 by (d)". I wrote instead:
"the condition asked in that seminorm has an order at least m + 14 by (c) and (d)".
- The largest seminorm need not be a level one.
- At the base, (c) assigns 2R_base + 16 ≥ ρ + 14.
- At a reference point, (d) assigns ρ + R_base + 16, the seminorm there being ‖·‖^+ at ρ + 2 + R_base.

This also settles the chapter 46 point of P-40-sem and R-P-40-sem: reg ‖·‖^+_(𝒴(α_1)) ≤ 2R_base + 2 is far below d − 5.

## Chapter 40 (14817ece, 85bcfe80, and 06988e45, which landed during this run)

- **The claim "regularity at most 2R_base + 2" is right for the base norms under the fine reading.**
  - ‖·‖^+_(𝒴(α_0)) bounds the α_0 base map into ‖·‖_(α_0), whose regularity is that of ‖·‖_(𝒴(α_1)) plus 2 (at most
    R_base + 2). The map adds at most R_base. So the regularity is at most 2R_base + 2.
  - ‖·‖^+_(𝒴(α_1)) is taken at the larger of the two.
  - ‖·‖^+_𝒴 of prop:iii-i15-2-12 (2) has regularity at most reg ‖·‖_𝒴 + 2 + 20,183.
  - Each of these has order at most 2R_base + 16.
- **The claim is not true everywhere.**
  - At a reference point inside a level comparison (lem:iii-i11-3-3, lem:iii-i13-2-3), the second seminorm of (i) at
    α′ has regularity up to ρ + 2 + R_base. (d)'s ρ + R_base + 16 already counts it.
  - In Step 4′, thm:iii-i11-4-1 applies (i) at α′ with a target at least the w_0 seminorm. That seminorm has regularity
    at most C_lev − 11 + I_lev + 2 + R_base ≤ T_11, within (d)'s ρ < T_12.
  - Under the cumulative reading the base norms are at most ρ_1 + 2 + R_base, and ρ_1 + 2R_base + 4 with the reference
    terms, as rem:uc-small-reading already states.
- **What changed in the text.**
  - The repaired sec:iii-i8-1 asks d large for the bounds by ‖h‖ "in these seminorms", the second ones included, and
    (i) now carries "d being large for ‖·‖_(α)". prop:iii-i15-2-5 now bounds e_rows in ‖·‖^+_(𝒴(α_1)), "d and the
    order of the seminorm of q being large".
  - These are smallness uses that (c) did not mention. (c) now:
    - names the second norms ‖·‖^+_(𝒴(α)) and ‖·‖^+_𝒴, whose regularity exceeds that of a fixed norm by at most
      2 + R_base, so they are at most 2R_base + 2;
    - lists them among "these norms";
    - adds lem:iii-i8-2-6 (c), which the repaired sec:iii-i8-1 now cites;
    - adds the bound behind eq:s25-motions-small, with ‖q‖.
- No order, D_*, D′_* or d_NM bound moves.
