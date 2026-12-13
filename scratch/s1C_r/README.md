# s1C_r — reference run (layout B, M = 184, fixed N1), paused 2026-12-13

Paused on the author's instruction at the weekly usage limit. The solver was stopped after its checkpoint
following **column 23/30** (Q1). This is the whole run directory (config, log, checkpoint s1C.ckpt) plus the solver
binary/source that ran it, as one tar in 22 parts.

- tar: 2105815040 bytes, md5 e09292385bd68925326107edcc7f77a0; parts.sha256 checks each part; LISTING.txt is `tar -tv`.
- Restore: `cat s1C_r.tar.part* > s1C_r.tar && md5sum s1C_r.tar` (compare tar.md5), then
  `tar -xf s1C_r.tar -C <scratch>/bsolv` and restart the solver in s1C_r/ with s1C.cfg; it resumes from s1C.ckpt.
- Paused-state index on the paper branch: research/warp-drive/paper/reader/pipeline/paused-2026-12-13/README.md.
