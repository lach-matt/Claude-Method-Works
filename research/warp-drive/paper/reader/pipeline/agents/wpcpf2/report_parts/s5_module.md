## 5. The module cpfmod2.py

`S/wpcpf2/code/cpfmod2.py`, function `F`, run by the store's `wpd.py addq RUN NAME cpfmod2.py F` under either wpd.py
(1477e3e6 or c0bb1c5a). It writes the same 24 names per m as cpfmod: F_m_{p,m,par,0}, FD_m and FY_m (= F_m_0), each
twice. `Q_raw` is the cell's own outward upper end. `Q = min(Q_raw, Q of the parent)`, the parent's value read from the
parent chunk's sidecar of the same NAME, which must be bound (WPE-K Lemma 3). The bounds are those of cpfq.py (§2) and,
on a split leaf, those of cpfsplit.py (§4).

**Settings** (environment). All but BATCH and MEMCAP are recorded in every sidecar, and a resume under other values is
refused:

| variable | values | meaning |
|---|---|---|
| `WPCPF_RUN`, `WPCPF_NAME` | required | the store and the NAME given to addq |
| `WPCPF_MMAX` | 0..3 (default 3) | the largest m on a leaf |
| `WPCPF_IMAX` | −1..MMAX (default MMAX) | the largest m on an interior cell; above it Q_raw = +∞ |
| `WPCPF_SPLIT` | `none` (default) or `aS,aT,MS,MAXSUB[,VMAX[,aX]]` | the split of §4 on leaves whose lower σ end lies at v < VMAX (default: every leaf), for m ≤ MS; aX (default −1, no x cut) cuts x on the leaves that touch the axis x = ±1 |
| `WPCPF_BATCH` | default 8, capped by CAP = {0: 8, 1: 1, 2: 1, 3: 1} | cells per batch at each m |
| `WPCPF_MEMCAP_MB` | default 2400 | memguard: exit 86 above it |

**Why CAP is {0: 8, 1: 1, 2: 1, 3: 1}.** The frozen `cpf.family_bounds`, which the module still calls at m ≥ 1, costs
more per cell in a batch of two than alone (§1: 33.4 against 13.8 CPU-s per cell at m ≤ 3, 4.09 against 1.38 at m ≤ 2,
computed), so m ≥ 1 is run one cell at a time. At m = 0 batching pays (rec is shared), and 8 is the batch the selftest
and split measurements used. The cap is a cost choice only: batching does not change a bound (§2.4), and the values
at batch 1 and batch 2 agree to 2.1 × 10⁻¹⁵ relative (computed).

**PIN, binding, memguard.** At import cpfmod2 checks the md5 of the 25 files its computation reads (cpfq, cpfsplit, cpf,
cpfp, cpl, memguard, elements, elemfile, phic, prodbg, g0's jets and sources and its two tables, ref's two final3 tables,
and the nine eng/ modules) and refuses if any differs. Each sidecar records NAME, the module's md5, the background, its
chunk's sha256 and the eight settings, and a parent's value is used only from a sidecar that matches in all twelve (the
selftest's `bind` alters each in turn and each is refused). memguard starts at import and exits 86 above
WPCPF_MEMCAP_MB. The refusals are listed under m5 below and tested by `refuse` (§6.1).

`WPCPF_FINE`, cpfmod's setting, is refused, so that a command line written for cpfmod cannot run this module by
mistake.

A cell is **interior** when it is the parent of a cell of the store's level plans as they stand when its chunk is
processed. This is the same rule as wpd.py's `refined_marks`, which `verify` and the `k3at` reader use to pick the
cover's leaves. Every other cell is a leaf. Refinement only adds cells, so a cell classified as interior stays interior.
A leaf may later become interior; it has then been computed in full, which costs time but is not wrong.

**Recorded per cell** besides the 24 × (MMAX + 1) values:
- `cpf_cpu`;
- the eight settings: `cpf_mmax`, `cpf_imax`, `cpf_split_aS`, `cpf_split_aT`, `cpf_split_m`, `cpf_split_max`,
  `cpf_split_vmax`, `cpf_split_aX`. With no split the last six are (0, 0, −1, 1, 0, −1);
- `cpf_mhere`, the m computed here;
- `cpf_interior`, `cpf_level`;
- `cpf_ns`, `cpf_nt`, `cpf_nx`, the split counts used (1, 1, 1 on a cell that is not split);
- `cpf_wpd`, the first 12 hex digits of the md5 of the wpd.py that ran it, as an integer (exact in binary64).

**The findings of R-WP-CPF that this module answers:**
- **n8.** The docstring states what the module does now (IMAX, SPLIT, the leaves), and quotes no stale memory figure.
- **n9.**
  - `_settings_check` reads every complete sidecar of NAME in the store, and refuses unless each is bound to this module,
    this NAME, the background and its chunk's current bytes, and carries the eight settings.
  - `_engine_check` compares the store's code/ record with the files here and with every engine module already loaded
    by wpd.py.
  - It requires the wpd.py that runs the process (`sys.argv[0]` or `__main__`) to be the store's recorded wpd.py, or one
    of 1477e3e6 (WP-D) and c0bb1c5a (WP-L4's patch).
- **m5.** Every refusal that can be decided before addq registers NAME is now decided at import (`_precheck`), on the
  store as it stands:
  - the level plans (a level-0 cell with a parent, a parent outside the plans, in another element or not containing its
    child);
  - every complete chunk (a chunk spanning two elements, boxes that are not cells of its level);
  - every chunk still without a sidecar of NAME: its cells' parent chunks must be complete, so that their sidecars are
    written first in addq's level order;
  - every existing sidecar's binding and settings (n9).

  Left at run time, because they cannot be known at import:
  - memory (memguard, exit 86);
  - a store that changes while addq runs: a chunk or a level written after the import. The same checks are repeated
    when F runs, and they refuse there;
  - a cell whose computation raises: it is halved down to one cell, and a single failing cell is written as +∞.

  wpd.py's addq writes the registration in config.json between the import and the first chunk. That cannot be moved
  without editing wpd.py, which the brief forbids. After a run-time refusal the registration stays, and `verify` reports
  every chunk without the sidecar until a later pass completes it. Nothing is half-written: wpd.py writes each sidecar
  atomically.
- **m6.** The s1x fixture's level-1 plan lacked `nchunk`. On the copy in S/wpcpf2/pilot/s1x it was added (`nchunk = 1`,
  the one chunk the plan names) and the .sha256 renewed. The original is kept as res/s1x_L01_orig.npz. See §6.2 for what
  verify then says.
- **m9.** IMAX (§8).
