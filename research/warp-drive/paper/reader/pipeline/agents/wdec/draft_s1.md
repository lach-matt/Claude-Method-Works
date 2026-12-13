## 1. What was read, and how W was measured

Read: WPF.md §§1, 2.2–2.4, 4.1, 4.1a and S/wpf's code; PORT-B.md with R-PORT-B.md (M1, m1–m5) and S/portb (copied
to S/wdec/pb, md5-identical); levelM_dz.py (38c26247) at the lines WPF cites and at the choice code (rf_u/rfn_u, G0r,
G0w, the one first-order family, krec, LSUP, P23FREE); WPH.md §§1.3–1.5, 4.7; PREFLIGHT 70–90; chapter 87
(134adfed) at 5623 (𝔤₁), 7913 (lem:tl5-hff-zero, 𝔶₀^h ∈ (0, μ⁻²]), 8952 (lem:tl5-hfa-zero, 𝔲₀), 9151 and 9189
(lem:tl5-hfj-forms, lem:tl5-hfj-face), 9962 (lem:tl5-hfxi-thresholds; (c) at 9989, (i) at 9998–10005), 10296
(lem:tl5-hfxi-choices), 11141 (lem:tl5-hfomega-zero); R-WPF's code fix (S/rwpf/code_fix).

W is the coefficient of 𝔜 in 𝔰_*^ℵ[𝔜]: W = sup over D^κ of μ⁻² e^(φ/2) E, E = (1 − 𝔵^ψ_q)⁻¹ max(𝔤₁C_S^h, C_S^f, C₁,
𝔨_rec), in the record's normalisation (C_(E,0)(𝔶) in, as WPF's revision of 2026-12-11 has it). All W are log₁₀.

Every proved number below comes from a copy of WPF's proved code (wpfrun.py and PORT-B's modules, S/wdec) with new
choices behind switches. With every switch at its old setting the copy reproduces WPF's W bit for bit
(11.928497971430184, the same four query levels of 512/624/736/848 cells), from a fresh build and from the cached
build. R-WPF's fix (the case's 𝔰_♭ in 𝔤₁, not 3·10⁻⁴) is applied in my copies of wdproved.build and wpfrun.py; at
(1, D_A) it changes nothing (𝔰_♭ = 3·10⁻⁴ there).

The evaluator end is the evaluator itself, rerun at (1, D_A) with WPF's settings and a dump patch (levelM_wdec.py =
levelM_wpf.py + mkpatch_wdec.py, ffc7df3e); its arrays equal WPF's dump array by array.
