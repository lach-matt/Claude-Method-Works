# RR20 — referee report

**Unit.** RR20, Ch 24: `chapters/33-s14-constraint-damping.md`, lines 3045–4878 (sec:iv6, the transition face model,
through the end of sec:s14-exceptional). All lines of the unit were read, in order; no line was left unread.

**Files** (P = research/warp-drive/paper/reader/)

| file | md5 | lines read |
|---|---|---|
| P/chapters/33-s14-constraint-damping.md | 8c40a5e302ab2a442d800e2765028360 | 3045–4878 (unit, in full); for context 33–406, 523–722, 842–870, 900–910, 992–1000, 1086–1235, 1979–1982 |
| P/chapters/96-tables.md | 9aeb0804a5326c45e0c79189df629544 | 1–259 (sec:tab-a, all subsections), 2256–2417 (sec:tab-t49) |
| P/chapters/34-s15-linearised.md | 86555dcd5b63c36b3c3266b8c7e14a3d | 263–302 (C1–C4′), the statement and proof of prop:iii-f1-2-3 (Z_exc), 522–640 (lem:iii-f1-2-4, lem:iii-f1-3-1) |
| P/chapters/22-s03-spectral-low.md | 2314990bf513d377f8209b171aa14935 | 570–600, 673–700, 800–815 (thm:i-c-4-3, def:i-c-5-1, cor:i-c-5-2, prop:i-c-5-3) |
| P/chapters/71-explicit-constants.md | d20a4a1cdd862000326dafc2955ba20c | statements only: lem:ec-lb-ind, prop:tr-eps, prop:tr-measure, def:uc-choice |
| P/STYLE.md | 991a0b238a9ae05b937fe81a2a2d67a4 | in full |

**Times.** Start Fri Dec 18 06:25:05 UTC 2026; end Fri Dec 18 06:53 UTC 2026 (by `date -u`; the session was
interrupted once and resumed, so the wall-clock span understates the work).

**Tools.** Python 3.13.18; sympy 1.14.0 (exact rational and integer algebra: determinants, discriminants,
resultants, polynomial identities, exact bound arithmetic); mpmath 1.3.0 at 40–80 digits (numerical values,
brackets, roots for orientation); Python integers/fractions. python-flint 0.9.0 was available and not needed. No
program under P/pipeline/ was used; nothing in P/notes/, P/proofs/, P/STATUS.md, P/OPEN-WORK.md or any other unit's
reading was opened.

**Checked by computation** (scripts in `checks/`, run `c1` first; it writes `sextic.pkl` used by c2, c4, c5, c6):

- `c1_sextic.py` — lem:s14-sextic-split: det(M⁰ + hM¹) = P_l from eq:s14-nl; det M⁰ = U, det M¹ = R₃; the text
  formulas for R₁ (via D₂) and R₂; the tables R₁, R₂; ε₀ = 625/64; the integer coefficients π_j of sec:tab-a-sextic;
  𝒬(2 + x, x) = 1683x/64; W(2 + x) = −(1683/64)x c with c⁰, c₁, c₂ and the factorisation of c₂; R₂(2 + x), R₃(2 + x);
  the re-expansions R₁(2 + x + s), R₁(a + s); the bounds on |hc₁ + h²c₂| and on c; Δ_𝒬, x₋ bracket, x₊, |ζ|²; Λ via the
  remainder; the quotient 𝒲; Π⁰; |Π − Π⁰|; vertex and values of Π⁰ and Π⁰′; eq:s14-pa-re numerically at four x.
- `c2_majorants.py` — the majorants R̄₁, R̄₂, R̄₃, R̄₂′, R̄₃′ equal the table; lem:s14-sextic-count (a) and (b)
  numbers (|hW| < 5.7·10⁶, |U| bound, |ζ|² ≤ 3657, the quadratics in x, y and y′).
- `c3_delta_vector_scalar.py` — prop:np-10-52 (i): the four roots of Q_l(ι − 1), the discriminant identity, eq:s14-theta
  and 0 < d₂ < d₁ < ¼ on a grid of u and z; (iii): f(50)/f(51), z/(3 + z/3), the final inequality; lem:s14-delta50:
  A, w, B and δ_50 to 25 digits, every printed bracket; cor:s14-eps-ind-point (d₁, d₂ at u = 2); the 6.309·10⁻⁹ of
  rem:s14-eps-ind-scope; lem:s14-vector-distance: Γ, ι_v = 3 at l = 1, the identity for X_k, the mod 8 / mod 25 sieve
  (survivors exactly the nine of sec:tab-a-vector, none a square, the squares of the table), and a brute-force check
  over every l ≤ 6927 with ι_v ≤ 51 (least distance 4.99998·10⁻⁶ ≥ 3/1000100); lem:s14-scalar-zero; C(1), C(3), C(4),
  C(5) of thm:t49-uniform; the four values of C in prop:t49-simple; the four values of p_(v); prop:t49-vector (c)
  (1/1001992, the gap formula and its monotonicity, the maximiser n = 35, l = 5656).
- `c4_exceptional.py`, `c4b_disc_digits.py` — eq:t49-coeffs against the determinant; eq:t49-shift as an identity in
  (K, s, h, e) for both signs; every modulus quoted in the proof of lem:t49-shifted and the assembled bounds on q₂, q₁,
  q₀, q₃; g(7.6), g′; P(y; κ, 0) = 4(y − 2)Q_5; the 0.19 perturbation sum (0.1818); eq:t49-disc: the discriminant of
  the integer sextic equals 144𝔇 with every one of the ten printed coefficients; the sign pattern; the four brackets
  and all printed leading digits and roots; eq:t49-res: Res_s(𝒜_k, ℬ_k) = 4𝔖 with all 52 printed coefficients and no
  others; 𝒫(k + iy) = 𝒜_k(y²) + iyℬ_k(y²); the leading coefficients 64 and φ₅; all 49 rows of the cubic table (signs,
  l_k, both values with their leading digits, sign of the discriminant, the positive root); cor:t49-right (𝒫(51; κ),
  its derivative's discriminant, the bracket, κ₀, the two lower bounds 71.98 and 54.99); prop:t49-six (the six
  intervals, Δ_l(h₁), Δ_l(10⁻⁶), 24e = 3/12800, R_j linear in ε₀, the formulas for R₁ᵉ, R₁⁰, R₃ᵉ, R₃⁰, the bounds 5.1,
  7.1, 1070, 4310, 42.1, the cubic ranges, |hW| < 5.7·10⁻⁵, and the sign constants).
- `c5_pieces_crossings.py` — every column of the two tables of sec:tab-a-pieces recomputed from its defining
  inequality with the exact majorants (all 4 + 5 rows hold); Ξ_ζ/(1 − L_Ξ) < 0.0023; lem:s14-sextic-large (b)
  (Δ_𝒬 values, 0.3898, 3.08·10⁻⁴, the majorant 93.42 < 94); all 49 rows of sec:tab-a-crossings (γ_n = c⁰(n − 2),
  σ_n = (2/3)Π⁰(x_n), nearest l and l′, both differences to 0.005, |difference| ≤ l), the four least moduli
  −14.398…, −321.679…, −141.079…, −392.128…; the arithmetic of lem:s14-crossings (3.0625 < 3.1, 32.651 < 33,
  26.981 < 27, 102.803 < 103, and the auxiliary bounds 0.006, 325h, 2716h, 0.002, 440h, 1430h, max|Π⁰|);
  the bounds in the proof of prop:s14-damping-distance (2.0179, (2.06, 2.98), (2.52, 2.88), 2.49, 2.87).
- `c6_expansions.py` — sec:tab-a-expansions: P_l(2 + hξ) = h²Σh^kG_k and P_l(3 + hξ) = hΣh^kL_k as identities, the
  𝒬 expansions, the form of G₀, the two tail bounds (coefficients 1, 19.77, 689.5, 1250.6 and 10⁻⁶, 24.30, 413.8,
  1289.2); lem:s14-sextic-small (β)–(δ): M̄_a(0, 0.018) = 47.58, the bound 49, Δ_𝒬(0.018), L₀(−2.94, κ),
  |E| bounds, G₀(2.93, 8) = 0.8968, G₀(2.94, 8) = −2.9044, G₀(2.94, κ), the 3328.97 at κ = 15.
- `c7_roots_scan.py` (orientation only, independent of the proofs) — all six roots of P_l at h = 10⁻⁶ for every
  l ≤ 8365: the left roots have real part < −999960, and among the 22063 roots with |ι − 1| ≤ 50 the only integer one
  is ι = 2 at l = 1 and the least distance of a real part from ℤ is 2.93235·10⁻⁶ (l = 2), next 8.68·10⁻⁶ (l = 3) and
  1.4398·10⁻⁵ (l = 999, the n = 3 crossing of the table), as prop:s14-damping-distance states.

**Checked by hand** (every step read and re-derived): lem:s14-tf-inputs (i)–(v); lem:iv6-0-1 (the conjugation
2iσρ(ρ∂_ρ − 3/2), the shift k = (a − 1)/2, S̄ = M and its spectrum, the symbols); lem:iv6-0-flow (the Hamilton field
from canonical coordinates, the flow y = −tanh, ρ⁻¹𝖧ρ = ±2, the formula for 𝖧a and its signs); def:iv6-0-2;
prop:iv6-1-1 (thresholds at R_out and R_in through t ↦ −t, the relative index formula with its hypotheses, the
λ-homotopy, the count at λ = 0 and index 0); thm:iv6-2-1 (η in (τ, r), the weights, the cut-off numbers and the a
priori sets); thm:iv6-3-1; thm:iv4-2-1 (regular-singular step, data classes, annulus argument, the adjoint weights
k > C_0 + 2 and the remark on C_0 + 3); thm:iv6-4-1; lem:iii-e-2-1 (the adjoint indicial identity); prop:np-10-31;
prop:iii-e-3-1 and rem:s14-counting; lem:iii-e1-2-1 to lem:iii-e1-2-3; prop:iii-e1-3-1 (δ̄ and Ē* on f dr ⊗_s V,
c_0 and κ_C, 2m − 3c_0 = mκ_C, Steps 2–4); the logic of prop:np-10-52 (ii), (iii); rem:t49-sets against (C1)–(C4′)
and against the definition of Z_exc in prop:iii-f1-2-3 (e); thm:t49-uniform; prop:t49-simple; prop:t49-pairs;
thm:t49-point; the continuity argument of prop:t49-six; prop:t49-vector (a)–(c); rem:t49-scope.

## Counts by grade

M: 0  m: 0  n: 0

## Findings

None. Every proof step, computation, constant, table entry and use of a cited result in lines 3045–4878 that I
checked holds as stated. `patches.json` is therefore the empty list.

## Hardest steps checked and found right

1. eq:t49-disc and eq:t49-res: the degree-9 discriminant 𝔇 and the resultant 𝔖 (degree 15 in k, 3 in κ) recomputed
   exactly from the integer sextic; all 10 + 52 printed integers agree digit for digit, and so do the sign brackets,
   the 49-row cubic table and the printed roots (to the last printed digit).
2. The location constants of sec:tab-a-pieces: each of the 4 + 5 rows rebuilt from the majorants of R₁(2 + x + s),
   R₁(a + s), R₂, R₃ and their derivatives; several columns are tight (e.g. M₁ = 532 against 532.0, L_Ξ = 3.34·10⁻³
   against 3.3396·10⁻³, Ξ_ζ = 0.002192 against 0.002191) and all hold.
3. lem:s14-crossings with the crossings table: all 49 rows, and the margins 26.981 < 27 and 102.80 < 103.
4. lem:s14-delta50: the brackets at 13 and 15 significant figures (δ_50 = 1.9413705684633556…·10⁻⁸).
5. lem:s14-vector-distance: the residue sieve leaves exactly the nine k of the table; confirmed by brute force over
   every l with ι_v ≤ 51.
6. eq:t49-shift and the bounds of lem:t49-shifted (the tightest, |q₁| < 22.5415 against 22.5414).
7. prop:t49-six: the decomposition R_j = ε₀R_jᵉ + R_j⁰ (R_j is indeed linear in ε₀), the bound |hW| < 5.7·10⁻⁵
   (5.692·10⁻⁵), and the six intervals.
8. eq:s14-pa-re: the Lagrange-interpolation identity giving Re(W(ζ)/U′(ζ)) = Π/2, confirmed to 20 digits at four x.
9. prop:iv6-1-1: the relative index formula is used with s ≥ 2 and weight steps below 1, as lem:iii-f1-3-1 requires,
   and its sign convention matches the count at λ = 0.
10. thm:iv6-3-1: the divergent integral (ρ_sf^5ρ_cf^(−5) = r^(−5), 2(α_sf + α_cf) = 0); the open set U on which
    |ω_0| ≥ c uses continuity of ω_0, which holds because (□^C)^(σ) is elliptic in the interior (its principal symbol
    there is the spatial one), so this is not a gap.
