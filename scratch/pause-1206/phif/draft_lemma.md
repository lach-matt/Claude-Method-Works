## 3. The fast path at the case μ

### 3.1 What is built, and what reads it

Notation as in chapter 87 (lem:tl5-hfphi-residual, lines 10509–10596) and PHI-C §2. For a real word J of length k, a
function r_q and a multi-index α with |α| ≤ k,

    c^(q,α)_MN = |Σ_U a^U_α (ℒ^(J∖U) 𝒲_q)(F^Φ_M, F^Φ_N)|,   the sum over U ⊂ {1, …, k} with |U| ≥ |α|   (line 10519).

The code expands J into complex words (`expand`, `expansion_matrix`: rows (J, mode), columns complex words of length
0…k) and writes each term a^U_α ℒ^(J∖U)𝒲_q as the product of the operator coefficient a_α(v) on the sub-word v = w_U
and the frame components of ℒ^u 𝒲_q on the complementary sub-word u = w_(∖U), times a power of X (the charge factor).
Stage 1 stores, for every complex word u of length ≤ k, every q and every frame pair (M, N), a first-order model of
the frame component φ_(u,q,MN) on the cell 𝒞:

    (m, l, r) with |φ(p) − m − l·δ(p)| ≤ r for every p ∈ 𝒞,  δ(p) ∈ [−1, 1]³ the cell's normalised coordinates.   (∗)

Stage 2 reads stage 1 only through (∗). It forms X^(q,α)_w = Σ_U a_α(w_U) · φ_(w∖U) · X^e with first-order products
(`_tmmul`, `_mulx`), which satisfy (∗) for the product whenever the factors do, and bounds |c^(q,α)_MN| from these
models: over each phase box in the "box" columns (weight power above mu_cut = 10⁻², or μ = 1), and phase-free in the
"low" columns by Σ_w |coefficient| (|X0| + Σ|X1| + Xr). Both bounds hold for any inputs satisfying (∗); PHI-C §2 and
R-PHI-C §2 checked them, and nothing in them is changed here.

### 3.2 The lemma

**Lemma (Ball words).** Fix a cell 𝒞, n₀ ≥ 1, and a complex word u with |u| ≥ n₀. Let (m, r) be what stage 1 stores
for φ_(u,q,MN) when `deep = n₀`: the word of length n₀ − 1 is formed in Taylor-model arithmetic as in the adopted
copy, turned into Balls, and its Lie derivatives along the remaining letters and their frame components are formed
in Ball arithmetic. Then |φ_(u,q,MN)(p) − m| ≤ r for every p ∈ 𝒞, so (m, 0, r) satisfies (∗).

*Proof.* (i) *Inputs.* The Ball computation starts from Taylor-model jets: the jet of the word of length n₀ − 1
(`ball_ten`), and the jets the letters and the frame contraction read, namely Y_L, the derivatives dY_L, the frame
vectors frame0, x + 1, the powers of X and the constant 1 (`BallView`). Each coefficient is a TMK T = Σ_(|β|≤K) c_β δ^β
with remainder rad, standing for every function g on 𝒞 with |g(p) − Σ c_β δ(p)^β| ≤ rad (eng/tmk.py, header). It is
converted by `TMK.to_ball` (tmk.py 294–295) to Ball(c₀, spread), spread = rup(Σ_(β≠0) |c_β| + rad) (tmk.py 215–218),
rounded upward. Since |δ^β| ≤ 1 on [−1, 1]³, |g(p) − c₀| ≤ Σ_(β≠0) |c_β| + rad ≤ spread at every p ∈ 𝒞. So at every
point of the cell each input coefficient lies in its Ball.

(ii) *Operations.* What follows is `che.Chart.lie` (eng/che.py 306–330) with `der`, `tmul` and `Xpow` (225–255), and
`Side.frame_comps` (phic.py 264–305): jet sums, truncated jet products (Cauchy products of the coefficients), products
with exact constants (integers, signs, ½), truncation, and the jet derivative `BJet.d` (bjet.py 213–219), which
multiplies a coefficient by an integer. There is no division, root or transcendental function. So each stored
number is a fixed polynomial of the input coefficients, the same at every point, and the code is the one the adopted
copy runs on TMK coefficients (che's operations take any coefficient type). Products whose factor is identically zero
are skipped (bjet.py 45–53, 135), which changes nothing since such a product is exactly zero.

(iii) *Arithmetic.* Every Ball operation returns a ball that contains the exact result for every choice of members of
its operands, with outward rounding (eng/ball.py, header). By induction along the operation sequence, at each p the
exact value of the sequence applied to the exact coefficients at p, which is φ_(u,q,MN)(p), lies in the final Ball.

(iv) *Stacking* (`PHIC_STACKQ`, on by default with `deep`). The eight q's tensors of the word of length n₀ − 1 have the
same slots, mode and order (asserted in `stack_ten`); they are laid side by side along the cell axis, and a component
that one q lacks enters as an exact zero ball. The letters' jets are repeated eight times along that axis
(`BallView(reps=8)`). Every Ball operation is elementwise along that axis, and ℒ_Y is linear in the tensor, so the
columns of q are the Lie derivatives of q's own tensor with its absent components set to zero, which is q's tensor. So
(i)–(iii) hold column by column. ∎

**Remark 1 (ADY).** In the coefficient pass (`adfs`), ℒ_Y of the scalar coefficient was called without dY, so che
recomputed dvec(Y) on every call (95 s of 123 s in the profile). For a tensor with no slots (A.sl = ''), `che.lie`
never reads dY (the loop over A.sl is empty), so passing the precomputed `Sd.dY[L]` gives the same numbers bit for
bit. Switch `PHIC_ADY` (default 1; 0 = the adopted call).

**Corollary (which columns change, and why the box columns do not).** In X^(q,α)_w the complementary word has length
|w| − |U| ≤ k − |α|, since |U| ≥ |α|. At the case μ, μ^(1/2) ≤ 10⁻² for every element (A 10⁻⁵ / 3 × 10⁻⁵, S1 10⁻⁶, S2
3 × 10⁻⁶), so the box columns are exactly those whose weight carries μ⁰: (q < 6, |α| = k) and (q = 6, 7, |α| = k − 1);
their complementary words have length at most 1. The top terms (q = 6, 7, |α| = k) read a_α only. So with n₀ = 2 the
Ball words enter only the low columns, whose weights carry μ^(1/2) or less, and the box columns and top terms are the
adopted copy's bit for bit (k0 and k1 agree to the last digit in every run below). `resolve_deep` sets n₀ = 2 exactly
when μ < 1 and μ^(1/2) ≤ mu_cut; at μ = 1 it is off.

**Remark 2 (what is not claimed).** The lemma gives fast ≥ the exact 𝒢^Φ, which is what the paper needs. It does not
give fast ≥ the adopted copy's bound; both are upper bounds of the same number, and a range bound of a Ball word need
not dominate the Taylor model's. That comparison is measured (§3.4): at k ≥ 2 every component's Ball bound |m| + r was
at least the Taylor model's |m| + Σ|l| + r at the tested cell (smallest ratio 1 − 10⁻¹³), and fast ≥ full holds at every
validation cell and every k.

### 3.3 Stage 2: the rows that can be nonzero, and the phase sums

**Lemma (row restriction; `stage2r`, switch `PHIC_S2ROWS`, default 1).** (a) All complex words in a row (J, m) of the
expansion matrix have the same length: k minus the number of Cartan letters (K12, K34) in J (`_row_len` asserts it at
every k used). (b) If a row's words have length n < |α|, then X^(q,α)_w = 0 exactly for each of them, and so are its
slopes and remainder. (c) Hence stage2t's contribution of column (q, α) to that row is an exact floating zero, and
leaving the row out changes only the order of the floating sums over rows and columns.

*Proof.* (a) by the assertion. (b) The coefficients a_α(v) are generated from A(∅) = {0: 1} by A(Lv) = Y_L A(v) + Σ_r
ζ_r(L) A(v)[α − e_r] (phic.py, `adfs`), which raises |α| by at most one per letter; so a_α(v) is never written for
|α| > |v|, and the arrays are initialised to zero. In X^(q,α)_w the sub-word w_U has length |U| ≤ n < |α|, so every
factor a_α(w_U) is an exact zero (mid, slopes and radius), and the products `_tmmul`, `_mulx` and `_tt_apply` of exact
zeros with finite numbers are exact zeros (the powers of X from `_powtm` are finite: non-finite values are replaced
there). (c) The bound of |c| from (0, 0, 0) is 0 (`_lin_abs`), so the row adds an exact zero to each sum. The rounding
allowances of stage2t (UR multiples and γ-type bounds of sums of products) hold for any order of summation (tmk.py
header E1; ball.py header), so they hold for the reordered sums. ∎

The top terms (q = 6, 7, |α| = k) carry the weight min(α₃ + 1, 2) p_α ρ⁻¹e^(−2P_i), which is zero for |α| ≠ k in the
code (`wtop`); stage2r keeps only |α| = k and the rows of length k, by (b).

**Two things tried and dropped.** (i) *Phase sums in real arithmetic.* Re(e^(iθ) H) = cos θ Re H − sin θ Im H
exactly, so F_J and its two phase slopes can be formed as one real sparse product over [Re H; Im H], with the rounding
allowance doubled. It is a bound, but on three cells at the case μ, k ≤ 4, alternated on the same stage-1 data, the
phase-box loop gained about 2 CPU-s and the preparation lost 6–11 (stage 2 117.5 / 128.5 / 130.2 CPU-s for off / on /
off). It was removed; the final code has no such path. (ii) *Several cells in one stage-2 batch at k = 4.* Three cells in
one batch cost 39–43 CPU-s per cell in stage 2, against 29–34 for one cell alone; I did not isolate the cause (the
word chunks shrink as the cell count grows, since `lim` caps their size). Stage 2 at k = 4 is therefore
run one cell at a time (`s2batch = 1`), with stage 1 still batched (its cost is mostly per operation, not per cell).
