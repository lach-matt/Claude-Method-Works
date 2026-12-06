The changes are in a copy, `S/rphic/code_fix/` (from `S/rphic/code/`, itself byte-identical to `S/phic/`). Only
`phic.py` changes: md5 024b73121e97a2c8f1603d0de76572fe → 22124672fdf976e7f4e34412b41f5f84. `diff code/phic.py
code_fix/phic.py` shows exactly these three:

1. **Line 86, F3/m1:** under `PHIC_IRHO=rinv4`, ρ⁻¹ is formed as √72 (R⁻¹)⁴ (`iR = R.recip(); iR2 = mul(iR, iR);
   irho = smul(mul(iR2, iR2), math.sqrt(72.0))`) in place of `smul(mul(Rsq, Rsq).recip(), math.sqrt(72.0))`. It is the
   same quantity, enclosed by the same rigorous TMK operations; the default is unchanged. I left it as a switch, not the
   default, because I measured it at six cells only.
2. **After line 1044, n8:** `assert all(v.c.c.shape[0] == TK.kc() for v in Fj.values()), 'jets of another
   Taylor-model order than K'`.
3. **Lines 1073–1075, n5:** `rhoP`'s conditional with two equal branches collapsed to one expression.

I also tried a margin in `element_cells` for n4 (endpoints clipped to [−1, 1] after an outward nudge). It broke the u*
edge: the computed chart end is 1 + 4.4 × 10⁻¹⁶, the clip cut the cover 4.4 × 10⁻¹⁶ short of it (`out/chk_grid_fix.log`,
"t True False" at S1(2,·) and S2(1,·)), so I reverted it. n4 stays a note.

**Re-runs on the fixed copy** (each at nice 19, one thread, one at a time):

| test | result | against the original |
|---|---|---|
| `phic.py --selftest` (`out/selftest_fix.log`) | PASS, 244 s wall, 130 CPU-s, 921 MB | every figure identical to `out/selftest_r.log` and the builder's `selftest3.log` |
| `PHIC_IRHO=rinv4 phic.py --selftest` (`out/selftest_rinv4.log`) | ⟦STRINV4⟧ | ⟦STRINV4CMP⟧ |
| `t11.py` (`out/t11_fix.log`), the jets path with the n8 assertion | order 4 vs 3: 4.68 × 10⁻¹⁵; order 5 vs 3: 9.47 × 10⁻¹⁵; 213 s, 857 MB | identical to the builder's (`out/jobB.log`); the assertion holds on the correct path |
| `chk_grid.py` (`out/chk_grid_fix2.log`) | all 14 covers contiguous and complete; 1,296 / 1,728 / 2,448 cells; 15,552 and 14,976; u* edge margin 5.96 × 10⁻⁸ (2⁻²⁴) | identical to the original code |
| `exp_irho.py` default (`out/exp_irho_code.log`) | A(1,0): thin 31.26, iso4 4,840 at k3 | identical to the builder's `t12_A10.json`; A(0,0) iso4 identical to the validation table (5,785) |
| `exp_irho.py` rinv4 (`out/exp_irho_rinv4.log`) | the table in §5 (F3) | thin cells unchanged; every wider cell tighter |

**The jets-order mismatch fails loudly** (`S/rphic/tkmix.py`): a K = 4 TMK handed to K = 3 tables raises `ValueError`
(a reshape) in `mul` and `recip`; `add` and spread do not raise, but every jet passes through a product before it is
used. So n8 is a robustness nit, not a hole; the assertion only makes the message plain.

**Not changed:** `vcell.py`, `vdiag.py`, `val.py`, `t9`–`t13`, the engine and `fl/gres5.py`. My own instruments
(`pnodes.py`, `fdiag.py`, `chk_grid.py`, `tkmix.py`, `exp_irho.py`) are new files in `S/rphic/` and import the copy.
