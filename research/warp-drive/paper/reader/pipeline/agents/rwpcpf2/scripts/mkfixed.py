"""R-WP-CPF: the fixed copy of WP-CPF.md (from the repository's 4a4908c4) by exact replacements; each old string must
occur exactly once.  usage: mkfixed.py IN OUT"""
import sys, hashlib
src = open(sys.argv[1], encoding='utf-8').read()
assert hashlib.md5(src.encode()).hexdigest().startswith('4a4908c4'), 'not the reviewed report'
T = '[R-WP-CPF]'
E = [
# header
("work is in S/wpcpf (S = the scratchpad, path in §10). Nothing was written in the repository or in another agent's\ndirectory.",
 "work is in S/wpcpf (S = the scratchpad, path in §10). " + T + " The report was also written into notes/reports/WP-CPF.md\n"
 "(WP-CPF's NOTES.md, 10:46Z; uncommitted by WP-CPF, against its brief); nothing else was written in the repository or in\n"
 "another agent's directory.\n\n" + T + " This is R-WP-CPF's fixed copy (review: S/reader/reviews/R-WP-CPF.md). Every change is marked " + T + ";\n"
 "the enclosures, the proofs and the module are unchanged."),
# l.25
("WPE should read `F_m_k`. The reduced form of (c) is never smaller,",
 "WPE should read `F_m_k`. The reduced form of (c) is never smaller (" + T + " for the true values, by (c); for the stored\n"
 "enclosures an observation, 0.115–0.80 over 864 pairs, so WPE may take the per-cell minimum of the two),"),
# l.46-48
("- **Near v = ½**, ℱ_(0,0) needs a half-width of 2^-9.4 to 2^-9.5, and the width is driven by σ alone. That is one or two\n"
 "  σ-halvings beyond p1A's maxlev 5 (about 2^-8.3 in σ), in the strip v < 0.6 (3.3 % of the σ range), and one halving\n"
 "  for v ∈ [0.6, 0.8).",
 "- **Near v = ½**, ℱ_(0,0) needs a half-width of 2^-9.4 to 2^-9.5 on cubes. " + T + " It is not driven by σ alone at the\n"
 "  store's leaf shapes: at p1A's maxlev-5 leaf (2^-7.43, 2^-8.27, 2^-9) it needs two σ-halvings (to about 2^-10.3; one\n"
 "  leaves 0.315 % at the loosest x measured), and on a leaf coarser than level 5 in t splitting σ alone stalls at about\n"
 "  1.3 %, so t must be halved too (FLOAT; R-WP-CPF M1). The strip is v < 0.6 (3.3 % of the σ range), with one σ-halving\n"
 "  for v ∈ [0.6, 0.8) on the same condition."),
# l.51-52
("At the\n  pilots' level 0 (2^-4) they are 26 to 134 times the value,",
 "At the\n  pilots' level 0 (2^-4) they are 26 to 134 times the centre value (" + T + " 5.3 to 112 times the largest sampled value),"),
# l.54
("The budget **can** be met at an affordable width on the store's own leaves plus a σ refinement of a thin strip.",
 "The budget **can** be met at an affordable width on the store's own leaves plus a refinement of a thin strip " + T + " if\n"
 "the store's leaves in the strip reach level 5 in t (then two σ-halvings suffice); where they do not, the refinement must\n"
 "halve t as well. Whether p1A's do is not known."),
# l.66-67
("Memory is at most 1.46 GB (m ≤ 2, batch 8). The sidecars add about 22.5 KB per 32-cell chunk at m ≤ 2: 2.0 MB for p1A's\nlevel 0.",
 "Memory is at most 1.46 GB (m ≤ 2, batch 8) " + T + " on the provisional background and tB2; it was not measured on p1A's\n"
 "production background (estimated 1.0–1.3 GB at m ≤ 3, batch 1). The sidecars add about 22.2 KB per 32-cell chunk at\n"
 "m ≤ 2: 2.1 MB for p1A's level 0 (96 chunks), about 2.7 MB at m ≤ 3."),
# l.69-71
("It refuses before any write, binds every\nparent value it intersects with, and passes `wpd.py verify` and its own checker on the pilots s1, s2, s1x and tB2\n(production), all copies in S/wpcpf.",
 "It refuses at import, before any write, everything\n"
 "but the run-time checks " + T + " (a parent sidecar missing or not bound, the structural checks, memguard's exit 86), which come\n"
 "after addq has registered NAME, so that a store so refused does not pass verify until the addq completes. It binds every\n"
 "parent value it intersects with, and passes its own checker on the pilots s1, s2, s1x and tB2 (production) and `wpd.py\n"
 "verify` on s1, s2, tB2 and tB2b (" + T + " s1x's level-1 fixture lacks `nchunk`, so verify cannot read it), all copies in S/wpcpf."),
# P-F7 selftest
("with it dropped the bound is 1.0 and fails.",
 "with it dropped the bound is 1.0 and fails. " + T + " This control does not kill R-WP-CPL M1's own wrong\n"
 "radius, which gives 1.693 on this member and passes; the fixed selftest (R-WP-CPF code_fix/cpfself.py) adds `gram2`, M1's\n"
 "model (true 1.309017), where the old radius gives 1.25 and is rejected."),
# P-F7b selftest
("with hi dropped, or with the centre in place of the vertices, it falls below.",
 "with hi dropped, or with the centre in place of the vertices, it falls below. " + T + " The member has rad = 0, so\n"
 "a bound that left the remainder out would pass; the fixed selftest adds `vertex2` (rad 0.05: bound 1.812311 against a\n"
 "sampled 1.809017, 1.762311 without the radius, rejected)."),
# l.337-338
("Near v = ½ the σ direction drives the width. Refining σ alone does what refining all three does, and refining t or x\nalone does nothing.",
 "Near v = ½ the σ direction drives the width of a 2^-10 cube at this point. Refining σ alone does what refining all\n"
 "three does, and refining t or x alone does nothing. " + T + " This is one x, and a mild one. At the store's leaf shapes\n"
 "and the loosest x measured, (0.7442, −0.984375, −0.047), t matters: with t at 2^-7 refining σ stops at 0.25 % for F_0_0;\n"
 "at the maxlev-5 shape (2^-7.43, ·, 2^-9) σ at 2^-9.27 gives 0.315 % and 2^-10.27 gives 0.127 %; at the level-4 shape\n"
 "(2^-6.43, ·, 2^-8) σ at 2^-10.27 and 2^-12 gives 1.29 % and 1.30 % (R-WP-CPF M1)."),
# l.506
("- **in σ only**: near v = ½ the width is driven by σ.",
 "- **in σ only**: near v = ½ the width of a 2^-10 cube at x = −0.5 is driven by σ (" + T + " not at the store's leaf shapes\n"
 "  at every x: see the refinement rule below)."),
# l.515-519
("There F_0_0 carries about 1 % (interpolated, computed), against the 0.2–0.23 % the budget allows. The rule of thumb\n(estimated):\n"
 "- in the strip v < 0.6 (σ < −0.933, 3.3 % of the σ range), ℱ_(0,0) needs about 2^-9.5 in σ: one more σ halving below\n"
 "  maxlev 5, or two to be safe, wherever the store's rule has not already gone there;",
 "There F_0_0 carries about 1 % (interpolated, computed; " + T + " 1.025 % measured at x = −0.047), against the 0.2–0.23 %\n"
 "the budget allows. The rule of thumb (estimated):\n"
 "- in the strip v < 0.6 (σ < −0.933, 3.3 % of the σ range), ℱ_(0,0) needs " + T + " two σ-halvings below a maxlev-5 leaf\n"
 "  (2^-10.3: 0.127 % at the loosest x measured; one halving leaves 0.315 %), and on a leaf coarser than level 5 in t it\n"
 "  needs t halved to about 2^-7.4 as well, since splitting σ alone stalls at 1.3 % there (FLOAT);"),
# l.528-530
("split a leaf in σ into 2^j sub-boxes and take the largest\nsub-box upper end.",
 "split a leaf in σ into 2^j sub-boxes (" + T + " and in t where the\n"
 "leaf's t is coarser than about 2^-7.4) and take the largest sub-box upper end."),
# l.622-624
("takes about 11.7 KB plus 336 B per cell: 12,812 B for 4 cells, 14,156\n"
 "for 8, 16,844 for 16 and 12,268 for 2 (measured). A 32-cell chunk is therefore about 22.5 KB, and p1A's level 0 (90\n"
 "chunks) about 2.0 MB (estimated from that rule).",
 "takes about 11.5 KB plus 336 B per cell (" + T + " least-squares fit 11,468 B +\n"
 "336 B per cell): 12,812 B for 4 cells, 14,156 for 8, 16,844 for 16 and 12,268 for 2 (measured). A 32-cell chunk is\n"
 "therefore about 22.2 KB, and p1A's level 0 (96 chunks) about 2.1 MB (estimated from that rule)."),
# l.630
("At its basis of 100 x-cells per sub-box, the uniform covers are 3.7 × 10^7, 1.1 × 10^8 and 3.6 × 10^8 cells.",
 "At its basis of 100 x-cells per sub-box, the uniform covers are 3.7 × 10^7, 1.1 × 10^8 and 3.6 × 10^8 cells\n"
 "  (" + T + " an isotropic cover has 256 x-cells at 2^-8 and 1,024 at 2^-10, so these are lower bounds)."),
# l.638-640
("At the\n  maxlev-5 leaves of p1A (about 2^-8), m ≤ 2 is what is needed, at 23 CPU-s per leaf in production.",
 "At the\n  maxlev-5 leaves of p1A (about 2^-8), m ≤ 2 is what is needed, at 23 CPU-s per leaf in production. " + T + " WPE §6\n"
 "  needs m = 0..3, so a store WPE will read needs m ≤ 3: 155.4 CPU-s per cell, level 0 alone 2,880 × 155.4 ≈ 124 CPU-h,\n"
 "  and every cell of every level is computed, interior cells included."),
# l.641-642
("Two σ-halvings inside the\n  module (4 sub-boxes per leaf, m = 0) cost 4 × 1.73 ≈ 7 CPU-s provisional per leaf there.",
 "Two σ-halvings inside the\n  module (4 sub-boxes per leaf, m = 0) cost 4 × 1.73 ≈ 7 CPU-s provisional per leaf there " + T + " on maxlev-5 leaves;\n"
 "  on leaves coarser in t, t must be split too (more sub-boxes)."),
# l.668-669
("**Which setting.** Keep FINE = MMAX (the default).",
 "**Which setting.** " + T + " For a store WPE will read: `WPCPF_MMAX=3 WPCPF_FINE=3 WPCPF_BATCH=1`. WPE §6 needs `F_m_k` for\n"
 "m = 0..3, and adding m = 3 later needs a second NAME and a second full pass (the module refuses a resume under other\n"
 "settings). Keep FINE = MMAX."),
("§4.2 overrules that: at a 2^-4 cell the m ≥ 1 enclosures are 26 to 134 times the value,",
 "§4.2 overrules that: at a 2^-4 cell the m ≥ 1 enclosures are 26 to 134 times the centre value (" + T + " 5.3 to 112\n"
 "times the largest sampled value),"),
# l.676-677
("leaves no partial sidecar, and running it again resumes where it stopped.",
 "leaves no partial sidecar, and running it again resumes where it stopped. " + T + " A chunk killed part-way keeps nothing:\n"
 "  at MMAX = 3 a 32-cell chunk is about 4,970 CPU-s, 1.4 h of wall time on an idle core and up to 9 h at nice 19 under\n"
 "  load, so each pass needs a timeout longer than that or it never makes progress."),
# l.678
("- addq rewrites config.json once, at the start, to register NAME.",
 "- addq rewrites config.json once, at the start, to register NAME. " + T + " From then on verify reports every chunk\n"
 "  without the NAME's sidecar, and `wpd_run.sh finish` refuses to pack until the addq has covered every chunk."),
# l.686
("Memory: 1.46 GB at m ≤ 2 (batch 8), under 1 GB at m = 3 (batch 1).",
 "Memory: 1.46 GB at m ≤ 2 (batch 8), under 1 GB at m = 3 (batch 1) (" + T + " provisional and tB2;\n"
 "  not measured on p1A's background)."),
# l.735
("WPE §5.3 makes m = 3 the least needed of the four.",
 "WPE §5.3 makes m = 3 the least needed of the four (" + T + " but WPE §6 needs an upper end for it: MMAX = 3 on a\n"
 "     store WPE will read)."),
# l.746
("with 10 of 90 chunks of jets done,", "with 10 of 96 chunks of jets done (" + T + " 96, not 90; 31 at 11:10 UTC),"),
# l.747-751 (9.7)
("It is not written. It needs one more environment setting and the same selftest controls",
 "It is not written. " + T + " It must split t as well where the leaf's t is coarser than about 2^-7.4\n"
 "   (R-WP-CPF M1), round the sub-box endpoints outward so that they cover the leaf, carry its setting in the sidecars\n"
 "   and refuse a resume under another, and as a new module md5 it needs a new NAME. It needs one more environment setting\n"
 "   and the same selftest controls"),
# l.758-760
("scratchpad. Nothing was written in the\nrepository or in another agent's directory.",
 "scratchpad. " + T + " The report was\n"
 "also written into notes/reports/WP-CPF.md (see the header); nothing else was written in the repository or in another\n"
 "agent's directory."),
# §8 table
("| drop the off-diagonal radius | 1.000000 < 1.25, rejected |",
 "| drop the off-diagonal radius | 1.000000 < 1.25, rejected (" + T + " M1's diagonal-only radius gives 1.693 and passes; `gram2` added) |"),
("| drop the degree ≥ 2 part; use the centre for the vertices | 1.512311 and 1.250000, both below the maximum, rejected |",
 "| drop the degree ≥ 2 part; use the centre for the vertices | 1.512311 and 1.250000, both below the maximum, rejected (" + T + " rad = 0 in the member; `vertex2` added) |"),
]
out = src
for old, new in E:
    n = out.count(old)
    assert n == 1, (n, old[:80])
    out = out.replace(old, new)
open(sys.argv[2], 'w', encoding='utf-8').write(out)
print('%d replacements; %d -> %d lines' % (len(E), src.count('\n'), out.count('\n')))
