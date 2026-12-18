## 6. What is left

Nothing in §4 is a bound on the text's W. Every letter and coupling there is a FLOAT reading of the evaluator, and the
rates are the evaluator's. What remains before WPF's output is a rigorous enclosure:

1. **The proved letters and couplings (WP-D).** The ten or thirteen numbers per cell and the two letters of §2.5, as upper
   bounds per PORT-B chart cell (or on a cover that maps onto it), through `entry_pi2.Provider(name, 'PROVED', source,
   cells=f)`. `wpfrun.py` then runs unchanged: `aleph_providers` is the one function to replace. Until then α^ℵ, the three
   𝔞_𝔄 families and ϖ′ in `wpfrun.py` are ChartStub readings, and their labels say FLOAT.
2. **The per-case numbers (WP-H).** 𝔰₁, 𝔵^ψ and 𝔵^ψ_q. The proved run takes the leaf's 𝔰₁ (COMB27's 𝔰₁ column, which is
   what the closing chose) and the evaluator's 𝔵^ψ = x·R22 and 𝔵^ψ_q = 1 − 1/fx; these are (read) from the record, not
   proved. 𝔵^ψ needs k₃ and so WP-D's K₃.
3. **The rates (WP-E).** φ in `bnbw.py` and `wpfrun.py` is the text's Φ_o(τ₁) + Φ_i(τ₂) with the evaluator's
   piecewise-linear node rates. The supremum over a cell is exact for those rates; the rates themselves are FLOAT.
4. **G6 needs WP-G.** `a_oi_aleph` forms 𝔞_o = 𝔣₀C_P^v + 𝔣₂^(o,j)𝔎^ℵ and 𝔞_i = 𝔣₁C_P^v + 𝔣₂^(i,j)𝔎^ℵ; 𝔎^ℵ and the n rule's
   𝔣₂^(o,j), 𝔣₂^(i,j) (9243–9244) are WP-G's and enter as arguments. 𝔣₀ and 𝔣₁ themselves were not checked against the
   evaluator: they need ϰ₀ (4616), which the evaluator does not dump (its g_KAP is the tilt κ = 0.01, not ϰ₀). G6 was
   checked as a composition with the evaluator's own 𝔣₀, 𝔣₁, 𝔣₂^o, 𝔣₂^i and 𝔎.
5. **υ on the stub route.** `validate.py` and `bnbw.py` take, at each node or cell, the least 𝔨_rec^r over a fixed grid of
   υ. Each value is a valid bound at its point and the function is continuous, but the selection is not the continuous υ
   of 8675 (§1.7). The proved route (`wpfrun.py`) uses PORT-B's equaliser υ₀(p), which is continuous. If the reader's
   edition wants the stub route's numbers to stand for the text's, lem:tl5-hfxi-choices would need a sentence admitting
   the least of finitely many fixed υ; WPF does not propose an edit, it records the gap.
6. **`bnbw.py` on PORT-B's chart cells with the proved entry.** `bnbw.py` runs on the evaluator's (u, v) grid with the
   FLOAT stub; `wpfrun.py` runs PORT-B's own query on the chart with the proved letter-free parts. A branch and bound
   with `bnbw.py`'s stopping guarantee over PORT-B's chart cells, with every part proved, was not built. PORT-B's query
   returns an upper bound over its leaves, but its stopping rule is a fixed number of levels, not a tolerance. In D_A
   its last step moved the bound by 0.024 and 0.0094 decades; in D* it does not converge: three levels at (1, D*) still
   moved 0.11 decades, and at six levels the steps stay at 0.02–0.04 decades at (2, D*) (0.018 at (1, D*)), because it
   bisects only the 16 largest cells per level while the supremum lies along a face of D^κ. **No lower bound of the proved
   W was computed in any case**, so its distance to the supremum is unknown.
7. **The D_A band the evaluator's grid does not reach.** In D_A the grid stops at u = −2.0228, short of u* = −2. The
   stub clamps to the last node there (25 cells at (1, D_A); 185 in the tau run at (2, D_A)). The proved letter-free parts
   in `wpfrun.py` cover the band; the stub letters do not, and a proved provider must. **At (2, D_A) the stub's supremum
   lies in the band** (vertex (−2.02135, 2.63393)), and the proved W's cell there (u ∈ [−2.147, −2]) and at (1, D_A)
   (u ∈ [−2.071, −2]) touch u* through it, so the stub's W and the letters in both proved W are readings of the clamp at
   their maximum. In D* the grid reaches u* = −1.1 and v* = 7/2 and D^κ lies inside it; the one boundary cell per run that
   pokes past the grid does so outside D^κ.
8. **k₁^(j,μ) and k₁^z have no evaluator counterpart.** They are transcribed and selftested (T1, T2) but not validated
   leaf by leaf: the evaluator forms only k₁^p and k₁^r. They do not enter the entry at index ℵ (k₁^p, k₁^r, k₁^D do).
9. **ϰ₀ is not dumped**, so 𝔣₀ and 𝔣₁ (5825) were not checked against the evaluator (item 4).
10. **The proved-parts rise is not decomposed.** In every case W rises by +0.58 to +0.86 decades when PORT-B's proved
    letter-free parts replace the evaluator's floats, and at the nodes every quantity rises (§4.5). It is attributed as a
    whole to PORT-B's enclosures at PORT-B's choices (11 to 21 face forms, 𝔶₀^h = 0.001μ⁻² to 0.03μ⁻² by case, its
    𝔲₀ rule, cell size) against the evaluator's per-node optima. Which choice costs what was not measured; PORT-B's own
    cell/point ratios for the face integrals (1.003–1.109) account for at most +0.045 decades of it. A decomposition would
    say which choice to revisit before a proved provider is paid for.
11. **In D* the record's maximum is at a node outside D^κ.** The record's supremum runs over the evaluator's grid nodes,
    including nodes outside D^κ: at (1, D*) the maximum over all nodes is 0.87 decades above the maximum over the nodes
    inside, at (2, D*) 0.44 decades. That is valid for the record (larger), but it is not the text's set, and it nearly
    cancels the text's own φ(τ₁, τ₂) excess (+0.78 and +0.36 decades at τ₁ = u*). The near-equality of the text's W and the
    record in D* (−0.06 and +0.004 decades) is that cancellation, not agreement term by term.
12. **Reruns.** Every step is scripted, one job at a time with the job prefix, nice 19, one thread and a free-memory wait:
    - `cd S/wpf/ev && JOBT=5400 timeout 5950 sh chainW2.sh 'S|U|MU|t2,sb,th,x,1'` with, per case,
      `'1|-2.0|1e-05|0.03,3e-4,0.6875,0.2,1'`, `'2|-2.0|3e-05|0.01,1e-4,0.75,0.25,1'`, `'1|-1.1|1e-06|0.1,1e-3,0.75,0.65,1'`
      and `'2|-1.1|3e-06|0.03,1e-4,0.875,0.45,1'`; a guard `sh out/memwatch.sh '[l]evelM_wpf.py S 4' 2400 LOG` beside it;
    - then `cd S/wpf && sh out/run_case2.sh SEED DOM a` (validate, selftest T1–T7, bnbw ×3);
    - then `WPF_NODES=1000 WPF_QMIN=6 sh out/run_case2.sh SEED DOM w` (wpfrun with the node stage; `WPF_QMIN=3` reproduces the
      D_A runs and the three-level (1, D*) run);
    - then `python3 summarize.py SEED DOM`, `python3 mk4.py SEED DOM` and `python3 prov4.py SEED DOM` for §4.
    No WPF process is running at the hand-back.

## 7. Files (all in `S/wpf/`; md5 measured at assembly)
