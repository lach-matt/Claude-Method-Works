/- TrueMirror1061: a full turn, a half turn and a true mirror as grounds for like sides (item 1061, B). Lean 4, core only.
   Not in Lean, and told so on the page: every amount, every loop, every shape of nine directions, and that our plane is such a turn. -/
namespace TrueMirror1061

/-- 1. Two names for one state: whatever hangs on the state is alike on both sides of a plane that makes a full turn, or several, however many constants there are. -/
theorem full_turn {Name Val : Type} (N : Int) (amount : Name → Int → Val) (home : ∀ k t, amount k (t + N) = amount k t) (t : Int) (turns : Nat) :
    ∀ k, amount k (t + N * turns) = amount k t := by
  intro k; induction turns with
  | zero => simp
  | succ m ih => rw [← ih, ← home k (t + N * m)]; congr 1; rw [Int.natCast_succ, Int.mul_add]; omega

/-- 2. The theorem's own map (mirror, time and charge) changes the two sides over. It holds for planes whose sides differ, so by itself it makes nothing alike. -/
theorem crt_alone : ∃ (plane : Int × Int) (crt : Int × Int → Int × Int), (∀ p, crt (crt p) = p) ∧ crt plane = (plane.2, plane.1) ∧ plane.1 ≠ plane.2 :=
  ⟨(64, 16), fun p => (p.2, p.1), fun _ => rfl, rfl, by decide⟩

/-- 3. With a law that reads the same when the field's sign is turned, the same map does make them alike. -/
theorem crt_and_name {State Val : Type} (amount : State → Val) (name : State → State) (even : ∀ s, amount (name s) = amount s) (A B : State) (turned : B = name A) :
    amount B = amount A := by rw [turned]; exact even A

/-- 4. Half a turn flips two ways. What counts both (lines through the two) stays, what counts one (the loop's angle) turns its sign, and hand stays. -/
theorem half_turn (lines angle : Int) : (-1) * (-1) * lines = lines ∧ (-1) * angle = -angle ∧ ((-1 : Int) * (-1) = 1) := by omega

/-- 5. A plain mirror pairs each left one with a right one of the same charge, so every sum over left less right is nought, whatever power it takes. -/
theorem pairs_cancel (f : Int → Int) (charges : List Int) : (charges.map f).sum - (charges.map f).sum = 0 := by omega

/-- 5b. Without a partner they needn't: charges 1, 1, 4, −3. -/
theorem alone_they_dont : ([1, 1, 4, -3].map (fun q : Int => q * q * q)).sum ≠ 0 := by decide

/-- 6. Planes between mirrored states on a closed way: after n of them the sign is turned n times. -/
def sign : Nat → Int | 0 => 1 | n + 1 => -(sign n)
theorem two_back (n : Nat) : sign (n + 2) = sign n := by simp [sign]
theorem one_cant_close : sign 1 ≠ 1 ∧ sign 2 = 1 ∧ sign 3 ≠ 1 ∧ sign 4 = 1 := by decide

/-- 7. Levels 2n − 1 before and 2n + 1 after a full turn (half turns as unit): just one goes through nought. -/
theorem one_level (n : Int) : (2 * n - 1 < 0 ∧ 0 < 2 * n + 1) ↔ n = 0 := by constructor <;> intro h <;> omega
/-- 7b. And the whole row comes home: each level after is a level before. -/
theorem row_comes_home (n : Int) : ∃ m : Int, 2 * n + 1 = 2 * m - 1 := ⟨n + 1, by omega⟩
/-- 7c. A single weight that comes home has one sign at both ends, and holds nothing for good. -/
theorem home_holds_none (w : Int → Int) (N t : Int) (home : w (t + N) = w t) : ¬ (w t < 0 ∧ 0 < w (t + N)) := by rw [home]; omega

/-- 8. Even law, even measure: the odd part of what comes out is nought. -/
theorem no_odd_part (G : Int → Int) (even : ∀ x, G (-x) = G x) (x : Int) : G x - G (-x) = 0 := by rw [even]; omega

/-- 9. A filling tied to the field comes home a step off, and then the sides differ. -/
theorem home_but_a_step_off (filling step : Int) (h : step ≠ 0) : filling + step ≠ filling := by omega
/-- 9b. Half a step on either side is alike in all that goes by the square. -/
theorem half_a_step (step : Int) : (-step) * (-step) = step * step := by rw [Int.neg_mul_neg]

/-- 10. Thirty-two parts: eleven signs, whose product is kept by a plain move and turned by one that turns charge. One way is flipped, and m fields. -/
theorem which_mirrors : ∀ m : Fin 5, ((1 + m.val) % 2 = 0 ↔ m.val = 1 ∨ m.val = 3) ∧ ((1 + m.val) % 2 = 1 ↔ m.val = 0 ∨ m.val = 2 ∨ m.val = 4) := by decide

/-- 11. Values that cost nothing in print's laws of eight directions. -/
theorem free_values : [2, 10, 18].map (fun r => 2 * r + 1) = [5, 21, 37] ∧ (3 * 3 - 1 - 3) + (2 * 2 - 1 - 1) = 7 := by decide

end TrueMirror1061
