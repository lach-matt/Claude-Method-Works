# SCOPE-H: the zeroth-order step of the word h and the products of level four, scoped and priced

Scope only. I edited no repository file and committed nothing. I read nothing under method/, drive/, extracted/ or
recovered/. p24n/ is untouched: I copied its program, runner and records into scratchpad/scopeh/, patched the copy, and
read its logs and chain scripts in place.
- **Jobs.** One at a time, each `nice -n 19` in a session that set `echo 10 > /proc/self/autogroup` first. Each
  background command stayed under 100 minutes: chains of at most four runs, each run under `timeout 1800`. Every run is
  at a single μ, round 24's optimal μ for its case, and the rule re-optimises the rest. Peak memory per job (VmHWM,
  sampled each minute) was 1.1 GB in D_A and 1.9 GB in D\*, at both levels. The coordinator later raised the limit from
  about 2 GB to about 4 GB.
- **Processes.** I touched no process but my own. By exact PID I stopped:
  - 6962, my first level-four run, three minutes in, to add the old S_M to its record; rerun;
  - 15248 and 11632 (two chain shells) and 19882 (their running job) at 23:22, after I found that my runner lacked round
    24's sb grid and 𝔫-rule weight (G0V_SB and G0V_NWD = 0.5 in p24n/chainA.sh). The one run finished under the wrong
    settings is kept as `*_Z_nw0` and used nowhere;
  - three chain shells that were only waiting, so that no chain would outlive 100 minutes, or to put the RIG-S2 reruns
    first: 20876 (00:12), 8985 (01:27) and 12613 (02:18).

  The memory sampler stopped at its own time limit at about 02:39 and was not restarted; every job type had been
  measured by then. One run crashed on a shape error in my patch (23:05, rc 1, no record); I fixed it, checked the
  patched blocks with dummy arrays (tshape.py), and reran.
- **Chapter 87.** I began at 083af332 (10,466 lines, md5 bc1425dd). The coordinator's message moved HEAD to f8a585ae
  (11,019 lines, md5 35af5ea3): round 24 is merged as sec:tl5-hfpi (87:10617–11019) after the new sec:tl5-hfphi, and
  proofs/P-GRD24.md is removed. The diff between the two heads is 553 lines appended after line 10,466, so every earlier
  line I cite is unchanged. HEAD has since moved to e661bc5b (G0x, STATUS and RIG-S2's report) and 4a11491c (RIG-COND's
  report); chapter 87 is unchanged. I cite by label, with line numbers at f8a585ae = 4a11491c. The evaluator does not
  read the chapter.
- **RIG-S2's correction** (coordinator's message; notes/reports/RIG-S2.md:29–35, 87–95 at e661bc5b;
  scratchpad/rig2/thresholds.json) is applied. Round 24's program has the same fault as G0x's. Each record's 𝔰₁ is
  checked against the proved cap at that record's own thresholds. Five records sat 0.747 % above it, all at seed 1 D_A.
  Three are rerun, two move by deduction, and the targets are recomputed (§2.5).

**Labels:**
- **computed**: floating point, mine; programs and records under scratchpad/scopeh/ (§5);
- **deduced**: an argument given here;
- **record**: round 24 (p24n records, notes/reports/P-GRD24.md), R-P-GRD24, G0x, RIG-S2 or chapter 87, cited.

**Summary.**
- **Level six: what is wasted in the zeroth-order step of h (deduced).** C_P⁰ is 𝔤₁ C_S^(h,j) at every point, and
  C_S^(h,j) takes its second way at every point (record). The second way bounds the rotation words by
  |ℒ_ZΨ|² ≤ 𝔷²(|D̂Ψ|² + |Ψ|²), summed as 6 max, with |D̂Ψ|² ≤ 𝔨₂′ P₁. Four things are lost:
  - a full gradient where only the leaf gradient enters: 𝔨₂′/𝔨_∥ = 50(c + κ′) = 19–25;
  - six times the largest |Z|² where the leaf eigenvalue λ_max(M) suffices (Σ K_ab ⊗ K_ab = γ₀⁻¹, lem:tl5-hf-fields (a));
  - a Cauchy–Schwarz that puts the zeroth-order part on the gradient's weight;
  - sums where maxima suffice.

  A third way, Z1, removes all four. At the supremum point the class falls from 0.974 to 0.394, and over all nodes the
  integrand falls by 0.11–0.39 decade (computed). 𝔨_γ is already in both ways. 𝔨_dir and the direction-resolved
  recovery cannot enter a step with no second derivative; their leaf counterpart λ_max(M) 𝔨_∥ enters instead.
- **Level six, price (computed).** Z1 pays exactly C_P⁰'s lead in all four cases: **+0.209 / +0.134 / +0.065 /
  +0.029**. C_P⁰ falls 0.35–0.45 decade. Afterwards the entry 𝔐^(2) binds, leading C_P⁰ by 0.140 / 0.247 (D_A) and
  C₁ by 0.307 / 0.358 (D\*).
- **Level four: what bounds S_M (record), and what is wasted (deduced).** S_M is the Hölder products 𝔛𝔜 of
  lem:tl5-hfs-mixed, each factor converted to the energy with 𝔨₂, which is the zeroth-order weight plus the full
  first-order one (∝ 1/κ′). Three levers:
  - 𝔜_(2,t) needs only the column D̂_(∂_γ)Ψ_B (𝔨_γ ≈ 1.03), against a different energy from its zeroth-order part, so
    the larger of the two parts with a free weight (SMR);
  - route B for the first-derivative factors (SMR);
  - the column step for the second part of 𝔜^l_(1,t), by lem:tl5-hfpi-words for the 49 words 𝔙₂ (YCOL).

  **𝔛^u_(1,t) and 𝔛^u_(2,t) cannot take the column step.** They are leaf suprema in the (2, ∞) norm, with no transport
  along ∂_γ; they take route B only.
- **Level four, price (computed).** ZS (Z1 with the three levers): **+0.384 / +0.304 / +0.117 / +0.036**. S_M falls
  0.53–0.87 decade and S_F becomes the larger part. Afterwards the closing binds in D_A (𝔰_\* 0.018 / 0.027 away) and
  𝔰_\* binds in D\* (𝔨_rec leads C₁ by 0.297 / 0.347).
- **The writer's estimate does not hold, and the levers are super-additive (computed).** At seed 1 D_A:
  - Z alone gives +0.069;
  - S alone gives +0.179, not the 0.010 that the 𝔰_\* gap at round 24's thresholds allows. The writer's 0.010–0.017
    is right only at fixed thresholds: the rule triples ϑ₁ and ϑ₂, which lifts 𝔰_\*'s threshold, and S_M's fall pays
    for it;
  - together they give +0.384, more than the sum of the two.
  - at seed 1 D\*, likewise: Z alone +0.010, S alone +0.023 (the gap there was 0.017), together +0.117.

  Within S, the column carries 0.182 of the 0.384, and SMR adds 0.133 on top of Z1 (ZR, computed).
- **The two small items.**
  - The exact count of E₁'s column is already in the text (lem:tl5-hfpi-words, 87:10772–10789); only the evaluator
    lacked it, and it is worth under 0.001 decade (deduced: each change is a factor 1 + O(𝔥), with 𝔥 ≤ 7.6 × 10⁻⁴).
  - The joint 𝔨_dir at 0.75 adds **+0.014** at level six seed 1 D_A on top of Z1, **+0.012** at level four seed 1 D_A
    on top of ZS, and **+0.023** at level four seed 1 D\*, where 𝔨_rec (formed with 𝔨_dir) leads. This is an upper
    figure on the assumption that every supremum sits at one point where the joint ratio is 0.75; the reader's frames go
    from 0.046 to 1.0.
- **RIG-S2's c_\* (applied, computed).** Round 24's program takes c_\* at the lattice's last node, as G0x's does
  (levelI.py:281, 480). Checked exactly against the proved caps:
  - round 24's level-four 𝔰₁ is below the cap in both D_A cases, so the targets move only by HMAX's fall, at 10⁻⁶–10⁻⁵
    decade;
  - round 24's level six (1, D_A) sat at the old cap: it falls from −26.706 to −26.710;
  - my two runs at the old cap, rerun, keep their gains (+0.209 at level six, +0.384 at level four).
- **Targets for Appendix C (record; rerun with c_\* at u\*).** At round 24's optimum, in the program's convention:
  - f/10: −21.544 / −24.952 / −28.150 / −20.475 in G0x's order (1, D_A), (2, D\*), (1, D\*), (2, D_A), equal to G0x's
    deduction to the last digit;
  - ϱ/10: −21.536 / −24.740 / −27.912 / −20.227, bound by ε in every case.

  f is the stricter target everywhere. At (2, D\*) ϱ does not become the stricter one: round 24's optimum took the
  split 0.9, not G0x's 0.95. RIG-S2's correction leaves all eight figures as printed (the largest move is 1.0 × 10⁻⁵
  decade).
- **Drafting (§3).** One section in the setting of sec:tl5-hfpi:
  - Z1: one new lemma (the rotation words at zeroth order), a corollary of lem:tl5-hfpi-dir (the joint eigenvalue) and
    a definition;
  - S: three lemmas (𝔜_(2,t) with a weight; route B in the products, a re-grouping; the column over 𝔙₂, a count), a
    definition and the theorem with a new index.

  Each new constant is a pointwise minimum with the old one, so no earlier text is edited.
- **Obstruction:** none in the mathematics. The joint 𝔨_dir needs the frame coefficients at each point before it can
  be priced or drafted.

## 1. What each part becomes

### 1.1 Level six: the zeroth-order step of the word h (candidate Z1)

**Where it stands (record, computed).** C_P⁰ = 𝔤₁ C_S^(h,j) at every point (hlead_frac 1.0), and C_S^(h,j) takes the
second way at every point (w2_frac 1.0). In the evaluator's form (levelI.py, rfn_u, `mk_`), with α = 𝔲₀ + 4|D̂∂_γ| +
4ℓ_γ + L₀ and β = 𝔲₀⁻¹ (route A, lem:tl5-hfpi-transport with r = 2) and route B's weights:

    first way   FW = max(α 𝔨₀^j, β 𝔨_γ),
    second way  W2h = max(β 𝔨_γ + 6 μ 𝔷² 𝔨₂′ α,  6 μ 𝔷² 𝔨_μ α + t FW),

𝔷² = max over Γ of |Z|² + 4|D̂Z|². At the point where C_S^h is largest (seed 1 D_A, μ = 10⁻⁵, node 12779) the second
way's first class is 0.974 = 0.375 (β𝔨_γ) + 0.599 (6μ𝔷²𝔨₂′α), with 𝔨₂′ = 94.9, 𝔷² = 24.1, 𝔨_∥ = 4.89, λ_max(M) = 4.92,
𝔨₀^j = 7.8, 𝔨_γ = 1.026, 𝔲₀ = 2.74, t = 0.01 (computed, dump).

**What is wasted (deduced).** The rotation words enter the second way through |ℒ_ZΨ_C|² ≤ 𝔷² (|D̂Ψ_C|² + |Ψ_C|²),
summed over six rotations as 6 max, and |D̂Ψ_C|² ≤ 𝔨₂′ P₁. Four things are lost:
1. **A full gradient where a leaf gradient suffices.** ℒ_ZΨ = ∇_ZΨ + Ψ(D̂Z ·, ·) + Ψ(·, D̂Z ·) with Z tangent to the
   leaf, so only ∇̸Ψ enters, and |∇̸Ψ|² ≤ 𝔨_∥ P₁ (lem:tl5-hfpi-dir (b) with α = 0). 𝔨₂′ carries 1/κ′ from κ′Ω̂²|w₋|²;
   𝔨₂′/𝔨_∥ = 50(c + κ′) = 19–25 here (κ′ = 0.01, c = 0.38–0.50).
2. **A count where an eigenvalue suffices.** Σ_(a<b) K_ab ⊗ K_ab = γ₀⁻¹ (lem:tl5-hf-fields (a)), so Σ_(a<b) |∇_(K_ab)Ψ|²
   ≤ λ_max(M) |∇̸Ψ|², λ_max(M) = R² max(e^(−2(P+Q)), e^(2P), e^(2Q)), the largest eigenvalue of the M of that lemma, by
   its proof. In place of 6 max_Z |Z|².
3. **A Cauchy–Schwarz without the density's weights.** (|Z||∇Ψ| + 2|D̂Z||Ψ|)² ≤ 𝔷²(|∇Ψ|² + |Ψ|²) puts the zeroth-order
   part on the gradient's weight. With θ ∈ (0, 1): Σ_Z |ℒ_ZΨ|² ≤ θ⁻¹ λ_max(M) |∇̸Ψ|² + (1 − θ)⁻¹ 4 d² |Ψ|², d² := Σ_Z
   |D̂Z|² ≤ 6 max_Z |D̂Z|², and |Ψ|² ≤ 𝔨₀^j P₀.
4. **Sums where a maximum suffices.** β𝔨_γ + (rotation part) is a sum of two bounds of one quadratic form in P₁; its
   least constant is the larger eigenvalue of β v vᵀ + λ 𝔨_∥ e₃e₃ᵀ in the weighted coordinates (√c Ω̂|w₊|, √κ′ Ω̂|w₋|,
   √(c+κ′) Ω̂|∇̸Ψ|), v = (1, (κ′/c)^(1/2), s₃^(1/2)):

       λ_top(β, λ) = T/2 + (T²/4 − β λ 𝔨̃_γ 𝔨_∥)^(1/2),   T = β 𝔨_γ + λ 𝔨_∥.

   And the parts with P₀ and with P₁ are bounds against different energies, so the class is the larger of them, not their
   sum, also in the class of h.

**The third way (deduced).** Per point, with θ from a grid and λ := μ α λ_max(M)/θ, z₀ := μ α 4 d² 𝔨₀^j/(1 − θ):

    class of f:  max( max(λ_top(β, λ), z₀),  μα max(max(λ_max(M) 𝔨_∥, 1 + c/κ′)/θ, (4d² + 4|D̂T|²)/(1 − θ) 𝔨₀^j) ),
    class of h:  max( max(λ_top(β, λ), z₀),  max(λ_top(tβ, λ), t α 𝔨₀^j + z₀) ),

where 1 + c/κ′ is the constant of |D̂_TΨ|² ≤ (1 + c/κ′) P₁ for T = ê₄ + cê₃ (the same lemma's Cauchy–Schwarz), and each
integrand is the pointwise minimum of the first, the second and the third way, so every constant is at most the one it
replaces. **At the sup point** the leaf part λ𝔨_∥ is 1/570 of 6𝔷²𝔨₂′ and the new class is max(β𝔨_γ = 0.375, tα𝔨₀^j + z₀
= 0.338 + 0.056) = 0.394 against 0.974: −0.39 decade in the integrand. Over all nodes the integrand falls by 0.106–0.393
decade (median 0.144) at the old 𝔲₀, 0.123–0.395 at its own (computed).

**Where 𝔨_γ, 𝔨_dir or a direction-resolved recovery enter (deduced).** 𝔨_γ is already in both ways (round 24). The
zeroth-order step has no second derivative, so 𝔨_dir and the direction-resolved recovery do not enter it. What enters
in their place is the leaf eigenvalue λ_max(M) with 𝔨_∥, the leaf counterpart of the column.

### 1.2 Level four: what bounds S_M, and what in it is wasted

**What bounds it (record).** S_M^l = μ^(−3/2) ∫ w_t (𝔠^Mq₁ 𝔛^u_(1,t) 𝔜^l_(1,t) + 𝔠^Mq₂ 𝔛^u_(2,t) 𝔜_(2,t)) [𝔨₂]_t dt
(def:tl5-hfu-constants and def:tl5-hfe-constants, 87:7136–7156 and 87:7566–7588; lem:tl5-hfu-mixed, 87:7158–7202).
Each product is the Hölder pair ⟦X⟧_(2,∞) ⟦Y⟧_(∞,2) of lem:tl5-hfs-mixed: 𝔛 is the leaf Sobolev step (sup over a leaf,
by the rotations ℒ^J), 𝔜 the transport along the curves (sup over v, by ∂_γ). Every factor is a coefficient of 𝔍_g,
and the factor [𝔨₂]_t is 𝔍_g² ≤ [𝔨₂]_t ℰ (eq:tl5-hfg-mixed), with 𝔨₂ = (1/z̲ + max(1/c, 1/κ′))/(2Ω̂²).

**What is wasted (deduced).** 𝒥_g² = Σ μ^|C| (|Ψ_C|² + |D̂Ψ_C|²) is converted to the energy in one step with 𝔨₂, the
sum of the zeroth-order weight 1/(2Ω̂²z̲) and the full first-order weight 𝔨₂′ = max(1/c, 1/κ′)/(2Ω̂²) ∝ 1/κ′. No factor
needs both:
1. **𝔜_(2,t), the transport of Ψ_B (|B| = 3, r = 2): a full gradient where a column suffices, and a sum where a maximum
   suffices.** The transport needs only D̂_(∂_γ)Ψ_B, and |D̂_(∂_γ)Ψ_B|² ≤ 𝔨_γ P₁ with 𝔨_γ ≈ 1.03 (lem:tl5-hfpi-dir (b));
   the zeroth-order part needs |Ψ_B|² ≤ 𝔨₀^j P₀. P₀ and P₁ are disjoint parts of ε₁, so the coefficient is the larger of
   𝔳₀⁴R⁻³ 𝔨₀^j (𝔲 + 8𝔲⁻¹|D̂∂_γ|²) and 𝔳₀⁴R⁻³ 2𝔲⁻¹ 𝔨_γ (or (𝔲 + 4|D̂∂_γ| + 4ℓ_γ) and 𝔲⁻¹, lem:tl5-hfpi-transport), with
   a weight 𝔲 per face that the text does not have here (𝔜_(2,t) = 𝔱₂(t)^(1/2) uses 𝔲 = 1 and the larger of the two
   coefficients 1 + 8|D̂∂_γ|² and 2|∂_γ|², both against 𝔨₂).
2. **𝔛^u_(1,t), the first part of 𝔜^l_(1,t), and 𝔛^u_(2,t): route B.** The leading terms of 𝔛^u_(1,t) (D̂Ψ_(JB)) and the
   first part of 𝔜^l_(1,t) (D̂Ψ_B) are first derivatives: 𝔨₂′ in place of 𝔨₂. In 𝔛^u_(2,t) the recovery's D-part
   𝔩_D(𝔙_Γ) goes with 𝒟_g (𝔨₂′) and its J-part and the remainders with 𝒥_g (𝔨_μ = max(𝔨₀^j, 𝔨₂′)), as in the first-order
   step's route B. 𝔨₂′/𝔨₂ = 0.25–0.92 (median 0.5) over the nodes of seed 1 D_A (computed).
3. **The second part of 𝔜^l_(1,t): the column step.** By lem:tl5-hfpi-transport with r = 3 the transport of A = D̂Ψ_B
   needs D̂_(∂_γ)D̂Ψ_B = D̂²Ψ_B(∂_γ, ·), the column, not |∂_γ|² |D̂²Ψ_B|². lem:tl5-hfpi-column and lem:tl5-hfpi-words for
   the family 𝔙₂ (the 49 words of length two, number μ^(3/2)) bound it by (𝔨_dir^(1/2) + 𝔩_D^Π √𝔨₂′ + 𝔩_J^Π √𝔨_μ)
   ℰ^(1/2) + (ϱ part) at each point, in place of |∂_γ| 𝔩(𝔙₂) [𝔨₂]^(1/2) ℰ^(1/2). The point products stay inside the
   transport integral, so the face supremum is of the product 𝔳₀⁶R⁻³ 𝔲⁻¹ (·)², not of the factors apart.
4. **𝔛^u_(2,t) cannot take the column step.** It is the (2,∞) norm of D̂²Ψ_Z: a supremum over the leaf by the leaf
   Sobolev inequality, whose derivatives are the rotations ℒ^J, with no transport along ∂_γ. Every slot of D̂²Ψ_(JZ) is
   needed, so neither 𝔨_dir nor the column enters; only route B (item 2) does. The same holds for 𝔛^u_(1,t).

**What the levers do (computed, ZS records at level four).** Over the faces, at the optimum μ, the factors fall by
(log10, minimum / median / maximum):

| | 𝔛^u_(1,t) | 𝔜^l_(1,t) | 𝔛^u_(2,t) | 𝔜_(2,t) |
|---|---|---|---|---|
| seed 1, D_A | −0.30 / −0.18 / −0.03 | −0.79 / −0.67 / −0.51 | −0.29 / −0.18 / −0.04 | −0.58 / −0.43 / −0.40 |
| seed 2, D_A | −0.27 / −0.18 / −0.02 | −0.76 / −0.64 / −0.46 | −0.29 / −0.18 / −0.04 | −0.54 / −0.43 / −0.40 |
| seed 1, D\* | −0.36 / −0.03 / −0.004 | −0.92 / −0.71 / −0.60 | −0.36 / −0.04 / −0.004 | −1.25 / −0.56 / −0.41 |
| seed 2, D\* | −0.34 / −0.02 / −0.004 | −0.90 / −0.63 / −0.55 | −0.35 / −0.03 / −0.004 | −1.05 / −0.53 / −0.41 |

The new 𝔜^l_(1,t) is the smaller one on every face; its weight 𝔲_M goes to 52–121 in D_A and 102–649 in D\* (grid
0.01–10⁵, 97 points; the old rule had 0.1–10⁵, 49). In D_A S_M falls by 0.574 and 0.533 decade at the ZS optimum, both
parts alike (𝔛₁𝔜₁ by 0.570 and 0.530, 𝔛₂𝔜₂ by 0.594 and 0.567); in D\* by 0.869 and 0.651. Afterwards S_F is the larger
part in all four cases, by 0.180 / 0.205 / 0.728 / 0.636. In D\* the route-B factors 𝔛 fall little at the median (𝔨₂′/𝔨₂
is 0.19 / 0.87–0.91 / 0.98 there, against 0.25 / 0.44–0.45 / 0.88–0.92 in D_A) and the column carries the fall.

## 2. Price (computed, except where marked deduced)

**Setting.** Round 24's records p24n/levelV_*_vq_dDK_w5s.json (copied to scopeh/base/) are the base of every gain:
- level 6: −26.706 / −24.520 / −35.744 / −30.986;
- level 4: −20.544 / −19.475 / −27.150 / −23.952.

Every run is levelJ.py (round 24's levelI.py with the switches of §5; with every switch off it is levelI.py) on round
24's settings: runI.sh's q_dDK, its sb grid and 𝔫 weight (G0V_SB, G0V_NWD = 0.5). Each run is at one μ, round 24's
optimum for its case (level 6: 10⁻⁵ / 3·10⁻⁵ / 10⁻⁶ / 3·10⁻⁶; level 4 the same), and the rule re-optimises everything
else. A gain at one μ is a lower figure for the gain with μ free.

The variants:
- **Z** (SH_ROT): the third way of §1.1 in C_S^(f,Π) and C_S^(h,Π), pointwise minimum with the old ways, at both
  levels;
- **S** (SH_SM, SH_SMR, SH_YCOL): the three S_M levers of §1.2, level 4 only, each a minimum with the old factor;
- **E** (SH_EX1, SD_LEAD = 0.75): the text's count of E₁'s column, and 𝔨_dir × 0.75 everywhere (an upper figure, §3).
- **C** (SH_CSTAR = 3/8): c_\* at u\* in the caps (RIG-S2, §2.5), marked by a C after the variant's letters.

Every gain is on round 24's own records. The two exceptions are level six (1, D_A) and level four ZS at (1, D_A), where
RIG-S2's correction moves the figure; there both the as-computed figure and the corrected one are given (§2.5).

### 2.1 Level six: Z

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **Z** | **−26.497 (+0.209)** | **−24.386 (+0.134)** | **−35.679 (+0.065)** | **−30.957 (+0.029)** |
| round 24's lead of C_P⁰ over 𝔐^(2) | 0.207 | 0.132 | 0.060 | 0.028 |
| C_P⁰'s fall, same parameters | 0.350 | 0.381 | (optimum moved) | 0.454 |
| afterwards: the entry leads by | 0.140 over C_P⁰ | 0.247 over C_P⁰ | 0.307 over C₁ | 0.358 over C₁ |
| with c_\* at u\* (§2.5) | −26.501 on −26.710 (+0.209) | unmoved (𝔰₁ below the cap) | unmoved (c_\* exact) | unmoved (c_\* exact) |

**Z pays exactly C_P⁰'s lead in all four cases**, and then the entry 𝔐^(2) binds (computed). 𝔰_\* binds at the
optimum before and after (route r, closing gap 2.2–5.3 decades). C_S^h falls by 0.38–0.56 decade at its supremum
(a_CSh_sup −0.044 → −0.424, −0.027 → −0.455, −0.066 → −0.540, −0.045 → −0.603 against C_S^l). In seed 1 D\* the optimum
moved (t₁ 0.0043 → 0.0013, t₂ 0.1 → 0.03), and the gain, 0.065, is 0.005 above the lead.

### 2.2 Level four: Z and S

| | **seed 1, D_A** | **seed 2, D_A** | **seed 1, D\*** | **seed 2, D\*** |
|---|---|---|---|---|
| **ZS** | **−20.161 (+0.384)** | **−19.171 (+0.304)** | **−27.033 (+0.117)** | **−23.916 (+0.036)** |
| binds before (record) | the closing (𝔰_\* 0.010 away) | the closing (0.015) | the closing (0.017) | 𝔰_\* (the closing 0.079 away) |
| binds after | the closing (𝔰_\* 0.018 away) | the closing (0.027) | 𝔰_\* (the closing 0.178 away) | 𝔰_\* (the closing 0.298 away) |
| S_M − S_F, before → after | +0.205 → −0.180 | +0.262 → −0.205 | +0.158 → −0.728 | −0.009 → −0.636 |
| fall of S_M; of S_F | 0.574; 0.189 | 0.533; 0.067 | 0.869; −0.018 | 0.651; 0.025 |
| 𝔰_\*'s supremum after | 𝔨_rec, 0.066 over C_P⁰ | 𝔨_rec, 0.162 over C_P⁰ | 𝔨_rec, 0.297 over C₁ | 𝔨_rec, 0.347 over C₁ |
| C_P⁰ before → after | 13.357 → 13.038 | 11.579 → 11.169 | 20.446 → 20.069 | 17.087 → 16.508 |
| with c_\* at u\* (§2.5) | −20.161 on −20.544 (+0.384) | unmoved (𝔰₁ below the cap) | unmoved | unmoved |

**What each lever does alone (computed).** Every row is a run, at the same μ, with the rule re-optimising the rest:

| seed 1 | figure | gain | binds after | ϑ₁; ϑ₂; 𝔵^z; θ | S_M; S_F | f/10; ϱ/10 |
|---|---|---|---|---|---|---|
| D_A: round 24 | −20.544 | — | the closing (𝔰_\* 0.010 away) | 0.00187; 0.01; 0.08; 0.75 | 14.671; 14.466 | −21.544; −21.536 |
| D_A: Z alone | −20.476 | +0.069 | the closing (𝔰_\* 0.004) | 0.00187; 0.01; 0.08; 0.625 | 14.671; 14.273 | −21.476; −21.432 |
| D_A: S alone | −20.365 | +0.179 | 𝔰_\* (the closing 0.015) | **0.00561; 0.03; 0.2**; 0.6875 | 14.146; 14.518 | −21.365; −21.149 |
| D_A: Z + SMR (ZR) | −20.342 | +0.202 | the closing (𝔰_\* 0.038) | 0.00187; 0.01; 0.07; 0.75 | 14.464; 14.272 | −21.342; −21.271 |
| D_A: ZS | −20.161 | +0.384 | the closing (𝔰_\* 0.015–0.018) | 0.00187; 0.01; 0.14; 0.6875 | 14.098; 14.277 | −21.161; −20.788 |
| D\*: round 24 | −27.150 | — | the closing (𝔰_\* 0.017 away) | 0.0043; 0.1; 0.6; 0.75 | 20.637; 20.479 | −28.150; −27.912 |
| D\*: Z alone | −27.139 | +0.010 | the closing (𝔰_\* 0.025) | 0.0043; 0.1; 0.5; 0.75 | 20.637; 20.454 | −28.139; −27.726 |
| D\*: S alone | −27.126 | +0.023 | 𝔰_\* (the closing 0.252) | 0.0043; 0.1; 0.65; 0.75, **𝔰_♭ 3 × 10⁻⁴ → 10⁻³** | 19.769; 20.520 | −28.126; −27.958 |
| D\*: ZS | −27.033 | +0.117 | 𝔰_\* (the closing 0.178) | 0.0043; 0.1; 0.65; 0.75, 𝔰_♭ 10⁻³ | 19.769; 20.497 | −28.033; −27.864 |

- **Z alone pays little at level four**, because the closing binds and S_M, which Z does not touch, leads it. In D_A Z
  lowers C_P⁰ by 0.35 and S_F by 0.19, and θ moves; the closing rises by 0.069.
- **S alone pays more than the gap.** At round 24's thresholds 𝔰_\* is 0.010 above the closing, so a deduction at fixed
  thresholds caps S alone at 0.010 (0.015 / 0.017 / 0 in the other cases; this was the writer's estimate of 0.010–0.017).
  The rule does not keep the thresholds. It triples ϑ₁ and ϑ₂ and raises 𝔵^z, which lifts 𝔰_\*'s threshold (𝔰₁ from
  5.9 × 10⁻⁵ to 10⁻⁴, at 𝔰_♭) at the closing's expense, and the 0.57-decade fall of S_M pays for that. With the old S_M
  at those thresholds the closing would sit 0.244 below 𝔰_\*. So the estimate holds only at fixed thresholds.
- **Together they pay more than the sum:** 0.384 against 0.069 + 0.179 in D_A, and 0.117 against 0.010 + 0.023 in D\*.
  Each lever removes the ceiling the other leaves: Z lowers C_P⁰, and so 𝔰_\*'s supremum, and S lowers S_M, and so the
  closing. With both, the rule keeps round 24's ϑ₁ and ϑ₂, and the closing and 𝔰_\* fall together.
- **In D\* the pattern is the same, with less room.** S alone lifts 𝔰_♭ in place of the ϑ's. 𝔰_\* then binds at once,
  with C_P⁰ leading its supremum (20.504 against 𝔨_rec's 20.411), which only Z lowers. Z alone leaves S_M leading the
  closing.
- **Within S (ZS − ZR, seed 1 D_A):** the column carries 0.182 of the gain and 0.367 of S_M's fall. SMR on top of Z
  gives 0.133. Without the column, 𝔛^u_(1,t)𝔜^l_(1,t) leads S_M (14.435 against 13.278); with it, both products fall
  alike.

### 2.3 The two small items (computed; the second an upper figure)

E is SH_EX1 (the text's count of E₁'s column, which only the evaluator lacks) together with SD_LEAD = 0.75 (𝔨_dir × 0.75
at every point, the reader's isotropic minimum, §3). Each is run on top of the lever that is already in, at the same μ:

| | level, case | before E | with E | E adds | what changes |
|---|---|---|---|---|---|
| ZSE − ZS | 4, seed 1 D_A | −20.161 | −20.149 | **+0.012** | 𝔨_rec −0.018, C₁ −0.020, S_F −0.013, S_M −0.010; the closing still binds, 𝔰_\* 0.024 away |
| ZE − Z | 6, seed 1 D_A | −26.497 | −26.483 | **+0.014** | the entry 𝔐^(2) −0.016, C₁ −0.016; 𝔰_\* binds, the entry now leads C_P⁰ by 0.126 |
| ZSE − ZS | 4, seed 1 D\* | −27.033 | −27.010 | **+0.023** | 𝔨_rec −0.024, C₁ −0.026, S_F −0.020, S_M −0.017, C_P⁰ unchanged; 𝔰_\* still binds (the closing 0.174 away), 𝔨_rec leads C₁ by 0.299 |
- **Which item pays (deduced).** E₁'s count changes 𝔩_D and 𝔩_J only by factors 1 + O(𝔥) with 𝔥 ≤ 7.6 × 10⁻⁴ (HMAX in
  the records), so it is worth under 0.001 decade. The increments are the joint 𝔨_dir's.
- **They are increments.** In D_A, ZSE and ZE were run with the old caps, as ZS and Z were, at the same thresholds, so
  each increment is unaffected by RIG-S2's correction to first order (§2.5). In D\* the old cap is the proved one to an
  ulp, and ZSE and ZS sit on it at the same thresholds.
- **It pays most where 𝔨_rec leads.** In D\* 𝔰_\* binds and 𝔨_rec, which is formed with 𝔨_dir, leads C₁, so E acts on
  the leading term: +0.023. In D_A the closing binds, and E pays only through the closing's slack: +0.012.
- **An upper figure.** 0.75 is the reader's minimum for an isotropic M with κ′/c < 0.1 (R-P-GRD24:109–113). At the
  points of D̄ the ratio is unmeasured, and over random frames it runs from 0.046 to 1.0 (median 0.62–0.86). If every
  supremum sits at one point where the ratio is 0.75, the gain is this; if the suprema sit where the ratio is near 1, it
  is nothing.

### 2.4 The level-four targets at round 24's optimum, for Appendix C (record, read by targets.py)

These are read from round 24's own records (p24n/levelV_s*_4_*_vq_dDK_w5s.json, computed by levelI.py on round 24's μ
grids; levelJ.py with its switches off is that program). No run was needed for them; the reruns with c_\* at u\*
(§2.5, and the last item below) confirm them. The figures are log₁₀ at the max-min optimum
of each case, in the program's convention, where one tenth is the figure minus 1 (as in G0x §G0x.2). They are
thm:tl5-hfpi4's (87:10929), route (𝔰) in all four cases, with r = 10⁻³:

| case | **f** | **ϱ** | stricter | **f/10; ϱ/10** | μ | 𝔵^z | 𝔰₁ | ϑ₁; ϑ₂ | 𝔰_♭; θ | split; η₀ | f bound by | ϱ bound by (the other two: 𝔯; 𝔰_\*) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **(1, D_A)** | **−20.544** | **−20.536** | f, by 0.009 | **−21.544; −21.536** | 10⁻⁵ | 0.08 | 5.86 × 10⁻⁵ | 0.0019; 0.01 | 10⁻⁴; ¾ | 0.99; 10^−17.4 | the closing (𝔰_\* 0.010 away) | ε (−18.37; −14.67) |
| **(2, D\*)** | **−23.952** | **−23.740** | f, by 0.211 | **−24.952; −24.740** | 3 × 10⁻⁶ | 0.85 | 5.21 × 10⁻⁵ | 0.0013; 0.03 | 3 × 10⁻⁴; 13/16 | 0.9; 10^−18.4 | 𝔰_\* (the closing 0.079 away) | ε (−21.44; −17.08) |
| **(1, D\*)** | **−27.150** | **−26.912** | f, by 0.237 | **−28.150; −27.912** | 10⁻⁶ | 0.6 | 1.71 × 10⁻⁴ | 0.0043; 0.1 | 3 × 10⁻⁴; ¾ | 0.95; 10^−19.3 | the closing (𝔰_\* 0.017 away) | ε (−24.65; −17.77) |
| (2, D_A) | −19.475 | −19.227 | f, by 0.248 | −20.475; −20.227 | 3 × 10⁻⁵ | 0.12 | 1.42 × 10⁻⁵ | 0.00056; 0.003 | 10⁻⁴; 11/16 | 0.999; 10^−17.3 | the closing (𝔰_\* 0.015 away) | ε (−17.75; −14.01) |

- **f/10 is G0x's deduction to the last digit** in all four cases (−21.544 / −24.952 / −28.150 / −20.475, notes/reports/
  G0x.md §G0x.8).
- **ϱ/10 is new:** −21.536 / −24.740 / −27.912 / −20.227. ϱ is ε's in every case, with 𝔯's bound 1.5–2.3 decades away
  and 𝔰_\*'s 5.2–9.1.
- **At (2, D\*) ϱ does not become the stricter target.** f is stricter by 0.211 because round 24's optimum moved the
  split from G0x's 0.95 to 0.9. That raises ϱ by log₁₀(0.1/0.05) = 0.301 and lowers f by log₁₀(0.9/0.95) = 0.023
  (deduced). It is the rule's own choice of split under the max-min, not a separate step.
- **At (1, D_A) f and ϱ nearly balance** (0.009 apart at split 0.99): there the rule's max-min sits almost on both.
- **RIG-S2's correction of c_\* does not move them at the printed precision (computed).** Round 24's program forms
  c_\* as the minimum of c over the grid (levelI.py:281), and Σ₂'s cap from the same minimum (levelI.py:480, P23TH). In
  D_A the grid's last node is u = −2.0228, where c = 0.3778024, not 3/8, so the cap 𝔰_(θ,Θ) and c_\*κ/2 are 0.747 %
  too high. In D\* the grid minimum is already 21/242.
  - c_\* enters only the cap on 𝔰₁ and HMAX. HMAX is an upper bound for 𝔥 ≥ 𝔰₁ in the constants, so a larger HMAX is
    conservative.
  - At round 24's level-four optimum 𝔰₁ lies below the proved cap in both D_A cases: 5.86 × 10⁻⁵ against 7.4999 × 10⁻⁵,
    and 1.42 × 10⁻⁵ against 2.2500 × 10⁻⁵. At (2, D\*) 𝔰₁ is the cap itself, 4.7 × 10⁻¹⁶ relative above the exact
    cap, which is the binary64 rounding (RIG-S2's "one ulp").
  - Rerun with c_\* = 3/8 in the caps (SH_CSTAR, with the ϑ₁ grid unchanged; the log prints Σ₂ = 7.4998945327 × 10⁻³ and
    c_\*κ/2 = 1.875 × 10⁻³, RIG-S2's figures), both D_A cases return to the same optimum and the same 𝔰₁. The figures
    rise by HMAX's fall alone: f by 1.1 × 10⁻⁶ and ϱ by 3.6 × 10⁻⁶ at (1, D_A), and f by 7.7 × 10⁻⁶ and ϱ by 1.0 × 10⁻⁵
    at (2, D_A).

  So the four targets stand as printed in the table, and Appendix C can be re-pinned to thm:tl5-hfpi4 with them. The
  figure that the correction does move is level six (1, D_A), where round 24's 𝔰₁ = 2.2668 × 10⁻⁴ is the old cap
  (§2.1).
- **If round 25 takes Z1 and S (§2.2), the targets move** (computed, ZS records, single μ):

  | case | f/10 | ϱ/10 |
  |---|---|---|
  | (1, D_A) | −21.161 | −20.788 (c_\* at u\*; −20.791 as first computed) |
  | (2, D\*) | −24.916 | −24.877 |
  | (1, D\*) | −28.033 | −27.864 |
  | (2, D_A) | −20.171 | −20.138 |

  f stays the stricter target in every case, by 0.039 at (2, D\*) and 0.033 at (2, D_A).

### 2.5 RIG-S2's correction of c_\* (computed, except where marked)

**The fault in round 24's program (record; deduced).** `cstar = c.min()` over the lattice (levelI.py:281) and Σ₂'s
coefficient min 2κc/(1 + κ²c²) over the lattice (levelI.py:480, the P23TH branch q_dDK uses) are both taken at the
lattice's last node. In D_A that node is u = −2.0228, where c = (1 − u⁻²)/2 = 0.3778024, not c(u\*) = 3/8 (RIG-S2:29–35,
87–88). In D\* the lattice minimum is already 21/242. Σ₁'s coefficient is a minimum at c(−10) and is unaffected. c_\*
enters three places, and nothing else:
- the cap 𝔰_(θ,Θ) = min(ϑ₁Σ₁, ϑ₂Σ₂);
- the cap c_\*κ/2;
- HMAX, an upper bound for 𝔥 ≥ 𝔰₁ in the constants, where a larger value is conservative.

So in D_A the caps were 0.747 % (0.0032 decade) too high, and a record is affected only if its 𝔰₁ exceeds the proved cap
at its own thresholds.

**The repair.** The switch SH_CSTAR = 3/8 puts c_\* at u\* into the caps and HMAX after the ϑ₁ grid is formed, so the
candidate thresholds are unchanged. Its log prints Σ₂ = 7.4998945327 × 10⁻³ and c_\*κ/2 = 1.875 × 10⁻³, which are
RIG-S2's figures (thresholds.json, `4|1|-2`).

| record (D_A) | 𝔰₁ at the optimum | proved cap at its thresholds | figure: as computed → with c_\* at u\* |
|---|---|---|---|
| round 24, level 4, seed 1 | 5.8635 × 10⁻⁵ | 7.4999 × 10⁻⁵ | −20.5444046 → −20.5444035 (same optimum) |
| round 24, level 4, seed 2 | 1.4184 × 10⁻⁵ | 2.2500 × 10⁻⁵ | −19.4751711 → −19.4751634 (same optimum) |
| **round 24, level 6, seed 1** | **2.2668 × 10⁻⁴ (over)** | 2.2500 × 10⁻⁴ | **−26.7064 → −26.7097 (−0.0032)** |
| **Z, level 6, seed 1** | **2.2668 × 10⁻⁴ (over)** | 2.2500 × 10⁻⁴ | **−26.4974 → −26.5006**; the gain is +0.209 either way |
| **ZS, level 4, seed 1** | **7.5559 × 10⁻⁵ (over)** | 7.4999 × 10⁻⁵ | **−20.16079 → −20.16075 (same optimum; the closing binds, so 𝔰₁ hardly enters)** |
| ZSE (level 4) and ZE (level 6), seed 1 | the old cap (over) | as above | not rerun; each moves as ZS and Z do (deduced: same thresholds, same 𝔰₁) |

- Every other record's 𝔰₁ is below the proved cap at its own thresholds:
  - S alone has 𝔰₁ = 𝔰_♭ = 10⁻⁴ against 2.2500 × 10⁻⁴ at ϑ₂ = 0.03;
  - Z and ZR at level four, and every seed 2 D_A record;
  - every D\* record (the cap is unchanged there). Five D\* records sit on the cap itself, 4.7–4.8 × 10⁻¹⁶ relative above
    the exact rational cap: round 24's level 4 (2, D\*), my S, ZS and ZSE at level 4 (1, D\*) and my Z at level 6 (1,
    D\*). This is the binary64 rounding of the cap, RIG-S2's "one ulp". Lowering 𝔰₁ by that much moves no printed digit
    (deduced: a change of 7.5 × 10⁻³ relative moved the figure by 0.0032 decade at most).

  The check is exact: the cap min(ϑ₁Σ₁(c(−10)), ϑ₂Σ₂(c_\*), c_\*κ/2, 𝔰_♭) in rationals, at each record's own ϑ₁, ϑ₂ and
  𝔰_♭ taken as exact dyadics, against its 𝔰₁. In every case the binding term is the ϑ₂ term, except S alone, which is
  on 𝔰_♭.

  These records move by HMAX's fall alone. The two level-four reruns measure that at 10⁻⁶–10⁻⁵ decade; for the rest
  it is deduced.
- **Level six (1, D_A) is the one figure the correction moves:** round 24's −26.706 becomes −26.710. It moves my gains
  only where the base and the variant sit at the cap differently. They do not at level six, and at level four the
  rerun ZS gives +0.384 either way.
- Every 𝔰₁ above is also below 8/(8 + 5k₃^Ξ) at its optimum, as before.

### 2.6 Checks (computed)

- **Switches off.** The dump run (level 6, seed 1 D_A, μ = 10⁻⁵, every switch off) gives an rf block identical to round
  24's record, with no differences. Every block the later builds added is under its switch (SH_CSTAR included), and the
  one changed expression (the 𝔩_D, 𝔩_J of the first-order step) keeps its old form in the `else` branch of SH_EX1.
- **Settings.** The 𝔫-rule weight (0.5), the caps and the R22 lines of every relaunched log agree line by line with
  p24n's logs for the same case.
- **Each record re-checks itself.** cmpH.py recomputes the max-min at the record's own parameters from its entries and
  gets the recorded figure in every level-four run, and gives the figure with the old S_M at those parameters (§2.2).
- **SH_EX1 against the text.** With 𝔵 := 𝔵^ψ, the text's 𝔩_J^Π (87:10780) expands to
  𝔵(k₁^r − k₁^(D,r) + 2) + 𝔰₁(1 − 𝔵)(k₁^r − k₁^(D,r)), over 1 − 𝔵^ψ. That is the evaluator's SH_EX1 branch with 𝔥 for 𝔰₁.
  The old branch has 𝔥(k₁^r − k₁^(D,r) + 2𝔵) and the factor F_A, so it is larger term by term (deduced).
- **Memory.** Peak resident memory per job was 1.1 GB in D_A and 1.9 GB in D\* at both levels (hwm.txt).

## 3. What would be needed to draft each candidate

Every candidate below takes, at each point or face, the smaller of the new bound and the one it replaces, so containment
is by the minimum and no earlier text is edited. The evaluator is `levelJ.py` (§5); its switches are named in brackets.

**Z1, the zeroth-order step of the words h and f, both levels [SH_ROT].** One lemma, one definition, the theorems'
re-statement:
1. *Lemma (the rotation words at zeroth order).* At a point of D̄, for a tensor Ψ and θ ∈ (0, 1),
   Σ_(Z∈Γ∖{T}) |ℒ_ZΨ|² ≤ θ⁻¹ λ^M_max |∇̸Ψ|² + (1 − θ)⁻¹ 4 d² |Ψ|², with λ^M_max := R² max(e^(−2(P+Q)), e^(2P), e^(2Q))
   and d² := Σ_Z |D̂Z|². The first part is Σ_(a<b) K_ab ⊗ K_ab = γ₀⁻¹ of lem:tl5-hf-fields (a) (87:3985) read for the
   largest eigenvalue of M where eq:tl5-hf-lambda prints the smallest (the same three numbers, by the lemma's proof). The
   second is ℒ_ZΨ − ∇_ZΨ = Ψ(D̂Z·, ·) + Ψ(·, D̂Z·) and Cauchy–Schwarz with θ.
2. *The directional constants (record, sec:tl5-hfpi).* |∇̸Ψ|² ≤ 𝔨_∥ P₁ and |D̂_(∂_γ)Ψ|² ≤ 𝔨_γ P₁ (lem:tl5-hfpi-dir,
   87:10654–10696), and their joint form, the larger eigenvalue λ_top of the 2 × 2 problem of §1.1 item 4, in
   the coordinates of the density; that is a three-line corollary of the same lemma's proof (𝔨̃_γ is already defined
   there).
3. *Definition.* C_S^(f,Z) and C_S^(h,Z): the integrands of C_S^(f,Π) and C_S^(h,Π) with the third way of §1.1 added
   to their pointwise minimum, θ from a stated finite grid (the evaluator uses {0.3, 0.5, 0.7, 0.8, 0.9, 0.95, 0.98,
   0.995}), and 𝔲₀ per face by G0u's rule re-formed on the new integrand. Every constant formed from them (C_P⁰, C_P^v,
   𝔨_rec, 𝔐^(m), C_(∞,μ)^(m), 𝔎, S_F, 𝔯, 𝔰_*) is formed with them, as def:tl5-hfpi-constants does for 𝔨_γ.
4. *Theorems.* thm:tl5-hfpi4 and thm:tl5-hfpi with index Z: the closing unchanged in form.

The proof is short; the only new estimate is item 1. **d² is taken global** in the evaluator (DZ1 = max |D̂Z| over the
domain, one number); a pointwise d² would only lower it further (§4).

**The S_M levers, level four only [SH_SM with SH_SMR, SH_YCOL].** Three lemmas on top of lem:tl5-hfu-mixed
(87:7158) and def:tl5-hfe-constants (87:7566), in the setting of sec:tl5-hfpi (87:10617):
1. *𝔜_(2,t) with a weight and the energies apart [SMR].* lem:tl5-hfpi-transport (87:10640) with r = 2 and
   A = Ψ_B, a weight 𝔲_M per face from a stated grid, |Ψ_B|² ≤ 𝔨₀^j P₀ and |D̂_(∂_γ)Ψ_B|² ≤ 𝔨_γ P₁ in place of both
   against 𝔨₂. The coefficient is a supremum over the face of the larger of the two parts; two forms, (𝔲 + 8𝔲⁻¹|D̂∂_γ|²,
   2𝔲⁻¹) and (𝔲 + 4|D̂∂_γ| + 4ℓ_γ, 𝔲⁻¹), as in C_S^Π.
2. *Route B in the products [SMR].* In the proof of lem:tl5-hfu-mixed, the first-derivative factors (the leading part
   of 𝔛^u_(1,t), the part μ𝔱_(3,0) of 𝔜^l_(1,t)) against 𝒟_g, with 𝔨₂′ in place of 𝔨₂; in 𝔛^u_(2,t), 𝔩_D(𝔙_Γ) against
   𝒟_g and 𝔩_J(𝔙_Γ) with the remainders against 𝒥_g (𝔨_μ). This is the first-order step's route B carried into the
   products: no new estimate, a re-grouping of eq:tl5-hfg-mixed (87:5420).
3. *The column of the words of length two [YCOL].* lem:tl5-hfpi-words (87:10772) for the family 𝔙₂ (the
   49 words of length two, weights 𝔬 = 1, number μ^(3/2)) in place of a family 𝔚 of the first-order step. Its proof
   uses the column lemma word by word and the weights only, so it applies; what must be written is the count: 7 for the
   nonlinear part where 𝔚 has its own, and k₁^(m)[2] for the couplings. Then 𝔜^l_(1,t)'s second part is the transport
   with r = 3 of A = D̂Ψ_B with D̂_(∂_γ)A the column, (𝔨_dir^(1/2) + 𝔩_D^Π √𝔨₂′ + 𝔩_J^Π √𝔨_μ)², both forms as in item 1
   with 18 and 6 for r = 3.
4. *Definition and theorem.* 𝔛^(u,H)_(1,t), 𝔛^(u,H)_(2,t), 𝔜^H_(1,t), 𝔜^H_(2,t) as minima with the old ones, S_M^H,
   𝔯_M^H, and thm:tl5-hfpi4 with index H.

The part with ϱ (𝔜′, ε_M) is kept in its old form at the new weight, which bounds the column's ϱ part since |∂_γ^1| ≤
|∂_γ| (deduced, not written out).

**The exact count of E₁'s column [SH_EX1].** Nothing to draft: the text already counts it exactly. lem:tl5-hfpi-words
puts 𝔵^Π := 𝔵^ψ + 𝔰₁(1 − 𝔵^ψ) (87:10775, with 𝔵^ψ ≤ 𝔵^Π ≤ 𝔵^ψ + 𝔰₁ at 87:10789), and its 𝔩_J^Π (87:10780) carries
∂_γ^1 𝔞_𝔄 and |∂_γ| 𝔯_♯ with no factor (1 − 𝔥)⁻¹. The evaluator counts 𝔵^ψ + 𝔥 (𝔥 its HMAX ≥ 𝔰₁), a factor F_A on 𝔞_𝔄
and 𝔯_♯ without (1 − 𝔥). SH_EX1 puts in the text's count; only the evaluator changes.

**The joint form of 𝔨_dir [SD_LEAD < 1].** One lemma. It would replace, in the proof of lem:tl5-hfpi-column, the
Cauchy–Schwarz inequality over a < b (|𝔟|² ≤ Σ(α_ab² 𝔨_(E₁) + |ℓ_ab|² 𝔨_∥) Σ P_(K_ab), 87:10760–10763), and the split (1 +
t)|𝔞|² + (1 + 1/t)|𝔟|² (87:10764–10766) that 𝔨_dir closes (87:10718), by the largest joint eigenvalue at the point.
That needs the frame coefficients c^ab_j of lem:tl5-hf-fields (a) at each point. The reader's measurement
(notes/reviews/R-P-GRD24.md: 109–113, n7 at 257) is over 4,000 random frames:
- 0.046–1.0 of 𝔨_dir, median 0.62–0.86 by the size of κ′/c;
- 0.750–0.999 with M a multiple of the identity and κ′/c < 0.1.

That is not a uniform factor, and it was not measured at the points of D̄. So a run with 𝔨_dir × 0.75 everywhere
(SD_LEAD = 0.75) gives an upper figure only, on the assumption that every supremum sits at one point where the ratio is
0.75. A price needs the evaluator to form c^ab_j and the eigenvalue point by point.

## 4. Obstructions and caveats

- **No obstruction in the mathematics** for Z1, the three S_M levers or the exact E₁ count. The joint 𝔨_dir needs the
  frame coefficients at each point; it is drafted only when an evaluator computes them.
- **𝔛^u_(2,t) and 𝔛^u_(1,t) cannot take the column step** (§1.2 item 4). This is structural: the (2, ∞) norm is a leaf
  supremum, not a transport.
- **No gap cap: a deduction withdrawn.** From round 24's records I deduced that an S_M lever alone pays at most the gap
  between the closing and 𝔰_\*'s threshold (0.010 / 0.015 / 0.017 decade where the closing binds, nothing in seed 2 D\*).
  The run refutes it: S alone gives +0.179 at level four seed 1 D_A, because the rule re-optimises the thresholds
  (ϑ₁ 0.00187 → 0.00561, ϑ₂ 0.01 → 0.03, 𝔵^z 0.08 → 0.2), which lifts 𝔰_\*'s threshold at the closing's expense, and the
  fall of S_M pays for that. G0x warned of this (a cap read at one optimum need not hold when the optimum moves). Every
  "alone" figure in this report is therefore a run, not a deduction at round 24's parameters.
- **ℓ_γ = 0, as in round 24.** The second transport form carries 4ℓ_γ (6ℓ_γ for r = 3, lem:tl5-hfpi-transport). The
  evaluator takes ℓ_γ = P21LG = 0, round 24's own value in q_dDK, where P-GRD21's ℓ_γ is not switched on. The first
  form (with |D̂∂_γ|²) carries no ℓ_γ and is taken at each face where it is smaller.
- **RIG-S2's c_\*.** Every record's 𝔰₁ is checked exactly against the proved cap at its own thresholds (§2.5). Five
  sat at the old cap in D_A. Round 24's level six (1, D_A), Z at level six and ZS at level four are rerun; ZSE and ZE
  move by deduction. The rest move by HMAX alone, at 10⁻⁶–10⁻⁵ decade.
- **Single-μ runs.** Every run is at round 24's optimal μ, with the rest of the rule re-optimised. A gain at a fixed μ
  is a lower figure for the gain with μ free.
- **Global d².** Z1 uses DZ1 = max |D̂Z| over the domain; the z₀ term then is a domain constant, and at the sup point
  it is 0.056 of 0.394. A pointwise d² is not computed.
- **The S_M levers' ϱ part** is kept at its old form at the new weight (§3), deduced, not written out.
- **The joint 𝔨_dir** is priced as a uniform 0.75, the reader's isotropic minimum; the joint ratio is down to 0.046 at
  some points and 1.0 at others. The figure is an upper figure **on the assumption that every supremum sits at one
  point where the ratio is 0.75**, which the record does not show.
- **Not run.**
  - Z alone and S alone at seed 2 (both domains), and ZR except at seed 1 D_A.
  - E at seed 2, and E at level six in D\* (queued, then dropped for RIG-S2's reruns).
  - ZSE and ZE in D_A with c_\* at u\*; each moves as ZS and Z do (deduced). In D\* the cap is unchanged.
  - The two small items apart: E₁'s count is deduced to be under 0.001, so E's increment is the joint 𝔨_dir's.
  - Any rule but round 24's for 𝔲₀, 𝔲₁, the forms, L, L₀, 𝔫 and υ.

## 5. Files

All under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/scopeh/`. p24n/
is untouched (its levelI.py still hashes f285cc9d).

- **The program.**
  - `levelI_src.py` is a copy of p24n/levelI.py (md5 f285cc9d); `runI.sh`, `ceq.py`, `sumI.py` and `cmpall.py` are
    copies of p24n's.
  - `mkJ.py` builds `levelJ.py` from it, with the source's md5 asserted and the result ast-checked. The runs up to
    ZE used md5 f433a344 (kept as `levelJ_f433a344.py`). The C runs and the last three (S, Z and ZSE at level four,
    seed 1 D\*, with SH_CSTAR off) used 54f24f8c, which adds SH_CSTAR and is otherwise the same program. Its switches,
    each read from the environment and each a pointwise or per-face minimum with the constant it replaces:
    - SH_ROT: the third way of C_S^(f/h) (§1.1), with SH_THS (the θ grid) and SH_KEEP;
    - SH_SM with SH_SMR (𝔜_(2,t) with a weight, and route B in the products) and SH_YCOL (the column of 𝔙₂ in
      𝔜^l_(1,t)), with SH_UGS (the weight grid, 97 points from 0.01 to 10⁵);
    - SH_EX1: the text's count of E₁'s column (lem:tl5-hfpi-words);
    - SD_LEAD (already in levelI.py): the multiplier on 𝔨_dir;
    - SH_CSTAR: c_\* in the caps and HMAX, applied after the ϑ₁ grid is formed (§2.5);
    - SH_JNT, SH_DDF, SH_DUMP: a variant, a diagnostic and the dump, not used for any price.

    With every switch off it is levelI.py. `mkJ_v1.py`, `mkJ_v2.py` and `mkJ_v3.py` are the earlier builders;
    `tshape.py` is the dummy-array test of the patched blocks.
- **The runners.** `runJ.sh SEED N U* q_dDK MU` is runI.sh's q_dDK with round 24's sb grid and 𝔫 weight, the variant
  from G0V_ENV and the record's suffix from G0V_SUF; `runJ_v1.sh` is the copy without them (its one record is
  `*_Z_nw0`, used nowhere). `chainZ6.sh`, `chainQ.sh` and `chainR.sh` run the jobs one at a time; `chainS4a.sh` was
  retired unused. `waitcmp.sh` prints the comparisons when a run ends, and `assemble.sh` joins the drafts into this
  report.
- **The printers.**
  - `cmpH.py SEED N U* SUF`: the gain on base/, the check of the closing at the new parameters, S_M's two parts with the
    old ones, and the patterns.
  - `prD.py N TAG -base TAG base`: gain, what binds, the lead of 𝔰_\*'s supremum, the thresholds, the entries and the
    column's quantiles.
  - `targets.py [DIR SUF]`: f, ϱ, f/10, ϱ/10, what bounds each, and the parameters (§2.4).
  - `capcheck.py`: each record's 𝔰₁ against RIG-S2's proved cap at its own thresholds, in rationals (§2.5).
  - `dedL4.py`: the deductions at round 24's parameters (its "S alone" line is withdrawn, §4).
  - `anaZ1.py`: the analysis of the dump (§1.1).
- **The records.** `base/` holds p24n's round-24 records `levelV_s<seed>_<N>_<u*>_vq_dDK_w5s.json`. Mine are
  `levelV_s<seed>_<N>_<u*>_vq_dDK_<variant>.json` (u\* −2.0 = D_A, −1.1 = D\*; variants Z, ZS, S, ZR, ZSE, ZE, and C,
  ZC, ZSC with c_\* at u\*), with the logs `j_*.log`, the dump `shdump_*.npz` and `shrf_*.json`, `runs.done` (every
  start and end) and `hwm.txt` (peak memory).
- **Notes and drafts.** `NOTES.md` (the running notes, with times) and the report's parts `draft_*.md`.

## 6. Ranked recommendation for round 25

1. **Z1 and the S_M levers together, as one section at both levels.** These are the gains (computed; level six (1, D_A)
   and level four (1, D_A) with c_\* at u\*):

   | | seed 1, D_A | seed 2, D_A | seed 1, D\* | seed 2, D\* |
   |---|---|---|---|---|
   | level 6 (Z1) | +0.209 | +0.134 | +0.065 | +0.029 |
   | level 4 (ZS) | +0.384 | +0.304 | +0.117 | +0.036 |

   Take them together, not one after the other. They are super-additive, because each lowers the ceiling the other
   leaves standing:
   - at seed 1 D_A, Z1 alone gives +0.069, S alone +0.179 and both +0.384;
   - at seed 1 D\*, +0.010, +0.023 and +0.117.

   The drafting is small and edits nothing earlier (§3):
   - Z1: one lemma (the rotation words at zeroth order) and a corollary of lem:tl5-hfpi-dir;
   - S: three lemmas, a transport with a weight, a re-grouping and a count;
   - a definition and the theorems with a new index.
2. **Within S, both levers, the column first if one must wait.** The column of 𝔙₂ (YCOL) carries 0.182 of the 0.384 at
   seed 1 D_A. SMR adds 0.133 on top of Z1 alone. Without the column, 𝔛^u_(1,t)𝔜^l_(1,t) leads S_M by 1.16 decade
   (computed, ZR). SMR is the cheaper to draft (no new estimate); the column needs only lem:tl5-hfpi-words' count for
   the 49 words.
3. **The exact count of E₁'s column: the evaluator only, at no cost.** The text already has it (lem:tl5-hfpi-words). The
   next evaluator should use SH_EX1's form; it is worth under 0.001 decade (deduced).
4. **The joint 𝔨_dir: measure at the points of D̄ before drafting.** Its upper figure on top of the levers is +0.014
   (level 6, seed 1 D_A), +0.012 (level 4, seed 1 D_A) and +0.023 (level 4, seed 1 D\*), at a uniform 0.75. That figure
   rests on the one-point assumption, and the reader's frames range from 0.046 to 1.0. Price it only after the evaluator
   forms the frame coefficients c^ab_j and the joint eigenvalue at each point; draft it only if the measured ratio at
   the suprema is near 0.75 or below.
5. **What binds after item 1, for the round after (computed).** Neither C_P⁰ nor S_M binds any more:
   - at level six the entry 𝔐^(2) binds, leading C_P⁰ by 0.140 / 0.247 in D_A and C₁ by 0.307 / 0.358 in D\*;
   - at level four in D_A the closing binds, with 𝔰_\* 0.018 / 0.027 away, after which 𝔨_rec leads C_P⁰ by
     0.066 / 0.162;
   - at level four in D\* 𝔰_\* binds, with 𝔨_rec leading C₁ by 0.297 / 0.347.

   The next lever is the recovery's constants (𝔨_rec and the entry, both formed with 𝔨_dir), which is where the joint
   𝔨_dir would act.
6. **Appendix C.** Re-pin it to thm:tl5-hfpi4 with the targets of §2.4:
   - f/10 −21.544 / −24.952 / −28.150 / −20.475;
   - ϱ/10 −21.536 / −24.740 / −27.912 / −20.227.

   RIG-S2's correction leaves them as printed. The level-six (1, D_A) figure under round 24 is −26.710 with c_\* at u\*,
   not −26.706.

