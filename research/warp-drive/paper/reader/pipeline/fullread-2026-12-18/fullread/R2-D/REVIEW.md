# Second reading, batch D: RR03 and RR11

Written 2026-12-18, 07:10 UTC, by the second reader of batch D, under BRIEF-RR2.md (md5 aa9d85e75675496d48db9b5e0c1b4ddc).

Files read, with md5 at the start of the reading (unchanged at the end; the paper was never written):
chapters/10-bondi.md 30eeac06680f659e5f9073a71ebaacf2, chapters/26-s07-energy.md 2a1fb9ba24ca49141801283b0550ea60,
STYLE.md 991a0b238a9ae05b937fe81a2a2d67a4, assemble.py d959d1a073431fc9b5940f4cbf7f9e2e, lint.py
1700b9502f4b0f0e7f5dd566d8f43c71. Also read, for the cited statements and the uses of labels: 03-theorems.md 212–240,
24-s05-dynamics.md 482–560 and 1165–1240, 25-s06-regularity.md 302–306 and 490–565, 28-s09-forward.md 1845–1858,
71-explicit-constants.md 1150–1175 and 1278–1292. PAPER.md was only searched. Referee files: RR03/FINDINGS.md
(e0943636…), RR03/patches.json (807582c4…), RR11/FINDINGS.md (c5c6c700…), RR11/patches.json (d4a640f1…), and both
units' checks. Line numbers below are those of the md5s above; "10:" is 10-bondi.md, "26:" is 26-s07-energy.md.

Tools: Python 3.13.18, sympy 1.14.0 and mpmath 1.3.0 (exact symbolic and rational arithmetic, mpmath only inside
RR11's c06). My own scripts and every output are in R2-D/checks/.

---

## RR03 (Chapter 10, 10-bondi.md 1–840): CONFIRMED WITH CHANGES

The only change from RR03/patches.json is the file field. The referee wrote "chapters/10-bondi.md", and the final has
"10-bondi.md", as the other units' finals do. The texts of all eight patches are unchanged.

### RR03-m1 (m): CONFIRMED, grade m

The finding is right. eq:bondi-shifts (10:354–355) gives ν and ρ only to order ς^(J−2), with remainders E_((J−1)/2).
10:487 says only that "the remainder of ρ is algebraic in those of (i)–(ii) and of u". 10:494 then claims every Bondi
function to order ς_B^(J−2). That holds for β, U, P1 and P2 but not for W. Since W = e^(2β) g^{r_B r_B} and
dr_B = (1 + ρ + r∂_rρ) dr + r∂_vρ dv + r∂_ϑρ dϑ, the term 2 g^{rv} (r∂_vρ)(∂_r r_B) with g^{rv} = 1 + E_2 puts
2∂_vρ_(m+2) into the ς^m coefficient of W. With ρ's remainder E_((J−1)/2), W is then known only to ς^(J−4). In β, U,
P1 and P2 the derivatives of ρ meet only g^{vv} = O(ς⁴) or the angular components, which are O(ς⁶), so those
functions keep order J−2.

Grade. The statement this affects is "W − 1 … to order r_B^(−3)" (03:226; also 10:367, 10:518, 10:758, 10:762). At
J = 8 the printed remainders give W only to ς⁴. The proof of prop:hierarchy-scri uses W only through w_1, …, w_4,
although its hypothesis (10:652) asks for W − 1 to ς⁶. The rerun of c4 shows this: R_vr at s⁵–s⁷ involves w_1–w_3,
and R_vv at s⁶ involves ∂_v w_4. So items 1–3 of thm:bondi-law stand without the repair. Only the stated order of W
is unproved, and three sentences close that gap. Grade m is right, not M.

The repair is correct and complete. The forcing terms of the ν equation are ε(dϑ) = −r⁻¹u(e_ϑ, ℓ) + E_4 and
r^(−2)∂_ϑů. The first is known to ς^(J+2) with remainder E_((J+3)/2) because u is known to ς^J. The second is known
to the same order because ů is known to ς^(J−2) and r^(−2) = ς⁴. The nonlinear term gains two orders, and
integrating ℓ from infinity gives ν to ς^J with remainder E_((J+1)/2).

In det q, ů enters in three ways: through b = −∂_ϑů/Δ multiplied by g_vϑ/r² = O(ς⁶) or by g_vv/r² = O(ς⁴), and
through the shifts of the arguments of the coefficients (at least O(ς³)). So the patch's "multiplied by O(ς³)" is a
correct upper bound, and ρ is known to ς^J with remainder E_((J+1)/2). W then follows to ς^(J−2), and its r_B-gains
follow as before.

The repair makes eq:bondi-shifts stronger and weakens nothing. The equation's other uses (10:428 for ů, 10:451) are
unchanged in content. Taking J = 10 in the theorem would also repair the finding, but the referee's repair is better.

My own check (R2-D/checks/rr03_m1_orders.py) builds the chart from the text in formal series at J = 6. The
coefficients of u at s^(J+1) and s^(J+2), and those of ů at s^(J−1) and s^J, are left as free functions that stand
for the remainders. Results:
- ν_k and ρ_k are free of remainder functions for k ≤ 6, and both depend on them at k = 7.
- ν_4 and ρ_4 agree with the text.
- With ρ generic, the s^m coefficient of W contains ∂_vρ_(m+2) with coefficient 2.
- With ρ from the areal condition, W is free of remainder functions up to s⁴ = s^(J−2) and depends on them at s⁵.

The model also shows that ρ_3 = (F_3 + G_3 + H_3)/6, which vanishes by the trace condition the text uses (10:340, 10:480). The
model tests which coefficient depends on which. It does not test the bookkeeping of derivative bounds in the classes
E_p, which I checked by hand.

### RR03-n1 (n): CONFIRMED

lem:bondi-half-order with m = 1 at q = 3 gives ℓu_4 ∈ E_(7/2), and the induction step at m = 2 (10:305) needs that
half-order. The patch prints E_(7/2). The rest of the sentence, "hence ℓu_1 … is in E_3", stays true, and nothing else
changes.

### RR03-n2 (n): CONFIRMED

5π²/108 = 0.456926129680…, so "0.45693…" puts an ellipsis after a rounded digit (10:826, 10:831). "0.456926…" is the
truncation. The comparison values in the remark keep their meaning: 0.4568 is 0.028 % off.

### Own findings (RR03)

None in the paper. I looked at the 20 lines around each site and at the cited statements: lem:bondi-half-order,
lem:bondi-orders, eq:bondi-first, rem:bondi-j8 and the forcing formula at 10:390–392. I rederived:
- the expansion of X and the O(ς⁸) bound on the ∂_v terms of g(X, X) (10:475–476);
- the O(ς⁸) bound on the nonlinear term of the ν equation (10:453);
- e^(−2β) to its first orders, W − 1 = O(ς²);
- β_2 = ∂_vC_4/4 and β_3 = ∂_vC_5/6 in rem:bondi-j8.

All are right.

### Patches (RR03)

All eight pass the patch checks (R2-D/checks/r2d_patchcheck.py, output in patchcheck_RR03.out):
- each old string occurs exactly once, both in the original file and in the file as patched so far;
- every touched line is at most 120 characters, counted as whole lines, including the line that patch 5 joins to
  "The r_B-gains …";
- no file names, program names, backticks or code;
- the one reference, [[eq:bondi-shifts]], resolves.

I applied them to a copy of chapters/ with assemble.py, lint.py, OUTLINE.md and STYLE.md under R2-D/tmp/RR03.
"assemble.py --check" exits 0 (5511 labels, 0 problems) and "lint.py --chapters" exits 0 (62 files, 0 hits). Both
outputs are identical to the runs on an unpatched copy. Both tools read their own directory, so they did not see the
paper.

### Referee's checks (RR03)

I reran all four. Each output is identical to the referee's apart from the exit line they appended.
- c1 (7 s): the exact Christoffel symbols and R_rr, R_rϑ of the Bondi form. These are real comparisons, each printed
  OK only on equality.
- c2 (11 s): eq:bondi-gamma-0 and eq:bondi-ric-0 exactly, and the parts linear in U. It also lists the nonzero symbols
  outside the displayed ones, which could fail and do not.
- c5 (48 s): the remarks at 10:811–834, including 5π²/108 = 0.45692612968006289902 and the relative offsets 0.4320,
  0.1694, 0.0276, 0.1912 and 0.0057 %.
- c4 (873 s): the full nonlinear Ricci series behind prop:hierarchy-scri, items (0) to (v). Every comparison is a
  computed difference equal to 0, so it could fail. One caveat about what c4 claims: its input series set the
  coefficients above s⁷ to zero rather than leaving them free, so its sentence that nothing is truncated silently is a
  little strong. This is harmless, because by the order counting of lem:bondi-orders those coefficients cannot reach
  the orders it compares.

prior-unrun/c3 was not run. The referee keeps it as an unrun earlier version, and c4 supersedes it.

---

## RR11 (Chapter 17, 26-s07-energy.md 1–1526): CONFIRMED WITH CHANGES

The referee's seven patches are kept unchanged. One patch of mine is added: RR11-r2-1 (n).

### RR11-M1 (M): CONFIRMED, grade M

lem:ii-e-3-1 (26:533–539) states its bound on U_F := {|ξ̂| ≤ 1/2, x′_I ≤ x_0, 1/2 ≤ t_* ≤ t̄}. U_F bounds ξ̂ but not
η̂ = η/σ, which is unbounded off the characteristic set. The proof (26:552) bounds the last term by "a function bounded
by C_d t_* on the cosphere bundle". That term is x′_I^(−2ℓ_I) t_*(ρ²d − ρ∂_σd) with d ∈ x′^(2ℓ_I)C^(d_0−1)P^[2], so it
is a quadratic polynomial in (ξ̂, η̂). The κO(x′^(2ℓ_I)) term coming from 𝖧x′_I is also linear in (ξ̂, η̂). So the
bound h̃_F ≥ κℓ_I/2 is false on the stated set: the statement is stronger than what is proved, hence M. c03 gives an
explicit d in the allowed class for which h̃_F = 2κℓ_I(1 − ξ̂) − κℓ_I x′²ξ̂ − εt_*η̂_1², negative at κ = 1, 10 and 1000.
The words "which is compact" at 26:609 also need η̂ bounded.

The repair is correct and complete. It adds |η̂| ≤ 1/2 at 26:534 and 26:608 and changes the proof's "on the cosphere
bundle" to "on U_F". On the new U_F, which is compact, C_d bounds the term. With κ := 4C_d t̄/ℓ_I and C independent of
κ, h̃_F ≥ κℓ_I − C_d t̄ − Cκx_0^(2ℓ_I) ≥ κℓ_I/2 for x_0 small.

The referee's claim that no later use is affected holds. I tested it at every use of the lemma, of eq:ii-e-3-1, of
U_F and of h_F and h̃_F; the grep covers all chapters, and h_F in 83-localised-data.md is an unrelated metric:
- 26:560–563, the sum of squares and the comparison with t^♭: pointwise statements, true on the new U_F, which is
  still a full neighbourhood of R at bounded times.
- 26:593 (t̄ := t_+ + 2, x_1 ≤ x_0) and 26:607–609: the symbol Ψ carries ψ(𝔐_R q) with ψ supported in (−1, 1) and
  𝔐_R ≥ 4, so q ≤ 1/4 on its support and |ξ̂|, |η̂| ≤ 1/2 there. The patched 26:608 says exactly this, and supp Ψ ⊂ U_F
  holds.
- 26:624–630, the chain rule for the time factors: used on the support of the other factors of Ψ, which lies in U_F.
- 71:1167 and 71:1285: these use only that h̃_F is of class C^(d_0−2), which is unchanged.

No other chapter cites the lemma. An optional tightening I did not patch: U_0 at 26:596–598 could also carry |η̂| < 1/2,
but the factor ψ(𝔐_R q) already gives it. I also rechecked the time-factor arithmetic of prop:ii-e-3-2: the supports
from t_− − 3ω_0/8 to t_+ + ω_0/2, the sets of E_− and E_+, and Q_ε = 8δ′. All of it is right.

### RR11-m1 (m): CONFIRMED

ω_0 := min(δ/2, η_0/4) (26:727). The operators of prop:ii-e-3-2 have kernels near times in [t_− − ω_0, t_+ + ω_0],
and those kernels must lie in U_2, or in Ω_3's interior in (b). With δ ≤ η_0/2:
- in (a), ω_0 = δ/2 and t_+ + ω_0 = T_1 + δ, which is the final face of Ω_2;
- in (b), t_− − ω_0 = T_0 − δ, which is the initial face of Ω_3.

The cases that occur are prop:ii-e-3-4 (i) at 26:785, where the room δ is small, and Step 3 at 26:808 and 26:815,
where δ := η_0/2 gives ω_0 = δ/2 exactly at the face. Step 2 (26:804, room 1) is fine as printed.

min(δ/4, η_0/4) leaves room δ/4 and keeps every other constraint:
- t_− − ω_0 = T_0 − 3ω_0/2 ≥ 1 − 7η_0/8;
- the E_− kernel stays below T_0 − 3ω_0/8, and the E_+ kernel stays within T_1 + ω_0/8;
- the use of this proof at 28:1853 relies only on t^♭ ≤ t_* and t_*^(1+ℓ_♭)x_I^(2ℓ_♭) < ω_0/4, not on ω_0's value.

lem:ii-e-5-3 has no ω_0. The grade is m because the gap is a constant on the safe side.

### RR11-m2 (m): CONFIRMED

In the proof of (a) (26:715), T_1 is never defined, and χ_1 is not bounded above. χ_1 must be supported below
t_+ = T_1 + δ/2, so that R over supp χ_1 is covered by prop:ii-e-3-2. For the second typical choice (26:695),
"T_1 the final time of Ω_1" is the reading that makes t_+ lie inside Ω_2. The patch is right and changes nothing else.

### RR11-m3 (m): CONFIRMED

prop:ii-e-5-6 (b) (26:1389–1391) replaces P below {r = a} by Seeley extensions of all its coefficients. That includes
the coefficients of P_0, which over the fixed width of the room are not close to P_0, so neither a wave operator nor dr
timelike is guaranteed there. lem:ii-e-1-2 escapes this only because r^♯ is chosen close to r_0 after the extension.
The only use is thm:ii-e-6-1 (26:1508, 26:1517–1518), at a = r_0. The patch takes P_0 plus the Seeley extension of the
coefficients of P − P_0. Seeley's operator preserves the norms, as in lem:ii-e-1-2 (ii), so this is P_0 + O(ε_P) below
a, and dr is future timelike there by lem:ii-e-1-2 (iv) applied to P_0. The room (r_0 − δ_1, r_0), with
δ_1 = ½ min(1, a − r^♯), lies above r^♯.

On wording only: "([[lem:ii-e-1-2]] (iv))" cites a statement about P^ext, while the new operator is covered by the
same argument. "as in [[lem:ii-e-1-2]] (iv)" would be more exact. I have not changed the patch, because the citation
is not wrong.

### RR11-n1 (n): CONFIRMED

"𝖧q ≤ −q … near R" (26:652) holds only on the characteristic set. At x = 0 and η̂ = 0 with ξ̂ ≠ 0, 𝖧⁰q = 0 > −q.
prop:ii-d-3-6 (25:540–565) gives 𝖧q ≤ −(4𝔐_R)⁻¹ on supp ψ′(𝔐_R q) off the characteristic set, which is what the sign
argument uses. The patch states that, and the grade n is right.

### Own findings (RR11)

**RR11-r2-1 (n).** 26:720–721 says that the backward curve "stays in {r > r_0 − δ}". That set is the right one for
the first typical choice of nested slabs (Ω_2 = Ω^♯, r ≥ r^♯ ≤ r_0 − δ). For the second choice, Ω_2 = Ω_(T_0,T_1)
with r ≥ r_0, the set is not contained in U_2. What the argument needs, and what its own reason ("r cannot decrease
along a backward curve there") gives, is that the curve stays in U_2. The patch replaces the set by U_2 (one line,
71 characters). There is nothing else of grade m or M within 20 lines of the sites or in the cited statements:
prop:ii-e-3-2, prop:ii-d-3-5 and prop:ii-d-3-6, lem:ii-c-5-3 and lem:ii-c-5-4 (|ξ̂| + |η̂| ≤ 7 on Σ), and
lem:ii-e-1-2.

### Patches (RR11)

All eight pass the same checks (patchcheck_RR11.out):
- each old string occurs once in the original and once in sequence;
- no touched line is over 120 characters;
- no file or program names and no code;
- [[eq:ii-b-7-4]], [[lem:ii-e-1-2]] and [[prop:ii-d-3-6]] resolve.

Applied to a copy under R2-D/tmp/RR11, "assemble.py --check" exits 0 (5511 labels, 0 problems) and "lint.py --chapters"
exits 0 (0 hits). Both outputs are identical to those on an unpatched copy.

### Referee's checks (RR11)

I reran c01, c02, c03, c04 and c06. Outputs are in R2-D/checks/rr11_*.rerun.out; all exit 0 and agree with FINDINGS.
- c01 (K and T differences 0) and c02 (the normal-form remainder x⁵(−x f_xx + 3f_x)/4): these check statements the
  referee found right, and they could fail.
- c03: computes h̃_F exactly for an admissible d and shows it negative, which tests M1 properly. Its line about the
  box |ξ̂|, |η̂| ≤ 1/2 is a printed sentence, not a computation. I checked that bound by hand (see M1).
- c04: exact rationals. The printed rule leaves room 0 for δ = 1/8, 1/4 and 1/32, and the repaired rule leaves δ/4. At
  δ = 1 both leave 3/8. It tests m1 as claimed.
- c06: the Seeley sums equal (−1)^j and 1, the absolute sums are finite for j ≤ 6, and the parity closed form holds
  for j ≤ 20.

I did not run c05, because it rewrites RR11/patches.json, which is outside my write area; my own patch check replaces it.
