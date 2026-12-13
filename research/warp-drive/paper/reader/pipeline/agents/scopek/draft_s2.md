## 2. Price (computed, except where marked deduced)

**Setting.** The base of every gain is the writer's round-25 record of its case (p25/, copied to scopek/p25/): _ZSY at
level four (the admissible runs) and _ZC at level six:
- level four: −20.2966 / −19.3050 / −27.0330 / −23.9158 (s1 D_A / s2 D_A / s1 D\* / s2 D\*);
- level six: −26.5006 / −24.3864 / −35.6787 / −30.9567.

The free choice of round 25 (_ZSC, not admissible) is −20.1608 / −19.1713 at level four D_A, the upper figure 0.1358 /
0.1337 that R-P-GRD25 names. Every run is levelK.py on the writer's settings (runJ.sh's q_dDK, its grids and weights,
the record environments of §5) at the writer's optimal μ for its case, and the rule re-optimises everything else. My
copy reproduces both base records to 10⁻⁹ in every number (§2.6). A gain at one μ is a lower figure for the gain with μ
free.

The variants (switches of levelK.py, each off by default, all off = levelJ.py f8fc0999):
- **J** (SK_JNT = 1): the joint 𝔨_dir of §1.1 in place of the text's, everywhere 𝔨_dir enters;
- **P** (SK_YT = 1, SK_YP = 1): the admissible rule in products, with the 𝔜′ condition tested in the text's forms (§1.4);
  **P′** is SK_YT alone, the test in the text's forms with the present definition;
- **X** (SK_X1 = 2): 𝔛^Ω_(1,t) with (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) under one supremum (§3), the smaller with the old;
- **Θ** (SK_THC = 1): the third way with θ chosen apart for its two transfers, the smaller with the old;
- **D** (SH_DDF = 0): d² = 0 in the third way, the upper figure for any pointwise d_K²;
- **U** (SK_ULO = 0.11181): υ ∈ [9 − √79, 7] at level six;
- **K**: P, X, J and Θ together;
- **K, no S_M** (K's switches and SK_NOSM = 1): the S_M family dropped (S_tot = S_F in the closing, 𝔯_M = 𝔯_M⁰ = ε_M = 0
  in the routes), S_F kept; the ceiling of every lever on S_M after K;
- **K, no closing** (K's switches and SK_NOCL = 1): the closing dropped, so the figure is 𝔰_\*'s alone; the ceiling of
  every lever on S_F and S_M together after K.

### 2.1 Level four, D_A

| variant | s1 D_A | gain | s2 D_A | gain | after it (s1; s2) |
|---|---|---|---|---|---|
| J | −20.2960 | +0.0006 | (deduced +0.0006) | | closing binds, 𝔰_\* 0.050 away; 𝔨_rec leads C_P⁰ by 0.060 |
| Θ | −20.2966 | +0.0000 | (deduced 0) | | the record is the writer's to 10⁻⁹ in all 4,963 numbers |
| X | −20.2200 | +0.0767 | [[X2]] | [[X2g]] | closing binds, 𝔰_\* 0.046 away; 𝔨_rec leads C_P⁰ by 0.065; [[X2b]] |
| P′ | [[P0]] | [[P0g]] | [[P0s2]] | [[P0s2g]] | [[P0b]] |
| P | −20.1743 | +0.1224 | [[P2]] | [[P2g]] | closing and 𝔰_\* tie; 𝔨_rec leads C_P⁰ by 0.065; [[P2b]] |
| K | −20.1442 | +0.1524 | [[K2]] | [[K2g]] | 𝔰_\* binds, closing 0.012 away; 𝔨_rec leads C_P⁰ by 0.064; [[K2b]] |
| K, no S_M | [[NS1f]] | [[NS1g]] | [[NS2f]] | [[NS2g]] | the ceiling of every lever on S_M: [[NSs1]] / [[NSs2]] above K; [[NSb]] |
| K, no closing | [[NC1f]] | [[NC1g]] | [[NC2f]] | [[NC2g]] | the ceiling of every lever on S_F and S_M together: [[NCs1]] / [[NCs2]] above K; [[NCb]] |
| D | [[D1]] | [[D1g]] | | | [[D1b]] |

What the runs show:
- **P recovers 90 % / 93 % of the free choice, admissibly** (0.1224 of 0.1358 at s1, 0.1242 of 0.1337 at s2). The weight 𝔲
  falls from 768–1,075 to 87–237 on the faces at s1, and from 464–649 to 62–143 at s2 (record shsm uY), and the first part of 𝔜₁² falls from 99 % to 50–82 % (P9): the two parts are
  nearly balanced, as in the free runs.
- **Most of P needs no text** (P′): the evaluator's test in the text's forms, with the definition as it stands, gives
  +0.1128 at s1 and +0.1136 at s2, 92 % / 91 % of P; the products add +0.0096 / +0.0106. The chapter's definition is already in those
  forms (§3, P item 4), so P′ corrects the program, not the chapter, and the 𝔜 half passes with 0.305 / 0.258 to spare (P10).
- **X adds a lever round 25 did not have**: 𝔛₁ falls a further 0.03–0.19 decade (median 0.05, record x1), worth +0.0767 alone.
- **Together they pass the free choice** (+0.1524 against +0.1358 at s1, +0.2340 against +0.1337 at s2), because X lowers 𝔛₁ itself and, under P, loosens
  the condition as well. After K the figure is bound by 𝔰_\* at s1, with the closing 0.012 away at K's point, and by the
  closing at s2, with 𝔰_\* 0.022 away. Neither distance is a bound, since the rule re-optimises (at P′'s point 𝔰_\* was
  0.010 away, yet K gained 0.040 more than P′). Two runs bound what is left, each the best the rule's grid allows:
  - **with the S_M family dropped and S_F kept** (row "K, no S_M"), the figure rises [[NSs1]] / [[NSs2]] above K, so no
    further lever on S_M, the integral rule among them, can give more. [[NSmove]]
  - **with the closing dropped** (row "K, no closing"), it rises [[NCs1]] / [[NCs2]], the most any lever on S_F and S_M
    together can give. The optimum moves to x 0.8 / 0.75, where the closing would be 0.849 / 1.025 decade short.

  K turns S_M from the larger part of the closing's S_tot into the smaller: S_M leads S_F by 0.113 / 0.078 decade at the
  writer's optimum, and S_F leads S_M by 0.348 / 0.564 at K's (computed, records SMab and the rule's S_F, S_M). What lies
  between the two ceilings needs S_F lowered, and I did not scope S_F. Beyond the closing, what moves the figure is
  𝔰_\*'s lead entry 𝔨_rec, the same entry as at D\*.
- **The 𝔜 half is certified in the text's forms at both optima measured** (P10, §1.4): log₁₀ of the lower bound of the
  text's old 𝔜^l_(1,t) over the evaluator's new 𝔜_(o,t) is at least 0.048 at the writer's own admissible optimum (the Θ
  run, whose record is theirs) and at least 0.371 at K's. So R-P-GRD25 n3's caveat (the 𝔜 half certified only in the
  evaluator's forms) is removed for s1; [[P10s2]].
- Θ is worth nothing: in the third way one transfer dominates at every θ where the third way is taken, so max(min E₁,
  min E_B) = min max(E₁, E_B).

### 2.2 Level four, D\*

| variant | s1 D\* | gain | after it |
|---|---|---|---|
| J | [[JD]] | [[JDg]] | [[JDb]] |

At D\* the closing is 0.119 / 0.239 away and 𝔰_\* binds through 𝔨_rec (record), so P, X, Θ and D, which act on S_M or on
C_S, cannot move the figure (deduced; 𝔨_rec's terms with C_S^h are under 2 × 10⁻⁴ of it, §1.3). J is the only candidate
of this scope that reaches 𝔨_rec, through C₁: deduced −0.002 to −0.015 decade on the entry, from the lattice's range of the
ratio and the lead share 0.84 / 0.81; [[JDnote]].

### 2.3 Level six

| variant | case | figure | gain | after it |
|---|---|---|---|---|
| J | s1 D_A | −26.4992 | +0.0014 | 𝔰_\* binds, closing 2.851 away; 𝔐^(2) leads C_P⁰ by 0.139 |
| J | s1 D\* | [[J6a]] | [[J6ag]] | [[J6ab]] |
| J | s2 D\* | [[J6b]] | [[J6bg]] | [[J6bb]] |
| U | s1 D_A | [[U1]] | [[U1g]] | [[U1b]] |

- J moves 𝔐^(2) by −0.0014 (20.3254 → 20.3240) and the figure by +0.0014 at s1 D_A; the ratio at 𝔐^(2)'s supremum is 0.972 (record rJ_M2_sup,
  the same at every (t₁, t₂, x) of the rule's grid). At s2 D_A the lattice and the ratio are the same (§1.1), so the gain is
  the same to the third decimal (deduced). [[J6note]]
- U can act only where υ sits at its lower end at the supremum, which is s1 D_A alone (υ = 1/7 there, 0.155 / 0.182 / 0.214
  in the other three, record n18). Its upper figure at the point is 𝔨_T(0.1118)/𝔨_T(1/7) ≈ (2.335/2.429)^(1/2), −0.0085
  decade on K_♯^υ at 𝔥 ≈ 0 (deduced); [[U1note]].
- P, X and Θ do not exist at level six (thm:tl5-hfomega has no products), and D and the other levers on C_S reach
  𝔐^(2) only through its terms with C_S^h: R-P-GRD25 n2 measured 0.0013–0.0018 for Z1's 0.35–0.45 decade fall in C_S, so
  any further C_S lever is worth under 0.002 at level six (deduced upper figure).

### 2.4 The unpriced items, priced

- **𝔨₀^j in place of 𝔨₂^j in the remainders of 𝔛₁**: this is X. Read with the split of lem:tl5-hfj-face (a), it is
  better than the substitution: (𝔨₂′ + ϖ₁ 𝔨₀^j)^(1/2) under one supremum. +0.0767 alone at s1 D_A; [[X2g]].
  The plain substitution (𝔨₂′^(1/2) + ϖ₁^(1/2) (𝔨₀^j)^(1/2), SK_X1 = 1) is weaker at every point and I did not run it.
- **A pointwise d_K²**: D is its upper figure, d² = 0: [[D1g]] at L4 s1 D_A. Any pointwise d_K² lies between. It does
  not reach the figure, but it lowers C_P⁰ by 0.455 decade at the writer's point, and C_P⁰ is the entry next below 𝔨_rec
  at level four D_A (0.064 / 0.166 after K). So it is the lever that would matter after a new construction of the
  recovery: with C_P⁰ lowered as far as D lowers it, the next entry would be C₁, 0.235 / 0.240 below 𝔨_rec at K's point
  (record _KPK).
- **A choice of way per class**: θ per transfer (Θ) is worth 0.0000; mixing way 1 never helps, since a class kept on its own
  density carries at least max(α 𝔨₀^j, β 𝔨_γ), which is way 1's value (deduced); mixing way 2 with way 3 per transfer acts on C_S only, so its upper figure is that of every C_S
  lever: zero where 𝔨_rec or 𝔐^(2) leads 𝔰_\* and the closing is not bound (L4 D\*, L4 D_A after K), under 0.002 at level six.

### 2.5 What is deduced, and the one-point assumption

Every deduced figure in this report reads a ratio at the supremum point of the entry it changes and assumes every
supremum of that entry stays at that point. A supremum can only move to a point where the changed entry is larger
than at the old one, so a deduced fall of an entry is an **upper figure** for the true fall. Where a run exists, it is
quoted instead. The J runs bear this out, each measured fall at or below its deduced one: on 𝔐^(2), s1 D_A
deduced ¼ × 0.61 × log₁₀ 0.972 = −0.0019, measured −0.0014, and s1 / s2 D\* deduced −0.0096 / −0.0096, measured
−0.0090 / −0.0060; on 𝔨_rec at L4 s1 D\*, deduced −0.0098, measured −0.0095.

### 2.6 Checks (computed)

- Base: levelK.py with every SK switch off reproduces the writer's _ZSY at L4 s1 D_A (4,963 numbers, none differing at
  relative 10⁻⁹) and _ZC at L6 s1 D_A (4,077 numbers; the one difference is the environment key SH_YCON, which the
  writer's older program did not record).
- The joint constant: closed form against a brute-force λ_max(L Lᵀ) over 20,000 random frames, to 2 × 10⁻¹⁵ (chkjoint.py);
  over the lattice it is never above the text's.
- P10's lower bound uses only the definition of 𝔱_(3,0)(t; 𝔲_M) (lem:tl5-hfe-face (c)) with its terms dropped; 𝔲_M is
  recovered per face from the evaluator's old 𝔜′, and comes out at points of the evaluator's own grid of weights
  (10^(23/8) = 749.894 and 10³, levelK.py:1751) to 10⁻¹², which checks the recovery.
- Θ's record against the writer's: identical to 10⁻⁹ (leafcmp.py), so it doubles as a third base check; and _KZY (every switch off, L4 s2 D_A) is the writer's s2 record in all
  4,963 numbers, a fourth.
