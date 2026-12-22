
### 6.2 Pins and margins

All FLOAT (H's inputs other than W are the record's). "W" is the case's lowest proved W (`covq` stage, §4.3), "over
record" is W less the row's own record W, "binding" is what sets the pins (s_* or the closing ε), and the margin is
element (2,1)'s, then with R-PHI-C's allowance. The last column repeats the case with the record's own W. The pins and
margins at the own split and with the fifteen splits swept are identical in every case, so one is shown.

**The present pin's leaf** (θ 0.6875, 𝔵 0.2, 𝔰₁ 1.16365·10⁻⁴):

| rates (record row) | W | over record | pins (ρ_t, f), binding | margin | with allowance | with the record's W: pins; margins | f, ϱ |
|---|---|---|---|---|---|---|---|
| evaluator's (XSC, rule row) | 11.402181 | +0.1051 | (−20.57, −20.72), s_* | 1.1638 | 0.8938 | (−20.47, −20.62); 1.2638, 0.9938 | no strip |
| evaluator's (WB0x, 𝔵 0.2 row = B0's rule row) | 11.402181 | +0.1232 | (−20.57, −20.72), s_* | 1.1638 | 0.8938 | (−20.47, −20.62); 1.2638, 0.9938 | no strip |
| WPE's depth-2 (WR1x, 𝔵 0.2 row) | 11.578594 | +0.0736 | (−20.74, −20.89), s_* | 0.9938 | 0.7238 | (−20.67, −20.82); 1.0638, 0.7938 | strip |
| V0 (WV0, rule row) | 11.293680 | +0.0734 | (−20.46, −20.61), s_* | **1.2738** | **1.0038** | (−20.41, −20.56); 1.3238, 1.0538 | strip |
| V0x (WV0x, rule row) | 11.334442 | +0.0736 | (−20.50, −20.65), s_* | **1.2338** | **0.9638** | (−20.44, −20.59); 1.2938, 1.0238 | strip |

**The rule row** (RC7cr's evaluator and settings):

| rates (record row) | W | over record | pins (ρ_t, f), binding | margin | with allowance | with the record's W: pins; margins | f, ϱ |
|---|---|---|---|---|---|---|---|
| evaluator's (RC7cr, θ 0.75, 𝔵 0.17, 𝔰₁ 9.6907·10⁻⁵) | 11.402907 | +0.1091 | (−21.05, −21.31), s_* | **0.6838** | **0.4138** | (−20.95, −21.20); 0.7838, 0.5138 | strip |
| WPE's depth-2 (RW1, θ 0.75, 𝔵 0.2, 𝔰₁ 1.14006·10⁻⁴) | 11.581451 | +0.1108 | (−21.25, −21.41), s_* | **0.4838** | **0.2138** | (−21.17, −21.34); 0.5638, 0.2938 | strip |
| V0, V0x | not run: RC7cr's evaluator cannot take them without a port (§6.4); on WPE's evaluator their rule row is the present pin's leaf above | | | | | | |

**WPE's depth-2 leaf** (θ 0.6875, 𝔵 0.25, 𝔰₁ 1.45452·10⁻⁴):

| rates (record row) | W | over record | pins (ρ_t, f), binding | margin | with allowance | with the record's W: pins; margins | f, ϱ |
|---|---|---|---|---|---|---|---|
| evaluator's (WB0x, 𝔵 0.25 row) | 11.405019 | +0.1231 | (−20.60, −20.62), s_* | 1.1338 | 0.8638 | (−20.59, −20.62); 1.1438, 0.8738 | no strip |
| WPE's depth-2 (R1c2p, rule row) | 11.581431 | +0.0736 | (−20.78, −20.81), closing | 0.9538 | 0.6838 | the same | strip |
| V0 (WV0, 𝔵 0.25 row) | 11.296518 | +0.0734 | (−20.53, −20.56), closing | 1.2038 | 0.9338 | the same | strip |
| V0x (WV0x, 𝔵 0.25 row) | 11.337279 | +0.0736 | (−20.57, −20.60), closing | 1.1638 | 0.8938 | the same | strip |

### 6.3 What the table shows

- Every row is admissible and A1 holds at the targets in every case. F1 (R-WPH's 𝔰₁ lowering) acts on the 𝔵 = 0.25
  rows only, one row at the own split and fifteen when swept; no other row needs it.
- The proved W lowers the pins by 0.01 to 0.10 where s_* binds. Where the closing ε binds (WPE's leaf on the depth-2
  rates, V0 and V0x), W at this size does not reach the pins at all.
- At the deep stage's W (0.0046 higher than `covq`'s) the pins fall by at most 0.01: ρ_t at the present pin on the
  depth-2 rates and at RC7cr's row (their margins fall by 0.01), f alone at RW1's row and at WPE's leaf on the
  evaluator's rates. Those rows are in h/out_final.json.
- Against W-DEC (lowest W 11.591370, evaluator's rates): the present pin's margin rises from 0.97 (0.70) to 1.1638
  (0.8938) and RC7cr's from 0.49 (0.22) to 0.6838 (0.4138).
- V0 and V0x lie above the evaluator's rates and WPE's depth-2 rates at both leaves where they were run. At the present
  pin V0 gains +0.11 in ρ_t over the evaluator's rates and +0.28 over WPE's depth-2 rates; V0x +0.07 and +0.24.
- The rule row costs 0.48 (evaluator's rates) and 0.51 (WPE's depth-2 rates) of margin against the present pin. If it
  cost the same under V0, V0's rule-row margin would be 0.76 to 0.79 (0.49 to 0.52 with the allowance). That is an extrapolation
  from two rate sets, FLOAT, and not a run (What is left, item 2).
