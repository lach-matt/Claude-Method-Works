# PREFLIGHT: the targets the proved route can reach, measured in float (WP-A of SCOPE-R)

S = the scratchpad. All work is in S/pflt/: NOTES.md, k3scan/, probe/, run/ and draft/. No repository file was edited,
nothing was committed, and nothing was written in the repository root. S/bsolv/ was not touched. S/prodprep/ was only
read (its configuration and the segment-0 check). No running process was touched. S/rig*, S/comb27/, S/scoper/ and
S/pres2/ were only read; what was needed was copied or imported read-only with bytecode writing off. Nothing under
method/, drive/, extracted/ or recovered/ was read. No Workflow tool and no subagents. Every computation ran alone, at
nice 19, autogroup 10, oom_score_adj 800, BLAS threads 1, under ulimit 2.5 GB, with at least 10,162 MB available at its
start. Every background command had a timeout under 100 minutes. __RUNSTATS__

Sources: chapters/87-ten-l5.md (md5 6a21e38a; line numbers below are this text's), proofs/P-APPC2.md (md5 443c510e),
the reports SCOPE-R (S/reader/reports, md5 3b66c0ee), COMB27 (md5 54092958), RIG-LIE2 (md5 74090767), P-RES2 (md5 c25011a2) with its
meas_tables.md (md5 82b3acb8), and B-SOLV (notes/reports, md5 842bca75). The code opened: comb27/levelM_dz.py (md5
38c26247), rig4l2/nodeval.py, cells.py and k3b.py (imported, not copied), pres2/levelS.py. SCOPE-R's findings were not
taken on trust: each one used here was re-derived by a run of my own, and the report says where they differ.

Labels: **(computed)** read from a run record or computed here; **(deduced)** read from the chapter or the code, or
argued from them; **(estimated)** a cost or size not measured; **(read)** taken from a report without re-deriving it.
Figures are log₁₀ f/10 and log₁₀ ϱ/10 (= log₁₀ ϱ_t) unless a table says otherwise. Case order is (1, D_A), (2, D_A),
(1, D*), (2, D*); Appendix C's own order is used only where its figures are quoted as printed. Run names: XSC is COMB27's
record; R* are §3's restricted controls; RG* are §4's; KF* are §2's; T5* are §5's; XF1 is §6's; C7, C7g, C7r and C7s*
are §7's.
