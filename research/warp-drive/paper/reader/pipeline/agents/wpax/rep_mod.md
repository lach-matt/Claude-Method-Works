## 5. The module

`S/wpax/code/axmod.py` (md5 **995444fe66510aab0f526104f014d42d**), function `A`, run by the store's own `wpd.py addq`
(1477e3e6). It reads only the store (the chunk, the level plans, the chunk's `cpl` and `cpf` sidecars and its own parent
sidecars) and one file of its own, `axmem.py` (md5 5c565352f0acfdf3010c01c14e66f4e5), which it pins. It computes no jets:
`bg` and `jets` are not used.

For each cell it writes, each as `Q_raw` (from this chunk's inputs) and `Q` = min(`Q_raw`, the parent's `Q`):
- `Mp_m`, `Hp_m`, `Fp_m`, m = 0, 1, 2 (upper ends of ℳ′_m, ℋ′_m, ℱ′_m);
- `A_j_jp`, 1 ≤ j ≤ 3, 0 ≤ jp ≤ j (𝒜^Ξ_(j jp); the six with jp < j are what WPF reads, the diagonal is for plain α);
- `Maleph` (ℳ^ℵ);
- `ax_cpu`, `ax_level`, and addq's own `id` and `meta`.
WPF's reading: ℳ^ℵ := `Maleph`, 𝒜^Ξ_(ij′) := `A_i_j′`, and a_C^ℵ := |C|·`Maleph` (lem:tl5-hfaleph-level).

**Environment.** `WPAX_RUN` (the store, equal to addq's RUN) and `WPAX_NAME` (equal to addq's NAME) are required;
`WPAX_CPL` (default `cpl`) and `WPAX_CPF` (default `cpf`) name the input sidecars; `WPAX_MEMCAP_MB` (default 2400).

**Refusals, all before any write** (at import, which wpd.py does before it rewrites config.json):
- either variable missing; `WPAX_NAME` not addq's NAME; `WPAX_RUN` not addq's RUN; the function not `A`;
- `WPAX_NAME` equal to an input name;
- an input name not registered in config.json, or registered with a module md5 not in `_accepted()` (cplmod 2d86d7dd
  and 2367c21d for `cpl`; cpfmod 58dc59e4 for `cpf`);
- any complete chunk whose input sidecar is missing or damaged (sha256), or whose meta does not name the input, the run's
  background and the chunk's sha256, or whose module md5 is not the one config.json registers, or whose ids differ, or
  (cpf) whose `cpf_mmax` is below 2, or that lacks any of `M_0..2`, `H_0..2`, `FD_0..2`, `FY_0..2`.
At each chunk `A` binds the inputs again, and binds the parent's own sidecar (this NAME, this module's md5, the run's
background, the parent chunk's current sha256) before it intersects; otherwise it stops (exit 1) and writes nothing for
that chunk. The memory guard stops the process with exit 86 above `WPAX_MEMCAP_MB`.

**One place to carry a fix over.** The module reuses no part of WP-CPF's code (neither its vertex bound nor its point
route); it reads cpfmod's stored results. If R-WP-CPF's review changes cpfmod, or a reader changes cplmod, the new md5 is
added in `_accepted()` and nowhere else. The independent float `axfloat.py` does reuse WP-CPF's float `ffloat.py`
(37a6b204, pinned) for 𝔭_K, ℛ^D and ℛ^Y at points; it is not the enclosure code, and §3.1 says what it adds.

**Run:**

    WPAX_RUN=<store> WPAX_NAME=ax [WPAX_CPL=cpl] [WPAX_CPF=cpf] python3 <store's wpd.py> addq <store> ax S/wpax/code/axmod.py A
    python3 S/wpax/code/axcheck.py <store> ax 995444fe66510aab0f526104f014d42d cpl cpf
    python3 <store's wpd.py> verify <store>

The checker (`axcheck.py`, md5 6814004274b6fd303ea334a0c1147e90) works in exact rationals. For every complete chunk it
checks binding (config.json registers NAME with the md5; meta; ids; chunk sha256), the inputs' binding (including the md5
config.json registers for them), outwardness (`Mp_m`² ≥ 7`M_m`², `Hp_m` ≥ `H_m`, `Fp_m`² ≥ `FD_m`² + `FY_m`²,
`Maleph` ≥ `M_0`, and every `A_j_jp_raw` ≥ the recursion evaluated exactly on the written primes), Q = min(raw, parent)
exactly, isotony and finiteness. It exits 1 on any problem.

**Tests** (computed; `S/wpax/axtest.sh`, log `S/wpax/logs/axtest.log`). Every store is a copy made in S/wpax/pilot.
s1xf, s1f and s2f are copies of WP-CPF's test copies (S/wpcpf/pilot/{s1x, s1, s2}, themselves copies of
S/rwpcpl/fixrun/pilot/s1x and S/wpd/pilot/{s1, s2}), taken because they already carry cpfmod 58dc59e4's `cpf` sidecars at
m ≤ 2 (and, on s1x, R-WP-CPL's `cpl` by cplmod 2367c21d); tB2 and s2 are copies of S/wpd/pilot/{tB2, s2}. Inputs missing on
a copy were made here with cplmod 2d86d7dd (the long run's) and cpfmod 58dc59e4, through the store-like wpd.py.

| store (cells) | inputs made here | cplcheck | cpfcheck | `ax` addq | axcheck | wpd verify | resume |
|---|---|---|---|---|---|---|---|
| tB2 (2; production ĝ, prodbg) | cpl 29.6 CPU-s, 203 MB; cpf 43.3 CPU-s, 409 MB | 0 problems | 0 problems | 1 chunk, 0.1 CPU-s, 52 MB | 0 problems | 0 problems | 0 chunks |
| s2f (16) | cpl 76.9 CPU-s, 648 MB | 0 problems | 0 problems | 1 chunk, 1.0 CPU-s, 51 MB | 0 problems | 0 problems | 0 chunks |
| s1f (8, 2 chunks) | cpl 68.2 CPU-s, 405 MB | 0 problems | 0 problems | 2 chunks, 1.0 CPU-s, 51 MB | 0 problems | 0 problems | 0 chunks |
| s1xf (16, levels 0 and 1) | none (R-WP-CPL's cpl by 2367c21d, WP-CPF's cpf) | 0 problems | 0 problems | 3 chunks, 1.0 CPU-s, 52 MB | 0 problems | fails (below) | 0 chunks |

All computed, 2026-12-12 12:10–13:36 UTC. On s1xf, the only copy with a refined level, `ax` intersected every level-1
child with its level-0 parent: the checker confirms Q = min(raw, parent) and isotony there, and the parent's values are
much wider (𝒜^Ξ_30 = 44,609 on the level-0 cell against 3,516 to 803 on its level-1 children). wpd verify stops on that
copy with `KeyError: 'nchunk'` before it reaches any extra: its level-1 plan was made by hand for R-WP-CPL's test and has
no `nchunk` entry. That is the fixture, not the module; WP-CPF verified only s1, s2 and tB2 for the same reason. The
refinement path is covered by axcheck and by the selftest's store test (§7), which builds its controls on this copy.

**Refusals** (`axtest.sh refuse`, all computed): eleven cases, each rc 1 with the reason printed, and the store's files
byte-identical before and after (md5 of every file):

| case | message |
|---|---|
| no environment | set WPAX_RUN to the store and WPAX_NAME to the addq NAME |
| WPAX_NAME ≠ addq's NAME | WPAX_NAME=other but addq is adding ax |
| WPAX_RUN ≠ addq's RUN | WPAX_RUN=… but addq is adding to … |
| WPAX_NAME = an input name | WPAX_NAME must differ from the input names |
| input name not registered | the store has no cpf extra nope of an accepted md5 (None) |
| `cpl` input written by cpfmod | the store has no cpl extra cpf of an accepted md5 (58dc59e4…) |
| `cpf` input written by cplmod | the store has no cpf extra cplc of an accepted md5 (2367c21d…) |
| `cpf` input with cpf_mmax 0 | … c00234.cpf0.npz is not bound to this chunk and an accepted module (cpf_mmax < 2; no FD_2; …) |
| function B | the function is A, not B |
| a damaged input sidecar (sha256 overwritten, s1xd) | cpf sidecar … L01/c00000.cpf.npz missing or damaged (run the cpf addq first) |
| a store without inputs (s2) | the store has no cpl extra cpl of an accepted md5 (None) |
