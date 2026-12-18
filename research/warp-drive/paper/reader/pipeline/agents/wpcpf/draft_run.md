## 7. Run instructions

The module is `S/wpcpf/code/cpfmod.py`, function `F`, called by the store's own `wpd.py addq` (md5 1477e3e6). It reads
nothing from the store but the chunk files, the level plans and its own earlier sidecars; it computes its own jets
(cpl.jets_rho, on the box padded by 2^-30 in x, re-parametrised by ρ), so the store's kept jets are not used.

    WPCPF_RUN=<store> WPCPF_NAME=cpf [WPCPF_MMAX=2] [WPCPF_FINE=2] [WPCPF_BATCH=8] \
        python3 <store's wpd.py> addq <store> cpf S/wpcpf/code/cpfmod.py F

| setting | adds | cost per cell (§6) |
|---|---|---|
| WPCPF_MMAX=2 (default), FINE=2 | `F_m_{p,m,par,0}`, `FD_m`, `FY_m` and their `_raw`, m ≤ 2, on every level | 10–15 CPU-s provisional; plus the production jets |
| WPCPF_MMAX=2, FINE=0 (recommended) | the same names; below level 0 only m = 0 is recomputed, m = 1, 2 are the parent's | level 0 as above; below it about 3 CPU-s |
| WPCPF_MMAX=3, FINE=0 | adds m = 3 (16 upper ends in all) at level 0 | about 100–170 CPU-s at level 0 |

Each sidecar also carries `cpf_cpu`, `cpf_mmax`, `cpf_fine`, `cpf_mhere`, `cpf_level`. `F_m_k` is the intersected value
WPE reads (child ∩ parent); `F_m_k_raw` is the cell's own enclosure.

When it is safe on a live store:
- addq handles complete chunks only and writes each sidecar atomically with its sha256; a process killed (memguard
  exit 86, timeout, signal) leaves no partial sidecar, and re-running resumes.
- addq rewrites config.json once, at the start (it registers NAME). wpd.py's `init` and `retol` also rewrite it, so do not
  run addq while either may run. The jets pass (`work`) does not write config.json.
- Levels are walked in order, so a child's parent sidecar exists when the child is processed, provided the parent
  chunk was complete when addq passed it. On a live store, chunks completed after an addq pass have no sidecar and
  `verify` reports them; run addq again after each level completes, or once at the end.
- Keep NAME, WPCPF_MMAX and WPCPF_FINE fixed for a store: the module refuses a resume under other settings, and refuses a
  parent sidecar that is not bound to this module and the parent chunk's current bytes.
- Never on S/wpdp/runs/p1A while the jets pass runs, by the brief; on a copy, or after the pass ends.
