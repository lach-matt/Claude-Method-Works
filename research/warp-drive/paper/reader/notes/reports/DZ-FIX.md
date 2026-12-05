# DZ-FIX: Appendix C's level-four targets with the non-bound inputs made valid

S = the scratchpad. All work is in S/dzfix/. No repository file was edited and nothing was committed. The notes are in
S/dzfix/NOTES.md, and `python3 S/dzfix/table.py` prints every figure below from the records.

## 0. Result

- **With every input made valid as the brief specifies, every target pinned in Appendix C still holds.** Here "valid"
  means: DZ1 and ZT are the proved suprema over D^κ per case, and DZ2 and 𝔷 are proved bounds at each grid point. All
  four bounds get looser, by +0.10 to +0.26 decades.
- **The margin comes from a tightening, not from the corrections.** The proved pointwise DZ2 is about half the old
  estimate.
  - Suppose only the failing inputs are corrected and nothing is tightened. That means DZ1 raised to its proved
    supremum, and DZ2 and 𝔷 raised wherever they fell below the proof.
  - Then both targets fail in each of the three cases where DZ1 fails: (2, D_A), (1, D*) and (2, D*). They fall short
    by 0.038, 0.070 and 0.043 decades.
- **Round 24's (2, D*) pair holds at its old optimum.** The evaluation's own re-optimisation (largest f) moves to
  another choice. There f improves, but ρ falls below round 24's ϱ_t.

## 1. Pinned targets, full patch set

The full set P is dz1, zt, dz2 and zfrmax. Each run is level four, at the pinned μ, c_*, choice of options and
settings (ZSC in D_A; in D*, ZSC reproduces SCOPE-H's ZS, see §4).

A target holds if the new bound/10 is not stricter than the printed target. The movement is given in decades and is
the same for f and ρ unless two figures are shown.

| case | pinned ϱ_t / f | record ρ/10 / f/10 | new ρ/10 / f/10 | movement | new, rounded down | target |
|---|---|---|---|---|---|---|
| (1, D_A) | −20.79 / −21.17 | −20.78804 / −21.16075 | −20.53209 / −20.90480 | +0.25595 | −20.54 / −20.91 | holds |
| (2, D*), old optimum | −24.88 / −24.92 | −24.87698 / −24.91580 | −24.74461 / −24.78343 | +0.13237 | −24.75 / −24.79 | holds |
| (2, D*), re-optimised | (same) | (same) | −24.77987 / −24.78273 | ρ +0.09711, f +0.13307 | −24.78 / −24.79 | holds |
| (1, D*) | −27.87 / −28.04 | −27.86434 / −28.03298 | −27.72170 / −27.89034 | +0.14264 | −27.73 / −27.90 | holds |
| (2, D_A) | −20.14 / −20.18 | −20.13792 / −20.17133 | −20.01842 / −20.05183 | +0.11949 | −20.02 / −20.06 | holds |
| round 24 (2, D*), old optimum | −24.75 / −24.96 | −24.74040 / −24.95153 | −24.69277 / −24.90390 | +0.04763 | −24.70 / −24.91 | holds |
| round 24 (2, D*), re-optimised | (same) | (same) | −24.78444 / −24.90138 | ρ −0.04404, f +0.05015 | −24.79 / −24.91 | ϱ_t fails, f holds |

**No re-pinning is required for the full set.** Every new bound is looser than the printed one.

The new figures could be pinned instead. This is optional; they are larger than the printed ones:

| case | ϱ_t | f |
|---|---|---|
| (1, D_A) | −20.54 | −20.91 |
| (2, D*), at the pinned choice | −24.75 | −24.79 |
| (1, D*) | −27.73 | −27.90 |
| (2, D_A) | −20.02 | −20.06 |
| round 24 (2, D*), at its choice | −24.70 | −24.91 |

## 2. Attribution

Each entry is the movement in decades, the same for f and ρ. For (2, D*) it is taken at the old optimum.

| patch | (1, D_A) | (2, D_A) | (1, D*) | (2, D*) |
|---|---|---|---|---|
| dz1 alone | +0.01537 (2.19 → 2.13993, a tightening) | −0.03843 (1.78 → 1.95824) | −0.07032 (2.19 → 2.51618) | −0.04271 (1.78 → 2.17948) |
| zt alone | +0.00084 (1.41 → 0.32523) | +0.00063 (0.93 → 0.19212) | not run | not run |
| dz2 alone | **+0.23927** | **+0.15780** | **+0.21179** | **+0.17419** |
| zfrmax alone | no-op (old form ≥ Gram at every grid point) | +0.0000003 (68 points raised, none binding) | not run | not run |
| C = dz1, dz2max, zfrmax (correction only) | identical to the reference | −0.03843 | −0.07032 | −0.04271 |
| full set P | +0.25595 | +0.11949 | +0.14264 | +0.13237 |

Two things to read alongside the table:
- In (1, D*) and (2, D*), the effect of ZT is about P − C − dz2, which is ≤ +0.001.
- Wherever the parts were all run, they add up to the full set within 0.0012 decades.

**What causes the movement:**
- **DZ2 dominates.**
  - The old estimate HS·max(nX, Kmax) is 0.66 to 3.60 times the proved upper bound at the grid points, with a median
    of 2.0 to 2.2 per case.
  - Using the proved pointwise bound tightens the evaluation by 0.16 to 0.24 decades.
- **The DZ1 correction costs 0.038 to 0.070 decades** in the three cases where the record fails.
- **ZT is almost inert**, at ≤ 0.001 decades, even where it falls from 1.41 to 0.33.
- **Raising DZ2 and 𝔷 where the old values were below the proof changes nothing measurable.**
  - The old DZ2 was below the proved lower bound at 0, 2, 56 and 2 grid points in (1, D_A), (2, D_A), (1, D*) and
    (2, D*).
  - The old 𝔷, with the proved DZ1, was below the Gram bound at 0, 0, 6 and 4 points.
  - In all three failing cases, C equals dz1 alone to five decimals.

**Under correction only, six pins would need re-pinning:**

| case | C, ρ/10 rounded down | C, f/10 rounded down | printed ϱ_t / f |
|---|---|---|---|
| (2, D_A) | −20.18 | −20.21 | −20.14 / −20.18 |
| (1, D*) | −27.94 | −28.11 | −27.87 / −28.04 |
| (2, D*) | −24.92 | −24.96 | −24.88 / −24.92 |

## 3. Optimum and re-optimisation

The pinned figures used the old optimum.

- **(1, D_A), (2, D_A), (1, D*):** the optimum does not move in P, in C or in any single-patch run. The choices θ, t2,
  r, s_b, split and x are all identical. So re-optimising recovers nothing, and each figure is both at the old
  optimum and re-optimised. The closing gap moves (for example −0.015 → −0.003 in (1, D_A)), but the choice does not.
- **(2, D*):**
  - In the old record, θ = 0.8125 and θ = 0.875 were 0.0003 apart in f.
  - Patched, the evaluation's rule (largest f) picks θ 0.875 (split 0.9, x 0.45). It wins by 0.0007 in f and costs
    0.0353 in ρ.
  - The patched record's per-θ row at 0.8125 has every discrete choice equal to the pinned one. That row is the value
    at the old optimum: +0.13237 for both f and ρ.
  - The dz2 single behaves the same way. Under C the optimum stays at 0.8125.
- **Round 24 (2, D*):**
  - Re-optimisation moves the choice to θ 0.875, μ 1e-5, s_b 1e-4, split 0.95, x 0.45. At that choice f is 0.0025
    better than at the old optimum, but ρ is 0.092 worse: −24.78444 against −24.69277. So round 24's ϱ_t fails there.
  - At the old optimum (θ 0.8125, μ 3e-6, s_b 3e-4, split 0.9, x 0.85, identical in the patched per-θ row), both of
    round 24's targets hold.
- **The full set has no loss to recover.** Under C the evaluation's own search keeps the old optimum in all three
  cases, so re-optimising over its grid does not recover C's loss.

## 4. What was run

**Copies and patches:**
- levelJ_ref.py is a byte copy of S/pgrd25/levelJ.py (f8fc0999).
- levelJ_dz.py (2361a70b) is written by mkdz.py (1cc1c9ef) through exact, uniquely matched replacements.
- Each patch is switched by DZ_PATCH. With DZ_PATCH empty the copy behaves as before; it adds only a diagnostic
  `dzfix` entry and print lines.
- The switches:
  - dz1: the proved U per (seed, domain).
  - zt: the proved U.
  - dz2, and dz2max = max(old, proved): applied at lines 90 and 736.
  - zfrmax = max(Gram, old form): applied at line 337.
  - The DZ1 switch reaches every one of the 13 use sites, because the value is set at the top of the u* loop.
- runJ.sh is pgrd25/runJ.sh with paths only. Jobs ran through queue chains at nice 19, one at a time, each chain under
  100 minutes.

**Reproduction.** The unpatched copy reproduced every record at tolerance 0:

| record | leaves compared | result |
|---|---|---|
| (1, D_A) ZSC | 4,963 | byte-identical file, 836b88df |
| (2, D_A) ZSC | 4,963 | byte-identical file, 1988a686 |
| (1, D*) against SCOPE-H's ZS | 4,975 | every common leaf equal |
| (2, D*) against SCOPE-H's ZS | 4,975 | every common leaf equal |
| round 24 base/_w5s | 16,742 | every common leaf equal |

- The new records add only round 25's diagnostic leaves.
- In D*, round 25's free choice ZSC (SH_YCON off) reproduces SCOPE-H's ZS exactly, so the D* runs use ZSC.
- Round 24 was run with levelJ and no SH switches. Every hunk where levelI and levelJ differ is SH-gated.
- It was run with the same four μ values as round 24, because levelJ couples the μ list: mref = the median of MUS, and
  the face optimisation's ex1 term.

**Proved inputs (thin balls, not per-cell tables):**
- Each of the 26,640 grid points per seed is enclosed in a box at most 2⁻²⁴ wide per axis.
- Two pieces of S-RIG code (S/rig5w/, imported, not edited) give the bounds:
  - tier2g.side_bounds at TMK order 1;
  - order2's order-2 Gram part for max_Z|D̂²Z|.
- On a test, the order-1 and order-3 upper bounds agree to 4.6e-12.
- Cost and precision: about 26 minutes per seed, relative width ≤ 1.1e-5. Script encl.py (da760bf2); outputs
  encl_s1.npz (8d96b812) and encl_s2.npz (597f3ac6).

**Mapping to S-RIG's chart:**
- Both sides use the same chart (t, σ, x).
- In every run, the evaluation's own |T| and |D̂T| lie inside the enclosures at all 26,640 points of both seeds, in
  both directions. The relative deviation is ≤ 6e-13.
- At S-RIG's own validation points (rig5w/val_o2d_s{1,2}.json, 23 points), encl.py reproduces S-RIG's recorded
  enclosures to 7.4e-14 (mapval.py, mapval.json).
- The first in-run check also compared the program's Kmax² with tier2g's K2max, and aborted. This was a mismatch of
  definitions, not of mapping:
  - the program's Kmax² is λ̄_M, the maximum over the whole rotation orbit;
  - tier2g's K2max is max(|K₁₂|², |K₃₄|²).
  K2max is now recorded only as a diagnostic.

## 5. Caveats

1. **Some grid points lie outside D^κ.**
   - The evaluation takes its supremum over u ≤ u* (all v and x). That set includes points outside D^κ, because of the
     tilt.
   - At those points the pointwise enclosures exceed the D^κ suprema that dz1 and zt use:
     - (1, D*): max|D̂Z| reaches 2.55265 against 2.51618, at 6 points; |D̂T| reaches 1.41221 against 1.32790, at 8
       points.
     - (2, D*): max|D̂Z| reaches 2.19209 against 2.17948, at 4 points.
     - D_A: none.
   - The brief's D^κ suprema were used. A variant with constants valid over the whole grid was not run.
   - DZ2 and 𝔷 are bounds at each grid point, so they are valid inside and outside D^κ.
2. **The old DZ2 also fails at the evaluation's own grid points**, beyond RIG-S3-A2's 480 points. This includes two
   seed-2 points, in (2, D_A) and in (2, D*).
3. **𝔷 was taken as max(Gram, old form), so 𝔷 contributes no tightening.** Pure Gram would tighten further: the old
   form over Gram has a median of 1.07 to 1.35. That variant was not run.
4. **Not run:**
   - level six;
   - round 24's correction-only run;
   - the zt and zfrmax singles in D*;
   - the pure-Gram 𝔷 variant.

## 6. Files (S/dzfix/)

- **Evaluator:** levelJ_ref.py, levelJ_dz.py and mkdz.py.
- **Proved inputs:** encl.py, encl_s{1,2}.npz, mapval.py / mapval.json and anaencl.py / anaencl.json.
- **Runners:** runJ.sh, runJx.sh (unused), chainQ.sh, chainQ2.sh, popfit.py and queue.txt.
- **Records:** levelV_s{1,2}_4_{-2.0,-1.1}_vq_dDK_ZSC_{ref,P,C,dz1,dz2,zt,zfrmax}.json for the cases run, and
  levelV_s2_4_-1.1_vq_dDK_R24_{ref,P}.json. Their logs are j_*.log.
- **Comparison:** cmprec.py, summ.py and table.py.
- **Run log:** runs.done.
- **Notes:** NOTES.md.
