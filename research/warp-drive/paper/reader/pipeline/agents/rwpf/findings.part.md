**M1 (𝔤₁ is not the text's in three of the four cases).** `S/wpf/wpfrun.py` line 274 and `S/wpf/wpfnodes.py` line 27
pass `sflat = 3e-4` to PORT-B's `EntryP0` in every case, and `pb/entry_p0.py` line 26 forms 𝔤₁ = (1 + 2·sflat)(1 + 2u)
from it. The text's 𝔤₁ is 1 + 2𝔰_♭ (5623) with the case's 𝔰_♭: 1.0006 at (1, D_A), 1.0002 at (2, D_A) and (2, D*), 1.002
at (1, D*). At the seed-2 cases the run's 1.0006 is larger (valid). At (1, D*) it is smaller, so the run's 𝔤₁C_S^(h,Ω),
and C_P⁰ wherever that branch leads (43 % of the three-level query cells), is 6.1·10⁻⁴ decades below the text's and not an
upper bound of it. The report calls 1.0006 "the text's 𝔤₁" in all four cases (lines 683, 862, 1034, 1228), and §2.4 does
not list 𝔰_♭ among the run's inputs. No W moves: recomputed from WPF's saved query cells with the text's 𝔤₁
(`chk/g1chk.py`), W changes by less than 2·10⁻¹⁶ decades in every case, because the cells where 𝔤₁C_S^h leads stay 0.95
to 4.2 decades below W; @@FIXS1@@ Fix: pass the case's 𝔰_♭ (`S/rwpf/code_fix/wpfrun.py`, `wpfnodes.py`) and correct the
four sentences and §2.4 (fixed copy). Graded M because the run's quantity at (1, D*) is not the text's and the report
states a false figure; no bound reported for W is affected.

**m1 (two validation rows are consistency checks, and a T6 control sits on one of them).** Report rows
"k₁^(N−1,μ,p) (6865)" (lines 521, 730, 901, 1100) and "k₁^(N−1,μ,r) (8544)" (524, 733, 904, 1103); `validate.py` lines
49, 76–77 and 81–83; `selftest.py` line 199. The comparators are not evaluator arrays: the k₁^p row feeds `wpf.k1_p` with
alk_ev, which validate.py recovers from the evaluator's K1M by inverting the same formula, and the k₁^r row compares
`wpf.k1_r` with K1M − KSK(1 + μ^(1/2)DZP) + KRR(1 + μ^(1/2)DZP), built from K1M by the text's substitution. Both agree
to rounding, which shows the transcription is consistent with its own inversion, not that it reproduces the evaluator.
T6's mutant "k₁^p without (1 − 𝔰₁)⁻¹" is measured on the first row, so an error shared by `wpf.k1_p` and the inversion
would pass. The row with the text's α^ℵ (`F5_k1p_mu_N-1_textalpha`, line 79) is independent of the inversion and agrees
to 1.2·10⁻¹⁵ in log10. No bound changes. Fix: label the rows (fixed copy) and measure the mutant on the independent row
(`S/rwpf/code_fix/selftest.py`); @@FIXST@@

**n1.** Report §1.1, trace table (lines 128–139): the steps 6581 (the factor 2 in front of the maxima defining C_P^v by
1/(1 − 𝔵), lem:tl5-hfy-abs) and 6702 (𝔵^z for 𝔵, lem:tl5-hfz-abs) are missing between 6415 and 9566–9568. The conclusion
(the text's factor is (1 − 𝔵^ψ_q)⁻¹) stands. Fix: two rows added (fixed copy).

**n2.** Report line 641 and the docstring of `S/wpf/prov4.py`: CSH = C2(RK(r), 1, 1) is levelM_dz line 806, not 807
(807 is FR). Fix: 806 (fixed copy; `S/rwpf/code_fix/prov4.py`).

**n3.** Report §2.3 (line 342) and `bnbw.py`: the lower bound L is said to be evaluated with φ rounded down and the
entry's lower end, but the last two products are rounded to nearest, so L can exceed the attained value by about two
ulps. Against slacks of 7·10⁻⁵ to 10⁻⁴ decades nothing changes. Fix: say so (fixed copy), or round those products down.

**n4.** Report §2.2 item 3, `wpfrun.ChartStub._rng` (lines 68–72): each cell is shrunk by 10⁻⁹(1 + max|grid|) at both
ends before its block is located, so a cell edge that close inside a node loses the node beyond it; and the 200-node map
check tests one of the four cell providers at zero-width cells only. FLOAT stub, negligible. Fix: say so (fixed copy).

**n5.** Report lines 81, 1287, 1365: the proved-parts rise at (2, D*) is given as +0.86 decades; it is 15.343142 −
14.488177 = 0.854965, +0.85 at two places (the +0.8550 of the §4.5 table is right). Fix: +0.85 (fixed copy).

**n6.** Report line 1352: "the steps stay at 0.02–0.04 decades at (2, D*)"; after the first fall (0.0550) they are
0.0160, 0.0179, 0.0359 and 0.0246. Fix: 0.016–0.036 (fixed copy).

**n7.** Report §1.6 (F7): the C₁ bracket is evaluated with ℓ_γ = 0 (validate.py; PORT-B's `entry_pi2` line 129), the
text's value when the forms are constant along the curves (9165, 9231); the report does not say so. Fix: one sentence
(fixed copy).
