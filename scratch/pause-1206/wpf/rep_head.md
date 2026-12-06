# WPF: the first-order constants, the recovery and W at index ℵ, built on stub letters

Builder WPF, 2026-12-06, for the reader's edition of "Five-Dimensional Vaidya Black Holes as High-Frequency Limits of
Vacuum Spacetimes". Scope: work package F of SCOPE-R (`S/reader/reports/SCOPE-R.md`, md5 3b66c0ee). That covers ϖ₁ and ϖ′,
α^(j,ν′,ℵ), the k₁ family with G6's 𝔞_o and 𝔞_i, the 𝔩's and 𝔞_𝔄 families, the C₁ family and C_(1,ϱ) at index Λ/ℵ, 𝔨_rec,
the entry and W, in outward-rounded interval arithmetic, with every letter and coupling entering through one provider
interface. S is the session scratchpad; everything lives in `S/wpf/` (§7). No repository file was edited, and nothing was
committed.

Inputs read:
- `chapters/87-ten-l5.md` (md5 134adfed, 12,077 lines, level four, index ℵ);
- the evaluator `S/comb27/levelM_dz.py` (md5 38c26247, read only), run here as the dump copy `S/wpf/ev/levelM_wpf.py`;
- COMB27's records `S/comb27/levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_XSC.json` (md5 957e33e6, 78a135c4, cd280b4c, 69c73bb4 for
  (1, D_A), (2, D_A), (1, D*), (2, D*));
- PORT-B's code, copied into `S/wpf/pb/` (`portrun.py` fd285353, `entry_pi2.py` c598e160; identical to `S/portb` and to
  `S/rportb/code`);
- SLAB-G's code after R-SLAB-G's fixes (`slabg.py`, `provider.py`, `phi.py`, `ball.py`, copied);
- the reports SLAB-G (584cda13), PORT-B (29dc0210), RIG-S3-A2 (a02d0709) and COMB27 (7c8a8ec4).

**This report is incomplete, and says where.** The work was stopped by the hand-back before the runs finished.
- **(1, D_A)** is validated in full: the transcription leaf by leaf, the entry, W by branch and bound, the selftests T1–T7.
  - Its run with the proved letter-free parts (`wpfrun.py`) was still in progress at the hand-back. It is PID 30710, under
    `timeout 5500`, writing `S/wpf/out/wpfrun_s1_A.json`.
- **(2, D_A), (1, D*) and (2, D*) were not run.**
  - The evaluator dumps they need have not been made.
  - The scripts for them are ready (§6, item 10).

## Summary

1. **Transcription (§1).** Every formula of F3–F9 and G6 is copied symbol by symbol from the current chapter. Each cite was
   re-read in the file.
   - **The closing uses index ℵ** (thm:tl5-hfaleph4, 11984–11992): α^ℵ in every k₁ (11961–11965), and 𝔎^ℵ for 𝔎^D
     (11966–11972).
   - **The entry's factor in front is (1 − 𝔵^ψ_q)⁻¹** (9566–9568, with 𝔰₁ for 𝔰₁^v at Θ). No later definition changes it.
     RIG-S3-A2 and PORT-B put (1 − 𝔵^Π_q)⁻¹ there, which is valid and larger but is not the text's factor.
   - At the closing, G6 is 𝔞_o = 𝔣₀C_P^v + 𝔣₂^(o,j)𝔎^ℵ and 𝔞_i = 𝔣₁C_P^v + 𝔣₂^(i,j)𝔎^ℵ.
2. **Machinery (§2).** All arithmetic is interval arithmetic with one outward step per operation.
   - Every formula except K_rec^r's closed form is nondecreasing in its inputs. A provider therefore delivers upper bounds,
     plus lower bounds of |T| and λ_M.
   - Three FLOAT stubs (at nodes, on (u, v) cells, and on PORT-B's chart cells) read the evaluator's own arrays. They sit
     behind PORT-B's `Provider` interface, so a proved provider replaces them without any change to the code.
   - W is found by branch and bound (`bnbw.py`). It returns an upper bound under every stopping rule.
   - **WP-D must hand over 10 numbers per cell** (13 with the optional a_C^ℵ), plus the letters Λ₁ and Λ₂. These are all
     upper bounds; the list is in §2.5.
3. **Selftests (§3), all passing at (1, D_A).** T1–T5 check enclosure, monotonicity, K_rec^r against bisection, α^ℵ ≤ α and
   closed values, each with a negative control.
   - T6: ten planted transcription errors, every one caught. The smallest moves the node ratio by 3.4·10⁻⁶ decades,
     against a tolerance of about 10⁻¹⁵.
   - T7: the branch and bound's U stays at or above the best lower bound under stops by levels, cells, a CPU budget of
     0 s and a loose tolerance. Its control (φ at a cell's lowest corner) is rejected.
4. **Validation (§4), (1, D_A) only.**
   - **Every F3–F9 and G6 leaf reproduces the evaluator** at all 13,320 nodes to 5·10⁻¹⁵ relative or better. None lies
     outside its interval, except where the difference is attributed below.
   - The two differences are both the evaluator's, and both are valid:
     - (a) its 𝔵^Π is 𝔵^ψ + HMAX, so 𝔩_D^Π and 𝔩_J^(∂′) are 2·10⁻⁴ to 3.5·10⁻⁴ above the text's;
     - (b) its α^ℵ array is derived by subtraction and carries a cancellation of 8·10⁻¹⁰. Formula against formula, the ratio
       is exactly 1.
   - **𝔨_rec and the node maximum of W reproduce the record to float precision**: difference 0.0 in ln W, with log10 W at
     the nodes 12.686358250103.
   - The record's lsupW (11.297089) is that value plus log10 of the ν⁻² term (qm_), which lies outside W.
   - The dump run's record equals COMB27's: all 18 lsupW leaves are identical.
   - **The text's W is larger than the record**: by branch and bound on the stub, log10 W ∈ [12.736248, 12.736291], that is
     +0.0499 decades. This difference is the text's own, split as:
     - +0.0626 from the text's φ(τ₁, τ₂) against the evaluator's φ(u, v);
     - −0.0127 from the record's nodes outside D^κ against the continuous supremum over D^κ.
5. **Costs (§5), (1, D_A).** The work is cheap once the dump exists:
   - validate: 1.5 s CPU;
   - selftest with T7: 27 s;
   - branch and bound: 2.6–2.9 s for a slack of 10⁻⁴ to 10⁻³ decades on about 1,100 cells.
   - The cost is the evaluator dump. Its CPU was not recorded at (1, D_A); it took about 33 minutes wall at load 9.
   - The run with the proved letter-free parts costs about 220 s CPU for PORT-B's cover alone.
6. **Left (§6).**
   - The three other cases.
   - The proved letters and couplings (WP-D), the per-case 𝔰₁, 𝔵^ψ and 𝔵^ψ_q (WP-H), the rates (WP-E), and 𝔎^ℵ with
     𝔣₂^(o,j) (WP-G).
   - The stub route's υ, which is not the continuous υ of 8675.
   - A tolerance-stopped branch and bound on PORT-B's chart cells.
   - The D_A band the evaluator's grid does not reach.
   - k₁^(j,μ) and k₁^z have no evaluator counterpart.
   - ϰ₀ is not dumped.

