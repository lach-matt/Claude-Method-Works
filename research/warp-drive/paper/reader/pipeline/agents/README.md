# pipeline/agents/: the code and small records of the scratchpad's agent workspaces

Staged by PRESERVE-2 on 2026-12-13 between 07:41 and 08:19:02 UTC from the session's scratchpad. That day the author
concluded the edition at its merged text and asked that all work, unfinished and proposed tasks included, be indexed and
placed in the repository in case it is revisited or expanded; their standing rule is that files are moved into the
repository so that they can be used for verification, never deleted. The scratchpad is lost when the container is
reclaimed, and another session cannot see it. This is the second preservation pass. The first, pipeline/ beside this
directory (04:43 to 05:01 UTC), staged the proved evaluation's code and configurations; nothing it holds is repeated
here.

Below, S is the scratchpad,
/tmp/claude-0/-home-user-Claude-Method-Works/36602a96-aefb-52fa-89f4-29a4ab038dc7/scratchpad, and P/ means
research/warp-drive/paper/reader/. Every file here was copied with cp -p, never moved, and its md5 checked equal to the
source's after the copy; every copy was checked against its source again at the end (no mismatch). MD5SUMS beside this
file lists every file of the tree (relative paths, this file included, MD5SUMS itself not); check it with
`md5sum -c MD5SUMS` from this directory.

## What the tree is

One subdirectory per scratchpad entry, agents/<entry>/..., with the relative paths inside the entry kept. The files at
the top level of S are in _top/ under their own names. What is here is what the repository could not already give back:
a file byte-identical to a tracked file, or whose exact version is in the branch's history, is left out and named in
EXCLUDED.tsv with the path or commit that holds it.

In all 10,845 files and 277,992,655 bytes, from 237 directory entries and 246 top-level files, with README.md, MD5SUMS,
INVENTORY.tsv, LARGE.tsv and EXCLUDED.tsv beside them. The scratchpad held 660 top-level entries and 17,853,713,690
bytes (the running entries measured by du and ls only); outside the running entries it held 106,275 files, and each of
them is in exactly one of three places: copied here (MD5SUMS), LARGE.tsv, or EXCLUDED.tsv.

P/.gitignore ignores directories named build/, and two entries hold one (build/, and rpcont/build/: 16 files, 337,591
bytes). The .gitignore in this directory re-includes them; without it a commit of this tree would leave them out and
`md5sum -c MD5SUMS` would fail on a fresh checkout.

## The rules, as applied

- Copied: every text file of at most 1 MB that no rule below excludes. That is code (.py, .sh, .c, .cpp, .h, .mjs,
  Makefile, .cfg), notes and reports (.md, .txt, .log, .diff, .patch), md5 lists, configurations and small results
  (.json, .jsonl, .tsv, .txt, .out, .dump and the like).
- Left out and recorded with the reason, in EXCLUDED.tsv:
  - DUP: byte-identical to a file tracked at HEAD 7acc5ad4 of branch ccr-af9edcf6-9a60sz, found by git blob id from
    `git ls-files -s` (never a scan of the tree); the reference is the tracked path. pipeline/ counts as tracked.
  - SNAPSHOT-IN-HISTORY: an earlier version of a repository file (a chapter, a crosswalk table, PAPER.md and the like)
    whose exact blob is in the branch's history; the reference gives the first commit that holds it, its date and its
    path. The clone is shallow from 2026-10-23, so an older version would not have been found and would have been copied
    as new.
  - DERIVED: __pycache__ and .pyc; compiled binaries, with their source named (rule/ or solver/ in the repository, or a
    source copied here); page images of render checks.
  - DUP-IN-TREE: identical to a file copied here under another entry; the reference is that copy's path in this tree.
    The copy kept is the one in the entry where the file appeared first (earliest change time), so a builder's file
    stays under the builder and its readers' copies point to it.
  - SYMLINK: a link, with its target; not followed.
  - RUNTIME: process id files.
  - EXTERNAL: three arXiv PDFs, each held twice; the text extracted from them is copied beside them.
  - RUNNING: reader/reports/WP-E2.md, being written by WP-E2 during this pass (39,492 bytes when last measured).
  - CAP-DEFERRED: not copied because of the cap (next section), with each file's md5.
- Left out and proposed on, in LARGE.tsv: every file over 1 MB and every .npz, .npy, .bin, .ckpt, .pkl, .pickle, store,
  element file or tar part, whatever its size.
- RUNNING-EXCLUDED, measured with du and ls only and not copied: S/wpe2 (WP-E2), S/wpdp (the jets pass p1A), S/bsolv
  (the reference rerun s1C_r), S/conclude and S/preview. Entries made after this pass's scan of 07:42 UTC, by the
  coordinator or by agents started since, are treated the same way: fullread, keepalive3.sh, pubaudit (PUB-REF and
  PUB-FRONT), regen.patch, site, site1 and site2. Their briefs are finished records and are copied
  (_top/brief_pubfront.txt, brief_pubref.txt, brief_rpubfront.txt, brief_site1.txt, brief_site2.txt). The keep-alive
  scripts write to standard output, which the coordinator's task captures outside S; none of that output was found in S.
  keepalive2.sh, not running at this pass, is copied as a script. S/preserve2 is this pass's own scratch. Anything made
  in S after 08:19:02 UTC is in none of the files here.
- _top/briefs.txt, the coordinator's brief log, is the log as it stood after its write of 08:18:36 UTC (277,332 bytes,
  md5 5295ed6f84f10f869bf9a334650fa5dc); the log grows as briefs are added.
- prov_p1A was checked against pipeline/prov first: 276 of its files are DUP (254 of pipeline/prov, 20 of pipeline/cpf,
  2 of pipeline/cplmod), 222 are identical to copies kept here under the builders that wrote them (wpprov, wpd, wpcpf,
  rwpax, rwpgf, rwpprov), 24 are symlinks and 194 are stores. Nothing in it is new, so it has no subdirectory here; its
  stores are in LARGE.tsv.

## The order and the cap

Copied in this order: (1) the entries the coordinator named first (rk3dec, rwpdn0, rwpprov2, wpf2, wpdn3, rwpf1, rwpi,
wpdn0, wpdn1, wpg1, wpprov2, rwpg1, rwpdn1, sdata, rsdata, sdn, rsdn, k3dec, wpi, wpf1, scopew, rscopew, pcont, rpcont,
wpdn2, prov_p1A); (2) S/reader; (3) every other entry, results and chapter trees apart; (4) results (.json, .jsonl,
.out, .dump, .done), the most recently changed entries first; (5) chapter-tree snapshots, the files under chapters/,
crosswalk/ or a research/warp-drive/ path inside an entry that history does not hold.

The tree may not exceed 300 MB. The copy stopped at 278,000,000 bytes to leave room for the index files beside it, and
1,003 files of 104,432,852 bytes were not copied. They are CAP-DEFERRED in EXCLUDED.tsv, each with its md5:
- 290 chapter-tree snapshots (69,981,508 bytes): working copies of chapters and crosswalk tables in agents' assembly
  trees, at most 1 MB each, at versions history does not hold;
- 713 results of the oldest entries (34,451,344 bytes: 446 .json, 206 .out, 61 .dump), most of them the records of the
  G0 rounds g0c to g0p.
Under the rules both groups would have been copied. They are the coordinator's to stage if the cap is raised.

## The index files

Scratchpad paths are relative to S. Every count and size in them was measured during this pass.

INVENTORY.tsv (entry, bytes, files, disposition, note) has one row per top-level entry of S, 660 rows. Bytes and files
count the whole entry. The note says what the entry is, then counts what became of its files: copied n (bytes), DUP of
tracked, in history, identical to a copy in this tree, derived, symlinks, pid files, deferred by the cap, large/store n
(bytes) with how many are KEEP, and large in repository (a large file the repository holds). The dispositions:
- PRESERVED-SMALL: something copied, and everything else in it is tracked, in history, derived, a link, a pid file or a
  copy kept here.
- PARTLY-PRESERVED: something copied, and something left out that is large or a store, deferred by the cap, or running.
- DUP-OF-REPO, SNAPSHOT-IN-HISTORY: nothing new; most of it tracked, or in history, respectively.
- LARGE-PROPOSED: nothing small to copy, and a file LARGE.tsv marks KEEP.
- LARGE-NOT-PROPOSED: nothing small to copy, and large files LARGE.tsv marks REGENERABLE.
- DERIVED: only derived files, or empty.
- RUNNING-EXCLUDED: as above (the row for S/preserve2 included).

| disposition | entries | files | bytes |
|---|---|---|---|
| PRESERVED-SMALL | 310 | 11,041 | 569,623,401 |
| PARTLY-PRESERVED | 200 | 89,560 | 11,474,765,342 |
| DUP-OF-REPO | 70 | 2,295 | 196,511,843 |
| SNAPSHOT-IN-HISTORY | 42 | 171 | 29,350,055 |
| DERIVED | 6 | 5 | 1,188,061 |
| LARGE-PROPOSED | 3 | 3 | 5,797,143 |
| LARGE-NOT-PROPOSED | 16 | 3,200 | 295,549,076 |
| RUNNING-EXCLUDED | 13 | 1,633 | 5,280,928,769 |

LARGE.tsv (path, bytes, md5, what, on_checkpoint_branch, regenerable, recommendation) has one row per file left out for
size or as a store, 10,852 rows and 9,112,262,413 bytes. on_checkpoint_branch is "yes" with the commit and the record
that settles it; "probably" where the 2026-12-06 pause save lists the file and its change time is before that save;
"n/a: in this branch" where this branch itself holds it (tracked, or in history); otherwise "unknown". regenerable says
how, and the cost where the agent's report states one. recommendation is KEEP (needed to resume or verify, and not
cheaply regenerated) or REGENERABLE.

EXCLUDED.tsv (path, bytes, md5, reason, reference) has one row for every other file left out, 84,578 rows:

| reason | files | bytes |
|---|---|---|
| DUP | 69,469 | 2,414,020,791 |
| SNAPSHOT-IN-HISTORY | 5,881 | 545,302,347 |
| DUP-IN-TREE | 6,556 | 77,755,560 |
| DERIVED | 846 | 38,335,737 |
| SYMLINK | 767 | 74,491 |
| RUNTIME | 49 | 574 |
| EXTERNAL | 6 | 2,576,492 |
| RUNNING | 1 | 39,492 |
| CAP-DEFERRED | 1,003 | 104,432,852 |

## The checkpoint branch

The branch ccr-af9edcf6-checkpoint (head cbc0bcb6) was not fetched. Its commits that this clone holds (5de4ed47,
a5e25649, 7ba7894b, b953186c, 111d5362 and 588850b1, the local origin ref) were read by blob id; cbc0bcb6 itself is not
here. Beyond those, three records settle rows: P/STATUS.md (the commits of the s1A hand-off segments 1 to 5),
S/prodprep/run_s1A/out/MOVED.md (case.txt moved to handoffs/s1A/case/ on the branch at cbc0bcb6), and the pause save of
2026-12-06 (commit 8ef9a58, scratch/pause-1206/; its lists are copied here as _top/pause_list.txt and
_top/pause_skipped.txt, with pause_files.txt in LARGE.tsv). A row these do not settle says "unknown".

## The proposal

KEEP: 11 files, 370,889,538 bytes.

| path | bytes | md5 | on the checkpoint branch |
|---|---|---|---|
| prodprep/run_s1A/out/case.txt | 135,859,490 | a9c98c15 | yes: handoffs/s1A/case/ in 95 MB parts, at cbc0bcb6 (MOVED.md, STATUS.md) |
| prodprep/run_s1A/out/handoff_05.bin | 35,806,964 | 05072f80 | yes: segment 5, b13fe4b/27d25cc (STATUS.md) |
| prodprep/run_s1A/out/handoff_04.bin | 35,800,354 | f42d3b3b | yes: segment 4, b1e9d6b/17d857f (STATUS.md) |
| prodprep/run_s1A/out/handoff_03.bin | 35,792,679 | 0077e58c | yes: segment 3, 530925a/78ec739 (STATUS.md) |
| prodprep/run_s1A/out/handoff_02.bin | 35,772,885 | ae10a817 | yes: segment 2, ce86f26/067d0d8 (STATUS.md) |
| prodprep/run_s1A/out/handoff_01.bin | 35,741,661 | 78a2a5b7 | yes: segment 1, a87b093 (STATUS.md) |
| prodprep/run_s1A/out/handoff_00.bin | 35,699,784 | 5df04e27 | yes: b953186c handoffs/s1A/handoff_00.bin (the branch's commits held locally) |
| irule/qdref/line15.npz | 14,618,578 | c8a4af03 | yes: 5de4ed47 scratch/irule/qdref/line15.npz (the branch's commits held locally) |
| pause_files.txt | 2,130,144 | 5bebb8ae | probably: listed in scratch/pause-1206/ (8ef9a58) and unchanged since |
| reach.objs | 2,033,928 | 80e97a1f | unknown |
| oldpacks.objs | 1,633,071 | 04608897 | unknown |

Of the KEEP bytes, 365,092,395 are recorded as already on the checkpoint branch, so the proposal asks for new storage of
at most 5,797,143 bytes: the three top-level records, of which pause_files.txt is probably in the pause save and the two
object lists are of unknown status. Everything else, 10,841 files and 8,741,372,875 bytes, is proposed REGENERABLE:
copies of stores the checkpoint branch receives, fixtures that their selftests rebuild, evaluator dumps and caches,
pickles, and large files the repository holds.

## Restoring an entry

An entry's files are the union of its copies here, its rows in EXCLUDED.tsv and its rows in LARGE.tsv.
- Copied: agents/<entry>/<path> (agents/_top/<name> for a top-level file).
- DUP: `git show HEAD:<tracked path>` (P/ expanded).
- DUP-IN-TREE: the copy in this tree that the reference names.
- SNAPSHOT-IN-HISTORY: `git show <commit>:<path>` with the commit and path of the reference.
- DERIVED: rebuild from the source named; SYMLINK: recreate the link to the target given.
- CAP-DEFERRED and LARGE.tsv rows: not here; the md5 identifies a copy found elsewhere, and LARGE.tsv says how to
  regenerate each.

## The table

Files and bytes are of this tree. "(part)" marks an entry that is PARTLY-PRESERVED. The entries the coordinator named
come first, in their order, then S/reader, then the others alphabetically, then the top-level files by kind. An entry
with nothing copied is not in the table; INVENTORY.tsv gives it.

| entry | files | bytes | what it holds | report |
|---|---|---|---|---|
| rk3dec/ (part) | 87 | 1,405,544 | R-K3-DEC's reading of the K3 decision at DONE.json | reviews/R-K3-DEC.md |
| rwpdn0/ (part) | 15 | 115,266 | R-WP-DN0's reading of the data check on N0 | reviews/R-WP-DN0.md |
| rwpprov2/ (part) | 76 | 683,097 | R-WP-PROV2's reading of the patched provider and run plan | reviews/R-WP-PROV2.md |
| wpf2/ (part) | 16 | 131,796 | WP-F2 (partial): the producer of s_eta0 on N0 | reports/WP-F2.md |
| wpdn3/ (part) | 15 | 81,998 | WP-DN3 (partial): the hierarchy Xi1..Xi4 | reports/WP-DN3.md |
| rwpf1/ (part) | 128 | 836,148 | R-WP-F1's reading of WP-F1, fixed code | reviews/R-WP-F1.md |
| rwpi/ (part) | 153 | 2,954,678 | R-WP-I's reading of WP-I | reviews/R-WP-I.md |
| wpdn0/ (part) | 56 | 366,886 | WP-DN0: data check on N0 (eta0 bound, computed), code and records | reports/WP-DN0.md |
| wpdn1/ (part) | 95 | 502,837 | WP-DN1: data checks on N1 and (X), (T), code and records | reports/WP-DN1.md |
| wpg1/ (part) | 49 | 288,736 | WP-G1: G's per-cell adapter, the f port, row constants | reports/WP-G1.md |
| wpprov2/ (part) | 144 | 982,169 | WP-PROV2: patched provider prov_p1A2, refine-named, run plan | reports/WP-PROV2.md |
| rwpg1/ (part) | 49 | 325,405 | R-WP-G1's reading of WP-G1 | reviews/R-WP-G1.md |
| rwpdn1/ (part) | 65 | 386,500 | R-WP-DN1's reading of WP-DN1 | reviews/R-WP-DN1.md |
| sdata/ | 4 | 33,821 | S-DATA: scoping of the data checks, draft lemmas | reports/S-DATA.md |
| rsdata/ | 6 | 128,423 | R-S-DATA's reading of S-DATA and its lemmas | reviews/R-S-DATA.md |
| rsdn/ | 10 | 107,036 | R-S-DN's reading of S-DN's parking document | reviews/R-S-DN.md |
| k3dec/ (part) | 72 | 325,602 | K3-DEC: the K3 decision at DONE.json (rule B), its measurements | reports/K3-DEC.md |
| wpi/ (part) | 114 | 1,492,519 | WP-I: S5 on the production case's elements | reports/WP-I.md |
| wpf1/ (part) | 48 | 361,008 | WP-F1: F's scale and constants, code and records | reports/WP-F1.md |
| scopew/ | 1 | 4,172 | SCOPE-W: dependency map of the proved evaluation | reports/SCOPE-W.md |
| rscopew/ | 3 | 76,587 | R-SCOPE-W's reading of SCOPE-W | reviews/R-SCOPE-W.md |
| pcont/ | 26 | 106,117 | P-CONT: the beyond-the-seed theorem draft |  |
| rpcont/ (part) | 35 | 603,022 | R-P-CONT's reading of P-CONT, fixed copy | reviews/R-P-CONT.md |
| wpdn2/ (part) | 26 | 396,700 | WP-DN2 (partial): the proved cover over N1 | reports/WP-DN2.md |
| reader/ (part) | 125 | 4,198,483 | raw reports and reviews as agents wrote them; P-GRD23 tree |  |
| appc3/ | 10 | 494,645 | A-APPC3: Appendix C edit scripts and diffs | reports/A-APPC3.md, reviews/R-A-APPC3.md |
| appc4/ (part) | 9 | 190,438 | A-APPC4: Appendix C edit scripts, figure and checks | reports/A-APPC4.md, reviews/R-A-APPC4.md |
| appcpend/ (part) | 9 | 257,629 | APPC-PEND: Appendix C's pending markers, draft and edits | reports/APPC-PEND.md, reviews/R-APPCPEND.md |
| aud1/ (part) | 39 | 159,886 | RIG-AUD1: adversarial reading of RIG-COND and RIG-S2, code copies and samples | reviews/R-RIG-AUD1.md |
| aud2/ (part) | 39 | 980,433 | RIG-AUD2: reading of RIG-FAST's Taylor-model engine, benchmarks | reviews/R-RIG-AUD2.md |
| build/ | 5 | 123,093 | an assembled draft and a placement check |  |
| cas/ (part) | 11 | 15,527 | symbolic curvature computations (sympy) |  |
| civp/ (part) | 11 | 13,536 | P-CIVP's workspace by its name: frame and curvature scripts (sympy) | reports/P-CIVP.md |
| civp2/ (part) | 13 | 213,092 | P-CIVP2's workspace: frame scripts and the pre-fix proof | reports/P-CIVP2.md |
| cldmerge/ (part) | 3 | 6,850 | merge of P-CLD into chapter copies | reports/P-CLD.md |
| comb27/ (part) | 73 | 3,081,358 | COMB27: level-four targets evaluated in four cases | reports/COMB27.md |
| dl/ | 1 | 176,063 | downloaded source material |  |
| dzfix/ (part) | 117 | 6,011,083 | DZ-FIX: enclosure chains and records | reports/DZ-FIX.md, reports/DZ-FIX2.md |
| fcivp12-num/ (part) | 11 | 198,509 | fixes to P-CIVP and P-CIVP2: staged copies, numerical checks | reports/F-P-CIVP.md, reports/F-P-CIVP2.md |
| fg1/ (part) | 9 | 146,724 | F-P-G1: fix of P-G1, build and merge scripts | reports/F-P-G1.md |
| fg3/ | 4 | 53,956 | F-G3: fix of chapter 63 ('maximal' kept and proved) | reports/F-G3.md |
| fix-u71small/ (part) | 21 | 1,349,184 | F-P-U71-small: edit scripts and diffs for chapter 71 | reports/F-P-U71-small.md |
| fp123tools/ | 2 | 4,449 | merge and numbering tools for fp123 |  |
| g/ | 1 | 960 | a numerical observation file |  |
| g0/ (part) | 65 | 234,891 | a G0 evaluation run (level targets) | reports/G0.md |
| g0c/ (part) | 13 | 77,906 | a G0 evaluation run (level targets) | reports/G0c.md |
| g0d/ (part) | 5 | 65,997 | a G0 evaluation run (level targets) | reports/G0d.md |
| g0e/ (part) | 16 | 122,181 | a G0 evaluation run (level targets) | reports/G0e.md |
| g0f/ (part) | 20 | 186,342 | a G0 evaluation run (level targets) | reports/G0f.md |
| g0g/ (part) | 17 | 117,558 | a G0 evaluation run (level targets) | reports/G0g.md |
| g0h/ (part) | 23 | 202,800 | a G0 evaluation run (level targets) | reports/G0h.md |
| g0i/ (part) | 30 | 164,921 | a G0 evaluation run (level targets) | reports/G0i.md |
| g0j/ (part) | 16 | 105,422 | a G0 evaluation run (level targets) | reports/G0j.md |
| g0k/ (part) | 24 | 134,643 | a G0 evaluation run (level targets) | reports/G0k.md |
| g0l/ (part) | 47 | 169,320 | a G0 evaluation run (level targets) | reports/G0l.md |
| g0m/ (part) | 58 | 216,613 | a G0 evaluation run (level targets) | reports/G0m.md |
| g0n/ (part) | 33 | 178,961 | a G0 evaluation run (level targets) | reports/G0n.md |
| g0o/ (part) | 41 | 189,581 | a G0 evaluation run (level targets) | reports/G0o.md |
| g0p/ (part) | 206 | 4,873,070 | a G0 evaluation run (level targets) | reports/G0p.md |
| g0r/ | 138 | 3,310,108 | a G0 evaluation run (level targets) | reports/G0r.md |
| g0s/ | 131 | 9,756,991 | a G0 evaluation run (level targets) | reports/G0s.md |
| g0t/ | 262 | 15,783,265 | a G0 evaluation run (level targets) | reports/G0t.md |
| g0u/ (part) | 416 | 25,996,588 | a G0 evaluation run (level targets) | reports/G0u.md |
| g0v/ (part) | 526 | 38,694,110 | a G0 evaluation run (level targets) | reports/G0v.md |
| g0w/ | 308 | 22,458,931 | a G0 evaluation run (level targets) | reports/G0w.md |
| g0x/ | 168 | 6,766,002 | a G0 evaluation run (level targets) | reports/G0x.md |
| gnt3/ (part) | 9 | 30,869 | GN-T test computations | reports/GN-T3.md |
| gnt4/ (part) | 8 | 31,827 | GN-T test computations | reports/GN-T4.md |
| gnt5/ (part) | 7 | 33,155 | GN-T test computations | reports/GN-T5.md |
| irule/ (part) | 134 | 3,052,141 | I-RULE: the rule build tests, pilots and hand-offs | reports/I-RULE.md |
| lit/ | 3 | 311,001 | literature texts (CCTW16, CP12) |  |
| ll/ | 4 | 9,064 | certified numbers for Lambda_4 with Chebyshev-Lobatto constants | reports/P-LL.md |
| llcheck/ | 6 | 15,681 | checks of P-LL's lemma and numbers |  |
| m33b/ (part) | 9 | 19,751 | a merge pass | reports/M-33b.md |
| mcivp/ (part) | 6 | 39,040 | a merge pass |  |
| mcivp4tools/ | 4 | 122,286 | a merge pass |  |
| mcivp5/ | 2 | 7,826 | a merge pass |  |
| md0ub3tools/ (part) | 3 | 10,636 | a merge pass |  |
| merge-grd2/ | 2 | 3,582 | a merge pass |  |
| merge-pgrd/ | 3 | 5,419 | a merge pass |  |
| merge34/ | 1 | 3,640 | a merge pass |  |
| mf123/ (part) | 4 | 16,332 | a merge pass | reports/M-F123.md |
| mi11ub/ (part) | 8 | 282,792 | a merge pass |  |
| mlb/ | 5 | 70,844 | a merge pass | reports/M-LB.md |
| ms7/ | 2 | 7,005 | a merge pass |  |
| mt49/ | 5 | 8,002 | a merge pass | reports/M-T49.md |
| mtr/ (part) | 4 | 73,594 | a merge pass |  |
| napp1/ (part) | 39 | 318,008 | N-APP1: certificates of the case approximant | reports/N-APP1.md |
| p19n/ | 14 | 186,639 | a P-GRD numerical round run |  |
| p20n/ | 83 | 5,259,065 | a P-GRD numerical round run |  |
| p21n/ | 113 | 7,257,371 | a P-GRD numerical round run |  |
| p22n/ | 87 | 6,110,503 | a P-GRD numerical round run |  |
| p23n/ | 53 | 4,531,367 | a P-GRD numerical round run |  |
| p24n/ | 26 | 2,905,377 | a P-GRD numerical round run |  |
| padm-work/ (part) | 41 | 563,090 | a writer workspace |  |
| pcivp4/ (part) | 21 | 310,875 | P-CIVP writer workspace | reports/P-CIVP4.md |
| pcivp5/ (part) | 41 | 1,031,827 | P-CIVP writer workspace | reports/P-CIVP5.md |
| pd0/ (part) | 18 | 157,976 | a writer workspace | reports/P-D0.md |
| pflt/ (part) | 206 | 9,291,740 | PREFLIGHT, builder: workspace | reports/PREFLIGHT.md |
| pg24b_work/ (part) | 30 | 1,069,974 | a writer workspace |  |
| pgrd24/ (part) | 30 | 298,119 | P-GRD writer workspace | reports/P-GRD24.md |
| pgrd25/ (part) | 45 | 1,417,673 | P-GRD writer workspace | reports/P-GRD25.md |
| pgrd26/ | 40 | 1,483,566 | P-GRD26 writer: workspace | reports/P-GRD26.md |
| pgrd27/ (part) | 59 | 2,660,775 | P-GRD27 writer: workspace | reports/P-GRD27.md |
| ph29/ (part) | 3 | 32,168 | a writer workspace | reports/P-H29.md |
| phf/ (part) | 11 | 48,158 | a writer workspace | reports/P-HF.md |
| phf34/ (part) | 12 | 17,986 | a writer workspace | reports/P-HF34.md |
| phfmerge/ | 2 | 4,714 | a writer workspace |  |
| phic/ (part) | 67 | 232,538 | PHI-C, builder: workspace | reports/PHI-C.md |
| phif/ (part) | 173 | 1,156,113 | a writer workspace | reports/PHI-F.md |
| phig/ (part) | 36 | 239,556 | a writer workspace | reports/PHI-G.md |
| pi11calc/ (part) | 18 | 149,893 | a writer workspace |  |
| pk/ (part) | 5 | 37,797 | a writer workspace | reports/P-K.md |
| plb/ (part) | 14 | 54,694 | a writer workspace | reports/P-LB.md |
| portb/ (part) | 17 | 131,286 | PORT-B: the port of the evaluator to boxes | reports/PORT-B.md |
| pres2/ (part) | 78 | 958,338 | P-RES2 builder: residue analysis and its records | reports/P-RES2.md |
| preserve/ | 4 | 397,336 | PRESERVE's staging of pipeline/ (first pass) |  |
| pri/ (part) | 8 | 378,667 | a writer workspace | reports/P-RI.md |
| prig0/ (part) | 9 | 189,823 | a writer workspace | reports/P-RIG0.md |
| prodprep/ (part) | 135 | 151,412 | PROD-PREP: production configuration, scripts, checks, case | reports/PROD-PREP.md |
| pshell/ (part) | 10 | 190,713 | a writer workspace | reports/P-SHELL.md |
| pslabtxt/ (part) | 4 | 21,438 | P-SLABTXT, writer: workspace | reports/P-SLABTXT.md |
| pt49/ (part) | 38 | 48,066 | a writer workspace | reports/P-T49.md |
| pt78/ (part) | 31 | 174,589 | a writer workspace | reports/P-T78.md |
| ptr/ (part) | 55 | 92,981 | a writer workspace | reports/P-TR.md |
| pub1/ (part) | 54 | 1,278,085 | a writer workspace | reports/P-UB1.md |
| pub2/ (part) | 23 | 986,675 | a writer workspace | reports/P-UB2.md |
| pub3/ (part) | 15 | 297,918 | a writer workspace | reports/P-UB3.md |
| pxith/ (part) | 7 | 1,410,169 | a writer workspace | reports/P-XITH.md |
| pxt/ (part) | 7 | 57,194 | a writer workspace | reports/P-XT.md |
| r2civp2/ (part) | 4 | 5,260 | second-reader workspace |  |
| r2pslabtxt/ (part) | 3 | 17,662 | R2-P-SLABTXT, confirming reader: workspace | reviews/R2-P-SLABTXT.md |
| r2tools/ | 5 | 9,966 | second-reader workspace |  |
| r2v87/ | 5 | 10,047 | second-reader workspace | reviews/R2-V87.md |
| r43q/ | 4 | 7,301 | a reader workspace | reviews/R-43-q.md |
| rappc3/ (part) | 4 | 18,107 | a reader workspace |  |
| rappc4/ (part) | 8 | 17,575 | a reader workspace |  |
| rappcpend/ (part) | 17 | 291,282 | a reader workspace | reviews/R-APPCPEND.md |
| rcpf2/ (part) | 73 | 306,675 | R-WP-CPF2's reading of WP-CPF2, fixed code |  |
| rev/ | 12 | 107,127 | a reader workspace |  |
| rg24b/ (part) | 7 | 729,020 | a reader workspace |  |
| rig/ (part) | 168 | 4,175,259 | RIG evaluator workspace |  |
| rig2/ (part) | 33 | 137,966 | RIG evaluator workspace |  |
| rig3c/ (part) | 87 | 254,244 | RIG evaluator workspace |  |
| rig3f/ (part) | 87 | 4,020,549 | RIG evaluator workspace |  |
| rig4l/ (part) | 60 | 593,507 | RIG evaluator workspace |  |
| rig4l2/ (part) | 170 | 1,034,076 | RIG evaluator workspace |  |
| rig5w/ (part) | 59 | 361,198 | RIG evaluator workspace |  |
| rm71/ (part) | 3 | 40,347 | a reader workspace |  |
| rml/ | 2 | 17,407 | a reader workspace |  |
| rp19r/ | 3 | 9,126 | a P-GRD19 rerun |  |
| rpcivp5/ (part) | 9 | 416,845 | P-CIVP reader workspace | reviews/R-P-CIVP5.md |
| rpf123cas/ (part) | 10 | 42,924 | a reader workspace |  |
| rpf123src/ | 3 | 378,838 | source papers (arXiv PDFs and text) for P-F123 |  |
| rpflt/ | 56 | 704,008 | R-PREFLIGHT, reader: workspace | reviews/R-PREFLIGHT.md |
| rpgrd/ (part) | 3 | 13,444 | P-GRD reader workspace | reviews/R-P-GRD.md |
| rpgrd2/ (part) | 3 | 8,588 | P-GRD reader workspace | reviews/R-P-GRD2.md |
| rpgrd23/ | 7 | 23,424 | P-GRD reader workspace | reviews/R-P-GRD23.md |
| rpgrd24/ (part) | 10 | 34,325 | P-GRD reader workspace | reviews/R-P-GRD24.md |
| rpgrd25/ (part) | 7 | 100,250 | P-GRD25 reader: workspace | reviews/R-P-GRD25.md |
| rpgrd26/ (part) | 18 | 115,779 | P-GRD26 reader: workspace | reviews/R-P-GRD26.md |
| rpgrd27/ (part) | 9 | 96,060 | P-GRD27 reader: workspace | reviews/R-P-GRD27.md |
| rphf34tools/ | 3 | 42,303 | P-HF34 reader tree |  |
| rphic/ (part) | 44 | 169,325 | R-PHI-C, reader: workspace | reviews/R-PHI-C.md |
| rphif/ (part) | 66 | 205,762 | R-PHI-F, reader: workspace | reviews/R-PHI-F.md |
| rphig/ (part) | 22 | 153,686 | R-PHI-G, reader: workspace | reviews/R-PHI-G.md |
| rpi11calc/ (part) | 4 | 21,740 | a reader workspace |  |
| rportb/ (part) | 11 | 85,479 | R-PORT-B, reader: workspace | reviews/R-PORT-B.md |
| rpres2/ (part) | 19 | 302,706 | R-P-RES2's reading of P-RES2 | reviews/R-P-RES2.md |
| rprig0/ (part) | 7 | 107,594 | a reader workspace | reviews/R-P-RIG0.md |
| rpslabtxt/ (part) | 5 | 24,333 | R-P-SLABTXT, reader: workspace | reviews/R-P-SLABTXT.md |
| rptr2/ (part) | 14 | 189,874 | a reader workspace |  |
| rpub3/ (part) | 3 | 2,865 | a reader workspace | reviews/R-P-UB3.md |
| rpxith/ | 11 | 1,380,694 | a reader workspace | reviews/R-P-XITH.md |
| rpxt/ (part) | 7 | 75,600 | a reader workspace | reviews/R-P-XT.md |
| rri/ (part) | 18 | 1,668,938 | a reader workspace |  |
| rri2/ (part) | 1 | 2,444 | a reader workspace |  |
| rscopep/ (part) | 54 | 541,580 | R-SCOPE-P, reader: workspace | reviews/R-SCOPE-P.md |
| rslabg/ (part) | 74 | 480,757 | R-SLAB-G, reader: workspace | reviews/R-SLAB-G.md |
| rt49/ (part) | 37 | 153,156 | a reader workspace |  |
| rt87/ (part) | 7 | 331,999 | R-T-87, reader: workspace | reviews/R-T-87.md |
| rv-i11/ (part) | 10 | 13,717 | a reader workspace | reviews/R-V-I11.md |
| rv87/ | 2 | 6,042 | a reader workspace | reviews/R-V87.md |
| rwdec/ (part) | 25 | 264,448 | R-W-DEC, reader: workspace | reviews/R-W-DEC.md |
| rwl2/ (part) | 33 | 846,492 | R-W-L2, reader: workspace | reviews/R-W-L2.md |
| rwpax/ (part) | 92 | 465,048 | R-WP-AX, reader: workspace | reviews/R-WP-AX.md |
| rwpcpf2/ (part) | 60 | 352,847 | R-WP-CPF's reading of WP-CPF, fixed code | reviews/R-WP-CPF2.md |
| rwpcpl/ (part) | 48 | 219,285 | R-WP-CPL, reader: workspace | reviews/R-WP-CPL.md |
| rwpd/ (part) | 76 | 602,397 | R-WP-D's reading of WP-D, fixed launcher and wpd.py | reviews/R-WP-D.md |
| rwpe/ (part) | 56 | 354,981 | R-WPE, reader: workspace | reviews/R-WPE.md |
| rwpek/ (part) | 50 | 215,564 | R-WPE-K, reader: workspace | reviews/R-WPE-K.md |
| rwpf/ (part) | 47 | 265,727 | R-WPF, reader: workspace | reviews/R-WPF.md |
| rwpgf/ (part) | 156 | 1,397,678 | R-WP-GF's reading of WP-GF, fixed supersede.py | reviews/R-WP-GF.md |
| rwph/ | 22 | 119,528 | R-WPH, reader: workspace | reviews/R-WPH.md |
| rwpl4/ (part) | 77 | 172,403 | R-WP-L4's reading of WP-L4, fixed worker | reviews/R-WP-L4.md |
| rwpp/ | 42 | 335,234 | R-WPP, reader: workspace | reviews/R-WPP.md |
| rwpprov/ (part) | 97 | 797,948 | R-WP-PROV, reader: workspace | reviews/R-WP-PROV.md |
| rwpz/ (part) | 73 | 418,589 | R-WP-Z, reader: workspace | reviews/R-WP-Z.md |
| sapp/ (part) | 17 | 50,771 | S-APP: case approximant runs | reports/S-APP.md |
| scoped/ | 67 | 3,349,930 | scoping workspace | reports/SCOPE-D.md |
| scopeh/ (part) | 89 | 3,038,030 | scoping workspace | reports/SCOPE-H.md |
| scopek/ | 103 | 4,424,144 | scoping workspace | reports/SCOPE-K.md |
| scopel/ | 106 | 4,336,541 | scoping workspace | reports/SCOPE-L.md |
| scopep/ (part) | 42 | 722,289 | SCOPE-P, scoping analyst: workspace | reports/SCOPE-P.md |
| scoper/ | 17 | 523,850 | SCOPE-R, scoping agent: workspace | reports/SCOPE-R.md |
| sh123/ (part) | 7 | 43,433 | scoping computations E1 to E3 of the target region (floating point) | reports/S-H123.md |
| shpt/ (part) | 15 | 354,896 | S-HPT: rank scans of d_NM | reports/S-HPT.md |
| sim/ | 6 | 441,077 | trial edits to chapter 71 (explicit constants) |  |
| slabg/ (part) | 91 | 696,893 | SLAB-G: the G slab evaluator and dumps | reports/SLAB-G.md |
| snap/ | 1 | 264,901 | three snapshots of chapter 33 |  |
| src/ | 4 | 1,030,178 | source texts (PDF, extracted text) |  |
| srig/ | 38 | 1,121,884 | S-RIG: scope of a rigorous evaluation of the constants behind Appendix C | reports/S-RIG.md |
| srule/ (part) | 32 | 270,922 | S-RULE: the rule scoping, coefficient files | reports/S-RULE.md |
| st4/ | 4 | 4,891 | S-T test computations | reports/S-T4.md |
| st5/ | 2 | 2,366 | S-T test computations | reports/S-T5.md |
| st6/ (part) | 14 | 37,013 | S-T test computations | reports/S-T6.md |
| t87/ | 8 | 133,377 | T-87, writer: workspace |  |
| tools/ (part) | 25 | 125,890 | composition and fix tools for chapter edits |  |
| v87/ (part) | 7 | 29,781 | f_ll at the named points of G at 60 digits (V87) | reviews/R-V87.md |
| vdiag/ | 2 | 5,279 | diagnosis of a two-element mismatch on a v-strip |  |
| vi11/ (part) | 5 | 9,988 | numerical observation of roots for I11 (V-I11) | reports/V-I11.md |
| wdec/ (part) | 93 | 1,026,175 | W-DEC: the decision run and its stores | reports/W-DEC.md |
| wl2/ (part) | 176 | 2,616,258 | W-L2: the second-level W evaluation | reports/W-L2.md |
| work/ (part) | 55 | 161,093 | merge work on chapters 46 and 71 (scripts, diffs) |  |
| wpax/ (part) | 102 | 668,966 | WP-AX, builder: workspace | reports/WP-AX.md |
| wpcpf/ (part) | 117 | 1,405,112 | WP-CPF, builder: workspace | reports/WP-CPF.md |
| wpcpf2/ (part) | 162 | 649,386 | WP-CPF2, builder: workspace | reports/WP-CPF2.md |
| wpcpl/ (part) | 91 | 198,439 | WP-CPL, builder: workspace | reports/WP-CPL.md |
| wpd/ (part) | 78 | 157,863 | WP-D: the jets pass as first built (superseded wpd.py) | reports/WP-D.md |
| wpe/ (part) | 2 | 6,282 | WPE, builder: workspace | reports/WPE.md |
| wpf/ (part) | 1 | 9 | WPF, builder: workspace | reports/WPF.md |
| wpgf/ (part) | 10 | 72,078 | WP-GF: the blend-residue fix, patches and test trees | reports/WP-GF.md |
| wph/ | 2 | 54,085 | WPH, builder: workspace | reports/WPH.md |
| wpl4/ (part) | 105 | 1,314,685 | WP-L4: the Lambda4 patch rounds | reports/WP-L4.md |
| wpp/ (part) | 1 | 33 | WPP, builder: workspace | reports/WPP.md |
| wpprov/ (part) | 126 | 835,605 | WP-PROV, builder: workspace | reports/WP-PROV.md |
| wpz/ (part) | 74 | 662,835 | WP-Z, builder: workspace | reports/WP-Z.md |
| _top/ | 101 | 780,355 | agent briefs (brief_<agent>.txt) | |
| _top/ | 1 | 277,332 | the coordinator's brief log, as of its write at 08:18:36 UTC | |
| _top/ | 39 | 86,861 | the coordinator's STATUS.md patch scripts | |
| _top/ | 1 | 14,754 | reports rewrapped for notes/ | |
| _top/ | 10 | 390,861 | records of the 2026-12-06 pause save | |
| _top/ | 36 | 81,208 | the coordinator's merge scripts | |
| _top/ | 7 | 71,695 | drafts, notes and pull-request bodies | |
| _top/ | 20 | 37,310 | other scripts (wrap, lint, checks, patches) | |
| _top/ | 31 | 593,197 | other records (lists, labels, diffs, object lists) | |

In all 10,845 files and 277,992,655 bytes, with this README and the four index files beside them.
