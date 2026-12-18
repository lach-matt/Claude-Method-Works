import sys
P = sys.argv[1]
t = open(P, encoding='utf-8').read()
R = []
def rep(old, new, n=1):
    R.append((old, new, n))

rep("""whose draft by P-CONT is saved on this branch as `proofs/P-CONT.md` (md5 606cabd5, commit
eeb34c03) and is to be merged when its markers close. If the merged label or parts differ, the corollary follows them.""",
"""whose draft by P-CONT is on this branch as `proofs/P-CONT.md`, now in its reader's fixed copy (md5 c59b09d2,
commit 4685ca64, review `notes/reviews/R-P-CONT.md`; S-DN read the draft at md5 606cabd5, and the fixed copy keeps the
statement of `thm:tl5-beyond` word for word). It is to be merged when its markers close, possibly one case at a time
(its §6). If the merged label, cases or parts differ, the corollary follows them: it is stated only for the cases of
`thm:tl5-beyond` that are merged, each with its own double-null marker.""")
rep("(`proofs/P-CONT.md` §2.6,\n  and its §5 item 6)", "(`proofs/P-CONT.md` §2.6, new text\n  at lines 332–366, and its §5 item 6, line 736)")
rep("""the markers are
Appendix C's certificates, the data checks and (X), (T)).""", """the markers are
Appendix C's certificates, parameters and targets, the rate markers `computational-appc-rates-*` that P-CONT's site 2.14
adds to Appendix C, the data checks and (X), (T), as P-CONT's §4 lists them per case).""")
rep("(`proofs/P-CONT.md` lines 106–125)", "(`proofs/P-CONT.md` lines 115–135)")
rep("""claimed ...", `proofs/P-CONT.md` §2.6),""", """claimed ...", `proofs/P-CONT.md` §2.6, lines 353–354),""")
rep("""The conditional sentences that P-CONT leaves alone,
  87:2010–2011, 87:4747–4751 and 87:5155–5160, stay as they are.""", """The conditional sentences stay as they are: 87:2010–2013,
  which P-CONT's site 2.15 rewrites to say the passage holds "under explicit conditions on the two metrics", and
  87:4747–4751 and 87:5155–5160, which P-CONT leaves alone (its §5, lines 782–784).""")
rep("""- Appendix C: a subsection giving the double-null enclosures per case and the three markers, and a row in
  `sec:appc-outcomes` (C:1229).""", """- Appendix C: a subsection giving the double-null enclosures per case and the three markers, and a row in
  `sec:appc-outcomes` (C:1229); by then Appendix C carries P-CONT's site 2.14 (the rate markers), so its line numbers
  will have moved.""")
rep("""this branch, `proofs/P-CONT.md` (md5 606cabd5, commit eeb34c03); P-CONT's working notes remain in scratch (`S/pcont/`)""",
    """this branch, `proofs/P-CONT.md`, R-P-CONT's fixed copy (md5 c59b09d2, commit 4685ca64; the draft S-DN read was 606cabd5, commit eeb34c03); P-CONT's and R-P-CONT's working notes remain in scratch (`S/pcont/`, `S/rpcont/`)""")
rep("""(A12, P-CONT's draft, was saved to this branch while this document was written.)""",
    """(A12, P-CONT's draft, was saved to this branch while this document was written, and replaced by its reader's
fixed copy at 4685ca64.)""")
rep("""The corollary's wording follows P-CONT's statement; if its label, cases or""",
    """The corollary's wording follows P-CONT's statement. Its reader's fixed copy
  (c59b09d2) kept the label, the cases and the conclusion, and its §6 lets the cases be merged one at a time, in which
  case the corollary is stated for the merged cases only; if its label, cases or""")

for o, n, k in R:
    c = t.count(o)
    if c != k:
        sys.exit('COUNT %d != %d for: %r' % (c, k, o[:90]))
    t = t.replace(o, n)
open(P, 'w', encoding='utf-8').write(t)
print('applied', len(R))
