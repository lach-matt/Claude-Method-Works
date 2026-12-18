# X-OPEN: the two items left open for the merge

Base: `run_trial19.sh` output (78 lists, 398 applied, 0 conflicts, 2 skipped ids). The 61 patches in
`patches.json` apply after it, in list order, each old unique at its turn. Nothing in the repository was written.

## Verdicts

| Item | Verdict | Grade | Patches |
|---|---|---|---|
| 1 (F-R2O-46) | The sentence at 46:288 is false as written, but not circular in effect: the lowered c is used only geometrically. The real dependence is one level down. Step (ii) of the proof of thm:iv3-2-1 runs the first step of lem:iv2-2-3 at the threshold c_♮/4. That needs r_1 above a bound in c_♮, and c_♮ is chosen after r_1. The fix is a few sentences that re-cite a bound already proved (Step 3 of thm:iv2-2-4 at the original c). It is not a reordering and not a new argument. | **m** (the 288 sentence alone: n) | XOPEN-1 to XOPEN-4 |
| 2 (RR44-r2-n1) | 𝒮 is taken across the edition, so 𝒮_A cannot be used. The sets become **𝖲_A** (U+1D5B2, MATHEMATICAL SANS-SERIF CAPITAL S), which is unused. | rename | XOPEN-5 to XOPEN-53 (S_A); XOPEN-54 to XOPEN-61 (variants, droppable) |

Not REPAIR NEEDED: every patch is local and cites only results the edition already proves.

## Item 1: the order of the constants in Chapters 37 and 38

**Chapter 37 (45-s26-exterior).**

1. The c of lem:iv2-2-1 is fixed first, as the smallness of x_I for prop:iv1-2-2 on Ω_c. No r₀ enters.
2. R₀ is fixed after lem:iii-c1-1-1 (45:121-126). Every "r₀ large" of the chapter asks r₀ above a bound depending on
   b₀, the gauge parameters, ℓ^♭₀, ℓ^♭_I and that c. The paragraph says so, and it is accurate.
3. Of those clauses, only one depends on c in fact: the first step of lem:iv2-2-3. The inclusion Ω′ ⊂ {τ′ ≤ 1 − c/8}
   holds for every c once r₀ ≥ |2 − C″|, which R₀ ≥ 4|C″| + 4 gives. But prop:iv-4-1 is applied there with δ = c/8,
   and it holds only "for ρ₁ small", with ρ₁ depending on δ. On Ω_(ext,r₀) ⊂ {ρ ≤ 1/r₀} this asks r₀ ≥ 1/ρ₁(c/8).
4. Every other such clause is uniform in c:
   - lem:s26-development needs only |δ| small;
   - rem:iv-4-2 needs only the past slab in τ ∈ [−1/12 − ε, ε];
   - lem:iv2-1-1 is stated for every c ∈ (0, ½] and r₀ ≥ R₀;
   - lem:iv2-1-2 (b) needs |x| ≥ 2(r₀ − C″);
   - lem:iv2-2-2 uses δ = ½;
   - cor:iv2-4-1 needs t_IVP ≥ ¼|x| from c ≤ ½.

So R₀ = R₀(c) genuinely, through prop:iv-4-1.

**Chapter 38 (46-s27-nonlinear), in the order of the text.**

1. R_5, R_6 (84-86).
2. r_ext ≥ R_0, and r_1 = 2r_ext ≥ R_6 (275).
3. ν, R_ν, c_ν.
4. R_8 and T″ (280).
5. **c and R_9 (288).**
6. The cover 𝒮, 𝔒 (lem:s27-cover).
7. R_K, the largest r on 𝔒, which is at least of order r_1/c.
8. c_♮ ≤ min(c/4, 4/(R_K + 2)), small for prop:iv1-2-2 (655). So c_♮ < 4/r_1.
9. thm:iv3-2-1.

**Which c is lowered, and where it is used.** Line 288 lowers "c as in lem:iv2-2-1", saying that nothing chosen before
depends on it. That is false for that c: r_ext ≥ R_0 = R_0(c). The lowered value, however, is used only in these places:

- the cover (lem:s27-cover, including lem:iv2-1-1 (a) at 325);
- |x| ≥ 1/c on 𝒮̄ (604);
- sec:iv3-1 (lem:iv3-1-1 and c_♮ ≤ c/4).

Each use is either lem:iv2-1-1, which holds for every c ∈ (0, ½], or elementary geometry with R_9 and T″. None of Ch 37's
analytic steps is meant to run with the lowered c, so on its own the sentence is a naming fault.

**Where the dependence is real.** Step (ii) of the proof of thm:iv3-2-1 (46:729-731) reads: on Ω_(ext,r_1) ∩
{τ′ ≥ 1/16} ∩ {ρ′_I > c_♮/4}, "the first step of lem:iv2-2-3 (prop:iv-4-1 …), unchanged". This step supplies the u₁ on
{ρ′_I > c_♮/4} that the commutator with χ̂_(c_♮)(ρ′_I) acts on in (iii). There are two readings, and both fail:

- **At the threshold c_♮/4.** The first step needs prop:iv-4-1 at δ of order c_♮, hence r_1 ≥ 1/ρ₁(c_♮/C). But c_♮ is
  fixed after r_1 (c_♮ < 4/r_1). The threshold is circular.
- **At the original c ("unchanged").** It covers only {ρ_I > c/4}. That leaves Ω_(ext,r_1) ∩ {c_♮/4 < ρ′_I ≲ c/4}
  without the H^(k+4) bound that (iii) uses.

The referee pass RR32 checked lem:iv3-1-1, c_♮ and the cover, and did not look at (ii).

**The fix (a re-citation; a few sentences).** The proof already runs Steps 2-6 of thm:iv2-2-4 on
Ω_(ext,r_1) ∩ {t_IVP ≥ 0} ("its steps on Ω_(ext,r_1) …"). With the original c, Step 3 of those (eq:iv2-2-2 and the
proof of lem:iv2-2-3) bounds the following, each by C(N_(k+4) + |h|_(k+6)N_5), which is the form *The estimate*
composes:

- u in H^(k+4,a₀)_b on {ρ_I > c/4};
- u − χ_cu in H^((1;k+3),(a₀,2γ₀))_(e,b;b) on Ω_c.

Two facts extend this to the whole set:

- ρ′_I − ρ_I = (T″ − 2)/|x| = (T″ − 2)ρ₀ρ_I, with ρ₀ bounded on Ω_(ext,r_1). So ρ_I > c_♮/C where ρ′_I > c_♮/4.
- Where x_I is bounded below, 𝒱_(e,b) = 𝒱_b by the definition at 45:174-178, and the weights at ℐ⁺ are equivalent. So
  H^((1;m))_(e,b;b) is H^(m+1)_b there, with equivalent norms.

Together they give u ∈ H^(k+4,a₀)_b on the set of (ii), with the same right side and C depending also on c_♮.
prop:iv-4-1 is never used at c_♮. Nothing is reordered, and no new estimate is needed.

**Patches (46-s27-nonlinear).**

- **XOPEN-1 (288).** Names c_ext, the c of lem:iv2-2-1 with which R_0 was fixed; c_ext is a new symbol with no other
  use. It states that R_0, and so r_ext, depends on c_ext, and that the steps of thm:iv2-2-4 taken on Ω_(ext,r_1) use it.
  It then fixes R_9 and c ∈ (0, min(c_ext, 1/R_9)]. Nothing chosen before depends on this c, which enters through the
  cover and sec:iv3-1, where lem:iv2-1-1 holds for every c ∈ (0, ½].
- **XOPEN-2 (thm:iv3-2-1, first paragraph of the proof).** Adds "with c_ext as their c (r_1 ≥ R_0)".
- **XOPEN-3 (lem:iv3-1-1).** Replaces "and r_ext large" with "(r_ext as above)". r_ext is fixed before c and c_♮, and
  the proof uses only r_ext ≥ R_0, R_9 and c_♮ ≤ c/4. Read as a new largeness condition, it would be circular in the same
  way. This patch can be dropped on its own.
- **XOPEN-4 ((ii)).** Rewritten as above. It keeps "and on the compact set Q, (L) of sec:s27-local for the forward
  problem, as follows", so (iii) ("given by (ii): on Ω_(ext,r_1) by its first part") reads unchanged.

Left alone:

- 45:121-126 is accurate.
- (iii) "with c_♮ in place of c" refers to the c of the cited Ch 37 steps and reads correctly.
- lem:iv3-1-1's "for c_♮ small" in the proof is met by c_♮ ≤ c/4 ≤ 1/(4R_9).

## Item 2: the symbol for the sets

**𝒮 is taken.** There are 848 occurrences in 46 files, including the chapters where the sets live. Some of the meanings:

- the set 𝒮 of the cover (Ch 38, lem:s27-cover);
- the symmetrizer 𝒮 of eq:data-symmetrizer (Ch 52, 82:276, 586);
- the collar 𝒮, 𝒮_δ, 𝒮′, 𝒮_0 (Ch 53, 83:780 and on);
- the parameter set 𝒮_1 (Ch 30 onward);
- 𝒮_l, 𝒮_j, 𝒮_K, 𝒮_T, 𝒮_m and 𝒮_ab (02, 04, 24, 30, 31, 63, 80).

𝒮_A itself has 0 occurrences, but the rule asks that 𝒮 be free too. It is not.

**Chosen: 𝖲_A.** 𝖲 (U+1D5B2) has 0 occurrences anywhere in the edition, including front matter and appendices. Sans-serif
capitals are already part of the notation: 𝖧 (919 uses), 𝖵, 𝖹, 𝖶, 𝖩, 𝖬, 𝖦 and others, with 𝗌, 𝗋, 𝗍 and 𝗆 in lowercase.
So 𝖲 introduces no new alphabet. 𝓢 (bold script) was rejected as too close to 𝒮. Š and 𝐒 also appear to be free, if the
coordinator prefers another.

**What is renamed.** Every occurrence of the closed (or compact) G-invariant sets of (H2)/(H2′) and their Vlasov
analogues: **57 S_A in 50 lines** (Ch 51: 22; Ch 52: 34; Ch 53: 1). This includes:

- every T_(τ0,U)(S_A);
- Step 3 of the proof of thm:class-stability (81:2364-2367);
- Step 10 (81:2502, 2503, 2535);
- part (iii), *Step 10 on the tubes*, of Ch 52 (82:1063-1076);
- the definitions S_A := S_(α_A) and S_A := S″_(α_A) (82:1148, 1504, 2243, 2380).

Three base lines (81:2365, 82:2203, 82:2204) are 121 characters long. They were rewrapped so that every changed line is at
most 120 (81:2365-2367 and 82:2203-2205 each become four lines). The words are unchanged apart from the symbol, and the
check script verifies this.

**Variant names of the same sets (XOPEN-54 to XOPEN-61), in separate patches so that each can be dropped:**

- 82:1075-1076, S′_A → 𝖲′_A (3 occurrences): the shrunk set inside S_A.
- 81:2552-2553 and 82:2126, 2242, S_in and S_out → 𝖲_in and 𝖲_out (6 occurrences). These are the sets of the families
  in and out in cor:class-two-dust, whose "for every A" includes them; Ch 52 cites them as "those of cor:class-two-dust".
- 82:2044 and 2382, S_𝔨 → 𝖲_𝔨 (2 occurrences): the set of the radial pair.

None of the variant patches' old strings contains an S_A, and they come after the main patches. So any group can be dropped
without breaking another patch.

**Not renamed (different objects):**

- S̊_A, S_A^ax, S_A^♮ and S^ax_𝔨 (functions);
- S_AB (02, 80: a tensor);
- S_(A,F,β) (30: an operator);
- S, S_α, S′, S″ and S″_(α_A) (the Vlasov compact sets; S_A := S_(α_A) keeps its right side);
- Ch 53's S_in and S_out at 83:305-317, 818-839 and 6579-6612. These are other objects: the pieces of Σ′ from which the
  sets S_in ∪ 𝒫_G are built, collar pieces, and Kruskal rectangles.

**Ch 53 lines 3300-4060.** There is no set occurrence there. The two S_A, at 83:3572 and 3574, are the function, and the
zone is unchanged (the check script verifies it).

### Every renamed site (base line numbers; context from base)

| Patch | Chapter (file) | Base line | Token | Context |
|---|---|---|---|---|
| XOPEN-5 | Ch 51 (81) | 269 | S_A | nts of S. Fix δ > 0, closed G-invariant sets S_A ⊂ Σ_τ0 containing supp q̊_A ∩ Σ_τ0 whose |
| XOPEN-6 | Ch 51 (81) | 1156 | S_A | (H2) closed G-invariant sets S_A ⊂ Σ_τ0 containing supp q̊_A ∩ Σ_τ0, whose tu |
| XOPEN-7 | Ch 51 (81) | 1160 | S_A | s within ε of ů's, and has supp q_A ∩ Σ_τ0 ⊂ S_A for every A, has a smooth G-invariant develo |
| XOPEN-8 | Ch 51 (81) | 1179 | S_A | itially, so supp q_A lies in the tube 𝒯_A of S_A for P_A; the integral curves of P_A from S_A |
| XOPEN-8 | Ch 51 (81) | 1179 | S_A | S_A for P_A; the integral curves of P_A from S_A stay within C ε of |
| XOPEN-9 | Ch 51 (81) | 1268 | S_A | smooth with dů_A ≠ 0 on Ω, with closed sets S_A ⊂ Σ_τ0 whose tubes lie at distance at least |
| XOPEN-10 | Ch 51 (81) | 1269 | S_A | the axes: for instance radial eikonals with S_A in an angular band {ϑ1 ≤ ϑ ≤ ϑ2}, 0 < ϑ1 < ϑ |
| XOPEN-11 | Ch 51 (81) | 1270 | S_A | ion, within ε of ů's, with supp q_A ∩ Σ_τ0 ⊂ S_A, has its non-round |
| XOPEN-12 | Ch 51 (81) | 1288 | S_A | q:class-system]] as long as the tubes of the S_A := supp |
| XOPEN-13 | Ch 51 (81) | 2347 | S_A | (H2′) closed G-invariant sets S_A ⊂ Σ_τ0 containing supp q̊_A ∩ Σ_τ0 such that |
| XOPEN-14 | Ch 51 (81) | 2352 | S_A | allows it, and in place of supp q_A ∩ Σ_τ0 ⊂ S_A its densities satisfy supp q_A ∩ Σ_τ0 ∩ Ω_U |
| XOPEN-14 | Ch 51 (81) | 2352 | S_A | ies satisfy supp q_A ∩ Σ_τ0 ∩ Ω_U ⊂ T_(τ0,U)(S_A) |
| XOPEN-15 | Ch 51 (81) | 2355 | S_A | ∩ Σ_τ0 ∩ Ω ⊂ S_A of [[thm:class-stability-off-axes]]. The dev |
| XOPEN-16 | Ch 51 (81) | 2365 | S_A | T_(τ0,U)(S_A). The points of T_(τ0,U)(S_A) lie within C ε |
| XOPEN-16 | Ch 51 (81) | 2365 | S_A | T_(τ0,U)(S_A). The points of T_(τ0,U)(S_A) lie within C ε of S_A, by the bound of [[de |
| XOPEN-16 | Ch 51 (81) | 2365 | S_A | he points of T_(τ0,U)(S_A) lie within C ε of S_A, by the bound of [[def:class-adapted]] at τ0 |
| XOPEN-17 | Ch 51 (81) | 2502 | S_A | on 𝒯′_A, the tube for P_A in Ω_U of T_(τ0,U)(S_A) ∪ L_A. Here L_A is the set of the points of |
| XOPEN-18 | Ch 51 (81) | 2503 | S_A | sets there, that come within δ1 of T_(τ0,U)(S_A) or of 𝒦̊_B ∩ |
| XOPEN-19 | Ch 51 (81) | 2535 | S_A | the leaf of u_A through a point of T_(τ0,U)(S_A) ∪ L_A, so in L_A; so the |
| XOPEN-56 | Ch 51 (81) | 2552 | S_in | he spheres {R = a} and {R = b(τ)} of Ω₂. Let S_in := {v_start − η ≤ v ≤ v_end + η} ∩ Σ_τ0 |
| XOPEN-57 | Ch 51 (81) | 2553 | S_out | and S_out := {u1 − η ≤ u ≤ u2 + η} ∩ Σ_τ0 with 0 < η < |
| XOPEN-20 | Ch 51 (81) | 2555 | S_A | S_A whose tubes avoid neighbourhoods of the poin |
| XOPEN-21 | Ch 51 (81) | 2557 | S_A | supp q_A ∩ Σ_τ0 ∩ Ω_U ⊂ T_(τ0,U)(S_A) for every A (Ω_U and T_(τ0,U) as in [[def:c |
| XOPEN-22 | Ch 51 (81) | 2562 | S_A | on the supports reads supp q_A ∩ Σ_τ0 ∩ Ω₂ ⊂ S_A ([[def:class-adapted]]). |
| XOPEN-23 | Ch 52 (82) | 991 | S_A | ith Ric(g̊) = Σ_A q̊_A dů_A ⊗ dů_A on Ω. Let S_A ⊂ Σ_τ0 be compact and G-invariant, put |
| XOPEN-24 | Ch 52 (82) | 992 | S_A | P̊_A := g̊⁻¹dů_A, and let the *tube* 𝒯̊_A of S_A be the set of points of Ω on the integral cu |
| XOPEN-24 | Ch 52 (82) | 992 | S_A | nts of Ω on the integral curves of P̊_A from S_A, each |
| XOPEN-25 | Ch 52 (82) | 1004 | S_A | of ů's, and has supp q_A ∩ Σ_τ0 ⊂ int S_A (interior relative to Σ_τ0) for every A, has |
| XOPEN-26 | Ch 52 (82) | 1006 | S_A | du_A future directed, on the tube 𝒯_A of int S_A for u_A (the points of Ω on the integral cur |
| XOPEN-27 | Ch 52 (82) | 1007 | S_A | g⁻¹du_A from int S_A, each followed forward while it stays in Ω), |
| XOPEN-28 | Ch 52 (82) | 1013 | S_A | of the compact set of the (x0, τ) with x0 ∈ S_A whose curve reaches Σ_τ inside Ω under the c |
| XOPEN-29 | Ch 52 (82) | 1047 | S_A | compact set supp q_A ∩ Σ_τ0, inside that of S_A. The integral curves of P̃_A from S_A stay |
| XOPEN-29 | Ch 52 (82) | 1047 | S_A | hat of S_A. The integral curves of P̃_A from S_A stay |
| XOPEN-30 | Ch 52 (82) | 1048 | S_A | within C ε of those of P̊̃_A from S_A, as in Step 3, and these trace 𝒯̊_A, on whic |
| XOPEN-31 | Ch 52 (82) | 1049 | S_A | tube of S_A for P̃_A lies in the interior of {ζ′_A = 1}, |
| XOPEN-32 | Ch 52 (82) | 1063 | S_A | of Ω on the integral curves of P̃_A from int S_A, each |
| XOPEN-33 | Ch 52 (82) | 1066 | S_A | of int S_A. By (ii) it lies in the interior of {ζ′_A = |
| XOPEN-34 | Ch 52 (82) | 1070 | S_A | t by the integral curve of P_A from x0 ∈ int S_A: |
| XOPEN-35 | Ch 52 (82) | 1075 | S_A | future directed, and 𝒯_A is the tube of int S_A for u_A. Let S′_A be compact with supp q_A ∩ |
| XOPEN-54 | Ch 52 (82) | 1075 | S′_A | and 𝒯_A is the tube of int S_A for u_A. Let S′_A be compact with supp q_A ∩ Σ_τ0 ⊂ |
| XOPEN-36 | Ch 52 (82) | 1076 | S_A | int S′_A and S′_A ⊂ int S_A, and 𝒯′_A ⊂ 𝒯_A its tube; it contains supp q |
| XOPEN-55 | Ch 52 (82) | 1076 | S′_A | int S′_A and S′_A ⊂ int S_A, and 𝒯′_A ⊂ 𝒯_A its tube; |
| XOPEN-55 | Ch 52 (82) | 1076 | S′_A | int S′_A and S′_A ⊂ int S_A, and 𝒯′_A ⊂ 𝒯_A its tube; it conta |
| XOPEN-37 | Ch 52 (82) | 1148 | S_A | _A) := (u_(α_A), (2π/n) q(·, α_A)), the sets S_A := S_(α_A), whose tubes 𝒯̊_A = D_(α_A)(S) li |
| XOPEN-38 | Ch 52 (82) | 1181 | S_A | ) ≥ c/2 and dF(P̃_A) ≥ c′/2, and the tube of S_A inside |
| XOPEN-39 | Ch 52 (82) | 1195 | S_A | from S_A stay within C 𝒩 of those of P̊̃_A, which tra |
| XOPEN-40 | Ch 52 (82) | 1196 | S_A | /4 of D_(α_A)(S), so for ε small the tube of S_A for P̃_A lies in the interior |
| XOPEN-41 | Ch 52 (82) | 1247 | S_A | 5), the integral curves of the P̃_A from the S_A stay within C (d(D) + C_k n^(−k)) of the tub |
| XOPEN-42 | Ch 52 (82) | 1263 | S_A | ⊗ du_A. Put ℓ_A := g0⁻¹du_A. For each A let S_A ⊂ Σ_τ0 ∩ Ω be a compact invariant set with |
| XOPEN-43 | Ch 52 (82) | 1264 | S_A | supp F_A ∩ Σ_τ0 ⊂ int S_A (interior relative to Σ_τ0), let 𝒱_A be the |
| XOPEN-43 | Ch 52 (82) | 1264 | S_A | or relative to Σ_τ0), let 𝒱_A be the tube of S_A for u_A and 𝒯_A ⊂ 𝒱_A that of |
| XOPEN-44 | Ch 52 (82) | 1295 | S_A | off 𝒯_A, a compact subset of the tube of int S_A, which is relatively open in Ω and lies in 𝒱 |
| XOPEN-45 | Ch 52 (82) | 1366 | S_A | and vanishing off the tube of int S_A, independent of λ, and apply Sobolev's inequ |
| XOPEN-46 | Ch 52 (82) | 1504 | S_A | S_A := S″_(α_A) and F_A := q_A^(1/2), and (i)–(i |
| XOPEN-47 | Ch 52 (82) | 2040 | S_A | [[eq:omega]], let g0, u_A, F_A and S_A (A = 1, …, n) be as in the setting of [[sec: |
| XOPEN-60 | Ch 52 (82) | 2044 | S_𝔨 | S_𝔨 := Σ_τ0 ∩ Ω, so that 𝒱_𝔨 = Ω. Assume (i) for |
| XOPEN-58 | Ch 52 (82) | 2126 | S_in | {R = a} = ∅, and let η, S_in, S_out, the tubes 𝒯̊_in := {v_start − η ≤ v |
| XOPEN-58 | Ch 52 (82) | 2126 | S_out | {R = a} = ∅, and let η, S_in, S_out, the tubes 𝒯̊_in := {v_start − η ≤ v ≤ v_end |
| XOPEN-48 | Ch 52 (82) | 2203 | S_A | ery family, Step 3 with the tube of T_(τ0,U)(S_A), which |
| XOPEN-48 | Ch 52 (82) | 2204 | S_A | is that of S_A here, T_(τ0,U) being the identity by (2), an |
| XOPEN-49 | Ch 52 (82) | 2241 | S_A | the supports is supp q_A ∩ Σ_τ0 ∩ Ω₂ ⊂ S_A (the last paragraph of [[def:class-adapted]] |
| XOPEN-59 | Ch 52 (82) | 2242 | S_in | dial densities are those of g0, supported in S_in and S_out, and the density of |
| XOPEN-59 | Ch 52 (82) | 2242 | S_out | ities are those of g0, supported in S_in and S_out, and the density of |
| XOPEN-50 | Ch 52 (82) | 2243 | S_A | each label lies in its set S_A := S_(α_A), in which supp F lies, off the ax |
| XOPEN-51 | Ch 52 (82) | 2314 | S_A | s densities satisfy supp q_A ∩ Σ_τ0 ∩ Ω₂^𝔡 ⊂ S_A, the radial |
| XOPEN-52 | Ch 52 (82) | 2380 | S_A | proof of [[thm:vlasov]], with the sets S_A := S″_(α_A) of that proof and u_A extended o |
| XOPEN-61 | Ch 52 (82) | 2382 | S_𝔨 | δ/2 from the axes for n large. For the pair, S_𝔨 := |
| XOPEN-53 | Ch 53 (83) | 332 | S_A | is supp q_A ∩ Σ′_L ⊂ S_A for every A. It holds: outside 𝒫_G the densi |

### Every S_A left as the function (base line numbers; read in context)

These are the bare S_A tokens. The lines that carry only S_A^ax or S_A^♮ (81:2371, 2375, 2388, 2389, 2499; 83:2920, 4493)
are the function as well, and were not touched.

| Chapter (file) | Base line | Context |
|---|---|---|
| Ch 51 (81) | 278 | (Aug3)   P_A(Θ_A) = ζ_A S_A + (1 − ζ_A) S̊_A, |
| Ch 51 (81) | 281 | with S_A := −(Θ_A − κ_A1 − κ_A2)² − κ_A1² − κ_A2² − Σ |
| Ch 51 (81) | 283 | eq:gauge]]), with its gauge vector D(g). ζ_A S_A is smooth, since ζ_A vanishes near the axes. |
| Ch 51 (81) | 292 | side −∣∇²u_A∣², which holds ∂p_A; and S_A at an axis point, where κ_A2 is of the order |
| Ch 51 (81) | 319 | *Proof.* (a) S_A is a polynomial in Θ_A, κ_Ai, q_B and g⁻¹(p_ |
| Ch 51 (81) | 1198 | audhuri]] ([[prop:class-structure]] (c)), so S_A(ů) = |
| Ch 51 (81) | 1201 | P_A(δΘ_A) = ζ_A (S_A(U) − S_A(ů)) − (P_A − P̊_A)(□_g̊ ů_A). |
| Ch 51 (81) | 1201 | P_A(δΘ_A) = ζ_A (S_A(U) − S_A(ů)) − (P_A − P̊_A)(□_g̊ ů_A). |
| Ch 51 (81) | 1203 | On supp ζ_A, g(K_i, K_i) ≥ c δ², so S_A is a smooth function of (g, dg, p_B, Θ_A, q_ |
| Ch 51 (81) | 1204 | (a)), and ∂^α(ζ_A (S_A(U) − S_A(ů))) is at most C(δ) (𝒩_k + 𝒩_k²) i |
| Ch 51 (81) | 1204 | (a)), and ∂^α(ζ_A (S_A(U) − S_A(ů))) is at most C(δ) (𝒩_k + 𝒩_k²) in L², the |
| Ch 51 (81) | 2374 | y in the slice joins S_A^ax near the axes to S_A of [[thm:class-stability-off-axes]] away fro |
| Ch 51 (81) | 2405 | the families present there (Step 6) and ζ_A S_A away from them; the leaves are those of |
| Ch 52 (82) | 1024 | P̃_A(Θ_A − Θ̊_A) = ζ′_A (S_A − P_A(Θ̊_A)), |
| Ch 52 (82) | 1027 | with S_A as in [[eq:class-aug3]]. Where ζ′_A = 1 thes |
| Ch 52 (82) | 1027 | ), (Aug3) with ζ_A = 1, and (Aug4); and ζ′_A S_A is |
| Ch 52 (82) | 1029 | first right side vanishes at ů; P̊_A(Θ̊_A) = S_A(ů) by [[eq:class-raychaudhuri]], since Ric(g |
| Ch 52 (82) | 1055 | P̃_A(δΘ_A) = ζ′_A (S_A(U) − S_A(ů) − (P_A − P̊_A)(Θ̊_A)), |
| Ch 52 (82) | 1055 | P̃_A(δΘ_A) = ζ′_A (S_A(U) − S_A(ů) − (P_A − P̊_A)(Θ̊_A)), |
| Ch 53 (83) | 1322 | eikonals −v and −u of Ĝ gives P̂_A(Θ̂_A) − S_A(Û) = −E(P̂_A, P̂_A); and (Aug4) is the conse |
| Ch 53 (83) | 2919 | P_A(Θ_A) = (1 − ψ_ax) S_A + ψ_ax S_A^ax, |
| Ch 53 (83) | 2922 | A ∈ {in, out}, with S_A of (Aug3), κ_A⊥ := κ_A1 near axis 2 and κ_A⊥ |
| Ch 53 (83) | 2963 | (1 − ψ_ax) S_A(Û) + ψ_ax S_A^ax(Û) = −∣∇²v∣²_Ĝ − T̂(P̂_A, P |
| Ch 53 (83) | 3031 | ht side of [[eq:class-raychaudhuri]] is both S_A and S_A^ax with |
| Ch 53 (83) | 3090 | q:class-x]] and [[prop:class-axis]] (d) both S_A and S_A^ax equal −∣∇²u_A∣² − T(P_A, P_A) at |
| Ch 53 (83) | 3572 | P_A(Θ_A) = (1 − ψ_♮) S_A + ψ_♮ S_A^ax, |
| Ch 53 (83) | 3574 | with S_A of (Aug3) and S_A^ax of [[eq:loc-axis-closur |
| Ch 53 (83) | 4492 | g3) is P_A(Θ_A) = S_A^♮, S_A^♮ := (1 − χ_ax) S_A + χ_ax S_A^ax, with S_A of |
| Ch 53 (83) | 4492 | S_A^♮ := (1 − χ_ax) S_A + χ_ax S_A^ax, with S_A of |
| Ch 53 (83) | 4512 | S_A(Û) = S_A^ax(Û) wherever both are defined and |
| Ch 53 (83) | 4581 | S_A(U′) = S_A^ax(U′) there, the leaves of U′ bei |

## Checks

`checks/apply_and_check.py` does the following:

1. Copies base to `tree/chapters/`.
2. Copies assemble.py, lint.py, STYLE.md and OUTLINE.md from the paper directory beside it.
3. Applies the 61 patches in order and runs both tools there.
4. Checks that:
   - each old is unique at its turn;
   - new lines are at most 120 characters, and no wrapped line begins with |, =, -, +, *, > or N.;
   - each remaining S_A in 81-83 is a base line classified as the function;
   - each changed block equals its base text with only S_A, S′_A, S_in, S_out and S_𝔨 → 𝖲 (whitespace aside);
   - Ch 53 lines 3300-4060 are unchanged;
   - no other file changed.

`checks/make_patches.py` rebuilds `patches.json` from base and checks uniqueness and the line rules.
`checks/sites.py` writes the site tables.

```
# applied 61 patches
$ python3 assemble.py --check
labels 5511, computations cited 0, problems 0
$ python3 lint.py --chapters
chapters: 62 file(s), 5511 label(s) defined, 0 hit(s)

# S_A left in Chapters 51-53 (each must be a base line classified as the function)
# 81: function lines with S_A^ax or S_A^♮ only, untouched: [2371, 2375, 2388, 2389, 2499]
# 81-class-system.md: 16 changed block(s); 20 line(s) with 𝖲
# 82: function lines with S_A^ax or S_A^♮ only, untouched: []
# 82-vlasov.md: 25 changed block(s); 35 line(s) with 𝖲
# 83: function lines with S_A^ax or S_A^♮ only, untouched: [2920, 4493]
# 83-localised-data.md: 1 changed block(s); 1 line(s) with 𝖲

# Chapter 53 lines 3300-4060 unchanged: True ; S_A there: [(3572, 'function'), (3574, 'function')]

# symbols: 𝖲 (U+1D5B2) in base: 0; c_ext in base: 0

RESULT: PASS
```

Both tools were also run under python3.11 in the same tree, with the same results ("problems 0", "0 hit(s)").

## Confidence

- **Item 1, the diagnosis: high.** prop:iv-4-1 says "for ρ₁ small" after "Let δ > 0", and 45:124-126 makes R₀ depend on
  c through it. That step (ii) needs the bound on {ρ′_I > c_♮/4} is explicit in (iii).
- **Item 1, the fix: fairly high.** It relies on two facts:
  - the identity ρ′_I − ρ_I = (T″ − 2)/|x|. Both are read in the chart eq:iii-c-1-2 with x¹ = t − |x|, ρ′_I being ρ_I of
    that chart translated in t, as 46:284 and 46:640 use it;
  - the equality of H^((1;m))_(e,b;b) and H^(m+1)_b where x_I is bounded below, which is immediate from 45:174-178.
- **Item 2: high.** Every S_A in the edition was read and classified, and the residual check agrees.
