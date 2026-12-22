# W-L2: the levers on the proved W, and the joint run at (1, D_A)

W-L2, 2026-12-11. Work in S/wl2 (S = the session scratchpad). The repository was read only and nothing was committed.
Every W is log₁₀ in the record's normalisation, rounded up at the sixth decimal. "PROVED" means PROVED in WPF's sense: an
outward-rounded enclosure over every cell of a cover of D^κ, with the FLOAT inputs named (§1, §7). Everything at nodes or
points, every record input to H, and every pin and margin is FLOAT and says so.

## Summary

1. **The levers.** (a), the first-order family with L per face, is the one that moves W: −0.1732 at WPF's leaf and
   −0.1738 at RC7cr's after refinement, measured alone on W-DEC's setting. (b), ζ₁ from the order-2 enclosures, raises W
   by 0.027 to 0.031 at both leaves and was dropped. (c) has nothing to give: K_rec^r is already formed per query cell.
   (d), the row's own 𝔵^ψ and 𝔵^ψ_q in place of the list maxima, gives −0.0089 and −0.0057 alone (first query) and −0.0111 and −0.0071
   on (a); a deeper query and the query cells' own order-2 enclosures (`covq`) give −0.0094 more. Re-optimising (t, 𝔲₀)
   cannot lower any of these W by more than 0.00166 decades, which is proved (§2.4), so it was not run.
2. **The lowest proved W** (evaluator's rates) is **11.402181 at WPF's leaf and 11.402907 at RC7cr's rule-row leaf**:
   −0.1892 and −0.1858 against W-DEC's lowest, +0.1051 and +0.1091 over the records. It sits 0.0434 above the point floor
   and 0.0737 above the node floor (both FLOAT as floors). At W, 𝔨_rec leads 𝔤₁C_S^h by 0.109 decades.
3. **The same setting on the other rates** shifts W almost uniformly: WPE's depth-2 rates +0.1764, WPE-K's V0 −0.1085,
   V0x −0.0677. On those three the refinement setting's W already meets its point floor (the maximum sits at the x = 1
   edge of D^κ), and `covq` goes 0.004 lower.
4. **The joint run** (R-WPH's H with each case's proved W, every other input the record's; FLOAT). Element (2,1)'s
   margin, without and with R-PHI-C's allowance:

   | | evaluator's rates | WPE's depth-2 rates | V0 | V0x |
   |---|---|---|---|---|
   | present pin's leaf (θ 0.6875, 𝔵 0.2) | 1.1638 / 0.8938 | 0.9938 / 0.7238 | 1.2738 / 1.0038 | 1.2338 / 0.9638 |
   | rule row (RC7cr's settings: θ 0.75; 𝔵 0.17, 0.2) | 0.6838 / 0.4138 | 0.4838 / 0.2138 | not run | not run |
   | WPE's depth-2 leaf (θ 0.6875, 𝔵 0.25) | 1.1338 / 0.8638 | 0.9538 / 0.6838 | 1.2038 / 0.9338 | 1.1638 / 0.8938 |

   The pins are in §6.2. The own split and the fifteen swept splits give the same pins in every case. On WPE's evaluator
   V0's and V0x's rule row is the present pin's leaf; RC7cr's evaluator cannot take V0 without a port (§6.4).
5. **The answer.** (1, D_A) is not certified at the rule row: the rates, the record's f, ϱ and leaf scalars, the
   letters, couplings and ϖ′, P-RES2's 2.187, B3 and the allowance are FLOAT. What is found is that with W proved,
   every margin computed at (1, D_A) is positive, the smallest 0.2138, at the rule row on WPE's depth-2 rates with the
   allowance (0.4138 on the evaluator's rates).
6. **Basis.** Every W includes the strip [u_N, u*]. The records' f and ϱ include it for RC7cr, RW1, the depth-2 rows,
   V0 and V0x, and omit it for the present pin and WPE's leaf on the evaluator's rates (XSC, B0); so V0 against
   WPE's depth-2 rates is like for like, and V0 against the evaluator's rates at the present pin is not (§6.5).

