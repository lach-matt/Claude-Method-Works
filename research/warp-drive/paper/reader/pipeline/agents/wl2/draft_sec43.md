### 4.3 The final setting on each rate set

The joint run needs W at each case's leaf on each rate set. Each run below is the final setting of §4.2 ((a) and (d),
W-DEC's ζ₁, five rounds of refinement, the deep query, then `covq` at the deep setting) at one leaf on one rate set; the
selection files are those of the evaluator-rate run at the same leaf (the selections do not use φ). The rates enter W only
through the weight e^(φ/2), so at a given leaf the entry at W is the same on every rate set (𝔨_rec 0.0016435 at the
present pin's leaf, 0.0016526 at WPE's leaf, 0.0016515 at RW1's) and the rate sets shift W almost uniformly.

| rates | leaf (θ, 𝔵, 𝔰₁) | first | REF 5 | deep | `covq` = lowest W | CPU-s |
|---|---|---|---|---|---|---|
| evaluator's | present pin, `wpf_own` (0.6875, 0.2, 1.16365·10⁻⁴) | 11.435775 | 11.411553 | 11.406815 | **11.402181** | 843 |
| evaluator's | RC7cr's rule row, `rc7cr_own` (0.75, 0.17, 9.6907·10⁻⁵) | 11.436499 | 11.412277 | 11.407538 | **11.402907** | 834 |
| evaluator's | WPE's leaf, `wpe_own` (0.6875, 0.25, 1.45452·10⁻⁴) | 11.438617 | 11.414405 | 11.409636 | **11.405019** | 843 |
| WPE's depth-2 (c2p) | present pin, `wpf_own` | 11.609363 | 11.583425 | 11.583228 | **11.578594** | 685 |
| WPE's depth-2 (c2p) | RW1's rule row, `rw1_own` (0.75, 0.2, 1.14006·10⁻⁴) | 11.612164 | 11.586267 | 11.586071 | **11.581451** | 746 |
| WPE's depth-2 (c2p) | WPE's leaf, `wpe_own` | 11.612149 | 11.586246 | 11.586049 | **11.581431** | 634 |
| WPE-K's V0 | present pin = V0's rule row, `wpf_own` | 11.325150 | 11.299235 | 11.298314 | **11.293680** | 636 |
| WPE-K's V0 | WPE's leaf, `wpe_own` | 11.327941 | 11.302057 | 11.301135 | **11.296518** | 633 |
| WPE-K's V0x | present pin = V0x's rule row, `wpf_own` | 11.365688 | 11.339351 | 11.339076 | **11.334442** | 627 |
| WPE-K's V0x | WPE's leaf, `wpe_own` | 11.368457 | 11.342206 | 11.341897 | **11.337279** | 609 |

Against the evaluator's rates at the same leaf, WPE's depth-2 rates raise the lowest W by 0.1764 (present pin) and 0.1764
(WPE's leaf), V0 lowers it by 0.1085 and 0.1085, and V0x by 0.0677 and 0.0677. The leaf moves W by at most 0.0029 on any
rate set. In every final the (t, 𝔲₀) share bound of §2.4 is at most 0.0038 of 𝔨_rec (at most 0.00166 decades), and
𝔤₁C_S^h sits 0.109 to 0.112 decades below 𝔨_rec at W.
