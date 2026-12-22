## 2. The enclosures and their proofs

A cell is a (t, σ, x) box of the store times the whole torus of phases. Every quantity below is an upper end valid at
every point of the cell, the axis x = ±1 and every phase included. The module reads two sidecars of the same chunk that
are already proved upper ends over the cell: cplmod's `M_m` and `H_m` (WP-CPL, as fixed by WP-Z, md5 2d86d7dd, confirmed
by R-WP-Z) and cpfmod's `FD_m` and `FY_m` (WP-CPF, md5 58dc59e4, under R-WP-CPF's review). It computes nothing from
jets itself. That is the route chosen (Route A below), and why it is chosen is in §2.1.

Notation. For one word K of length m + 1 write T_K for the map v ↦ 𝔭²_K·ℛ^V v, with v = (v_Z)_(Z∈Γ) normed by
(Σ_Z |v_Z|²)^(1/2), and T_(K,Z) for its restriction v_Z ↦ 𝔭²_K·ℛ^V v. WP-CPL's ℳ_m is the operator norm of
v ↦ (T_K v)_K into the family over the 5·7^m real words, Euclidean family norm; ℋ_m = (Σ_K (π_K^11)²)^(1/2); WP-CPF's
ℱ^D_m and ℱ^Y_m = ℱ_(m,0) are the norms of D ↦ (𝔭²_K ℛ^D D + 𝔭¹_K D)_K and Y ↦ (𝔭²_K ℛ^Y Y + 𝔭⁰_K Y)_K into the same
family.

**P-AX1. The scalar form of ℛ^V.** PROVED. Inputs: lem:tl5-hf-recovery (87:4216), WP-CPL P4.
By the recovery lemma ℛ^V enters D̂²Ψ only through D̂²Ψ(A, 0) = |T|⁻¹ v_T(F_A) (with the A = 0, 1 entries combined as
(π^00 + π^11) and 2π^01) and D̂²Ψ(A, 2+j) = Σ_ab c^ab_j v_ab(F_A). Contracting with π_K gives
𝔭²_K·ℛ^V v = Σ_(Z,A) w_(K,Z,A) v_Z(F_A), where every w is a real number and each v_Z(F_A) is an element of 𝒮_p. So
T_(K,Z) = w_(K,Z,·) ⊗ I, and with the Euclidean norm on (v_Z(F_A))_A,
‖T_(K,Z)‖ = |w_(K,Z)|,   ‖T_K‖² = Σ_Z |w_(K,Z)|²   (T_K T_K* = Σ_Z |w_(K,Z)|² I).
The second identity is where the scalar form is needed: for general blocks, Σ_Z ‖T_(K,Z)‖² only bounds ‖T_K‖² from
above, the wrong direction. The selftest (`scalar`) builds the recovery matrix slot by slot and checks the weights
against axfloat's, with a negative control that drops the exchange term.

**P-AX2. ℳ′_m ≤ 7^(1/2) ℳ_m ≤ `Mp_m`.** PROVED. Inputs: P-AX1, def:tl5-hfxi-terms (87:10069), lem:tl5-hfxi-couplings
(c), WP-CPL P1 (phase), P2 (axis), P5, P7 (the cell enclosure of ℳ_m, as fixed by WP-Z).
At a point, for each word K, by Cauchy–Schwarz over the seven fields and P-AX1,
Σ_Z ‖T_(K,Z)‖ ≤ 7^(1/2) (Σ_Z |w_(K,Z)|²)^(1/2) = 7^(1/2) ‖T_K‖ ≤ 7^(1/2) ℳ_m,
since one word's map is a block of the family's. The maximum over K is ℳ′_m. `M_m` is an upper end of ℳ_m at every
point of the (t, σ, x) box (WP-CPL), and ℳ_m is the same at every phase (WP-CPL P1), so the bound holds at every point
of the cell. The module writes `Mp_m` = up(SQ7 · `M_m`) with SQ7 = nextafter(√7 rounded, +∞) ≥ 7^(1/2) and up the next
double above the rounded product (≥ the exact product of two nonnegative doubles). NaN and +∞ are written as +∞.

**P-AX3. ℋ′_m ≤ ℋ_m ≤ `Hp_m`.** PROVED. Inputs: def:tl5-hfxi-terms, WP-CPL P1, P2, P7.
‖L ↦ 𝔭²_K·ℛ^L L‖ = |π_K^11| (ℛ^L is L times the identity), and max_K |π_K^11| ≤ (Σ_K (π_K^11)²)^(1/2) = ℋ_m.
`Hp_m` = `H_m` with no operation.

**P-AX4. ℱ′_m ≤ (ℱ^D_m² + ℱ^Y_m²)^(1/2) ≤ `Fp_m`.** PROVED. Inputs: def:tl5-hfxi-terms (the norm (|D|² + |Y|²)^(1/2)),
WP-CPF P-F1 (phase, axis), P-F5–P-F8 (the cell enclosure).
For one word write F^D_K D = 𝔭²_K ℛ^D D + 𝔭¹_K D and F^Y_K Y = 𝔭²_K ℛ^Y Y + 𝔭⁰_K Y. Then
|F^D_K D + F^Y_K Y| ≤ ‖F^D_K‖ |D| + ‖F^Y_K‖ |Y| ≤ (‖F^D_K‖² + ‖F^Y_K‖²)^(1/2) (|D|² + |Y|²)^(1/2),
and ‖F^D_K‖ ≤ ℱ^D_m, ‖F^Y_K‖ ≤ ℱ^Y_m (one word is a block of the family). WP-CPF's `FD_m` and `FY_m` are upper ends of
ℱ^D_m and ℱ^Y_m at every point of the cell. `Fp_m` = up(up(√(up(up(FD²) + up(FY²)))): each square and the sum rounded
upward, the square root correctly rounded by IEEE and then raised two steps (one suffices).

**P-AX5. ℳ^ℵ ≤ ℳ_0 = `Maleph`.** PROVED. Inputs: lem:tl5-hfaleph-level (87:11883), P-AX1, WP-CPL.
ℳ^ℵ = max_(Z′∈Γ) ‖T_((Z′))‖ on the Euclidean family, and the one-letter words are the m = 0 family, so
ℳ^ℵ ≤ ℳ_0 ≤ `M_0`. This is 7^(1/2) tighter than the text's ℳ^ℵ ≤ ℳ′_0 used through P-AX2. WPF then forms
a_C^ℵ ≤ |C| ℳ^ℵ (lem:tl5-hfaleph-level).

**P-AX6. 𝒜^Ξ_(jj′) ≤ `A_j_jp`.** PROVED. Inputs: eq:tl5-hfxi-recursion (87:10080) with "or any numbers at least as
large" (10075), lem:tl5-hfxi-couplings (c), P-AX2–P-AX4.
The recursion 𝒜^Ξ_(jj′) = Σ_(m=0)^(j−1) C(j, m+1)(δ_(j′,j−m) ℳ′_m + δ_(j′,j−1−m) ℱ′_m + ℋ′_m 𝒜^Ξ_(j−1−m,j′)) has
nonnegative coefficients, so it is nondecreasing in every prime, and the lemma allows any numbers at least as large in
place of the primes. The module evaluates it from (`Mp`, `Fp`, `Hp`) with every addition and product rounded upward;
by induction on j each rounded value is at least the exact value of the recursion at the rounded inputs, hence at least
𝒜^Ξ at every point of the cell. For N = 4 it reads ℳ′_(0,1,2), ℱ′_(0,1,2), ℋ′_(0,1) (ℋ′_2 is written, not used):
A11 = M0, A10 = F0; A22 = 2M0, A21 = 2F0 + 2H0M0 + M1, A20 = 2H0F0 + F1; A33 = 3M0, A32 = 3F0 + 6H0M0 + 3M1,
A31 = 3H0A21 + 3F1 + 3H1M0 + M2, A30 = 3H0A20 + 3H1F0 + F2. The selftest (`rec`) checks the module's recursion against
this expansion in exact rationals, with a control that drops the ℋ′𝒜 term.

**P-AX7. Child ∩ parent and isotony.** PROVED. Inputs: wpd.py cmd_addq (levels walked in order; a child's box lies in
its parent's), P-AX2–P-AX6.
Each Q is written as `Q_raw` (from this chunk's two sidecars) and Q = min(`Q_raw`, the parent's Q). Both are upper ends
at every point of the child (the parent's at every point of the parent's cell, which contains the child), so their
minimum is. Q ≤ the parent's Q by construction. The parent sidecar is used only if its meta names this NAME, this
module's md5, the run's background and the parent chunk's current sha256.
