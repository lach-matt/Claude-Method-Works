### F1. chapter summary, 71-explicit-constants.md lines 24–28

Old (5 lines):

```old
for the index sets as the proofs construct them ([[cor:uc-two-offsets]]). At that point, at one admissible choice of
the weights and of the free orders and inner products ([[def:uc-choice]], [[def:cs-choices]]), d_acc and d_NM, the
latter the d of [[thm:iii-k-3-2]], at least the orders at which its lemmas ask U small ([[prop:uc-d-small]]), are at
most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). That parameter
point is not shown to lie in the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]), and the bounds at
```

New (6 lines):

```new
for the index sets as the proofs construct them ([[cor:uc-two-offsets]]). At that point d_acc, d_R and d_NM are bounded
above by explicit functions of the admissible ε_K of the gap condition and of the counts of the index sets
([[prop:ec-upper]], [[prop:uc-dependence]]); every admissible ε_K there is below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]), and
the admissible ε_K and the number of points of Λ below 3 + ε_+ are not evaluated here, so these bounds are not evaluated.
That parameter point is not shown to lie in the set on which [[thm:settling]] is proved ([[rem:ec-point-outside]]), and
the bounds at
```

### F2. chapter summary, 71-explicit-constants.md lines 33–33

Old (1 lines):

```old
being an explicit number of derivatives; at the computational point K is at most an integer below 3.45745 × 10⁵¹
```

New (1 lines):

```new
being an explicit number of derivatives; at the computational point K exceeds 2.7493 × 10²⁵
```

### F3. thm:loss-d, last sentence, 71-explicit-constants.md lines 1497–1499

Old (3 lines):

```old
the index sets. At the computational point [[thm:uc-integer]] evaluates every number of steps and every such count, and
[[lem:uc-small-orders]] and [[prop:uc-d-small]] the orders at which the proof of [[thm:iii-k-3-2]] asks U small: d_acc
and d_NM are at most an integer below 1.57157 × 10⁵⁰, and N_NM at most one below 3.30029 × 10⁵¹.
```

New (2 lines):

```new
the index sets. At the computational point [[prop:uc-dependence]] gives d_acc, d_R and d_NM upper bounds that are
explicit functions of the admissible ε_K and of the counts of the index sets, which are not evaluated.
```

### F4. rem:ec-lb-unbounded, 71-explicit-constants.md lines 1809–1810

Old (2 lines):

```old
proved set, and an explicit upper bound for it can hold at points of that set but not on all of it; in particular d_NM
exceeds 1.57157·10⁵⁰, the bound of [[thm:uc-integer]], at every point of the proved set with h ≤ 4.48·10⁻²⁶. Likewise, at
```

New (1 lines):

```new
proved set, and an explicit upper bound for it can hold at points of that set but not on all of it. Likewise, at
```

### F5. rem:ec-upper-point, 71-explicit-constants.md lines 2206–2215

Old (10 lines):

```old
**Remark {#rem:ec-upper-point}** (The upper bound at the computational point.) At the computational point ε_g ≤ ε_Υ <
1.46214·10⁻¹⁰ ([[lem:ec-gauge-gap]], [[rem:ec-gauge-gap]]), and for the index sets as the proofs construct them 𝔡₀ and 𝔡₁
are increments of Λ ([[cor:uc-two-offsets]], [[rem:uc-offset-d0]]) and (G) holds exactly for ε_K < μ_G, where μ_G <
1.64160217198·10⁻¹⁴ ([[thm:is-gap]]). The levels are then less than μ_G apart, and the first line of [[eq:ec-upper]] is
of the order 3/(ε_Kε_g), the order of the lower bound 3R of [[prop:ec-rounds]]. [[prop:uc-explicit]] evaluates it at the
admissible choice of [[def:uc-choice]], with ε_K = 1.6416·10⁻¹⁴ and ε_g = ε_Υ = 1.4619·10⁻¹⁰: it is less than
1.2587·10²⁴, of which less than 4.30775·10²¹ comes from the window loops at ι⁺ (bounded there through ε^ι_ind = 𝔡₁,
[[lem:uc-gaps]]), and less than 1.0072 times the lower bound 3R > 1.2498·10²⁴ at the same choice ([[thm:uc-integer]]).
The losses c(β_k), c_b and c′_b of single steps enter the second line with the multiplicities K < 1.22077·10¹⁴ and N_b,
N_b + 1 < 6.10383·10¹³, and c_0 once; [[prop:cs-cstar]] bounds their largest value c_* by 6.4368·10³⁵.
```

New (7 lines):

```new
**Remark {#rem:ec-upper-point}** (The upper bound at the computational point.) At the computational point ε_g ≤ ε_Υ <
1.46214·10⁻¹⁰ ([[lem:ec-gauge-gap]], [[rem:ec-gauge-gap]]), and for the index sets as the proofs construct them every ε_K
with which (G) holds lies below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]). The levels are then less than 1.6747859·10⁻¹⁷ apart,
and the first line of [[eq:ec-upper]] is of the order 3/(ε_Kε_g), the order of the lower bound 3R of [[prop:ec-rounds]].
In the second line the levels above 3, about 1/ε_K of them, are each charged at most C_lev = 2N_ι + N̄_Λ + 529, which is
quadratic in a bound N̄_Λ for the number N_Λ of points of Λ below 3 + ε_+ ([[lem:cs-levels]], [[prop:uc-dependence]]).
The admissible ε_K and N_Λ are not evaluated in this paper, and so neither is the bound.
```

### F6. thm:uc-integer, then prop:uc-dependence as in M12, 71-explicit-constants.md lines 2759–2796

Old (38 lines):

```old
**Theorem {#thm:uc-integer}** (The loss d at the computational point.) At the computational point, with the index sets as
constructed, the admissible choice of the weights of [[def:uc-choice]] and the free orders and inner products of
[[def:cs-choices]], let c_* be the largest of the numbers c(β_k) (1 ≤ k ≤ K), c_b, c′_b and c_0 defined before
[[prop:ec-upper]] and c^Ψ(β_k), c^Ψ_b, c′^Ψ_b and c^Ψ_0 of [[lem:uc-dr]]: the largest loss that [[def:ec-accounted-loss]]
assigns to a single step outside the long iterations. Then
c_* < C_* := 643,680,000,000,000,000,000,000,000,000,000,000 = 6.4368·10³⁵ ([[prop:cs-cstar]]), and

    d_acc ≤ d_R ≤ D_acc,     d_NM ≤ D_NM := D_acc,     N_NM = 21d_NM + 6 ≤ 21D_NM + 6,                 {#eq:uc-integer}

where, with D_e = 1.2587·10²⁴ = 1,258,700,000,000,000,000,000,000 and M_c = 2.44153·10¹⁴ = 244,153,000,000,000,

    D_acc := D_e + M_c C_* = 157,156,403,040,000,000,000,000,001,258,700,000,000,000,000,000,000 < 1.57157·10⁵⁰,
    21D_NM + 6 = 3,300,284,463,840,000,000,000,000,026,432,700,000,000,000,000,000,006 < 3.30029·10⁵¹.

The losses of [[lem:iii-k-2-2]] and [[prop:iii-j2-4-3]] satisfy d_Ψ, d_FM ≤ 1,038,326,399,999,948, and the finer bounds
d_acc, d_R < 2.6193·10⁴⁹ and d_NM < 5.2386·10⁴⁹ hold ([[lem:cs-sharp]], [[prop:uc-d-small]]). At a level β ∈ (3, α],
1 + n_ι ≤ c(β) ≤ 2N_ι + N̄_Λ + 529 = C_lev, with N_ι of [[eq:uc-n-iota]], N̄_Λ = 16,747,199,999,999 and C_lev of
[[eq:cs-clev]] ([[lem:cs-levels]]). Against these, for every admissible choice of the weights,

    d_NM ≥ d_acc ≥ 3R > 1.2497·10²⁴,     N_NM > 2.624·10²⁵,                                                {#eq:uc-lower}

and at the choice of [[def:uc-choice]], 3R > 1.2498·10²⁴, so that D_e < 1.0072 · 3R.

*Proof.* By [[prop:cs-cstar]], c_* < C_*. By [[lem:uc-admissible]] the hypotheses of [[prop:ec-upper]] hold, and by
[[lem:uc-gaps]] it holds with the T_2 and W of [[eq:uc-t2-w]]. Its first line is less than D_e by [[prop:uc-explicit]],
and its second line is at most Σ_k c(β_k) + N_b c_b + (N_b + 1)c′_b + c_0 ≤ (K + 2N_b + 2)c_* ≤ M_c C_*, again by
[[prop:uc-explicit]]. So d_acc ≤ D_e + M_c C_* = D_acc. Here M_c C_* = 244,153 · 64,368 · 10⁴⁰, which is
15,715,640,304 · 10⁴⁰ = 157,156,403,040 · 10³⁹; adding D_e = 1,258,700 · 10¹⁸ gives the integer printed, and
21D_acc + 6 is 21 · 157,156,403,040 · 10³⁹ + 21 · 1,258,700 · 10¹⁸ + 6, that is
3,300,284,463,840 · 10³⁹ + 26,432,700 · 10¹⁸ + 6.
[[lem:uc-dr]] gives the same bound for d_R, its first line being the same and its single-step losses being at most
c_* < C_*; and d_R ≥ d_acc ([[thm:loss-d]]). By [[prop:uc-d-small]] (d), d_NM < D_acc, so d_NM ≤ D_NM, and the finer
bounds are [[lem:cs-sharp]] and (b), (c) there; the bounds for d_FM and d_Ψ are [[lem:uc-lambda]] (d).
N_NM = 21d_NM + 6 by [[thm:loss-d]], so N_NM ≤ 21D_NM + 6. The statements at the levels above 3 are
[[lem:uc-fourier-count]] and [[lem:cs-levels]] (b). [[eq:uc-lower]] is [[cor:uc-two-offsets]] (a),
whose hypothesis holds by (b) there. At the choice of [[def:uc-choice]], [[prop:ec-rounds]] gives
R > (1 − 3ε_K − 2δ̂ − δ̄)/(ε_Kδ̂), where 3ε_K + 2δ̂ + δ̄ < 1.98·10⁻⁸ and ε_Kδ̂ = 2.400249024·10⁻²⁴ < 2.40025·10⁻²⁴; so
3R > 3(1 − 1.98·10⁻⁸)/(2.40025·10⁻²⁴) > 1.2498·10²⁴, and 1.0072 · 1.2498 > 1.2587. ∎
```

New (53 lines):

```new
**Theorem {#thm:uc-integer}** (The loss d at the computational point.) At the computational point, with the index sets as
constructed, let the weights be chosen as in [[def:uc-choice]], with ε_K and ε_+ for which the choice is admissible, and
the free orders and inner products as in [[def:cs-choices]], and let c_* be the largest of the numbers c(β_k) (1 ≤ k ≤
K), c_b, c′_b and c_0 defined before [[prop:ec-upper]] and c^Ψ(β_k), c^Ψ_b, c′^Ψ_b and c^Ψ_0 of [[lem:uc-dr]]: the
largest loss that [[def:ec-accounted-loss]] assigns to a single step outside the long iterations. Then c_* ≤ C_*, at a
level β ∈ (3, α] 1 + n_ι ≤ c(β) ≤ C_lev, and

    d_acc ≤ d_R ≤ D_acc,     d_NM ≤ D_NM,     N_NM = 21d_NM + 6 ≤ 21D_NM + 6,            {#eq:uc-integer}

with C_*, C_lev, D_acc and D_NM the explicit functions of ε_K, ε_+, N̄_Λ, k̄_0, J_* and l_* of [[prop:uc-dependence]].
Every admissible ε_K is below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]); this paper evaluates neither the admissible ε_K nor N_Λ,
and so gives no number for D_acc or D_NM. Against these, for every admissible choice of the weights,

    d_NM ≥ d_acc ≥ 3R > 1.2497·10²⁴,     N_NM > 2.624·10²⁵.                                {#eq:uc-lower}

*Proof.* The bounds for c_* and at the levels above 3 are [[prop:cs-cstar]], [[lem:uc-fourier-count]] and
[[lem:cs-levels]] (b), and the others are [[prop:uc-dependence]]; N_NM = 21d_NM + 6 by [[thm:loss-d]]. [[eq:uc-lower]] is
[[cor:uc-two-offsets]] (a), whose hypothesis holds by (b) there. ∎

**Proposition {#prop:uc-dependence}** (The bound as a function of the choice.) Let a choice be made as in
[[def:uc-choice]], except that ε_K and ε_+ are any numbers with 0 < ε_K < ε_+ < 10⁻¹³ for which it is admissible, and let
N̄_Λ ≥ N_Λ, k̄_0, J_* and l_* be integers for which [[lem:uc-lambda]] (b) and (c) hold, with J′ := (J_* + 1)(l_* + 1).
Put Δβ_0 := 0.999²ε_K and Δτ_0 := 0.999ε_Υ, L_<, L_> and R_b as in [[eq:uc-levels]], N_ι as in [[eq:uc-n-iota]], k̄_max
:= k̄_0 + J′N̄_Λ, d̄_Φ := 62N̄_Λ + 2, C_lev := 2N_ι + N̄_Λ + 529, I_lev := 34,268,829,852, I_base := 935R_b + 466 +
23,524,832(R_b + 3), T_12 := C_lev + I_lev + 4k̄_max + 24, R_base := 22,097 + I_base,

    F_1 := 3((1 + Δβ_0/2)² + (1 + ε_K + Δβ_0/2)²)/(2Δβ_0Δτ_0) + 3(3 + 2ε_K)/Δβ_0 + 6 + 4/Δτ_0 + 8
           + 3((1 + ε_K)/Δβ_0 + 1)((1 + ε_+)/𝔡₁ + 2) + 16(0.4901/𝔡₁ + 1)((3 + ε_K)/Δβ_0 + 5),
    C_* := 6N_ι + 3N̄_Λ + 3I_lev + 8k̄_max + I_base + d̄_Φ + (N̄_Λ + 2)(d̄_Φ + 30) + 45,862,
    D′_* := T_12 + 18 + 20,565,308,337L_< + (C_lev + I_lev − 9)L_> + 2R_base,
    D_acc := D_e + 497L_< + L_>C_lev + 935R_b + 466 + C_*,     D_NM := D_acc + D′_* + d̄_Φ,

with D_e any number at least F_1. Then d_acc ≤ d_R ≤ D_acc, d_NM ≤ D_NM and N_NM ≤ 21D_NM + 6. Each of N_ι, k̄_max, d̄_Φ,
C_lev, I_base, T_12, R_base, C_*, D′_* and D_acc − D_e is a polynomial with non-negative coefficients in N̄_Λ, k̄_0, J′,
L_<, L_> and R_b; L_<, L_> and R_b are non-increasing in ε_K, and F_1 is non-increasing in ε_K and non-decreasing in ε_+.
So, with D_e := F_1, D_acc and D_NM are non-decreasing in N̄_Λ, k̄_0, J′ and ε_+ and non-increasing in ε_K. Moreover
D_acc = L_>C_lev + D_e + 497L_< + 935R_b + 466 + C_*, and L_>C_lev > J′N̄_Λ(N̄_Λ + 1)(1 + ε_K)/Δβ_0: the bound is at
least quadratic in N̄_Λ and of the order 1/ε_K.

*Proof.* The proofs of [[prop:uc-explicit]], [[lem:cs-levels]], [[lem:cs-base]], [[lem:cs-iterations]], [[lem:cs-rest]],
[[prop:cs-cstar]], [[lem:cs-sharp]], [[lem:uc-small-orders]], [[rem:uc-small-reading]] and [[prop:uc-d-small]] use, of
the numbers of [[def:uc-choice]] and [[lem:uc-lambda]], only N_Λ ≤ N̄_Λ, k̄(λ_i) ≤ k̄_0 + J′i, Δβ ≥ Δβ_0, a♭_K − 2 ≥
Δβ_0, Δτ ≥ Δτ_0, ε_K < ε_+ < 10⁻¹³ and the bounds of [[lem:is-offsets]] (b); and they give d_acc, d_R ≤ D_acc and d_NM ≤
D_NM with the expressions above. F_1 is the bound for the first line of [[eq:ec-upper]] that [[eq:ec-upper-counts]],
[[eq:uc-t2-w]], ℓ⁺_tf = 1, r_ι ≤ 16 and η_2 − η_1 < ε_+ give, with N_< ≤ 1/Δβ_0, N_> ≤ (1 + ε_K)/Δβ_0 + 1 and N_b ≤
1/Δβ_0 + 1 ([[eq:ec-upper-counts]]): 3(T_< + T_> + T_2) + 4(1/Δτ + 2) + 16W(N_< + N_> + N_b + 3), 1/Δτ ≤ 1/Δτ_0, written
out; 1/𝔡₁ may be replaced by any upper bound. C_* is the right side of [[eq:cs-c0]] written out (1,587 + 44,227 + 48 =
45,862 and 2X_12 = 8k̄_max + 48), I_base is that of [[eq:cs-iterations]] (469R_b + 466(R_b + 1) = 935R_b + 466 and 16 ·
1,470,302 = 23,524,832), and 22,097 = 20,183 + 1,914. These are sums of products of N̄_Λ, k̄_0, J′, L_<, L_>, R_b and
positive constants, so they do not decrease when one of these integers increases. As ε_K increases, Δβ_0 increases, and
1/Δβ_0 and (1 + ε_K)/Δβ_0 = 1/Δβ_0 + 1/0.998001 decrease, and so do their integer parts; each term of F_1 is
non-increasing in ε_K, as x ↦ (1 + cx)²/x decreases on (0, 1/c) and (1 + ε_K)/Δβ_0 and (3 + ε_K)/Δβ_0 decrease, and ε_+
enters F_1 only through the factor 1 + ε_+. Finally C_lev > 2N_ι ≥ J′N̄_Λ(N̄_Λ + 1) and L_> > (1 + ε_K)/Δβ_0. ∎
```

### F7. prop:uc-data-order (d), 71-explicit-constants.md lines 5122–5130

Old (9 lines):

```old
(d) At the computational point, with the index sets as constructed and the choices of [[def:uc-choice]] and
[[def:cs-choices]], J ≤ 8; so L_P ≤ 39 in the class of [[eq:vii-0-1]] and L_P ≤ 44 in the class ℰ_0^½. With D_acc of
[[thm:uc-integer]],

    K ≤ 22D_acc + 345 = 3,457,440,866,880,000,000,000,000,027,691,400,000,000,000,000,000,345 < 3.45745·10⁵¹,

d_1 ≤ 22D_acc + 331 and N ≤ 22D_acc + 348. For the fixed seminorms of [[lem:uc-small-orders]] (d), K < 5.7624·10⁵⁰,
and for those of [[rem:uc-small-reading]], K < 1.15248·10⁵¹; and K > 22d > 2.7493·10²⁵. In the class ℰ_0^½,
k1 ≤ 22D_acc + 340 and 1.0078·10⁵¹ < K*(a, M, k1) < 4.78156·10¹⁰³ for every a ∈ (ℓ0 − 1, 3).
```

New (4 lines):

```new
(d) At the computational point, with the index sets as constructed and the weights, orders and inner products chosen as
in [[def:uc-choice]] and [[def:cs-choices]] with an admissible ε_K, J ≤ 8; so L_P ≤ 39 in the class of [[eq:vii-0-1]] and
L_P ≤ 44 in the class ℰ_0^½, K ≤ 22d + 345, and K > 22d > 2.7493·10²⁵. In the class ℰ_0^½, k1 > 22d > 2.7493·10²⁵ and
K*(a, M, k1) > 1.0078·10⁵¹ for every a ∈ (ℓ0 − 1, 3).
```

### F8. prop:uc-data-order, proof of (d), 71-explicit-constants.md lines 5209–5230

Old (22 lines):

```old
(d) At the choice of [[def:uc-choice]], ℓ_I < 3.5 and γ_Υ = e_Υ = 1/100 ([[def:ec-point]]), so
ℓ^♭_I = 3/2 + ¼ · (99/100) · (1/100) = 60,099/40,000 and 4(ℓ_I − ℓ^♭_I) + 1 < 4(7/2 − 60,099/40,000) + 1 = 89,901/10,000
< 9; so J ≤ 8, the weights being the same for the two classes ([[thm:own-half-settling]]). With L_0 ≤ 23, resp. 28,
L_P ≤ 39, resp. 44, and K = 22d + 306 + L_P ≤ 22d + 345. Here d is the d_NM of [[prop:uc-d-small]], and d_NM ≤ D_acc
([[thm:uc-integer]]). D_acc = 157,156,403,040 · 10³⁹ + 1,258,700 · 10¹⁸, and 22 · 157,156,403,040 = 3,457,440,866,880 and
22 · 1,258,700 = 27,691,400; so 22D_acc = 3,457,440,866,880 · 10³⁹ + 27,691,400 · 10¹⁸, which with 345 added is the
integer printed, with leading digits 3.4574408. d_1 = K − 14 and N = K + 3 give the next two bounds. By
[[prop:uc-d-small]] (b) and (c), d_NM is at most D_b, resp. D_c, where

    D_b := 26,192,562,436,216,086,593,489,752,012,524,648,819,225,884,778,644,
    D_c := 52,385,124,872,431,314,948,189,146,848,603,890,726,471,509,831,693,

and

    22D_b + 345 = 576,236,373,596,753,905,056,774,544,275,542,274,022,969,465,130,513 < 5.7624·10⁵⁰,
    22D_c + 345 = 1,152,472,747,193,488,928,860,161,230,669,285,595,982,373,216,297,591 < 1.15248·10⁵¹.

By [[eq:uc-lower]], d ≥ d_acc > 1.2497·10²⁴, so K > 22d > 2.74934·10²⁵. In the class ℰ_0^½, d_1 ≤ 22d + 336 and
k1 = d_1 + 4 ≤ 22D_acc + 340 =: k̄, and by (c) K*(a, M, k1) < k̄ + 4 + (4k̄ + 35)(k̄ + 3) = 4k̄² + 48k̄ + 109. As
k̄ > 10⁵¹, 48k̄ + 109 < 10⁻⁴⁹k̄², and as k̄ < 3.4574408669·10⁵¹, k̄² < 11.95389735·10¹⁰²; so
K*(a, M, k1) < (4 + 10⁻⁴⁹) · 11.95389735·10¹⁰² < 4.78156·10¹⁰³. And K*(a, M, k1) > (4/3)k1², with
k1 > 22d > 2.74934·10²⁵, so K*(a, M, k1) > (4/3) · 7.5588·10⁵⁰ > 1.0078·10⁵¹. ∎
```

New (6 lines):

```new
(d) At such a choice, ℓ_I < 3.5 and γ_Υ = e_Υ = 1/100 ([[def:ec-point]]), so ℓ^♭_I = 3/2 + ¼ · (99/100) · (1/100) =
60,099/40,000 and 4(ℓ_I − ℓ^♭_I) + 1 < 4(7/2 − 60,099/40,000) + 1 = 89,901/10,000 < 9; so J ≤ 8, the weights being the
same for the two classes ([[thm:own-half-settling]]). With L_0 ≤ 23, resp. 28, L_P ≤ 39, resp. 44, and K = 22d + 306 +
L_P ≤ 22d + 345. By [[eq:uc-lower]], d ≥ d_acc > 1.2497·10²⁴, so K > 22d > 2.74934·10²⁵. In the class ℰ_0^½, k1 = d_1 +
4 > 22d > 2.74934·10²⁵, and by (c) K*(a, M, k1) > k1 + 4 + (4k1 + 35)(k1 + 2)/3 > (4/3)k1² > (4/3) · 7.5588·10⁵⁰ >
1.0078·10⁵¹. ∎
```

### FO1. front matter, 00-front.md lines 35–37

Old (3 lines):

```old
damping parameter, so that d is unbounded on that set, and, at a parameter point not shown to lie in it, for one
admissible choice of the weights, orders and inner products and the index sets as the proofs construct them,
1.2497 × 10²⁴ < d < 1.57157 × 10⁵⁰; at equality, μ0 = √72 l5², timelike
```

New (3 lines):

```new
damping parameter, so that d is unbounded on that set, and, at a parameter point not shown to lie in it, for every
admissible choice of the weights and the index sets as the proofs construct them, d > 1.2497 × 10²⁴; at equality, μ0 =
√72 l5², timelike
```

### FO2. introduction, 01-introduction.md lines 155–156

Old (2 lines):

```old
lie in it, d > 1.2497 × 10²⁴ at every admissible choice of the weights, for the index sets as the proofs construct them,
and d < 1.57157 × 10⁵⁰ at one admissible choice of the weights, orders and inner products ([[thm:uc-integer]]). A
```

New (2 lines):

```new
lie in it, d > 1.2497 × 10²⁴ at every admissible choice of the weights, for the index sets as the proofs construct them.
A
```

### FO3. theorems chapter, 03-theorems.md lines 316–319

Old (4 lines):

```old
computational point of [[def:ec-point]], which is not shown to lie in that set ([[rem:ec-point-outside]]), and at one
admissible choice of the
weights, orders and inner products, d is at most an integer below 1.57157 × 10⁵⁰ ([[thm:uc-integer]]), and K at most
one below 3.45745 × 10⁵¹.
```

New (3 lines):

```new
computational point of [[def:ec-point]], which is not shown to lie in that set ([[rem:ec-point-outside]]), d > 1.2497 ×
10²⁴ at every admissible choice of the weights ([[cor:uc-two-offsets]]); an upper bound there is an explicit function of
the admissible ε_K of the set Λ, which lies below 1.6747859·10⁻¹⁷ ([[thm:is-gap]]) and is not evaluated here.
```

### FO4. theorems chapter, list item, 03-theorems.md lines 363–366

Old (4 lines):

```old
  explicit lower bounds ([[thm:loss-d]]) and explicit upper bounds for d and N_NM at one admissible choice of the
  weights, orders and inner products ([[thm:uc-integer]]); through the lower bounds, upper bounds for δ and for the
  modulus of the initial family at 2δ (and λ1 < δ); explicit resolvent bounds on five-dimensional Tangherlini
  ([[ch:resolvent-bounds]]); and where explicit evaluation of λ1 and δ stops ([[ch:explicit-constants]]).
```

New (3 lines):

```new
  explicit lower bounds ([[thm:loss-d]], [[cor:uc-two-offsets]]); through the lower bounds, upper bounds for δ and for
  the modulus of the initial family at 2δ (and λ1 < δ); explicit resolvent bounds on five-dimensional Tangherlini
  ([[ch:resolvent-bounds]]); and where explicit evaluation of λ1 and δ stops ([[ch:explicit-constants]]).
```

### FO5. scope chapter, 90-scope.md lines 75–79

Old (5 lines):

```old
loss that this proof's choices produce, not for the least loss with which the tame estimates hold ([[thm:loss-d]]). At
that point, for those index sets and at one admissible choice of the weights and of the free orders and inner products,
d is at most an integer below 1.57157 × 10⁵⁰ and N_NM at most one below 3.30029 × 10⁵¹ ([[thm:uc-integer]]). The order
of the approximant of [[thm:settling]] is K = d_1 + 14 = 22d + 306 + L_P, with L_P ≤ 43 an explicit number of
derivatives, so that at that point K is at most an integer below 3.45745 × 10⁵¹ ([[prop:uc-data-order]]). The
```

New (5 lines):

```new
loss that this proof's choices produce, not for the least loss with which the tame estimates hold ([[thm:loss-d]]). An
upper bound at that point is an explicit function of the admissible ε_K of the set Λ, below 1.6747859·10⁻¹⁷
([[thm:is-gap]]), and of the counts of the index sets, which are not evaluated here ([[thm:uc-integer]]). The order of
the approximant of [[thm:settling]] is K = d_1 + 14 = 22d + 306 + L_P, with L_P ≤ 43 an explicit number of derivatives
([[prop:uc-data-order]]). The
```

### FO6. own-data chapter, 63-own-data.md lines 70–71

Old (2 lines):

```old
quadratic in d_1 ([[prop:uc-data-order]]); d is bounded above only at the computational point of [[def:ec-point]], which
is not shown to lie in the set where the theorem is proved. The order k_P is what the subtracted
```

New (2 lines):

```new
quadratic in d_1 ([[prop:uc-data-order]]); d is bounded below, and no upper bound for it is evaluated in this paper. The
order k_P is what the subtracted
```

### FO7. own-data chapter, 63-own-data.md lines 298–299

Old (2 lines):

```old
([[prop:uc-data-order]]). None of ε, λ1, δ is evaluated, in either class, and d is bounded above only at the
computational point. (c) The weights α_1, α′ avoid finitely many more points in each bounded interval.
```

New (2 lines):

```new
([[prop:uc-data-order]]). None of ε, λ1, δ is evaluated, in either class, and no upper bound for d is evaluated. (c) The
weights α_1, α′ avoid finitely many more points in each bounded interval.
```

### F9. rem:ec-other-losses, last sentence, 71-explicit-constants.md lines 425–425

Old (1 lines):

```old
[[thm:loss-d]] (ii)), and at the computational point [[thm:uc-integer]] bounds d_acc, d_NM and N_NM from above.
```

New (2 lines):

```new
[[thm:loss-d]] (ii)), and at the computational point [[thm:uc-integer]] bounds d_acc, d_NM and N_NM from above by
explicit functions of the admissible ε_K and of the counts of the index sets, which are not evaluated.
```
