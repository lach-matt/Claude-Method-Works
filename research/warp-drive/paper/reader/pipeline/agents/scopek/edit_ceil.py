"""SCOPE-K: rewrite the level-four D_A ceilings into two (K, no S_M; K, no closing). Asserted replacements."""
def rep(p, pairs):
    s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:80], s.count(a)); s = s.replace(a, b)
    open(p, 'w').write(s)

rep('draft_s2.md', [
("""- **K, no closing** (K's switches and SK_NOCL = 1): the closing dropped, so the figure is 𝔰_\\*'s alone; the ceiling of
  every lever on S_F and S_M after K.""",
"""- **K, no S_M** (K's switches and SK_NOSM = 1): the S_M family dropped (S_tot = S_F in the closing, 𝔯_M = 𝔯_M⁰ = ε_M = 0
  in the routes), S_F kept; the ceiling of every lever on S_M after K;
- **K, no closing** (K's switches and SK_NOCL = 1): the closing dropped, so the figure is 𝔰_\\*'s alone; the ceiling of
  every lever on S_F and S_M together after K."""),
("""| K, no closing | [[NC1f]] | [[NC1g]] | [[NC2f]] | [[NC2g]] | the ceiling of every lever on S_F and S_M: [[NCs1]] / [[NCs2]] above K; [[NCb]] |""",
"""| K, no S_M | [[NS1f]] | [[NS1g]] | [[NS2f]] | [[NS2g]] | the ceiling of every lever on S_M: [[NSs1]] / [[NSs2]] above K; [[NSb]] |
| K, no closing | [[NC1f]] | [[NC1g]] | [[NC2f]] | [[NC2g]] | the ceiling of every lever on S_F and S_M together: [[NCs1]] / [[NCs2]] above K; [[NCb]] |"""),
("""  the condition as well. After K the figure is bound by 𝔰_\\*, with the closing 0.012 away at K's point. That distance is not a bound,
  since the rule re-optimises (at P′'s point 𝔰_\\* was 0.010 away, yet K gained 0.040 more than P′); the bound is the
  run with the closing removed (K's switches and SK_NOCL, row "K, no closing"), the best figure 𝔰_\\* allows on the
  rule's grid. So **no further lever on S_M or S_F can give more than [[NCs1]] at s1 and [[NCs2]] at s2**; what moves
  the figure next is 𝔰_\\*'s lead entry 𝔨_rec, the same entry as at D\\*.
""",
"""  the condition as well. After K the figure is bound by 𝔰_\\* at s1, with the closing 0.012 away at K's point, and by the
  closing at s2, with 𝔰_\\* 0.022 away. Neither distance is a bound, since the rule re-optimises (at P′'s point 𝔰_\\* was
  0.010 away, yet K gained 0.040 more than P′). Two runs bound what is left, each the best the rule's grid allows:
  - **with the S_M family dropped and S_F kept** (row "K, no S_M"), the figure rises [[NSs1]] / [[NSs2]] above K, so no
    further lever on S_M, the integral rule among them, can give more. [[NSmove]]
  - **with the closing dropped** (row "K, no closing"), it rises [[NCs1]] / [[NCs2]], the most any lever on S_F and S_M
    together can give. The optimum moves to x 0.8 / 0.75, where the closing would be 0.849 / 1.025 decade short.

  K turns S_M from the larger part of the closing's S_tot into the smaller: S_M leads S_F by 0.113 / 0.078 decade at the
  writer's optimum, and S_F leads S_M by 0.348 / 0.564 at K's (computed, records SMab and the rule's S_F, S_M). What lies
  between the two ceilings needs S_F lowered, and I did not scope S_F. Beyond the closing, what moves the figure is
  𝔰_\\*'s lead entry 𝔨_rec, the same entry as at D\\*.
"""),
])

rep('draft_s14.md', [
("""  0.122 of the 0.136 at s1 (§2.1), and after K, with the closing removed altogether, the figure rises only [[NCs1]] at
  s1 and [[NCs2]] at s2 (computed, §2.1), which bounds every further lever on S_F or S_M, the integral rule included.""",
"""  0.122 of the 0.136 at s1 (§2.1), 0.013 / 0.010 short of it. After K, with the S_M family dropped altogether, the
  figure rises [[NSs1]] at s1 and [[NSs2]] at s2 (computed, §2.1); that bounds every further lever on S_M, the integral
  rule included. How much of that ceiling the rule would take I did not measure."""),
])

rep('draft_sum.md', [
("""  D_A figure is bound by 𝔰_\\* at s1 (closing 0.012 away) and by the closing at s2 (𝔰_\\* 0.022 away), with 𝔨_rec leading
  𝔰_\\*. With the closing removed altogether it rises only [[NCs1]] / [[NCs2]] more (computed), which bounds every
  further lever on S_F or S_M.""",
"""  D_A figure is bound by 𝔰_\\* at s1 (closing 0.012 away) and by the closing at s2 (𝔰_\\* 0.022 away), with 𝔨_rec leading
  𝔰_\\*. Two runs bound what is left (computed):
  - with the S_M family dropped, it rises [[NSs1]] / [[NSs2]] more, the ceiling of every further lever on S_M;
  - with the closing dropped, it rises [[NCs1]] / [[NCs2]] more, the ceiling of S_F and S_M together.

  K makes S_F the larger part of the closing (0.35 / 0.56 decade over S_M at K's optimum). What lies between the two
  ceilings needs S_F lowered, and S_F is the one part of the closing I did not scope."""),
("""- **The levers are running out.** After K every case at both levels is bound by the recovery entry, or (L4 s2 D_A) within
  0.022 of it, and that entry is at the floor of its construction. This scope leaves about 0.15 / 0.23 at level four D_A,
  0.006–0.010 at D\\* (J, at both levels) and 0.001–0.002 at level six D_A. Beyond that, every case needs a different
  construction of the recovery, or a lemma on the coupling; a sharper constant in the present one will not do.""",
"""- **The levers of this scope are running out.** After K every case at both levels is bound by the recovery entry, or
  (L4 s2 D_A) within 0.022 of it, and that entry is at the floor of its construction. This scope leaves about 0.15 /
  0.23 at level four D_A, 0.006–0.010 at D\\* (J, at both levels) and 0.001–0.002 at level six D_A. One part of the
  present construction is left unpriced: at level four D_A the closing's S_M can give at most [[NSs1]] / [[NSs2]] more
  after K, and S_F with it at most [[NCs1]] / [[NCs2]] (ceilings, not levers). Beyond that, every case needs a different
  construction of the recovery, or a lemma on the coupling; a sharper constant in the present one will not do."""),
])

rep('draft_s4.md', [
("""    These gains are exposed through their ceiling. After K the figure is bound by 𝔰_\\* through 𝔨_rec, or
    lies 0.012 / 0.022 from it, with C_P⁰ next. If valid inputs raise 𝔨_rec, 𝔰_\\* binds lower and K's gain is cut to
    the new ceiling; that could happen in every case but s1 D_A through DZ1, and at s1 D_A through DZ2 and 𝔷. The cut would
    be largest at s2, where the closing binds with 𝔰_\\* only 0.022 away. The ceiling run (K, no closing) is 𝔰_\\*'s
    alone, so it is the most exposed figure in §2.1.""",
"""    These gains are exposed through what binds after them. After K, 𝔰_\\* binds through 𝔨_rec at s1 and lies 0.022
    from binding at s2, where the writer's optima had it 0.049 / 0.058 away. If valid inputs raise 𝔨_rec, 𝔰_\\* falls in
    every run and binds at K's point first. Held at the two optima, K's gain would fall by at most 0.049 / 0.036, to the
    difference of 𝔰_\\* between them, 0.103 / 0.198 (deduced from the records; the rule re-optimises both runs, so this
    is an estimate, not a bound). That could happen in every case but s1 D_A through DZ1, and at s1 D_A through DZ2
    and 𝔷.
  - **The two ceilings of §2.1** (K, no S_M; K, no closing) are set on 𝔰_\\*'s side, by leps_s (levelK.py:2336), which
    falls one for one with lsupW, the supremum of 𝔰_\\*'s entries. So they carry DZ1, DZ2 and the coupling through
    𝔨_rec and are the most exposed figures of §2.1. The lead of S_F over S_M after K does not run through S_M, whose
    value carries none of the four (above); S_F I did not trace."""),
])

rep('draft_s6.md', [
("""   - After K the figure is bound by 𝔰_\\* through 𝔨_rec (0.064 over C_P⁰ at s1 [[K2b2]]), and with the closing removed
     altogether the figure rises only [[NCs1]] / [[NCs2]] above K (computed), so S_M is spent: no further lever on S_F
     or S_M can buy more than that.""",
"""   - After K the figure is bound by 𝔰_\\* through 𝔨_rec at s1 (0.064 over C_P⁰ [[K2b2]]) and by the closing at s2. With
     the S_M family dropped it rises [[NSs1]] / [[NSs2]] above K, the most any further lever on S_M can buy; with the
     closing dropped it rises [[NCs1]] / [[NCs2]], and the difference needs S_F, now the larger part of the closing
     (0.35 / 0.56 decade over S_M), which this scope did not price (computed)."""),
("""   - the integral rule, at most [[NCs1]] / [[NCs2]] after K (the ceiling of §2.1);""",
"""   - the integral rule, at most [[NSs1]] / [[NSs2]] after K (the ceiling of S_M, §2.1); before X it stood 0.013 /
     0.010 beyond P;"""),
("""**Are the levers running out? Yes, for the present construction.** After K, every case at both levels is bound by
𝔰_\\* through the recovery entry (𝔐^(2) at level six, 𝔨_rec at level four), or, at L4 s2 D_A, has 𝔰_\\* within [[K2s]] of
the closing; and at L4 D_A no lever on S_F or S_M can add more than [[NCs1]] / [[NCs2]] (the closing removed, computed). That entry is at the floor of its construction:""",
"""**Are the levers running out? Yes, for the present construction, with one part unpriced.** After K, every case at both
levels is bound by 𝔰_\\* through the recovery entry (𝔐^(2) at level six, 𝔨_rec at level four), or, at L4 s2 D_A, has
𝔰_\\* within [[K2s]] of the closing. At L4 D_A the closing still holds room: no lever on S_M can add more than [[NSs1]] /
[[NSs2]], and levers on S_F with it no more than [[NCs1]] / [[NCs2]] (ceilings, computed); S_F is the one part of the
present construction this scope did not price. The recovery entry is at the floor of its construction:"""),
("""any lever on S_M at most [[NCs1]] |""", """S_M at most [[NSs1]], S_F and S_M at most [[NCs1]] |"""),
("""any lever on S_M at most [[NCs2]] |""", """S_M at most [[NSs2]], S_F and S_M at most [[NCs2]] |"""),
("""So round 26 can take about 0.15 / 0.23 at level four D_A and about 0.01 elsewhere from this scope; beyond that, every case
needs the recovery entry itself sharpened,""",
"""So round 26 can take about 0.15 / 0.23 at level four D_A and about 0.01 elsewhere from this scope. Beyond that, level four
D_A has the closing's ceilings above, which only a lever on S_M or S_F can reach; every other case needs the recovery
entry itself sharpened,"""),
])
print('ok')
