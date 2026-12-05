# P-GRD25: writer's report (sec:tl5-hfomega, the zeroth-order step through the leaves and the products of level four against their energies)

**In short:** SCOPE-H's recommendations 1 and 2 hold as one section, at both levels (N = 4 and N ≥ 6). The section has
five lemmas, a definition, two theorems and a remark. It is built on round 24's thm:tl5-hfpi4 and thm:tl5-hfpi, with 𝔰₁
free as there. The section letter is Ω, as suggested. It gains in every computed case (seed 1 D_A / seed 2 D_A / seed 1
D* / seed 2 D*):
- level six (Z1): +0.209 / +0.134 / +0.065 / +0.029, on −26.710 / −24.520 / −35.744 / −30.986;
- level four, admissible choice (with containment): +0.248 / +0.170 / +0.117 / +0.036;
- level four, free choice (the theorem holds, without containment): +0.384 / +0.304 / +0.117 / +0.036.

**The obstruction claim, checked.**
- It holds for Z1, 𝔛₁, 𝔛₂ and 𝔜₂. Each is a pointwise minimum with the old constant.
- It does not hold as stated for 𝔜₁. An option fixes 𝔜 and its part with ϱ, 𝔜′, together, from one weight. A minimum
  taken over 𝔜 alone can raise 𝔜′, and so 𝔯_M, η, A and B. In the free runs 𝔜′ rises to 3.1–3.3 times the old value.
- This is not a mathematical obstruction:
  - the theorem holds for every choice of options;
  - containment is stated for admissible choices (𝔜 and 𝔜′ both at most the old ones), which include the old choice at
    every face;
  - no earlier text is edited.
- So the writer went on. The runs give the admissible choice beside the free one.

Line numbers are quoted against HEAD 3cd5e417. The brief named 96871520, and 3cd5e417 adds notes/reviews/R-RIG-AUD1.md
only. HEAD is now 71fce03d, which adds three notes (RIG-FAST, RIG-S3, R-RIG-AUD2) and no chapter. Chapter 87 is the same
file throughout (11,019 lines, md5 35af5ea3), and the checks were rerun on a fresh tree at 71fce03d. Nothing is
committed. The only repository file written is proofs/P-GRD25.md.

## 1. What each part became

- **lem:tl5-hfomega-rot and eq:tl5-hfomega-kgp.** The derivatives along the fields and along the leaf.
  - λ̄_M = R² max(e^(−2(P+Q)), e^(2P), e^(2Q)) is the largest eigenvalue of M. This is proved through the orthonormal
    frame of the leaf: K_ab = Σ_j ĝ(K_ab, f_j) f_j.
  - (a) Σ|D̂_(K_ab)Ψ|² ≤ λ̄_M |∇̸Ψ|². The Lie derivatives follow with a parameter θ, using d_K² := Σ_(a<b) |D̂K_ab|².
  - (b) All seven fields of Γ are bounded against P₁ and P₀, with the constant max(λ̄_M 𝔨_∥, 1 + c/κ′). T enters through
    D̂_TΨ = √c Ω̂ (w₊ + w₋), which uses only the parts of P₁ with w₊ and w₋. That is why the two terms enter by a maximum
    and not a sum.
  - (c) The joint constant 𝔨_(γ∥)(β, λ) of β|D̂_(∂_γ)Ψ|² + λ|∇̸Ψ|², in closed form: the larger eigenvalue of a 2 × 2 Gram
    matrix. It lies between the larger diagonal entry and the trace, and equals the larger entry when b̂ = 0. It is
    SCOPE-H's λ_top, written with the square of a difference so that it is visibly real.
- **lem:tl5-hfomega-zero and eq:tl5-hfomega-cs.** The third way in the zeroth-order step, for the families and for h.
  - There are three classes of words: |J| = 2; J′B with |J′| ≤ 1, which receive from the six words K_ab W; and B′, which
    receive from at most one Z ∈ Γ per field.
  - The constants are 𝔨_(1,θ), 𝔨_(f,θ) and 𝔨_(h,θ), with α = 𝔲₀^a + 4ℓ_γ, β = 𝔲₀⁻¹, λ_θ = μαλ̄_M/θ and
    z_θ = 4μα d_K² 𝔨₀^j/(1 − θ).
  - C_S^(f,Ω) and C_S^(h,Ω) are each a minimum of three entries. The first two entries are those of C_S^(f,j) and
    C_S^(h,j) with 𝔨_γ.
  - The way and θ are chosen at each point, for all classes at once, on Borel sets, as in lem:tl5-hff-zero.
  - C_S^(f,Ω) ≤ C_S^(f,j) and C_S^(h,Ω) ≤ C_S^(h,j), with equality when Θ_Ω is empty.
- **lem:tl5-hfomega-transport and eq:tl5-hfomega-transport.** The transport along the curves at level four, in rank r,
  with D̂_(∂_γ) and with the coefficients kept under the integral.
  - The setting of lem:tl5-hfu-face has forms with constant coefficients, so ℒ_(∂_γ) h₀ = 0 and there is no ℓ_γ.
  - There are two pairs: (𝔲 + 2r²𝔲⁻¹|D̂∂_γ|², 2𝔲⁻¹) and (𝔲 + 2r|D̂∂_γ|, 𝔲⁻¹). The first is at most the old form of
    lem:tl5-hfe-face (c).
- **lem:tl5-hfomega-fam and eq:tl5-hfomega-fam.** Route B in the second derivatives over a weighted family 𝔙 of
  lem:tl5-hfu-fam.
  - 𝔩_D^Ω goes with 𝒟_g and 𝔩_J^Ω with 𝒥_g. Their sum is the old 𝔩(𝔙) with index Θ.
  - (b) The column D̂²Ψ_C(∂_γ, ·) over the family is bounded through a third energy 𝒟_γ(𝔙), with 𝔩_D^(Ω,∂) and
    𝔩_J^(Ω,∂). For 𝔙₂ the weights give 49(μ/ν)³, hence the factor 7(μ/ν)^(3/2) in the part with ϱ. Its hypothesis
    |H| ≤ 𝔰₁ comes from Step 1 of the proof of the theorem.
  - (c) The three energies are bounded against ε_g, with 𝔨₂′, 𝔨₂^j and 𝔨_dir.
- **lem:tl5-hfomega-mixed and eq:tl5-hfomega-factors.** The four products, each bounded against the energy of the face.
  - The factors are 𝔛^Ω_(1,t) and 𝔛^Ω_(2,t) (route B), and 𝔜_(o,t) and 𝔜′_(o,t) for an option o = (𝔲, pair).
  - 𝔜^Ω_(2,t) is a minimum of the old factor and the new ones, over U_Ω and the two pairs with r = 2.
  - The option ∘ is the old pair (𝔜^l_(1,t)[𝔨₂]_t^(1/2), 𝔜′^l_(1,t)). A choice is admissible if both of its parts are at
    most those of ∘ at every t.
  - The lemma defines S_M^Ω and 𝔯_M^Ω. Part (b) gives the comparisons with index Π, including S_M^Ω ≤ S_M^Π and
    𝔯_M^Ω ≤ 𝔯_M^Π for an admissible choice.
- **def:tl5-hfomega-constants and eq:tl5-hfomega-constants.** The constants with index Ω are those with index Π, with
  C_S^(f,Ω) and C_S^(h,Ω) at the sites of def:tl5-hff-constants and, at N = 4, with S_M^Ω and 𝔯_M^Ω. The definition also
  gives η_Ω, A_Ω, B_Ω, Y_Ω and 𝔰_*^Ω.
- **thm:tl5-hfomega4 and eq:tl5-hfomega-closing4.** N = 4, route (𝔰), for every choice of options, with containment for
  an admissible choice. The proof is that of thm:tl5-hfpi4 with two changes: the zeroth-order steps, and the products in
  Step 2 (as in the proof of thm:tl5-hfu, with 𝔰 ≤ 𝔰₁ from Step 1).
- **thm:tl5-hfomega and eq:tl5-hfomega-closing.** N ≥ 6, either route and either option, with no products. Containment
  holds, with equality when Θ_Ω is empty.
- **rem:tl5-hfomega-what.** What changes, in words, and how lem:tl5-hfxi-theta carries over:
  - with index Ω, and with Θ_Ω, U_Ω and the choice of options fixed;
  - 𝔵^Π formed with 𝔵^(ψ,Ξ) in its (a);
  - its (c) with s_Π replaced as in rem:tl5-hfpi-what.

**Differences from SCOPE-H, all stated in Comparison §1:**
- the containment of 𝔜₁ is stated for admissible choices (above);
- Z1 is one lemma, with SCOPE-H's corollary of lem:tl5-hfpi-dir as its (c);
- the leaf eigenvalue goes through the frame of the leaf, and T through w₊ and w₋;
- d_K² is pointwise in the text; the evaluator's global 6 max|D̂Z|² bounds it;
- there is no ℓ_γ in the level-four transport;
- the part with ϱ of 𝔜₁ is written out, where SCOPE-H had "deduced, not written out";
- 𝔲₀ stays a datum of the theorem.

Recommendation 3 (SH_EX1) was not used in any run. Recommendation 4 (the joint 𝔨_dir) was neither drafted nor measured.

## 2. File, labels, containment, checks

**File.** research/warp-drive/paper/reader/proofs/P-GRD25.md, md5 1174a9c78c6e08287f631d0e0d17bd29, 741 lines, copied
once. It has four parts:
- chapter text, lines 1–388;
- ### Placement at 390;
- ### Comparison and the factors for the evaluation at 449;
- ### Crosswalk rows at 722.

The drafts are in the scratchpad's pgrd25/, with NOTES.md there and the runs logged in runs.done.

**Placement.**
- **Where:** at the end of ch:ten-l5, after rem:tl5-hfpi-what. This is the only place: the section cites
  lem:tl5-hfpi-dir, -column, -words and -transport and lem:tl5-hfxi-theta, all in Sections 57.38 and 57.40.
  sec:tl5-hfphi (57.39) is not used. No printed number changes.
- **Pointer line:** one line appended after 87:11019 (87:11018–11019 are quoted exactly):
  "[[sec:tl5-hfomega]] sharpens the zeroth-order step and the products ([[thm:tl5-hfomega4]], [[thm:tl5-hfomega]])."
  It is 112 characters, 95 once resolved. The version ending "of level four" would be 126.
- **New numbers:**
  - Section 57.41;
  - Lemmas 57.319–57.323 (rot, zero, transport, fam, mixed);
  - Definition 57.324;
  - Theorems 57.325 (thm:tl5-hfomega4) and 57.326 (thm:tl5-hfomega);
  - Remark 57.327;
  - displays (57.229)–(57.236).
- **After the merge:** the chapter has 11,409 lines (md5 3fb6278ddcb8e1e410b73f5002a0d267). The pointer is at 87:11020,
  a blank line at 87:11021, and the section at 87:11022–11409.
- If another section is merged at the end first, this one goes after it, the pointer line moves to that section's
  closing remark, and the numbers rise by its counts.

**Index Ω, label prefix tl5-hfomega.** In chapter 87 the plain Ω occurs on 50 lines and never on a constant:
- Ω² = e^(2W) (87:791–932, 1087–1089, 1446, 4042–4089);
- a proof-local Ω (87:1725–1737);
- the Casimir operator Ω (87:5969–7039).

None of the new symbols occurs in chapter 87, and no label has this prefix (checked by grep). The near-clashes are listed
in the Comparison: Ω̂; the Casimir Ω; (c₀, c₁) beside the constant c; z_θ beside z; λ_θ beside the wavelength λ; α, β
beside (α, β, β′) of lem:tl5-hfj-face (a); and P_𝔙 beside the metric function P.

**Labels (18):**
- sec:tl5-hfomega
- lem:tl5-hfomega-rot, eq:tl5-hfomega-kgp
- lem:tl5-hfomega-zero, eq:tl5-hfomega-cs
- lem:tl5-hfomega-transport, eq:tl5-hfomega-transport
- lem:tl5-hfomega-fam, eq:tl5-hfomega-fam
- lem:tl5-hfomega-mixed, eq:tl5-hfomega-factors
- def:tl5-hfomega-constants, eq:tl5-hfomega-constants
- thm:tl5-hfomega4, eq:tl5-hfomega-closing4
- thm:tl5-hfomega, eq:tl5-hfomega-closing
- rem:tl5-hfomega-what

**Containment.** With the same choices, each new theorem contains the one it extends, and through it every earlier
theorem at its levels. At N = 4 this holds for an admissible choice of options, which includes ∘ at every t.
- C_S^(f,Ω) ≤ C_S^(f,j) and C_S^(h,Ω) ≤ C_S^(h,j) pointwise, as each is a minimum of the two old entries and the new one.
  These constants enter the index-Π constants only at the sites of def:tl5-hff-constants (87:7924–7930), always with
  nonnegative coefficients. def:tl5-hfpi-constants is at 87:10914–10926, lem:tl5-hfj-face (b) at 87:9161–9162, and
  eq:tl5-hfa-cs at 87:8913–8917.
- At N = 4:
  - 𝔛^Ω_(1,t) ≤ 𝔛^u_(1,t)[𝔨₂]_t^(1/2), 𝔛^Ω_(2,t) ≤ 𝔛^u_(2,t)[𝔨₂]_t^(1/2) and 𝔜^Ω_(2,t) ≤ 𝔜_(2,t)[𝔨₂]_t^(1/2), since
    𝔨₂′ ≤ 𝔨₂^j ≤ 𝔨₂ and the supremum of a sum is at most the sum of the suprema;
  - for an admissible choice the two parts of 𝔜₁ are also at most the old ones, so S_M^Ω ≤ S_M^Π and 𝔯_M^Ω ≤ 𝔯_M^Π. This
    is checked term by term against eq:tl5-hfu-constants (87:7153–7156) and eq:tl5-hfe-constants (87:7581–7588).
- Every constant is nondecreasing in its inputs, so Y_Ω ≤ Y_Π and 𝔰_*^Ω ≤ 𝔰_*^Π.
- Equality holds when Θ_Ω and U_Ω are empty, ∘ is chosen at every t, and the old 𝔛 factors are taken.

**Checks.** On a fresh tree from `git archive` of HEAD 71fce03d, merged as the Placement says (the same merged chapter as
at 3cd5e417):
- `lint.py --chapters`: 62 files, 5,482 labels, 0 hits;
- `assemble.py --check`: 0 problems;
- the in-memory check: `[] 0`;
- the longest resolved line in the paper is 121 characters, and the section's own lines are at most 120;
- no wrapped line starts with a forbidden prefix;
- the section opens 7 proofs and closes 7 (∎);
- the chapter text has no file or program names (the lint's list, 0 hits).

**Crosswalk rows** (18, at `paper/reader/proofs/P-GRD25.md@PENDING:<line>`, ASCII, tab-separated, in chapter order), at
lines 1, 28, 34, 65, 80, 122, 128, 145, 158, 200, 212, 276, 291, 293, 300, 334, 340 and 352. Each was checked against its
label in the file.

## 3. Gains (computed)

**Assumptions.**
- Every supremum is taken at one point. The gains are figures of these runs at the parameters named, and the upper
  figures hold only at those parameters.
- Each run is at one μ, round 24's optimum for its case, with the rest of the optimum chosen again by the rule. With μ
  free a figure can only rise.

**The runs.**
- The evaluator is SCOPE-H's levelJ.py (md5 54f24f8c), run with SH_CSTAR = 0.375 as directed. It is copied to the
  scratchpad's pgrd25/levelJ.py (md5 f8fc0999), with one switch added, SH_YCON, inside the level-four products only. The
  original is kept as levelJ_54f24f8c.py.
- SH_YCON = 1 admits an option only where its part with ϱ is at most the old one, both in the evaluator's forms. That
  bound is at least the text's, so the text's 𝔜′ condition holds.
- The runs use round 24's settings and grids (records _vq_dDK_w5s), with 𝔨_μ = 𝔨₂^j.
- **Base check:** with SH_YCON off, the copy reproduces SCOPE-H's ZSC record (level four, seed 1 D_A) in all 4,958 common
  numeric leaves, with none differing. At level six, seed 1 D_A, it reproduces the ZC record to every digit (−26.50056).
- The evaluator's forms bound the text's from above:
  - separate suprema of the parts of 𝔜₁, 𝔛₁ and 𝔛₂;
  - dgam ≥ |∂_γ| and dgam ≥ √2 ∂_γ^1;
  - a global d² in place of the pointwise d_K²;
  - HMAX ≥ 𝔰₁;
  - the part with ϱ taken as 2 dgam²/𝔲, at least c₁(∂_γ^1)²;
  - ℓ_γ = 0 at level four, which is the text's form.

Columns are seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.

| | Result | Gain on round 24 | Round 24's headline (c_* at u*) |
|---|---|---|---|
| level six | −26.501 / −24.386 / −35.679 / −30.957 | **+0.209 / +0.134 / +0.065 / +0.029** | −26.710 / −24.520 / −35.744 / −30.986 |
| level four, admissible | −20.297 / −19.305 / −27.033 / −23.916 | **+0.248 / +0.170 / +0.117 / +0.036** | −20.544 / −19.475 / −27.150 / −23.952 |
| level four, free | −20.161 / −19.171 / −27.033 / −23.916 | **+0.384 / +0.304 / +0.117 / +0.036** | the same |

These match SCOPE-H's Z and ZS figures. The seed 1 D_A level-six gain is +0.206 on the −26.706 printed without c_*.

**Level six (Z1 only; there are no products).**
- The gain is about round 24's lead of C_P⁰ over the entry 𝔐^(2) (0.207 / 0.132 / 0.060 / 0.028). Seed 1 D* gains 0.005
  more, at a moved optimum: x 0.95 → 0.4, 𝔰₁ 1.31 × 10⁻⁴ → 5.21 × 10⁻⁵, ϑ₁ 0.0043 → 0.00129, ϑ₂ 0.1 → 0.03.
- 𝔰_* binds in all four cases, with the closing 2.85 / 2.17 / 5.26 / 4.52 decades away.
- C_P⁰ falls by 0.350 / 0.381 / (optimum moved) / 0.454. The supremum of C_S^(h,·) falls by 0.38–0.56.
- **Afterwards the entry 𝔐^(2) binds.** It leads by 0.140 / 0.247 over C_P⁰ in D_A, and by 0.307 / 0.358 over C₁ in D*.

**Level four, admissible.**
- **D_A:** the closing binds, with 𝔰_* 0.049 / 0.058 away, at round 24's optimum.
  - log₁₀ S_F falls 14.466 → 14.273 and 13.377 → 13.317.
  - log₁₀ S_M falls 14.671 → 14.385 and 13.640 → 13.395. S_M is still the larger part, by 0.113 / 0.078, led by its
    term 𝔛₁𝔜₁.
  - The gain equals the fall of the sum.
  - With the old S_M at these parameters the figure would be −20.480 / −19.455. So Z1 accounts for 0.064 / 0.020 and the
    S_M levers for the rest.
- **D*:** 𝔰_* binds, with the closing 0.119 / 0.239 away.
  - S_M falls by 0.584 / 0.405, and S_F is now the larger part.
  - The optimum moves. In seed 1, x moves 0.6 → 0.65 and 𝔰_♭ 3 × 10⁻⁴ → 10⁻³. In seed 2, x moves 0.85 → 0.8, 𝔰_♭
    3 × 10⁻⁴ → 10⁻⁴ and the split 0.9 → 0.95. 𝔰₁ moves slightly in both.
  - In seed 2 the gain is Z1's alone: the old S_M gives the same figure. In seed 1 the S_M levers let 𝔰_♭ rise.
- **What leads afterwards:** C_P⁰ falls by 0.349 / 0.381 / 0.377 / 0.579. 𝔨_rec then leads 𝔰_*'s supremum, by 0.062 /
  0.167 over C_P⁰ in D_A and by 0.297 / 0.347 over C₁ in D*.
- **The factors**, log₁₀ new/old, medians:
  - 𝔛₁: −0.18 / −0.18 / −0.03 / −0.02;
  - 𝔜₁: −0.34 / −0.27 / −0.33 / −0.32 (free: −0.67 / −0.64 / −0.71 / −0.63);
  - 𝔛₂: −0.18 / −0.18 / −0.04 / −0.03;
  - 𝔜₂: −0.43 / −0.43 / −0.56 / −0.53.

  The new 𝔜₁ is taken on every face. The admissible weights 𝔲 are 768–1075, 464–649, 2488–5760 and 1503–3481. The
  constraint is met with equality at one face in seed 2 D*.

**Level four, free.**
- These are a figure of thm:tl5-hfomega4, which holds for every choice, but they are not contained: the part with ϱ
  of 𝔜₁ rises to 10^0.49 / 10^0.52 times the old one.
- D_A: the closing binds with 𝔰_* 0.015 / 0.027 away, and θ, x and 𝔰₁ move.
- Seed 2 D_A: my run gives −19.17133 against SCOPE-H's −19.17136. The 3 × 10⁻⁵ difference is c_* = 3/8 being exact in
  my run, not in theirs.
- D*: the admissible runs already give SCOPE-H's ZS figures to every printed digit, for both f and ϱ, so the free choice
  was not rerun there.
- Admissibility costs 0.136 / 0.134 in D_A and nothing in D*.

**Level-four targets** (one tenth = the figure minus 1), in the order (1, D_A), (2, D*), (1, D*), (2, D_A):

| | f/10 | ϱ/10 |
|---|---|---|
| admissible choice (my optimum) | −21.297 / −24.916 / −28.033 / −20.305 | −21.288 / −24.877 / −27.864 / −20.057 |
| free choice | −21.161 / −24.916 / −28.033 / −20.171 | −20.788 / −24.877 / −27.864 / −20.138 |
| round 24 | −21.544 / −24.952 / −28.150 / −20.475 | −21.536 / −24.740 / −27.912 / −20.227 |

- f is the stricter target in every case.
- f is bound by the closing in D_A and by 𝔰_* in D*. ϱ is bound by its entry ε.
- The free-choice targets are SCOPE-H's §2.4 targets with ZS, reproduced here.

## 4. What is left open

- **Level six:** the entry 𝔐^(2) now binds, leading by 0.140 / 0.247 / 0.307 / 0.358, so a lower C_P⁰ pays nothing. The
  next lever is the entry, which is formed with 𝔨_dir.
- **Level four, D_A:**
  - The closing binds, with 𝔰_* 0.049 / 0.058 away; a smaller S_F + S_M pays at most that before 𝔰_*, led by 𝔨_rec,
    binds.
  - S_M is still the larger part, by 0.113 / 0.078, led by 𝔛₁𝔜₁.
  - Admissibility costs 0.136 / 0.134 against the free choice. Choices in between (admissible on most faces, or
    intermediate weights) are allowed by the theorem but not explored.
- **Level four, D*:** 𝔰_* binds, led by 𝔨_rec.
- **The joint 𝔨_dir** (recommendation 4) acts on 𝔨_rec, on the entry and on the column of 𝔜₁. It is neither measured
  nor drafted. It needs the frame coefficients c^ab_j and the joint eigenvalue at each point of D̄.
- **The text's admissibility of 𝔜₁ is not certified.** The runs certify the 𝔜′ condition, but the 𝔜 condition is
  checked only in the evaluator's forms, which bound both sides. The theorem and all the figures are unaffected; only the
  containment statement for that particular choice is unshown. An evaluator that forms the text's two 𝔜₁ at each face
  would settle it.
- **Not priced:**
  - 𝔨₀^j in place of 𝔨₂^j in the remainders of 𝔛₁ (the remark says so);
  - a pointwise d_K² in the evaluator;
  - a choice of way per class.

## Process

- The writer followed the brief:
  - no Workflow tool and no subagents;
  - every evaluator job prefixed with the autogroup line, and with oom_score_adj 800 from the coordinator's message on
    (set on the running chain at once, and in runJ.sh and chainR.sh for later jobs);
  - nice 19, one job at a time, each background command under 100 minutes;
  - bsolv, prodprep, rig*, aud1 and PIDs 360 and 375 not touched;
  - method/, drive/, extracted/ and recovered/ not read.
- **The first launch of chain A failed** because the evaluator imports ceq.py from its own directory. The writer copied
  the scope's ceq.py and killed its own chain by exact PIDs (27810, 27811 and 28866) before relaunching.
- **Three chains ran:** A (level six, 04:23–05:37; its first two jobs on the copy before SH_YCON was added, which does
  not touch level six), B (level four admissible, 05:37–06:41) and C (level four free, D_A, 06:41–07:06).
- **The machine load was about 7**, so the D* jobs took 22–23 minutes against the 30-minute cap per job. Chain C used a
  2,900 s cap per job (chainT.sh, a copy of chainR.sh with the cap settable). No run was lost.
- The report was written to the scratchpad at reader/reports/P-GRD25.md.
- No job of the writer's is still running.
