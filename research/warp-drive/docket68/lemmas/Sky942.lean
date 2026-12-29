/-
Sky942.lean: the algebra of SKY-942 (item 942).  Lean 4, core only.  Whole numbers stand for amounts told in a fine
enough unit.  H2: the sky's pace squared; S: the bulk's one pull; p q r s: the four bends squared.
-/
namespace Sky942

/-- (1) THE GROWING SKY OVER FOUR SHEETS.  u = H²|y|²/4, m = Σ k y.  The wave's height N/Ω, N = 1 - u, Ω = 1 + m + u,
climbs just as his law asks, |slope|² = κ² height² + H², if Σ k² = κ² + H²: that comes down to this. -/
theorem climbs (u m : Int) :
    u * ((2 + m) * (2 + m)) + m * ((1 - u) * (2 + m)) + (1 - u) * (1 - u) = (1 + m + u) * (1 + m + u) := by grind

/-- (2) THE THIRD SENTENCE, any sky that bends by dark energy alone.  KB = κ² Σ height⁴, HV = H² x the room, F = Σ k x
(height⁴ over the sheets, both sides).  Between the sheets the bulk gives 12 (KB + HV) + 30 KB, the sheets -6 F.  What
is left is the room times just the constant that such a sky asks for: -6 H².  So strength x room is the bulk's own. -/
theorem action_closes (KB HV F : Int) (flow : 7 * KB + 3 * HV = F) :
    12 * (KB + HV) + 30 * KB - 6 * F = -(6 * HV) := by omega

/-- (3) one depth only: κ² room = k - H² d, d the foot's depth -/
theorem room_in_five (KV HHd k : Int) (foldA : 2 * KV + 2 * HHd = 2 * k) : KV = k - HHd := by omega

/-- (4) MORE ROOM, WEAKER: one bulk, two universes, strength x room the same.  No flat sky is asked. -/
theorem more_room_weaker (L V L' V' : Int) (one : L * V = L' * V') (hL : 0 < L) (hV : 0 < V) (more : V < V')
    (hL' : 0 < L') : L' < L := by
  rcases Int.lt_or_le L' L with h | h
  · exact h
  · have a : L * V < L * V' := Int.mul_lt_mul_of_pos_left more hL
    have b : L * V' ≤ L' * V' := Int.mul_le_mul_of_nonneg_right h (by omega)
    omega

/-- (5) THE TURN.  s our push; along our ways s + rho, along time s - 2 rho - 3 p.  Alike just when weight + push is
nought: dark energy never parts them, matter does. -/
theorem one_turn (s rho p : Int) : s + rho = s - 2 * rho - 3 * p ↔ rho + p = 0 := by omega

/-- (6) THE PIXEL WHEN THE SKY GROWS -/
theorem floor_grows (p q r s S H2 : Int) (one : p + q + r + s = S + H2) (a : p ≤ q) (b : p ≤ r) (c : p ≤ s) :
    4 * p ≤ S + H2 := by omega

/-- a sky whose pace squared is at most one part in N of the pull: the floor moves by no more than that part -/
theorem gentle (p q r s S H2 N : Int) (one : p + q + r + s = S + H2) (a : p ≤ q) (b : p ≤ r) (c : p ≤ s)
    (hN : 0 ≤ N) (slow : N * H2 ≤ S) : 4 * (N * p) ≤ (N + 1) * S := by
  have f : 4 * p ≤ S + H2 := by omega
  have g : N * (4 * p) ≤ N * (S + H2) := Int.mul_le_mul_of_nonneg_left f hN
  have e1 : N * (4 * p) = 4 * (N * p) := by grind
  have e2 : N * (S + H2) = N * S + N * H2 := by grind
  have e3 : (N + 1) * S = N * S + S := by grind
  omega

/-- (7) REST NEEDS A ROUND SKY.  W: Σ clock x ruler³ x (weight + push), told in bends; R: Σ clock x ruler; b: the sky's
own bend, above nought when round. -/
theorem rest_needs_round (W R b : Int) (rest : W = 2 * (b * R)) (weighs : 0 < W) (hR : 0 < R) : 0 < b := by
  rcases Int.lt_or_le 0 b with h | h
  · exact h
  · have := Int.mul_nonpos_of_nonpos_of_nonneg h (by omega : 0 ≤ R)
    omega

/-- a flat or hollow sky with anything in it that weighs: no rest -/
theorem hollow_never_rests (W R b : Int) (hollow : b ≤ 0) (weighs : 0 < W) (hR : 0 ≤ R) : W ≠ 2 * (b * R) := by
  have := Int.mul_nonpos_of_nonpos_of_nonneg hollow hR
  omega

/-- round, but n times too little for its weight: no rest -/
theorem not_round_enough (W R b n : Int) (m1 : 1 < n) (weighs : 0 < W) (short : n * (2 * (b * R)) ≤ W) :
    W ≠ 2 * (b * R) := by
  intro h
  rw [← h] at short
  have a : 2 * W ≤ n * W := Int.mul_le_mul_of_nonneg_right (by omega) (by omega)
  omega

/-- (8) LUMPS, in four, at rest: the room's bend summed, B = 4 W + 2 L; the clock's sum: L = P, P the summed weight + 3
push.  Then the sky is round on the whole. -/
theorem lumps_need_round (B W L P : Int) (room : B = 4 * W + 2 * L) (clock : L = P) (weighs : 0 < W) (nn : 0 ≤ P) :
    0 < B := by omega

end Sky942
