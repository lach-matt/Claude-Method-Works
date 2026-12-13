@@KSHARP
`S/rwpf1/code_fix/ksharp.py` on WP-F1's seven cells files (0.9 to 2 CPU-s and about 65 MB each; logs
`S/rwpf1/out/logs/ksharp_*.log`): K_rec^r recomputed with lf3 agrees with the cells' C1G_Pi1L2/C1GL2 to 4 × 10⁻¹⁶
relative, and 𝔨_♯K_rec/K_rec^r lies in [1.4739, 1.5744] (median 1.5205) on the 70-chunk cells at the choice. The fixed
`cinf.py store --ksharp` on the same cells gives s_ρ = **3.91565 × 10¹⁰** (ln 24.3908) at s_u = 0.125, 1.342 times
WP-F1's 2.918 × 10¹⁰ and 9.53 times the stub, and 1.259 to 1.447 times WP-F1's value on the other six files (check 4). k₁
runs over 2.873–8.048, not 1.843–6.394. The maximising cell moves to an unrefined cell, t ∈ [−0.145, −0.023],
σ ∈ [0, 0.25], x ∈ [0.5, 0.75] (C_(1,ϱ)^Π 252.7, k₁ 5.097, 𝔨_♯K_rec 2.4672 against K_rec^r 1.6447), because WP-F1's
refinement was steered by the K_rec^r objective. The sound fallback c(h)K_rec^r gives 4.08103 × 10¹⁰. On cells refined by the corrected constant (Job C: the fixed
wscan's CREF objective with 𝔨_♯K_rec, 16 levels, 844 → 2,636 cells, last step 0.13 %) the fixed cinf gives s_ρ =
**3.58554 × 10¹⁰** (ln 24.3028), 1.229 times WP-F1's value and 8.73 times the stub, with the same result from the cells'
own 𝔨_♯K_rec column and from `ksharp.py` run on them. Its cell is t ∈ [−0.0844, −0.0692], σ ∈ [0.1563, 0.1875],
x ∈ [−0.0625, −0.0313], next to WP-F1's, with C_(1,ϱ)^Π 147.9, k₁ 7.974, 𝔨_♯K_rec 2.3719 against K_rec^r 1.5666.
@@SIGMA
- Where: the report's §3.2 (lines 95–96) and §9 (lines 419–420); the mechanism is in the frozen provider,
  `cons/wpf/wpfrun.py` `EntryAleph._bo_lo` (S/prov_p1A, about line 207; WP-PROV2's copy lines 221–226, the same code) and
  `prov/adapters.py` line 165.
- What is wrong: the report says that with 70 chunks the provider serves more of ℵ's letters from the store. WP-F1's own
  accounting files say otherwise: alphaA, aA1 and aA7 fall back to the stub on all 24,928 cover cells on both stores
  (`wscan_p70_acct.json`, `wscan_c46_acct.json`); only ϖ′ is served, on 19,447 cells of the 70 chunks and 7,480 of the
  copy. Σ^Π is proved exactly where ϖ′ fell back. On the 70 chunks my rerun's cross-tabulation of inL against "ϖ′ from the
  stub" has 5,481 cells true–true and 19,447 false–false and no others (Job A); on the copy 17,448 true–true and 7,480 false–false and no others (Job B). On every
  store-served cell ϖ′'s lower end is −1.5 × 10⁻³²³, the store's 0 rounded outward twice by `adapters.py`; `_bo_lo` takes
  √(2ϖ′_lo), which is NaN, so bo_lo is NaN and bP_up ≤ bo_lo is false: Σ^Π fails closed. On stub cells the lower end is a
  node value (FLOAT, positive) and Σ^Π holds on every one of them. So 22.0 % and 70.0 % are the stub shares of ϖ′
  (5,481 and 17,448 of 24,928), not a property of the background.
- What follows: no bound is wrong (it fails closed). But (a) the move of W's minimum from 4 to 0.125 between the stores
  follows the store's coverage of ϖ′, not the background; (b) under WPPROV_PURE=1 on the complete store nothing falls
  back, Σ^Π holds on no cell, s_Π² is max(d_γ, d_γ¹)² everywhere, and the scan measures that; (c) clamping the lower end
  at 0 is valid, since ϖ′ = 6ρ₁′² + 36ρ₂′² ≥ 0 (`wpf.varpip`, 87:6523); with it, Σ^Π holds on every one of the 24,928 cover cells on both stores (Jobs B and C: 100 % against 70.0 % and
  22.0 % unclamped). So s_u can be chosen only on
  the complete store, under PURE, with the provider code F will use, after the provider's owner has decided on the clamp;
  a choice made on a hybrid store measures the stub's share.
- Fix: the fixed copy's §0, §3.2 and §9 say this. The fixed `choose` refuses a scan whose letters were not all read from
  the store (unless `--allow-hybrid`, for measurements). The clamp (in `_bo_lo`, `vp_lo = max(vp_lo, 0)` with 87:6523
  cited) belongs to the frozen provider's owner, not to WP-F1, and is not in my code fixes. Graded m: a wrong statement
  of fact behind the choice, with no bound wrong.
@@RERUNS
I read `wscan.py` in full against the frozen `wpfrun.py` main (its query loop is that main's lines 313–352, line for
line), PORT-B's `portrun.py` and `sufix.py`. The build forms the cover and the background before either scan; each
candidate then re-forms the ported tables from su2 and queries W. All four reruns used my own verified copies of the
chunks (`S/rwpf1/store/p70`, 75 files, rundigest 58ae48a0…; `S/rwpf1/store/p46`, 49 files, rundigest 344387bc…, every
chunk equal to its .sha256) and my copies of the providers, through `S/rwpf1/code/rwscan_diag.py`, which runs the
script under test and saves the per-cell terms of Σ^Π.

| run | code | result | cost |
|---|---|---|---|
| Job A: 70 chunks, s_u = 0.125 and 4 | WP-F1's wscan.py (39e1771d), frozen provider | log10 W = **12.692572821115485** and **13.309424442335565**, equal bit for bit to WP-F1's lines; inL 0.21987 at both | 217 CPU-s (build 204), 451 MB |
| Job B: 46 chunks, PORT-B's own scan (auto) | WP-F1's wscan.py, frozen provider (code.md5 1eed1752 checked) | log10 W = **12.471567741961694**, equal bit for bit to WP-F1's and to A46 (the adopted 12.471568), with code.md5 1eed1752 printed in the log; inL 0.6999 | 215 CPU-s (build 209), 448 MB |
| Job C: 70 chunks, the frozen choice 0.125, CREF 16, under WP-PROV2's drun | fixed wscan.py, WP-PROV2's provider copy (wpfrun 903f8356) | drun rc 0, `moved: false`, before = after = 58ae48a0…, output sha256 122c91e9…; log10 W at the choice **12.692572821115485**, equal bit for bit to Job A and WP-F1 (so WP-PROV2's patches leave W unchanged); 2,636 cells with 𝔨_♯K_rec and the choice's sha256; s_ρ 3.58554 × 10¹⁰ by the fixed cinf | 218 CPU-s (build 206), 452 MB |
| Job D: F1-b, F's main with the choice, under WP-PROV2's drun | fixed sufix_run.py, WP-PROV2's patched wpfrun | drun rc 0, `moved: false`, output sha256 7f88fade… (it covers the sufix record); su2 0.125, choice sha256 31ea16ad… and one hook call recorded in the output; log10 W[entry_txtPi1L2] **12.692572821115485**, bit for bit; the old F outputs in the provider tree and `ce0_cache.json` unchanged | 222.6 CPU-s, 437 MB |

The Σ^Π figure is an artefact of the partial store (m1): 22 % and 70 % are the shares of cover cells where ϖ′ fell back
to the stub. For when s_u can be chosen this means: on the complete store, under WPPROV_PURE=1, with the provider code F
uses, after the clamp is decided. A choice made today measures the store's coverage.
@@GAP
With the text's k₁ the gap is 8.7 times on the cells refined by the corrected constant (Job C) and 9.5 times on
WP-F1's cells. It cannot be closed soundly today. At s_ρ's refined cell C_(1,ϱ)^Π is 4.1 times the evaluator's largest
node value of the same term (147.9 against t·C1rx_ = 36.4) and k₁ 1.9 times its largest (7.97 against 4.24). The excess comes from (i) the decoupled bound: the global sup of q₁ (FLOAT; no program writes 𝔔_CJ
or q₁ on the store) and the global sup R³ with the factor 2π²(b − ½), in place of the evaluator's joint face maximum;
(ii) boxes in place of nodes, with z′ a box maximum. Sound ways to narrow it, with their costs: (a) an upper end of R per
cover cell in place of sup R³ (PORT-B forms S['R'] in `_face_terms` and keeps only R⁻³'s upper end; a change in its
owner's code, then one build, about 170–180 CPU-s); (b) more refinement by the corrected objective (Job C's 16 levels brought s_ρ from
6.245 × 10¹⁰ to 3.586 × 10¹⁰, the last level moving it 0.13 %, inside one build of about 210 CPU-s; more levels gain little); (c) q₁ per cell, which needs a producer of 𝔔_CJ or q₁ on the store (a new program and
its review; the largest item). What cannot be done soundly is to take node values for box sups, or K_rec^r for 𝔨_♯K_rec.
The stub is FLOAT, so the ratio is not a measurement in either direction.
