## 6. The joint run at (1, D_A)

### 6.1 How it was run

`h/jointH.py` runs R-WPH's fixed H (h.py f9c4165b and conv.py da36e584, copied unchanged) on one record row at a time,
as wnorm.py's variant (c) does: the row at its own split, then again with the evaluator's fifteen splits swept; the
printed pins as provisional pins where the case has them; A1 at the targets; and F1, R-WPH's 𝔰₁ lowering, where a row
needs it. The row's W is replaced by a proved W from §4 (log10 in the record's normalisation, rounded up at the sixth
decimal; a larger W can only lower the pins, so rounding W up is safe). Every other input is the record's own and is
FLOAT. Element (2,1)'s margin is pin_ρ_t − 2.187 − log10(1.2·10⁻²⁴) = pin_ρ_t + 21.733819 (PREFLIGHT 525–534: P-RES2's
factor 10^2.187 and the expected B3 = 1.2·10⁻²⁴, both FLOAT); R-PHI-C's allowance takes 0.27 more. Margins are printed
rounded down at the fourth decimal.

Each case pairs a W with the record row whose leaf it was computed at (θ, 𝔵, 𝔰₁ and the row's own R₂₂, R₂₂Q), with the
same rates on both sides:

- **evaluator's rates**: the present pin, XSC's rule row (θ 0.6875, 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴), and the same row of my B0 run
  with WL2_XROWS (WB0x, identical to B0); the rule row, RC7cr's (θ 0.75, 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵); WPE's depth-2 leaf, the
  best 𝔵 = 0.25 row of WB0x (θ 0.6875, 𝔰₁ 1.45452·10⁻⁴);
- **WPE's depth-2 rates** (phi_1A_c2p.npz): the present pin's leaf, the 𝔵 = 0.2 row of WR1x (R1c2p's settings with
  WL2_XROWS, identical to R1c2p); the rule row, RW1 (RC7cr's settings with WPE_PHI; its rule picks θ 0.75 again but at
  𝔵 0.2, 𝔰₁ 1.14006·10⁻⁴, so W was computed at that leaf, `rw1_own`); WPE's depth-2 leaf, R1c2p's own rule row (𝔵 0.25);
- **WPE-K's V0 and V0x** (the coordinator's addition): WPE's evaluator with WL2_XROWS (WV0, WV0x, every key of WPE-K's
  records reproduced exactly). V0's rule row there is the present pin's leaf (θ 0.6875, 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴), and the
  𝔵 = 0.25 row is WPE's depth-2 leaf (𝔰₁ 1.45452·10⁻⁴). RC7cr's evaluator could not take V0 (§6.4).

**The strip [u_N, u*] = [−2.0228, −2].** Every W in this report includes it, whatever the rates: the proved code's D^κ
reaches u*, and its weight (phi.py) continues each rate constantly past its last knot, as the text's φ does. The records'
f and ϱ do not all include it:
- WPE's evaluator (and COMB27's, which made XSC) on the evaluator's own rates stops at the last u node: XSC, B0 and WB0x
  omit the strip (R-WPE m3).
- WPE's evaluator with a φ file reads Φ_o at τ₁ clamped to u* (WPE_PHIMODE tau): WR1x, R1c2p, WV0 and WV0x include it
  (R-WPE-K m2).
- RC7cr's evaluator (pf7c) runs with PF_TAU strip and tauw, which carry the face integrals S_F and S_M^u on to u* with
  the τ-form of φ (levelM_pf7c 370–396): RC7cr and RW1 include it, on either rates.

So the present pin and WPE's leaf on the evaluator's rates are on B0's basis (no strip in f, ϱ); every other case is on
the strip-included basis; and W is strip-included in every case. R-WPE-K puts the strip at about 0.035 decades of f and
ϱ at (1, D_A) (estimated).
