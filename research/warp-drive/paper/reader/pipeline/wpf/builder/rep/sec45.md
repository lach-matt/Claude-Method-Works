
### 4.5 The four cases side by side

All W in the record's normalisation (log10; the stub's text W shifted by log10 qm_, §4.1a). The stub columns are FLOAT
letters with the evaluator's constants; the proved columns are PORT-B's proved letter-free parts with FLOAT letters. Neither is
a bound on the text's W (§6).

| case | μ | qm_ | record lsupW | stub text W, U (slack) | text − record | τ against uv | continuous against inside nodes | record nodes outside D^κ |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 10⁻⁵ | 0.040807 | 11.297089 | 11.347022 (9.9·10⁻⁵) | +0.0499 | +0.0626 | +0.0965 | −0.1092 |
| (2, D_A) | 3·10⁻⁵ | 0.053705 | 9.846329 | 9.913322 (7.3·10⁻⁵) | +0.0670 | +0.0649 | +0.0021 | 0 (its maximising node is inside) |
| (1, D*) | 10⁻⁶ | 0.022947 | 17.989240 | 17.929005 (8.2·10⁻⁵) | −0.0602 | +0.7793 | +0.0266 | −0.8662 |
| (2, D*) | 3·10⁻⁶ | 0.030200 | 14.484596 | 14.488177 (9.9·10⁻⁵) | +0.0036 | +0.3585 | +0.0860 | −0.4409 |

| case | proved W (text factor) | minus the stub U | minus the record | refinement levels after the start grid; fall on the last | entry shift at 1,000 nodes (min / median / max) | cell ratio, entry (min … max) | CPU s | VmHWM MB |
|---|---|---|---|---|---|---|---|---|
| (1, D_A) | 11.928498 | +0.5815 | +0.6314 | 3; 0.024 | +0.123 / +0.435 / +0.569 | 2.21 … 5.81 | 228.6 | 429 |
| (2, D_A) | 10.711045 | +0.7977 | +0.8647 | 3; 0.0094 | +0.145 / +0.458 / +0.811 | 3.17 … 9.71 | 256.3 | 428 |
| (1, D*), 3 levels | 18.701343 | +0.7723 | +0.7121 | 3; 0.108 | +0.116 / +0.420 / +0.706 | 2.17 … 15.4 | 124.2 | 592 |
| (1, D*), 6 levels | 18.624869 | +0.6959 | +0.6356 | 6; 0.018 | (the same nodes) | 2.17 … 15.4 | 116.2 | 591 |
| (2, D*), 6 levels | 15.343142 | +0.8550 | +0.8585 | 6; 0.025 | +0.184 / +0.460 / +0.908 | 2.70 … 11.8 | 194.2 | 625 |

What the table shows:
- **The transcription reproduces the record exactly in every case** (§4.1–4.4): the node maximum of ln(μ⁻²e^(φ/2)E) agrees
  to 0 or 3.6·10⁻¹⁵, and the record is that value plus log10 qm_. qm_, recomputed as (C2(0, μ⁻², μ⁻¹)/C2(0, 1, 1))^(1/2)
  with the evaluator's `ceq.py` at its J2MAX = 80,000, equals the dump's in all four cases (to every digit; 2·10⁻¹⁶ relative
  at (2, D_A)). With ceq's default J2MAX = 40,000 the values differ by 10⁻⁷ to 1.5·10⁻⁵, which is why the setting is named.
- **The text's W against the record** is small in every case (−0.06 to +0.07 decades), but in D* it is the difference of two
  large terms of opposite origin: the text's weight φ(τ₁, τ₂) is 0.36–0.78 decades above the evaluator's φ(u, v) at τ₁ = u*
  (the text's), and the record's supremum runs over grid nodes outside D^κ, 0.44–0.87 decades above the inside maximum (the
  evaluator's, valid for the record). In D_A both terms are below 0.11 decades.
- **The proved letter-free parts raise W in every case**, by +0.58 to +0.86 decades over the stub. In D_A the rise is close
  to the largest entry shift at the nodes (+0.58 against +0.57, +0.80 against +0.81). In D* it is not a clean comparison
  because the query has not converged (computed; an observation, not a decomposition).
- The entry's cell ratios never fall below 1: no query cell's proved upper end is below the evaluator's largest node value in
  it times qm_, in any case.
