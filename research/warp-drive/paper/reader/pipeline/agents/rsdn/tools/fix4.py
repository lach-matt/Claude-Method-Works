import sys
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
R = []
def rep(old, new, n=1):
    R.append((old, new, n))

# 3.1 T0
rep("extend the script of item A3 with length weights on (z, q), the weight w(t) on q and the frame ε, on G0's stand-ins, for all three cases | items A3, A4 |",
    "extend the script of item A3 (run as A3 says) with length weights ℓ = R e^(−(P+Q)) on (z, q), the weight w(t) on q, per generator, and the frame ε, applied together, with L, L₂, Λ₀, Λ₁ and Λ₂ re-formed in that norm, on G0's stand-ins for all three cases, and on the production ĝ for (1, D_A) if `case.txt` is at hand (A5, A7) | items A3, A4 |")
# 3.2
rep("| E1 | ρ and R > 0 on the collar (D6) | exact rational arithmetic on the element files' coefficients: R_s minus ρ⁴ times a bound of Σ χ_i ψ_j G^R_ij just outside the first boxes |",
    "| E1 | a value of ρ, with R > 0 on the collar (D6; existence is already proved) | exact rational arithmetic on the element files' coefficients: below v = 1/2, R_s minus ρ⁴ times a bound of G^R_11 (the only element there) just outside its box; for u < −10, first check whether the certified first ξ-boxes, which extend 2 × 10⁻⁴ beyond u = −10 (C:67), already cover the collar |")
rep("| one module run by `wpd.py addq` on the jets pass's store (`notes/reports/WP-D.md` §3.5): per cell,",
    "| one module run by `wpd.py addq` on a copy of the jets pass's store (`notes/reports/WP-D.md` §3.5), never on the main line's store: `addq` writes a sidecar per chunk and registers the name in `config.json`, which changes the store digest that H's output is bound to (`notes/reports/WP-PROV.md` §8.4). Per cell,")
rep("| the jets pass code and store (items A8, A9), the engines `bjet`, `ball`, `cells`, `prodbg.py`; this scoping's float code",
    "| the jets pass code in force (`wpd.py` 15288c29 with its `gf/`, or 042da6c7 once installed after DONE.json; item A8) and a copy of its store (item A9), the engines `bjet`, `ball`, `cells`, `prodbg.py` with WP-GF's fix (item A7); this scoping's float code")
rep("9,100–13,000 cells for (1, D_A) (WP-D §5.4) gives 1.5–8 CPU-h;", "9,100–13,000 cells for (1, D_A) (WP-D §5.4, where F4 makes every row ±2×) gives 1.5–8 CPU-h;")
rep("| read from H's output set bound to the final store's digest and one 𝔰₁^Ξ", "| read from H's output set bound to the main line's final store digest (not to the copy E3 runs on) and one 𝔰₁^Ξ")

# 4 rows
rows = {}
rows['A3'] = "| A3 | this scoping's code and results: `dnconst.py` (the measurement), `solve.py` (the requirement from stored constants, in log space), `summ.py`, `sprof.py` (the shift's profile), `lib/jets.py` and `lib/sources.py` (copies of G0's, md5 bd4c1e8a and 44b8cb1b), the result files `r_1A_g0.json`, `r_1D_g0.json`, `r_2D_g0.json`, `r_1D_seed.json`, `t_seed_med.json`, `t_seed_small.json` with their `.err` logs and `runs.log`, and `NOTES.md` (about 75 KB without the tables; md5s of all but `NOTES.md` in `MD5SUMS` beside them) | §2.4, T0, the float reference for E3 | this branch, `notes/parked/dn/` (commit 2268b2ab; `md5sum -c MD5SUMS` there passes) | there | rerun, given A4. `dnconst.py` (lines 12–13) and `sprof.py` (line 4) name this session's scratchpad, so: copy `notes/parked/dn/` to a work directory W outside the repository and the two tables into W/g0/; set line 12 of `dnconst.py` to `HERE = 'W'` and line 13 to `sys.path.insert(0, HERE + '/lib')`, and `HERE` in `sprof.py` likewise; then from W run `python3 -I -B dnconst.py CASE SOURCE 24 17 13` (CASE 1A, 1D or 2D; SOURCE g0 or seed; `-B` because `-I` ignores PYTHONDONTWRITEBYTECODE), about 2 minutes wall and 15 CPU-s each (R-S-DN's rerun of 1A g0 reproduced `r_1A_g0.json` byte for byte), and `python3 -I -B solve.py r_*.json` |"
rows['A4'] = "| A4 | G0's float interpolants `appC_R528_264_40_48.npz` (seed 1, md5 078cdcab) and `appC2_R528_264_40_48.npz` (seed 2, md5 793bdecf), 1.29 MB each | the stand-ins of §2.4 and T0 | this branch, `notes/parked/dn/` (commit 2268b2ab), which `pipeline/README.md` also names as their place for the frozen post-pass modules | there | from the reference solutions as the G0 reports describe (`notes/reports/G0*.md`); not cheap, so keep them |"
rows['A6'] = "| A6 | the production case configuration and the small part of its case directory, and the D* cases' when they exist | rebuilding ĝ | this branch, `pipeline/prod-cfg/` (commit 6eaba9e9): `cfg/s1A.cfg` (md5 19fcb095, parameter digest e725aa99…), the production scripts, the segment check records, `out/digests.txt` and the sha256 files of every element file and hand-off; `case.txt`, the hand-offs and the element files are on the checkpoint branch (A5) | there | `notes/reports/PROD-PREP.md` and `notes/reports/I-RULE.md` |"
rows['A7'] = "| A7 | `prodbg.py` (md5 0cb8e30e, 48,933 bytes), `elements.py` (3540b16c), `elemfile.py` (6150d0c5), `phic.py` (22124672): the provider of the production ĝ, used with WP-GF's fix (`gffix.py` 1e5294a6, `gphi_gf.py` f8d9d1b1), without which the χψ blend inflates the radii (`notes/reports/WP-GF.md` §0) | E1, E3, T0 on the production ĝ | this branch, `pipeline/wpd/code/` and `pipeline/wpd/gf/` (commit 6eaba9e9), and `pipeline/prodbg/rphig_code_fix/` with the independent reader of `case.txt`, `myghat.py` | there | — |"
rows['A8'] = "| A8 | the jets pass's code as p1A runs it: `wpd.py` 15288c29 (WP-GF's patch, installed 2026-12-12 18:28 UTC; it loads `gf/gffix.py` 1e5294a6 and `gf/gphi_gf.py` f8d9d1b1 beside itself and refuses any other md5), to be replaced after DONE.json by 042da6c7 (WP-GF §7 step 4); `wpd.py.v1` 1477e3e6 (R-WP-D's fixed copy, the base of both patches and the rollback, not the code in force); `run/wpd_run.sh` 5ddaf2fa and `run/worker.sh` dfb8bd63 (bf878311 after DONE.json); the engines `che`, `tmk`, `ball`, `cells`, `bjet`, `cells3`, `letters`, `tm`, `k3b` (md5s in `notes/reports/WP-D.md` §9) | E3–E5 | this branch, `pipeline/wpd/` and `pipeline/gf/` (commit 6eaba9e9); the versions installed after DONE.json are to be staged then (`pipeline/README.md`, \"To stage after hand-back\") | there | not regenerable except by rewriting; WP-D §9 and WP-GF name every file |"
rows['A10'] = "| A10 | the provider and H | E6 | the frozen provider and H on this branch, `pipeline/prov/` (from `S/prov_p1A/`: storeprov 81e6e73f, hbind 318d04ce) and `pipeline/wph/` (`h.py` f9c4165b), commit 6eaba9e9; `S/wpprov2/` (25 MB, the patched provider, which supersedes `pipeline/prov/` for the run plan) scratch only, to be staged after hand-back (`pipeline/README.md`) | this branch (code and small records); bulk outputs to the checkpoint branch | the reports `notes/reports/WP-PROV.md`, `WPH.md` |"
rows['A11'] = "| A11 | the data checks and (X), (T): S-DATA's and WP-DN0/1's code and outputs (`S/sdata/` 48 KB, `S/rsdata/` 148 KB, `S/wpdn0/` 6.8 MB, `S/wpdn1/` 53 MB on 2026-12-13 at 05:00 UTC) | the continuation statement on which the corollary rests | scratch only; listed for staging after hand-back in `pipeline/README.md` | this branch (code and records), by the main line; bulk outputs to the checkpoint branch | `notes/reports/S-DATA.md`, `S-DATA-LEMMAS.md` |"
lines = t.split('\n')
done = set()
for i, ln in enumerate(lines):
    for k, v in rows.items():
        if ln.startswith('| %s | ' % k):
            lines[i] = v; done.add(k)
assert done == set(rows), done
t = '\n'.join(lines)

rep("b13fe4b and 27d25cc segment 5, head cbc0bcb); D*: not yet produced",
    "b13fe4b and 27d25cc segment 5; the head cbc0bcb carries the assembled case, `case.txt` 135.9 MB, sha256 51bac7e8…, with `digests.txt`, which `prodbg.py` reads, as STATUS.md's (1, D_A) production paragraph records); D*: not yet produced")
rep("| E3–E5 through `addq` | scratch |", "| E3–E5 through `addq`, on a copy (§3.2, E3) | scratch |")
rep("""**To move into the repository now (scratch only and needed):** A3, A4, A7, A8, A10, A11, and A6's configuration
file. (A12, P-CONT's draft, was saved to this branch while this document was written, and replaced by its reader's
fixed copy at 4685ca64.) A9 goes to the checkpoint
branch when the pass finishes, as planned.""",
"""**Still to move into the repository (scratch only and needed):** `S/wpprov2/` (A10) and A11, both scheduled in
`pipeline/README.md` ("To stage after hand-back"), and the jets-pass files installed after DONE.json (A8). A3 and A4 were
committed with this document (2268b2ab); A6, A7, A8 as it runs now and A10's frozen part with `pipeline/` (6eaba9e9).
(A12, P-CONT's draft, was saved to this branch while this document was written, and replaced by its reader's fixed copy
at 4685ca64.) A9 goes to the checkpoint branch when the pass finishes, as planned; until then the store is live and is
never to be touched.""")
rep("""and not in the list of files saved
to the checkpoint branch by 2026-12-06""", """(checked again by R-S-DN at 6eaba9e9), and not in the list of files saved
to the checkpoint branch by 2026-12-06""")

# 5
rep("""An analyst extends the script of A3 to the frame form""", """An analyst extends the script of A3 (run as A3 says) to the frame form""")
rep("""5. **(1, D_A) enclosures**, after the main line has (1, D_A)'s final store and H's run on it: a builder writes the
   `addq` module and the aggregator (E1–E5, E7), runs them on the store, and reads 𝔰_*^ℵ from H (E6). A reader reruns
   them.""", """5. **(1, D_A) enclosures**, after the main line has (1, D_A)'s final store and H's run on it. Preconditions: a copy of
   the store, restored from the checkpoint branch (A9) or copied after H's binding is recorded, never the main line's
   own; `case.txt` from the checkpoint branch (A5); the `wpd.py` then in force (A8). A builder writes the `addq` module
   and the aggregator (E1–E5, E7), runs them on that copy, and reads 𝔰_*^ℵ from H's output bound to the main line's
   digest (E6). A reader reruns them.""")
rep("""- Whether to move the scratch-only artefacts listed in §4 into the repository now.""",
    """- Whether to move the remaining scratch-only artefacts of §4 (`S/wpprov2/` and A11) into the repository now; the rest
  is there (§4).""")
# Risks
rep("""(1, D*); the frame form and the time-dependent weight are unmeasured.""", """(1, D*) (the last against (2, D*)'s budget); the frame form and the time-dependent weight are unmeasured.""")
rep("""- **Loss of scratch.** Every item marked scratch only in §4 is lost when the container is reclaimed; A3, A4, A8 and A10
  are not cheaply regenerable.""", """- **Loss of scratch.** Every item marked scratch only in §4 is lost when the container is reclaimed. A3, A4, A6–A8 and
  A10's frozen part are now in the repository; `S/wpprov2/` and A11 are not yet, nor the jets pass's store (A9) until
  the pass's `move`.""")
rep("""- **The collar below v = 1/2.** Whether the partition of unity of Appendix C is defined there was not checked (D6).""",
    """- **The collar below v = 1/2.** Settled (D6): Appendix C's partition of unity is defined there and only the element
  (1, 1) contributes; what remains is a value of ρ (E1).""")
rep("""repeat the measurement on the production ĝ through `prodbg.py` once A7 is in the repository.""",
    """repeat the measurement on the production ĝ through `prodbg.py` (in `pipeline/`, A7), which needs `case.txt` from the
  checkpoint branch (A5).""")

for o, n, k in R:
    c = t.count(o)
    if c != k:
        sys.exit('COUNT %d != %d for: %r' % (c, k, o[:90]))
    t = t.replace(o, n)
open(P, 'w', encoding='utf-8').write(t)
print('applied', len(R), 'rows', len(rows))
