/-
Closed956.lean: the algebra, counts and order behind CLOSED-956.md (items 956, 958, 959).  Lean 4, core only.
Whole numbers stand for lengths and slopes in one common small unit.
-/
namespace Closed956

/-! ### 1. Down once, down for ever.  `F n`: the depth factor after n equal steps along one hidden way.  Nothing
below nought, in hidden ways scaled like ours: each step raises it by no less than the step before (`bends`). -/

theorem steps_grow (F : Nat → Int) (bends : ∀ n, F (n + 1) - F n ≤ F (n + 2) - F (n + 1)) (m : Nat) :
    ∀ j, F (m + 1) - F m ≤ F (m + j + 1) - F (m + j) := by
  intro j
  induction j with
  | zero => exact Int.le_refl _
  | succ j ih =>
      have h := bends (m + j)
      have e1 : m + (j + 1) = m + j + 1 := by omega
      have e2 : m + (j + 1) + 1 = m + j + 2 := by omega
      rw [e2, e1]
      omega

/-- once a way leads down (F rises) it goes down at least as fast for ever: it never comes up again and has no floor -/
theorem no_way_up_again (F : Nat → Int) (bends : ∀ n, F (n + 1) - F n ≤ F (n + 2) - F (n + 1)) (m : Nat)
    (down : 1 ≤ F (m + 1) - F m) : ∀ j : Nat, F m + (j : Int) ≤ F (m + j) := by
  intro j
  induction j with
  | zero => simp
  | succ j ih =>
      have h := steps_grow F bends m j
      have e : m + (j + 1) = m + j + 1 := by omega
      rw [e]
      have c : ((j + 1 : Nat) : Int) = (j : Int) + 1 := by omega
      rw [c]
      omega

/-- so inward no place is the weakest: below any depth there is a deeper one -/
theorem no_last_place (F : Nat → Int) (bends : ∀ n, F (n + 1) - F n ≤ F (n + 2) - F (n + 1)) (m : Nat)
    (down : 1 ≤ F (m + 1) - F m) : ∀ B : Nat, ∃ j : Nat, F m + (B : Int) < F (m + j) := by
  intro B
  refine ⟨B + 1, ?_⟩
  have h := no_way_up_again F bends m down (B + 1)
  have c : ((B + 1 : Nat) : Int) = (B : Int) + 1 := by omega
  rw [c] at h
  omega

/-! ### 2. Two tops in a hidden space that may bend.  T, S: the depth factors of the two tops, M: the floor's, k and k'
the slopes, all above nought.  `held`: the exact condition of nothing below nought along the shortest way. -/

theorem faint_top (T S M k k' : Int) (hk : 0 < k) (hk' : 0 < k') (hT : T < M) (hS : S < M)
    (held : k * ((M - 2 * T) * (M - S)) ≤ k' * ((2 * S - M) * (M - T))) (deep : 2 * T < M) : M < 2 * S := by
  by_cases h' : M < 2 * S
  · exact h'
  · exfalso
    have h : 2 * S ≤ M := by omega
    have a : 0 < (M - 2 * T) * (M - S) := Int.mul_pos (by omega) (by omega)
    have b : 0 < k * ((M - 2 * T) * (M - S)) := Int.mul_pos hk a
    have c : (2 * S - M) * (M - T) ≤ 0 := Int.mul_nonpos_of_nonpos_of_nonneg (by omega) (by omega)
    have d : k' * ((2 * S - M) * (M - T)) ≤ 0 := Int.mul_nonpos_of_nonneg_of_nonpos (by omega) c
    omega

/-- two like tops: the floor between them is never under half their pace -/
theorem like_tops (T M k k' : Int) (hk : 0 < k) (hk' : 0 < k') (hT : T < M)
    (held : k * ((M - 2 * T) * (M - T)) ≤ k' * ((2 * T - M) * (M - T))) : M ≤ 2 * T := by
  by_cases h : 2 * T < M
  · have := faint_top T T M k k' hk hk' hT hT held h
    omega
  · omega

/-! ### 3. The rooms -/

/-- a side's share 3! 3!/7!/3! = 1/840, all sixteen 2/105; by gravity's own weight 3! 1!/5!/3! = 1/120 and 2/15 -/
theorem rooms : 840 * (6 * 6) = 5040 * 6 ∧ 16 * 105 = 2 * 840 ∧ 120 * (6 * 1) = 120 * 6 ∧ 16 * 15 = 2 * 120 := by decide

/-- pull against pushes in 638, for each of the four ways: 24 steps on a sheet, 84 in the rooms -/
theorem balance : 24 * 7 = 2 * 84 ∧ 12 + 12 = 24 ∧ 4 * 21 = 84 := by decide

/-- the skin of the tunnel: 8 corners, 24 edges, 32 faces, 16 rooms: nought, a closed skin without an edge -/
theorem skin : (8 : Int) - 24 + 32 - 16 = 0 ∧ 4 * 16 = 2 * 32 := by decide

/-! ### 4. One inward, not sixteen.  A side is four yes-or-noes; below the top one can cross any single sheet. -/

def cross (i : Fin 4) (s : Fin 4 → Bool) : Fin 4 → Bool := fun j => if j = i then !(s j) else s j

inductive Joined : (Fin 4 → Bool) → (Fin 4 → Bool) → Prop
  | here (s) : Joined s s
  | step {s t} (i : Fin 4) : Joined s t → Joined s (cross i t)

theorem fix_one (s t : Fin 4 → Bool) (i : Fin 4) (h : Joined s t) (g : Fin 4 → Bool) :
    ∃ u, Joined s u ∧ u i = g i ∧ ∀ j, j ≠ i → u j = t j := by
  by_cases e : t i = g i
  · exact ⟨t, h, e, fun _ _ => rfl⟩
  · refine ⟨cross i t, Joined.step i h, ?_, ?_⟩
    · simp only [cross, if_true]
      cases ht : t i <;> cases hg : g i <;> simp_all
    · intro j hj
      simp [cross, hj]

theorem one_inward (s g : Fin 4 → Bool) : ∃ u, Joined s u ∧ ∀ i, u i = g i := by
  obtain ⟨a, ha, a0, _⟩ := fix_one s s 0 (Joined.here s) g
  obtain ⟨b, hb, b1, bk⟩ := fix_one s a 1 ha g
  obtain ⟨c, hc, c2, ck⟩ := fix_one s b 2 hb g
  obtain ⟨d, hd, d3, dk⟩ := fix_one s c 3 hc g
  refine ⟨d, hd, ?_⟩
  intro i
  match i with
  | 0 => rw [dk 0 (by decide), ck 0 (by decide), bk 0 (by decide)]; exact a0
  | 1 => rw [dk 1 (by decide), ck 1 (by decide)]; exact b1
  | 2 => rw [dk 2 (by decide)]; exact c2
  | 3 => exact d3

/-! ### 5. The round sphere -/

/-- a size that nothing holds: strength n/(n+2), so bend over slowing is 2 : (2n + 2), one in n + 1; for four, a fifth -/
theorem fifth (n : Nat) : (n + 2 - n) * (n + 1) = (n + 2 + n) * 1 := by
  have e : n + 2 - n = 2 := by omega
  rw [e]
  omega

/-- lobes: only one lobe holds the size (mu = 4: 16); two, three, four lobes let it run off -/
theorem lobes : (4 : Int) * (8 - 4) = 16 ∧ (10 : Int) * (8 - 10) = -20 ∧ (18 : Int) * (8 - 18) = -180 ∧
    (28 : Int) * (8 - 28) = -560 := by decide

/-- a walk that comes home has crossed each sheet an even number of times -/
def side : List Unit → Bool → Bool
  | [], b => b
  | _ :: l, b => side l (!b)

theorem home_is_even : ∀ (l : List Unit) (b : Bool), side l b = b → l.length % 2 = 0
  | [], _, _ => rfl
  | [_], b, h => by cases b <;> simp [side] at h
  | _ :: _ :: l, b, h => by
      have h' : side l b = b := by simpa [side] using h
      have := home_is_even l b h'
      simp only [List.length_cons]
      omega

#print axioms faint_top
#print axioms no_last_place
#print axioms one_inward
#print axioms home_is_even
end Closed956
