import sys
p='/home/user/Claude-Method-Works/research/warp-drive/paper/reader/STATUS.md'
t=open(p,encoding='utf-8').read()
def rep(a,b):
    global t
    assert t.count(a)==1, (t.count(a), a[:60])
    t=t.replace(a,b)
rep('## Work in progress (2026-12-05, 17:55 UTC)','## Work in progress (2026-12-05, 21:00 UTC)')
rep('''- SCOPE-L, the scope of round 27: S_F at level four D_A (the one part of the closing not yet priced), the coupling part
  of C₁, and whether a different construction of the recovery entry could lower it.
''','''- Round 27 (P-GRD27), the writer: at level four D_A, the products 𝔓 counted by the kinds of their two factors (the
  recovery entry only where the first factor is D̂²h, 𝔷 only where it is needed), and at both levels a bound of the
  same-level part of the coupling row of C₁ with no Schur factor. SCOPE-L priced them at +0.079 / +0.280 at level four
  D_A (seed 1 / seed 2, a model of the count) and +0.006 to +0.039 elsewhere.
''')
rep('''  four pinned cases reproduce exactly before the patch; at (1, D*) the correction alone tightens the targets by 0.07,
  the correction with the proved tightenings loosens them by 0.14.''','''  four pinned cases reproduce exactly before the patch. The correction alone tightens the targets, by 0.07 at (1, D*)
  and 0.04 at (2, D_A); the correction with the proved tightenings loosens them, by 0.14 at (1, D*), 0.26 at (1, D_A)
  and 0.12 at (2, D_A), and keeps round 24's (2, D*) pair at its pinned choice of options.''')
rep('''- The reference rerun s1C_r (layout B, M = 184): 8 of 30 columns done, about 5 h per column.
- Production segment 0 of (1, D_A): 372 of 480 cells at 17:54 UTC; it should end near 2026-12-06 02:00 UTC. Then''','''- The reference rerun s1C_r (layout B, M = 184): 9 of 30 columns done, about 5 h per column.
- Production segment 0 of (1, D_A): 399 of 480 cells at 19:44 UTC; it should end near 2026-12-06 01:30 UTC. Then''')
rep('''**Done since 13:35.** RIG-LIE2''','''**Done since 13:35.** SCOPE-L (notes/reports/SCOPE-L.md): at level four D_A, 97 % of S_F is the word-by-word term,
which pays 7², the Gram constant 𝔷 and the recovery entry on every monomial; counting the products by kind takes most of
it, and products over the words for every monomial (S1) would take more, at the length of a lemma as long as the one
it replaces. A bound of the coupling row with no Schur factor reaches every case. No other construction of the recovery
entry was found: the present one is at its floor for the seven fields, and everywhere but level four D_A the figure is
bound by it, 0.14 to 0.36 decade ahead of the next entry. The rule for 𝔫 has nothing left. RIG-LIE2''')
rep('''0.01–0.02, of the D* cases by at most 0.01); round 27 from SCOPE-L; production''','''0.01–0.02, of the D* cases by at most 0.01); round 27's reader and merge; production''')
open(p,'w',encoding='utf-8').write(t)
print('ok')
