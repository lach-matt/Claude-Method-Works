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
    c_\*κ/2 = 1.875 × 10⁻³, RIG-S2's figures), both D_A cases return to the same optimum and the same 𝔰₁. The figures rise
    by HMAX's fall alone: f by 1.1 × 10⁻⁶ and ϱ by 3.6 × 10⁻⁶ at (1, D_A), and f by 7.7 × 10⁻⁶ and ϱ by 1.0 × 10⁻⁵ at
    (2, D_A).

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
