## 1. Where the 155 CPU-s go (the profile)

`scripts/prof_m3.py` ran the frozen route (cpfp.cell_F, cpfmod 58dc59e4's code, unchanged) under cProfile on one
production cell: tB2b's chunk L00/c00100, cell 200, element (2, 1), box (t, σ, x) = [−0.1803, 0.1791] × [0.4735, 0.6840]
× [−1, −0.875], m ≤ 3, N = 6 (`res/prof_m3.json`, `logs/prof_m3.log`). The values it produced equal WP-CPF's stored
`cpf3` sidecar (F_0_0 = 55.05983675992075, F_3_0 = 668775.1872052507). CPU 284.4 s and VmHWM 853 MB under the profiler,
which inflates the time; in production the same cell costs 155.4 CPU-s (WP-CPF's `cpf_cpu`).

The route's own timer (CPU-s under the profiler, computed):

| part | CPU-s | what it is |
|---|---|---|
| jets | 1.6 | cpl.jets_rho: ĝ's jets on the cell |
| rec | 8.4 | che.Chart, cpl.P0, cpl.frame, cpf.recovery: the cell's background and R^D, R^Y |
| words | 259.3 | cpfp.point_words: P, a, B, QY of every word, 780 words for k ≤ 4 |
| of which: word inputs | 204.5 | h, D̂h, D̂²h of every word (letters.get → che.lie, then cpfp.dense012) |
| of which: algebra | 54.3 | cpfp.algebra: the word convolutions (cpfp.conv) |
| gram | 15.1 | cpf.family_bounds: the Gram and vertex bounds of the 16 + 4 families |

The profiler's cumulative times (wall under the profiler, 1,453 s in all) give the same picture: word_inputs 1,086 s
(75 %), of which dense012 504 s (35 %), che.lie 394 s (27 %) and cov2 + tocov 185 s (13 %); algebra 249 s (17 %);
family_bounds 72 s (5 %). At the bottom, 1.65 million TMK multiplications (tmk.py `__mul__`, 464 s cumulative),
15,000 TMK einsums (400 s) and 6.3 million reshapes. Every one of these is per word: the same operations repeated for
780 words, most of which are mirror images of one another (§2).

So the cost is in the words, and in particular in the 780 Lie brackets and their three derivative tensors. That is what
§2 attacks. The Gram bounds and the recovery are per cell and were left alone.
