
### 6.5 Which basis the V0 figures use

The coordinator asked which basis the figures use (R-WPE-K m2). Every W in this report includes the strip [u_N, u*]
(§6.1). The V0 and V0x records were made as WPE-K made them (WPE_PHIMODE tau, Φ_o read at τ₁ clamped to u*), so their f
and ϱ include the strip too: every V0 and V0x figure here is on the strip-included basis throughout. Like for like:

- V0 and V0x against WPE's depth-2 rates (R1c2p, WR1x) and against RC7cr and RW1: the same basis.
- V0 and V0x against the evaluator's rates at the present pin and at WPE's leaf (XSC, B0, WB0x): not the same basis.
  There f and ϱ omit the strip, which R-WPE-K estimates at about 0.035 decades. V0's +0.11 in ρ_t over the evaluator's
  rates at the present pin would then be nearer +0.14 like for like (an estimate, FLOAT).

## 7. What is still FLOAT

- **In W:** the letters, couplings and ϖ′ (WPF's ChartStub); the rates in every case (the evaluator's, WPE's depth-2
  fit, WPE-K's V0 and V0x, which their reader has confirmed but which are still fitted floats); the leaf scalars 𝔰₁, 𝔵
  and the row's R₂₂, R₂₂Q (record values; 𝔵^ψ = 𝔵 R₂₂ and 𝔵^ψ_q = 𝔵 R₂₂Q follow from them; at RC7cr's and RW1's rows R₂₂Q
  is the maximum over the record's three θ, an upper value of the row's own).
- **Beside W:** the point and node floors, as floors.
- **In H:** every record input other than W (f, ϱ, the split, θ, the ε's, K₃, C_ρε and the rest of the row); the
  targets; the pins and margins, which H labels FLOAT.
- **In the margin:** P-RES2's factor 10^2.187, the expected B3 = 1.2·10⁻²⁴ and R-PHI-C's allowance 0.27.
- **Estimates in this report, labelled where they occur:** the strip's 0.035 (R-WPE-K's), the like-for-like +0.14 of
  §6.5, and the extrapolated rule-row margin under V0 of §6.3.

## 8. Costs

42 jobs, one at a time, **11,134 CPU-s** in all, peak 1,057 MB (VmHWM; every W run 878 to 881 MB). Disk: 27 MB.

| item | CPU-s |
|---|---|
| selftests and checks (§3) | 895 |
| levers one at a time, and on (a) (§4.1) | 1,979 |
| finals on the evaluator's rates, three leaves | 2,522 |
| finals on WPE's depth-2 rates, three leaves, and the RW1 record | 2,457 |
| V0 and V0x: the two records, four finals with `covq` (2,508), two earlier finals without `covq` whose stages the later ones repeat bit for bit (560), two failed starts (4) | 3,280 |
| H on every case | 2 |

The coordinator's addition (V0, V0x) took 3,280 CPU-s against the 220 to 440 estimated for the records and H alone: the
proved W at each leaf on each rate set is a separate run of about 620 CPU-s with `covq`.

## What is left

1. **(2, D_A)** was not started.
2. **RC7cr's rule row under V0 and V0x.** RC7cr's evaluator needs a port of its φ to arbitrary knots (its strip and τ
   forms are built on its node arrays, §6.4); then RC7cr's settings on V0 and V0x (about 390 CPU-s each), W at the new
   rule row's leaf if it moves (about 630 CPU-s each with `covq`), and H. Until then the rule row's margin under V0 is
   known only as the extrapolation of §6.3.
3. **Certification needs the FLOAT inputs of §7 proved or enclosed**: above all the rates, the record's f and ϱ, and
   the letters, couplings and ϖ′. W is the one input of the joint run that is now proved.
4. **What is left of W.** On the evaluator's rates the lowest W is 0.0434 above its point floor on the refinement
   setting; on the other rates that setting is at its point floor. At every W cell 𝔨_rec leads 𝔤₁C_S^h by 0.109 to
   0.112 decades, so first-order levers alone can give at most that much at that cell before the zeroth order leads.
   A ζ₁ built per cover cell from the uniform-scale optimum (wdzcell.py's diagnostic) was not built, and its gain is
   not measured. L above 16 is unlikely to matter (L = 16 is chosen on 0.7 % of the fine pieces); a finer JF than 4 was
   not tried.
5. With phi-file rates the maximum sits at the x = 1 edge of D^κ, between nodes; a refinement aimed at that edge was not
   tried, and on the refinement setting there is nothing left to gain there (§5).
