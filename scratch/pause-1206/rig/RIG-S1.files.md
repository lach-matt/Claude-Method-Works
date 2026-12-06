
## RIG-S1.9 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/rig/`)

- Report: `RIG-S1.md` (this; copy at `scratchpad/reader/reports/RIG-S1.md`); notes as I went: `NOTES.md` (the interim note on the
  rotation proxy is its section "INTERIM NOTE").
- Engine and measurements: `lie5.py`, `lie5c.py`, `test_lie5.py`, `test_lie5c.py`, `lamexc.py`, `compare_lam.py` (→ `cmp_s1_sub2f.json`,
  `cmp_s2_sub2f.json`), `mexact.py`, `gres.py`, `zfields.py`, `xeps.py` (→ `xeps.out`), `chk_mex.py`, `chk_prep.py`.
- Lattices (resumable chunk files): `lamexc/`, `mexact/`, `gres/`, `gres2row/`; lattice grids `sub2f.npz`, `sub2x.npz`, `g2row.npz`;
  fields on G0w's grid `zf_s1_g0w.npz`, `zf_s2_g0w.npz`.
- The program: `mkS.py` (builds `levelS.py` from `levelG.py`, md5 ee03a96b, a byte copy of G0w's), `coupling_rec.py` (the recursion,
  isolated), `rigio.py`. Runners: `runL.sh` (G0w's runG.sh pointed at levelS), `runcase.sh` (variants per case), `qchain.sh`,
  `qchain2.sh`, `q2.sh`, `q3.sh`, `q4.sh`, `runlam.sh`, `plan.txt`. Records: `levelV_s{1,2}_4_{-2.0,-1.1}_vH_w5<variant>.json`, logs
  `g_*.log`, `runs.done`; tables `mktables.py` → `tables.md`, `table.py`, `sumS.py`; the saved choices `save_s*_*.npz` (and `_tilt`).
- Dense node sets: `mkgrid2.py` (→ `dA2/grid.npz`, `dS15/grid.npz`), `prep_nodes.py`, `dense.sh`; `dA2/` holds seed 1's per-node data.

To run what remains (each part under 100 minutes, resumable, one at a time; see `plan.txt`):

    ./dense.sh prep 2 ; ./dense.sh zf 2                      # dA2 for seed 2 (and RIG_DENSE=dS15 for D*, both seeds)
    ./dense.sh run S U MU node RIG_Z= RIG_ADM=1               # G0w's choices interpolated, the program's formulas
    ./dense.sh run S U MU allP RIG_LOAD=save_sS_U_MU_tilt.npz RIG_TILT=1 RIG_LAM='lamexc/sS_sub2*_c*.npz|sub2f.npz' \
        RIG_MEX='mexact/sS_sub2f_c*.npz|sub2f.npz' RIG_ZPT=1 RIG_THR=1 RIG_GRES='gres/sS_sub2x_c*.npz|sub2x.npz' RIG_ADM=1
