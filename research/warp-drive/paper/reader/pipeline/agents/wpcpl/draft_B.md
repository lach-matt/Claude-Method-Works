## 5. The modules and how to run them

cplmod.py exposes two addq functions with WP-D's interface FUNC(bg, boxes, elems, jets):

| function | writes, per cell (each as Q_raw and as Q = child ∩ parent) | CPU-s per cell (computed) | VmHWM |
|---|---|---|---|
| couplings | H_m, M_m, M_m_p, M_m_m, M_m_par for m ≤ 3; sqcO3, T_lo, lamM_lo, Krec0 | 3.8–6.7 provisional (batch 8 of WP-D's chunk); 11.7 production (tB2, 2 cells) | 640 MB provisional, 203 MB production |
| bulk | B_k_l_<case> (10 per case), Eo_0/2/3_<case>, Ei_1/2/3_<case>; the same four scalars | 0.2–0.5 provisional; 0.8 production | 200 MB |

Both functions also write cpl_cpu (CPU-s per cell), cpl_mmax and cpl_level. Lower ends are T_lo, lamM_lo, Eo_* and Ei_*; every other quantity is an upper end.

**Running them.** Run the commands in this order. The store's levels must be walked from 0 upward, as addq does, so that each parent's sidecar exists before its children are written.

    export WPCPL_RUN=/path/to/RUN
    WPCPL_NAME=cplc python3 wpd.py addq $WPCPL_RUN cplc /path/to/wpcpl/code/cplmod.py couplings
    WPCPL_NAME=cplb python3 wpd.py addq $WPCPL_RUN cplb /path/to/wpcpl/code/cplmod.py bulk

- WPCPL_RUN must be the same RUN that addq is given.
- WPCPL_NAME must be the addq NAME. The module checks that the name is registered in config.json.
- The module refuses to run without both variables, rather than write unintersected values under an intersected name.
- Optional: WPCPL_MMAX (default 3) and WPCPL_BATCH (default 8).
- The run's own K is used (TK.set_order(cfg['K'])). The jet order is N = 4, which is what was validated. The jets kept by the run (keep_jets) are not used: cpl.py takes its own jets, on the padded boxes, re-parametrised by ρ.
- Resuming works as addq does: chunks already carrying the sidecar are skipped.
- The cases are cfg['cases'] in a provisional run and cfg['case'] in a production run.

**The parent of a cell** is found from the run's level files: levels/Lxx.npz holds box, elem, parent, plev and chunk. Early stores have no plev; there the parent is taken at L − 1, as in the s1 pilot. The parent's value is read from the parent chunk's sidecar of the same NAME, after that sidecar's sha256 has been checked. A cell or batch that raises is halved; a single failing cell gets +∞ for upper ends and 0 for lower ends, as WP-D does.

**Binding.** wpd.py addq records cplmod.py's md5 in config.json and refuses a module with a different md5. It binds each sidecar to its chunk's sha256 and ids, and wpd.py verify checks that every registered extra is present and bound. cplmod.py also pins the md5 of cpl.py and of every engine file it imports (PIN, checked at import), so the md5 addq records fixes the whole computation.

**Tested on copies (computed):**

| store (copy in S/wpcpl/pilot/) | mode | cells | result |
|---|---|---|---|
| s1x = s1 plus a fabricated level 1 (mkfix.py: the 8 grid bisections of cell 936, no letters; a test fixture, not a WP-D store) | prov, seed 1 | 8 at level 0 (c00234, c00494) + 8 at level 1 | both functions rc 0, no failed cell; isotony and binding checked by the selftest |
| s2 | prov, seed 2 | 16 (c00187) | both rc 0, no failed cell |
| tB2 | prod (1, D_A), element (2, 1), production ĝ through prodbg's dispatcher | 2 (c00100) | both rc 0, no failed cell |
| mock (WP-D's) | prov mock, cells of half-width 1/4 and 1/8 | 72 | every cell +∞ / 0. WP-D's own jet routine (cells.t_of_u_jet) raises at those widths; WP-D's real stores start at 1/16 |
