### 1.2 The coupling part of C₁: what 𝔄 is made of, and a lemma

**What the program bounds.** The family norms 𝔞_𝔄(B), 𝔞_𝔄(𝔚) and 𝔞_𝔄(𝔙) are operator norms of maps whose rows are the
words of a family and whose columns are the jets ξ_K (def:tl5-hfz-constants 87:6634–6640, def:tl5-hfp-constants
87:6827–6833, lem:tl5-hfu-fam 87:7101–7106). The chapter bounds each by Schur's test with the crude column count c_B ≤
(number of rows) · r_B (lem:tl5-hfz-words (a), 87:6667 and its proof 87:6679–6683; lem:tl5-hfp-words 87:6909, 6930;
lem:tl5-hfu-fam 87:7115, 7131), so 𝔞_𝔄(𝔚) ≤ (43n)^(1/2) r_B, with r_B ≤ 2^(−1/2) α_𝔄^(N−1,μ) the largest weighted row
sum, and lem:tl5-hfxi-couplings (b) bounds the row sums through the terms of one commutator (87:10049–10055). The
program follows this: 𝔞_𝔄 = (43n/2)^(1/2) α_𝔄 with α from the recursion's 𝒜^Ξ (levelL.py `couplings`, `k1weighted`).

**The same-level part is most of a row at s1 and a quarter at s2.** By def:tl5-hf-coupling (87:4273–4275) the maps 𝔄_IJ
with |J| = |I| come only from the recovery of D̂²Ψ_(I′), |I′| = |I| − 1; in the recursion they are the terms C(j, 1) ℳ′₀ =
j ℳ′₀ of 𝒜^Ξ_(jj) (eq:tl5-hfxi-recursion, 87:10039–10043), one for each letter of the row's word, and ℳ′₀ is a sum over the
seven fields Z of per-field norms (def:tl5-hfxi-terms, 87:10024–10027), which the program bounds by √7 times the norm with
the seven members in l² (`al[j][j] = j √7 cs_x`). At the K optimum (computed, P13, μ-weighted rows of α at the points
named):
