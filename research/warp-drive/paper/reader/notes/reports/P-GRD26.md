# P-GRD26: writer's report (sec:tl5-hflambda: the Gram matrix of the column of ∂_γ, the products of level four, and a wider range of υ)

(The harness refused the writer's write to the scratchpad's reader/reports/, so the coordinator saved this report from
the writer's hand-back. The fourteen crosswalk rows the hand-back quoted are not repeated here; they are in
proofs/P-GRD26.md under ### Crosswalk rows.)

**In short:** SCOPE-K's recommendations 1 to 3 are drafted as one section, Section 57.42, covering both levels (N = 4
and N ≥ 6):
- K at level four D_A (P and X together, with P′);
- J at both levels;
- U (the optional item, taken).

The section has four lemmas, a definition, two theorems and a remark. It is built on round 25's thm:tl5-hfomega4 and
thm:tl5-hfomega, with 𝔰₁ free as there. The section letter is Λ (χ is reserved).

It gains in every computed case. Columns are seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*:

| | Gain | Round 25's figure |
|---|---|---|
| level four, a choice admissible in products (P, P′, X and J) | **+0.152 / +0.234 / +0.009 / +0.006** | −20.297 / −19.305 / −27.033 / −23.916 |
| level six (J and U) | **+0.002 / +0.005 / +0.009 / +0.006** | −26.501 / −24.386 / −35.679 / −30.957 |

These reproduce SCOPE-K's measured figures (its K at level four D_A, its J at level-four seed 1 D* and at level-six D*,
its J and U at level-six seed 1 D_A) to the printed digits. One case was not measured by SCOPE-K and one of its
deductions does not hold:
- level-four seed 2 D* (+0.0065) is new;
- **U also acts at level-six seed 2 D_A** (+0.0038), where SCOPE-K deduced it could not act (section 4).

**Containment.**
- Λ ≤ Ω for every choice of options, with the same choice on both sides.
- Λ ≤ Π for a choice admissible in products.
- Every choice admissible in round 25's sense, and ∘ at every t, is admissible in products.
- At N ≥ 6 the theorem with υ in [1/7, 7] contains thm:tl5-hfomega.

**The 𝔜 half of admissibility in products is certified in the text's forms in every run.** P10 gives margins of
0.265–0.399 decade without the products, at every level x. The 𝔜′ half is the evaluator's test in the text's forms. So
R-P-GRD25 n3's caveat does not arise for these runs.

Line numbers are quoted against HEAD 928c49a5, as the brief named. HEAD is now 3e5a422e:
- 92ea9f62 changes STATUS.md only;
- 3e5a422e adds notes/reports/RIG-LIE2.md only.

Chapter 87 is the same file throughout (11,410 lines, md5 b6e4459e). The checks were run on a fresh tree at 3e5a422e.
Nothing is committed. The only repository file written is proofs/P-GRD26.md.

## 1. What each part became

- **lem:tl5-hflambda-dir and eq:tl5-hflambda-kdir (J).** The column of ∂_γ through its Gram matrix.
  - 𝔨_ℓ^Λ = R⁻² e^(2(P+Q)) |∂_γ^∥|² 𝔨_(E₁) + 𝔨̃_γ tr M⁻¹.
  - 𝔨_dir^Λ = max(λ_Λ, λ_M⁻¹ 𝔨_γ), where λ_Λ is the larger eigenvalue of |T|⁻²[[𝔨_γ, 1 − κ′/c], [1 − κ′/c, 𝔨̃_γ + |T|²𝔨_ℓ^Λ]].
  - (a) The bound of the column, attained at each point. (b) 𝔨_ℓ^Λ ≤ 𝔨_ℓ and 𝔨_dir^Λ ≤ 𝔨_dir. (c) The words, c1, fam and
    mixed lemmas hold with 𝔨_dir^Λ, and everything formed with it falls (Σ^Π rises).
  - Proof: the 5 × 5 Gram matrix G_Λ = L_Λ L_Λᵀ in the scalar product q of the weighted components of P₁. It is block
    diagonal.
- **lem:tl5-hflambda-split (X).** 𝒱_g = (Σ μ^|C| |Ψ_C|²)^(1/2), so that 𝒥_g² = 𝒟_g² + 𝒱_g². At every point 𝒟_g +
  ϖ₁^(1/2)𝒱_g ≤ (𝔨₂′ + ϖ₁𝔨₀^j)^(1/2)((1 − κκ′)ε_g)^(1/2), and (𝔨₂′ + ϖ₁𝔨₀^j)^(1/2) ≤ 𝔨₂′^(1/2) + ϖ₁^(1/2)(𝔨₂^j)^(1/2).
- **lem:tl5-hflambda-mixed and eq:tl5-hflambda-factors (P, X), at N = 4.**
  - 𝔛^Λ_(1,t) = C_(E,3)(𝔶) 𝔵₃(t)^(1/2) [(𝔨₂′ + ϖ₁𝔨₀^j)^(1/2)]_t.
  - 𝔜^Λ_(o,t) is 𝔜_(o,t) formed with 𝔨_dir^Λ, and 𝔜^Λ_(∘,t) = 𝔜_(∘,t).
  - "Admissible in products": 𝔛^Λ𝔜^Λ_(o_t) ≤ 𝔛^u[𝔨₂]^(1/2)𝔜_∘ and 𝔛^Λ𝔜′_(o_t) ≤ 𝔛^u[𝔨₂]^(1/2)𝔜′_∘.
  - S_M^Λ and 𝔯_M^Λ are formed as in round 25.
  - (a) The bounds. (b) Λ ≤ Ω for every choice; round-25-admissible choices and ∘ are admissible in products; Λ ≤ Π for
    a choice admissible in products.
- **lem:tl5-hflambda-low (U).** υ_Λ = 9 − √79.
  - (a) 𝔨_♯² = 5𝔨_tr² + 𝔥(3𝔥 + 3/√2 − 2)/(1 − 𝔥)².
  - (b) lem:tl5-hfr-low holds on [υ_Λ, 7].
  - (c) The seven theorems hold on [υ_Λ, 7].
- **def:tl5-hflambda-constants**, **thm:tl5-hflambda4** (N = 4, route (𝔰), every choice of options) and
  **thm:tl5-hflambda** (N ≥ 6, either route and option, υ in [υ_Λ, 7]).
- **rem:tl5-hflambda-what.** It covers:
  - why the Gram matrix beats lem:tl5-hfpi-column (c);
  - the split and the products;
  - the fourteen sites of [1/7, 7], each accounted for and none edited;
  - what is unchanged;
  - how lem:tl5-hfxi-theta carries over: (c) with s_Π formed with 𝔨_dir^Λ, (d) at level four for a choice admissible in
    products, (g) with [υ_Λ, 7].

**Differences from SCOPE-K** (all stated in Comparison item 1):
- Each in-place edit is a new statement that cites the one it sharpens; no earlier line is edited.
- Admissibility in products is defined with the new factors on the left, which only weakens the condition.
- X.1–X.4 become the split lemma plus the new factor 𝔛^Λ_(1,t). SCOPE-K's 𝒵_g is 𝒱_g.
- J needs no minimum, because 𝔨_dir^Λ is attained. J also reaches Σ^Π, s_Π and C_(1,ϱ)^Π through 𝔟_Π, which SCOPE-K does
  not list; all of these move the right way.
- U takes the exact end 9 − √79 rather than [1/8, 7].
- Two of SCOPE-K's citations are corrected: 𝔨_♯ is defined in lem:tl5-hfz-rec, not eq:tl5-hfk-rec, and 87:8832–8840
  carries no 𝔨_dir.

Not drafted, as directed: Θ, D, the per-class way, the integral rule, and the plain 𝔨₀^j substitution.

## 2. File, labels, containment, checks

**File.** research/warp-drive/paper/reader/proofs/P-GRD26.md, md5 f180055a317339a37035d78d6727011b, 693 lines, copied
once. It has four parts:
- chapter text, lines 1–301;
- ### Placement at 303;
- ### Comparison and the factors for the evaluation at 364;
- ### Crosswalk rows at 678.

The drafts are in the scratchpad's pgrd26/draft/ (build.py assembles them). NOTES.md and runs.done are in pgrd26/.

**Placement.**
- The section goes at the end of ch:ten-l5, after rem:tl5-hfomega-what. That is the only place, since it cites Section
  57.41.
- Pointer line, appended after 87:11410: "[[sec:tl5-hflambda]] sharpens 𝔨_dir, the products and the range of υ
  ([[thm:tl5-hflambda4]], [[thm:tl5-hflambda]])." It is 115 characters, 95 once resolved.
- New numbers: Section 57.42; Lemmas 57.328–57.331; Definition 57.332; Theorems 57.333 and 57.334; Remark 57.335;
  displays (57.237)–(57.241).
- After the merge the chapter has 11,713 lines (md5 7a84b9cb73e53ce7f10fe3b8bb73e1aa): the pointer at 87:11411, a blank
  line at 87:11412, and the section at 87:11413–11713.
- No printed number changes.

**Index Λ.**
- Λ occurs in chapter 87 on 143 lines, only as background coefficients.
- None of the new symbols occurs in chapter 87, and no label has the prefix tl5-hflambda.
- Proof-local symbols that clashed with the chapter were renamed: λ̂, y₃/X³, a(X), L, G.

**Labels (14):** sec:tl5-hflambda; lem:tl5-hflambda-dir, eq:tl5-hflambda-kdir; lem:tl5-hflambda-split;
lem:tl5-hflambda-mixed, eq:tl5-hflambda-factors; lem:tl5-hflambda-low; def:tl5-hflambda-constants,
eq:tl5-hflambda-constants; thm:tl5-hflambda4, eq:tl5-hflambda-closing4; thm:tl5-hflambda, eq:tl5-hflambda-closing;
rem:tl5-hflambda-what.

**Containment.** With the same choices each new theorem contains the one it extends, and through it every earlier
theorem at its levels.
- 𝔨_dir^Λ ≤ 𝔨_dir pointwise. 𝔨_dir (87:10718) enters only as the constant of lem:tl5-hfpi-column (c).
- At N = 4:
  - 𝔛^Λ ≤ 𝔛^Ω and 𝔜^Λ ≤ 𝔜, so S_M^Λ ≤ S_M^Ω and 𝔯_M^Λ ≤ 𝔯_M^Ω for every choice;
  - a choice enters S_M and 𝔯_M only through 𝔛₁𝔜₁ and 𝔛₁(𝔜′₁ϱ + 𝔜″₁η₀), with nonnegative coefficients (87:11241–11244,
    7153–7156);
  - so S_M^Λ ≤ S_M^Π and 𝔯_M^Λ ≤ 𝔯_M^Π for a choice admissible in products.
- At N ≥ 6 the range of υ enters only pointwise, through lem:tl5-hfr-low.
- Every constant is monotone in its inputs, so Y and 𝔰_* follow.
- Equality holds when 𝔨_dir and 𝔛^Ω_(1,t) are taken in place of the new ones.

**Checks.** On a fresh `git archive` of 3e5a422e, merged as the Placement says:
- `lint.py --chapters`: 62 files, 5,496 labels, 0 hits;
- `assemble.py --check`: 0 problems;
- the in-memory check: `[] 0`;
- the longest resolved line in the paper is 121 characters (already there before this section); the section's own lines
  are at most 120; the pointer is 95 once resolved;
- no wrapped line starts with a forbidden prefix (checked with Python; indented display lines are exempt, as in 62
  chapter lines);
- 6 proofs opened and 6 closed (∎);
- no file or program names in the chapter text.

**Crosswalk rows:** 14, at lines 1, 26, 30, 86, 100, 107, 152, 181, 195, 197, 203, 240, 247 and 262 of the file, each
checked against its label. They are in proofs/P-GRD26.md, with `@PENDING:` in place of the adoption commit.

## 3. Gains (computed)

**Assumptions.**
- Every supremum is taken at one point.
- Each run is at round 25's optimum μ for its case, with the rest of the optimum chosen again by the rule.
- The runs are mine, one at a time at nice 19, on SCOPE-K's evaluator (levelK.py, md5 c0793d46). My copy (md5 df5cb01d)
  adds only a diagnostic P10x block.
- Settings are round 25's: level four as its admissible runs (_ZSY), level six as _ZC.
- Switches: SK_JNT=1, SK_X1=2, SK_YP=1, SK_YT=1 and SK_ULO=0.11181. The value 0.11181 is at least 9 − √79 = 0.1118056,
  so the grid stays inside [υ_Λ, 7].
- The evaluator forms 𝔨_dir^Λ exactly. Its 𝔛₁ is at least 𝔛^Λ. Its 𝔜′ test uses the text's forms.
- The present DZ1, DZ2, ZT and Gram 𝔷 are used, as directed.
- Peak memory was 1,052–1,843 MB per run.

Columns are seed 1 D_A / seed 2 D_A / seed 1 D* / seed 2 D*.

| | Result | Gain |
|---|---|---|
| level four (_LA) | −20.1442 / −19.0710 / −27.0235 / −23.9093 | **+0.1524 / +0.2340 / +0.0095 / +0.0065** |
| level six (_LU) | −26.4984 / −24.3817 / −35.6698 / −30.9507 | **+0.0022 / +0.0046 / +0.0089 / +0.0060** |

**Level four, D_A.**
- What binds:
  - seed 1: 𝔰_* now binds, with the closing 0.012 decades away;
  - seed 2: the closing binds, with 𝔰_* 0.022 away (round 25: 0.049 / 0.058).
- S_M and S_F:
  - log₁₀ S_M falls 14.385 → 13.960 and 13.395 → 12.752, led by 𝔛₁𝔜₁ (14.350 → 13.858, 13.381 → 12.689);
  - S_F stays, so it is now the larger part, by 0.349 / 0.564.
- The optimum moves:
  - seed 1: θ 0.75 → 0.6875, x 0.08 → 0.14, 𝔰_♭ 10⁻⁴ → 3×10⁻⁴;
  - seed 2: θ 0.6875 → 0.75, split 0.999 → 0.99;
  - 𝔰₁ sits at its cap ϑ₂Σ₂ in both.
- 𝔨_rec leads, by 0.064 / 0.166 over C_P⁰.
- The ϱ figure rises from −20.288 / −19.057 to −19.772 / −18.545.
- Weights: the options taken have weights 87–121 / 52–87. These are round 25's free-choice weights, now admissible in
  products.

**Level four, D*.**
- 𝔰_* binds at round 25's optimum. The closing is now 0.207 / 0.362 away (was 0.119 / 0.239), because S_M falls 0.52 /
  0.83.
- The gain is J's: 𝔨_rec falls 0.010 / 0.007 (20.411 → 20.401, 16.926 → 16.919).
- 𝔨_rec still leads C₁, by 0.297 / 0.348.

**Level six.**
- 𝔰_* binds in all four cases, with the closing 2.85 / 2.17 / 5.26 / 4.52 away.
- 𝔐^(2) falls 0.002 / 0.005 / 0.009 / 0.006 and still leads, by 0.138 / 0.242 over C_P⁰ in D_A and by 0.308 / 0.359 over
  C₁ in D*.
- J and U apart:
  - seed 1 D_A: J alone +0.0014, U adds +0.0008;
  - seed 2 D_A: J alone +0.0008, U adds +0.0038;
  - D*: U adds nothing.

**P10 and 𝔜′.**
- The least P10 margins over the faces taken, at the optimum x, are 0.368 / 0.296 / 0.401 / 0.387 without the products
  and 0.586 / 0.755 / 0.507 / 0.659 with them.
- The new option is taken on every face.
- The text's new 𝔜′ exceeds the evaluator's 𝔜′ of ∘ by up to 10^0.168 / 10^0.215 / 10^0.272 / 10^0.256. These choices
  are admitted only by the products.

**Factors** (log₁₀ new/old, medians, against round 24's factors as in P-GRD25):
- 𝔛₁: −0.227 / −0.371 / −0.227 / −0.358;
- 𝔜₁: −0.672 / −0.645 / −0.706 / −0.636;
- 𝔛₂: unchanged.

The ratio 𝔨_dir^Λ/𝔨_dir is 0.968–0.980 in D_A and 0.847–0.980 / 0.893–0.980 in D*, never above 1.

**Level-four targets** (f/10 and ϱ/10), in the order (1, D_A), (2, D*), (1, D*), (2, D_A):

| | f/10 | ϱ/10 |
|---|---|---|
| this section | −21.144 / −24.909 / −28.024 / −20.071 | −20.772 / −24.871 / −27.855 / −19.545 |
| round 25 (admissible) | −21.297 / −24.916 / −28.033 / −20.305 | −21.288 / −24.877 / −27.864 / −20.057 |

f is the stricter target in all four cases.

## 4. What is left open

- **Level four, D_A.** At these parameters a smaller S_F + S_M pays nothing at seed 1 and at most 0.022 at seed 2 before
  𝔰_* binds. S_F is now the larger part. SCOPE-K's ceilings with the optimum free are +0.103 / +0.086 for S_M and +0.395
  / +0.725 for S_F with it. The remaining room is S_F's, and no scope has priced it.
- **Everywhere else** the recovery entry binds: 𝔨_rec at level four, 𝔐^(2) at level six. After J and U it is at the
  floor of its construction, except as below. A further gain needs another construction of the recovery, or a lemma on
  the coupling.
- **U at level-six seed 2 D_A** (new finding). SCOPE-K deduced that U acts only at seed 1 D_A. It also acts at seed 2
  D_A (+0.0038), where the υ at the supremum moves from 0.155 to the new lower end 0.11181. So a lower end would pay
  there. This proof gives nothing below 9 − √79 except through the 𝔥 term, which is worth under 10⁻⁵ at the runs' 𝔰₁.
  Why that υ moved was not analysed.
- **J at level-six seed 2 D_A** is +0.0008, not the ~0.0014 SCOPE-K deduced.
- **The 𝔜 half in products is unused.** Options whose 𝔜 exceeds that of ∘ while the product falls are allowed by the
  theorem, but the evaluator keeps a new option only where its 𝔜 falls. This was not priced.
- **DZ-FIX.** Every figure is measured with the present DZ inputs and should be repeated with DZ-FIX's patch. 𝔨_dir^Λ
  carries none of those inputs; the entries and 𝔜^Λ do.
- **𝔨_dir is exact after J.** A further gain in the column needs a bound that does not go through P₁ word by word.

## Process

- No Workflow tool and no subagents were used.
- Every job had the autogroup/oom prefix, ran at nice 19 with one thread, one at a time, with explicit timeouts. Each
  chain was under 100 minutes, and each started only when more than 4,000 MB was available.
- Four chains ran, 13:29–16:57: 11 runs, each 13–31 minutes. The load average was about 8.
- Directories and processes I was told not to touch were not touched. method/, drive/, extracted/ and recovered/ were
  not read.
- No job of mine is still running. Nothing is committed.
- Scratch trees are tree1/ and tree2/ in pgrd26/.

Files:
- research/warp-drive/paper/reader/proofs/P-GRD26.md (the deliverable)
- scratchpad/pgrd26/NOTES.md and scratchpad/pgrd26/runs.done
- scratchpad/pgrd26/draft/ (sources and build.py)
