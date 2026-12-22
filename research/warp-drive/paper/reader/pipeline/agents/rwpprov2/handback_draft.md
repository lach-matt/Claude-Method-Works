R-WP-PROV2 hand-back.

VERDICT: CONFIRMED WITH THE FIXED COPY AND FIXED CODE.

FINDINGS
M1 h_conv l.141,179-186 / hbind bind: with --store, --F-base/--G-base put the hand case's value (moved by a difference to an unbound file) into H's rows, and hbind bound it (hand log10 W 11.346 bound while the set recorded F's 12.322; any W with another base). Fixed: refused in both.
M2 hbind bind: the case file's rows were never compared with what h_conv writes; rows' W edited to 1000 after h_conv were BOUND. Fixed: h_conv records its arguments; hbind redoes the conversion and refuses any difference.
M3 h_conv l.157-217: a conversion the provider refused (tB2b: all 7 K3 rows and every G_rho, 15 refusals) still wrote a hand-K3 case, and hbind bound it; hbind's positive control was such a set, so it did not show served values reaching H. Fixed: any served-value refusal writes no case; controls run on served values via a fixture.
M4 h_conv l.118-119: W and S_F labels typed; with --store a typed PROVED would reach H while F says FLOAT. Fixed: label taken from the output; a differing typed label refused.
M5 report §10 step 1a + precheck l.77-79: one precheck for two moments (K3-DEC §7 step 1 and after the post-passes); its retol remedy is forbidden at the later one, and no check sees an addq (no claim), so the plan can lead to a retol while an addq writes. Fixed precheck (/proc scan, message, docstring); plan A0/C1.
M6 (R-WP-G1 M2, confirmed) h_conv l.152 replaces consumers, hbind ignores entries other than F, G: G's R_rho, R_0 set by rowc.py hconv reach a BOUND set with no store digest or s1 (demonstrated); applied before h_conv the entry is dropped and the rows kept. Fixed: hbind --rowc third bound input (unbound rowc refused); h_conv refuses an already converted case.
⟨MREST⟩
