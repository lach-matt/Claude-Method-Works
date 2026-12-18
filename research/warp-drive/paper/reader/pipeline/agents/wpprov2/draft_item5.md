## 5. Item 5 (m9): engine binding

**What a chunk records.** Each chunk's `meta` carries:
- `engine`: the md5s of every engine file, wpd.py included;
- `wpd_md5`;
- `gf_md5`, when WP-GF's hooks were installed.

These fields are the chunk's engine record. Every chunk of p1A has one, so `superseded.tsv` and `chunks.log` are used
only as a cross-check: `superseded.tsv` lists the 20 copies WP-GF moved aside (c00024–c00043, all 1477e3e6). The
p1A copy `S/wpprov2/p1Asnap` holds all 45 complete level-0 chunks there were at copy time (c00000–c00044, each `.npz`
equal to its `.sha256`), plus `levels/`, `config.json`, `chunks.log`, the gphi record of element (1,1) and
`superseded_gf/` (the 20 superseded copies and the tsv).

**The rule (`storeprov.py`, `ENGINE` per background; WP-PROV2 block above `VENDOR`).** On p1A's background a letters
chunk is accepted in exactly two ways.

The `gf` route:
- `meta.wpd_md5` is 15288c29 or 042da6c7 (WP-GF's hooks), and `gf_md5` is 1e5294a6.

The `v1-residue-free` route:
- `meta.wpd_md5` is 1477e3e6 (v1, before the fix), and
- the chunk is at level 0, and
- it is not a copy listed in `superseded.tsv` (matched by level, chunk and sha256), and
- every one of its cells has 0 residue neighbours in WP-GF's census `d5_residue.npz`. The census is vendored with its
  md5 (ab1e3bc7) pinned, and it is bound to p1A's level-0 plan by the plan's sha256 (4202f8bf…).

In both routes the chunk's `meta.engine` must equal the run's `config.engine`. Anything else is refused with kind
`engine`. The other records are bound too:
- Sidecars (cpl, cpf, ax), L4 and C_f records of the production store must carry `gf_md5` 1e5294a6.
- A gphi record is accepted with WP-GF's `gf` block (gffix 1e5294a6), or without it only for an element whose 𝒢^Φ
  cover has no residue cell in the census. That is element (1,1).
- A pilot background, named only explicitly, has no WP-GF analysis. Its engine is reported, not bound.

**Why these two routes.** WP-GF has two results here.
- §1.3 PROVES that every finite value v1 wrote is a valid bound, given TMK's soundness and `phi_jet`'s exact
  constants. The residue only loosens it.
- §4.3 computes that the fix changes nothing on a cell with no residue neighbour. On p1A's c00000, recomputed whole,
  41 of 41 stored arrays are bit for bit.

The rule accepts v1 where both hold: on residue-free level-0 cells, a v1 value is what the fixed engine writes. It
refuses v1 wherever only §1.3 holds. That covers residue cells, the copies WP-GF moved aside, and any level ≥ 1, where
a sub-box has no census and residue can appear on sub-boxes. This is the stricter of the two readings of "shows
sound". The looser one, §1.3 alone, would also serve a superseded copy. It is one entry in `ENGINE` if the owner
prefers it. On p1A as it stands the two readings serve the same chunks.

**Found on the p1A copy.** `storeprov.py check S/wpprov2/p1Asnap` (`logs/check_p1Asnap.json`). 0.19 CPU-s.
- The cover is complete over 2,880 level-0 leaves.
- Letters: 1,368 served, which is every cell of the 45 chunks held. The other 1,512 are `missing-leaf`, because they
  are not in the copy. The copy holds no sidecars, so cpl, cpf, ax and l4 are all `missing-leaf`.
- `engines`:
  - `L00 v1-residue-free wpd 1477e3e6`: 24 chunks, c00000–c00023;
  - `L00 gf wpd 15288c29 gf 1e5294a6`: 21 chunks, c00024–c00044.
- `engine_refusals` is empty.
- `engine_records`: gphi (1,1) is served with no `gf` block. Its element has no residue cell, so it needs none.

**What it found about chunks 0–23.**
- All 24 were written by v1 (wpd.py 1477e3e6) with no `gf_md5`, between 04:51 and 08:47Z on 2026-12-12. Their ids
  are 0–719, which is the whole of element (1,1): 23 chunks of 32 cells and c00023 with the last 8.
- WP-GF's census gives element (1,1) 0 residue cells of 720.
- None is listed in `superseded.tsv`, whose 20 rows are c00024–c00043.
- Every one's `meta.engine` equals `config.engine`.

So all 24 are accepted under the stricter reading, and WP-GF §4.3's whole-chunk recomputation of c00000 (41 of 41
arrays bit for bit) is the computed witness for that route. The chunks of element (1,2) now in the store (c00024–c00044)
are the gf rewrites. The v1 copies they replaced are refused wherever they appear (below). 1477e3e6 is therefore
accepted for exactly c00000–c00023 and for no other chunk.

**Damaged copies** (provider selftest §19, 90/90). Each damage is refused with kind `engine`:
- p1A's superseded v1 copy of c00024 put back with its own `.sha256` (24 residue cells; listed in `superseded.tsv`).
  R-WP-PROV's own `old-chunk` damage was *served* by the frozen provider.
- The same with `superseded.tsv` removed: the census alone refuses it.
- c00030 relabelled as written by 1477e3e6: element (1,2) has residue cells.
- c00030 by 15288c29 without `gf_md5`.
- c00005 whose engine record differs from the run's (one file, k3b.py).
- c00005 by a wpd.py outside the accepted set (acca2d4e, the pilot's).
- c00005 recording no wpd.py.
- A level-1 chunk by 1477e3e6.
- With the census not as pinned, every v1 chunk.
- A gphi record of element (1,2) written before the fix.
- A cpl sidecar and an L4 record without `gf_md5`.

Each refusal has a control that passes: the same level-1 chunk by 15288c29 with gffix is served; gffix chunks are
still served under a bad census; the (1,2) gphi record with WP-GF's block is served; the sidecar and L4 record with
`gf_md5` are served.
