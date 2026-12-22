## 13. The coordinator's three questions

**R-WP-G1's M2 holds** (by reading; my test of it was not run). h_conv l. 152 drops any consumers entry already in the case, and hbind binds only the inputs
named on its command line, so G's R_ρ and R₀, set by `rowc.py hconv`, can reach a BOUND set unbound (§4).
hbind should bind rowc; the fixed hbind does, with `--rowc` (M6), written and untested. R-WP-G1's interim pair `rowc.py hconv` then `rowc.py bindcheck`
keeps working beside it; with the fixed hbind the bindcheck is redundant, and binding `h_g.json` without `--rowc` is
refused.

**The ϖ′ clamp (R-WP-F1's m1) is applied, untested,** in `code_fix/cons/wpf/wpfrun.py` (dd45c6a6): `vp = np.maximum(ϖ′_lo, 0.0)`
in `EntryAleph._bo_lo`, the only place F uses ϖ′'s lower end (its upper end, used elsewhere, is untouched). What it
changes: no value the provider serves (storeprov hands out ϖ′ as before; the clamp is in the consumer); in F, only
Σ^Π's membership test and so the cover cells over which F's W is taken; on the stub nothing, since every stub cell's
lower end is already ≥ 0 (F on the stub proves Σ^Π on 100.0 % of the cells, and `np.maximum` is the identity there;
`tools/test_clamp.py`: ⟨T-CLAMP⟩). Through the p1A copy: ⟨CLAMP-RUN⟩. W-L2's own copy of wpfrun
(`cons/wl2/wpfrun.py`, 8639462e) keeps the unclamped line, so W-L2 on a store still proves Σ^Π on fewer cells than it
could; W-L2's figure is bound into nothing (m14), and I left it as it is. Anything that imports
`S/wpprov2/prov_p1A2/cons/wpf/wpfrun.py` directly (WP-F2's s_η0 producer reads prov_p1A2) gets the unclamped code;
it should read the install `P` of §11, as R-WP-F1's commands do through `WPF1_PROV=$P`.

**R-WP-F1's run procedure fits** (by reading) my §11 as C6a (F1-a), C7 (F1-b), C7a (F1-c), with these changes: its precondition 1
(code.md5 50e9f35f, wpfrun 903f8356, drun 8343db35) becomes the install check of C0, since `P` now carries the clamp
and the fixed drun; every drun and job.sh call gets `WPPROV_HOME=$P` (both default to WP-PROV2's directory, m17) and
every command `WPF1_PROV=$P`; the fixed drun's whole-string NAME test accepts its names (`pass_k/F1a`, `pass_k/F`,
`pass_k/F1c`) and logs (`pass_k_F1a.log` and the like). Its step numbers are WP-PROV2's; the map is at the end of §11.
`WPPROV_CASE` defaults to 1A in every consumer and is compared with nothing (m22); it is p1A's only case, so no figure
moves, and §11 sets it on every command. F1-d does not fit as written: "H takes s_ρ from cinf_k.json" has no route,
and the fixed hbind refuses a case file edited by hand after h_conv (§11, note on F1-d). WP-F2's s_η0, meant to run
after F1-c, has the same want of a route; until one exists H runs on the case's own s_ρ and s_η0. R-WP-F1's F1-d also asks that G's and H's outputs record SHA_u and the md5 of `cinf_k.npz`; nothing records them yet (rowc takes C_(∞,ρ) and C_(∞,0) as typed numbers), so §11 has the coordinator record them by hand at C9b.
