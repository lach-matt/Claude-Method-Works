## 1. What was read, and how W was measured

Read: W-DEC.md (all), R-W-DEC.md (all), R-W-DEC's fixed wdproved.py (md5 2aa481d8) and wdself3.py, W-DEC's wdrun2.py,
wpfrun.py, pb/ (face.py, entry_pi.py, entry_pi2.py, entry_p0.py, lf3.py, portrun.py, cs.py, cs3.py), wdzeta.py; WPH.md
§§1.3–1.5 and 4.7 with R-WPH's fixed h.py (f9c4165b), conv.py (da36e584), validate.py, wnorm.py; WPE.md §§5.5–5.6 with
its evaluator copy levelM_wpe.py (910f5f3e) and run scripts; R-PREFLIGHT's levelM_pf7c.py and rc7cr.sh; chapter 87
(md5 134adfed): lem:tl5-hfj-forms (9151), lem:tl5-hfj-face (9189–9262), lem:tl5-hfxi-choices (10296–10318),
eq:tl5-hfr-krec (8686) and K_rec^r's closed form (8443–8444), and the leaf conditions. For the coordinator's addition:
WPE-K.md as adopted from R-WPE-K's fixed copy (md5 4c26b41f), §7, and R-WPE-K.md (d14e6553), m2; WPE-K's V0 and V0x
(phi_1A_V0.npz 21164782, phi_1A_V0x.npz a5b2eb64, copied to S/wl2/r with equal md5s) and its solo evaluator records
(…_V0.json 6efe0228, …_V0x.json 4db0b042).

Every W here is the proved code's W (WPF's EntryAleph over PORT-B's pb/, W-DEC's switches, R-W-DEC's fix), now with the
switches of §2: W = sup over D^κ of μ⁻² e^(φ/2) E with E = (1 − 𝔵^ψ_q)⁻¹ max(𝔤₁C_S^h, C_S^f, C₁, 𝔨_rec), bounded over
query cells that cover D^κ, in the record's normalisation (log10). It is **PROVED in WPF's sense**: PORT-B's letter-free
parts and every choice are outward-rounded enclosures over each cell, every choice is admissible, and the cells cover
D^κ; the letters, couplings and ϖ′ (WPF's ChartStub, FLOAT), the rates (the evaluator's, or WPE's fit: FLOAT), and the
leaf's 𝔰₁, 𝔵, 𝔵^ψ, 𝔵^ψ_q (record values, FLOAT) are inputs, so no W here is a bound on the text's W. Each W is printed
rounded up at the sixth decimal (at least 10⁻¹² decades above the computed value, which covers the float log10 and the
last rounding of the entry, below 10⁻¹⁵ decades; R-W-DEC M1's kind of gap sits there too: `1/rdn(1 − 𝔵^ψ_q, 1)` and the
product before `rup(·, 2)` can leave the entry up to about 2⁻⁵⁴ relative below the exact product, 2·10⁻¹⁷ decades).

A run is a sequence of stages on one admissible setting: the first query on the base cover (24,921 cells), five rounds
of cover refinement each followed by a query (REF 1–5), a deeper query (QTOL 0.0005, QMAX 30) and a last query with the
query cells' own order-2 enclosures (`covq`). Each stage is a proved bound for its own choices, so the least stage is the
run's W. The query settings of every stage up to REF are W-DEC's (QTOP 32, QLEV 3, QTOL 0.002, QMAX 14), so stages
compare one to one with W-DEC's runs z0cbR (WPF's leaf) and z0cbrc (RC7cr's leaf). Two floors are given beside each W,
both FLOAT as floors: the point floor (the same proved code at a few hundred points of the top query cells; a maximum over points
is a lower bound on the supremum for these choices) and the node floor (at the 12,150 evaluator nodes inside D^κ).

Jobs ran one at a time under the brief's rules (autogroup, oom_score_adj 800, nice 19, one thread, started only above
4,000 MB available, each under 100 minutes); peak memory was 1,057 MB.
