**Rerun at (1, D_A).** `wpfrun.py 1 A` from the unaltered copy, as WPF ran it on 2026-12-06 (three query levels, no node
stage): every key of `out/wpfrun_s1_A.json` equals WPF's except the costs, and every array of `wpfrun_s1_A_cells.npz` is
identical. W (text factor, L2) = 11.928497971430184 in log10, cover 24,921 cells, query 512 → 624 → 736 → 848 cells
with falls of 0.1413, 0.0429 and 0.0240 decades, lead fractions over the query cells 𝔤₁C_S^h 0.355 and 𝔨_rec 0.645, at W
𝔨_rec^r = 0.005500 against 𝔤₁C_S^h 0.003831 and C₁ 0.005283, status FLOAT, stub map check true. Cost 150.9 CPU-s
(837.8 s wall, peak RSS 429 MB), against WPF's 228.6 s on a busier machine.

**Rerun at (1, D*) with the case's 𝔰_♭** (`S/rwpf/code_fix`, `WPF_QMIN=6 WPF_NODES=1000`, the fix of M1 and nothing
else): @@FIXS1RUN@@
