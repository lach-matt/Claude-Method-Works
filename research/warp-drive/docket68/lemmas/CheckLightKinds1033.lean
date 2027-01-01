/- CheckLightKinds1033: second reader of LIGHTKINDS-1033. Lean 4, core only. Whole numbers.
   Not here: every wave sum, and that any law of the world is one of these. -/
namespace CheckLightKinds1033

/-- A thing of weight m and its opposite, both at rest, end as one quantum e and a rest of weight x. Energy and push kept
    give 4·m·e + x² = 4·m². So the quantum never has more than m. -/
theorem at_rest_at_most (m e x : Nat) (h0 : 0 < m) (kept : 4 * m * e + x * x = 4 * m * m) : e ≤ m := by
  have h : 4 * m * e ≤ 4 * m * m := by omega
  exact Nat.le_of_mul_le_mul_left h (by omega)

/-- It has just m only if nothing that weighs is left beside it. -/
theorem all_of_it_only_bare (m e x : Nat) (kept : 4 * m * e + x * x = 4 * m * m) (top : e = m) : x = 0 := by
  subst top
  have h : x * x = 0 := by omega
  exact (Nat.mul_eq_zero.mp h).elim id id

/-- The theorem's first step never asks which form the flash has: if each form that closes in makes room enough, and some
    form does close in for every README, there is room for every README. So naming the form moves no proof. -/
theorem form_moves_no_proof {Form : Type} (flash : Form → Nat → Prop) (size room : Nat → Nat)
    (arrival : ∀ f s, flash f s → size s ≤ room s) (gather : ∀ s, ∃ f, flash f s) : ∀ s, size s ≤ room s :=
  fun s => (gather s).elim fun f h => arrival f s h

/-- But a claim on every flash isn't a claim on hard ones: where soft waves make no such hole it needs the clause. -/
theorem soft_waves_need_the_clause : ∃ (hard shutIn : Bool → Prop), (∀ f, hard f → shutIn f) ∧ ¬ ∀ f, shutIn f :=
  ⟨(· = true), (· = true), fun _ h => h, fun h => absurd (h false) (by decide)⟩

end CheckLightKinds1033
