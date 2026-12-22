
## G0p.6 Files (under `/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad/g0p/`)

- `P-GRD13.md` (md5 f1467bc9): the section as read, from 3b2784e4.
- `patchL.py` builds `levelL_tail.py` from `g0o/levelO_tail.py` and `levelL_mid.py` from `g0n/levelU_mid.py`. After it
  come the C_S scaling line (`G0P_CSS`) and `patchL2.py`, which adds two switches that isolate the new face searches
  (`G0P_REOM`, `G0P_CSNEW`), with their defaults unchanged. `levelL.py` = `g0l/levelZ_head.py` + `levelL_mid.py` +
  `levelL_tail.py`.
- Switches (default on): `G0P_L` (all of P-GRD13), `G0P_U1`, `G0P_U0`, `G0P_UM`, `G0P_RHO`, `G0P_REOM`, `G0P_CSNEW`;
  scalings `G0P_U1S` (𝔲₁), `G0P_CSS` (C_S), `G0I_C1S` (C₁).
- `runL.sh SEED N U* VARIANT` runs one case at nice 19. Variants: `v0`, `main`, `nou1`, `nou0`, `noum`, `norho`, `c1o`,
  `cso`, `reo`, `u1x2`, `u1h`, `c1h`, `csh`, `sbr`, `thx`, `sb6`.
- `schedL.sh` with `jobsL.txt` (58 jobs), then `schedL2.sh` with `jobsL2.txt` (20 jobs), two at a time.
- `ruleL.py TAG [REFTAG]` prints the tables; the records are `levelV_s<seed>_<N>_<u*>_<tag>.json`, the logs `p_*.log`.
