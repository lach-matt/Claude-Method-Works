/- Second reader's short proofs for CHARGEREADME-1033.md. Lean core only. Each statement says no more than its words. -/
namespace CheckChargeReadme1033

/-- Charge and its own light share one table, K, -s, -s, L with s*s = K*L. Sent along (L, s) they feel nought of it, in both lines. -/
theorem free_together (K L s : Int) (h : s * s = K * L) : K * L - s * s = 0 ∧ L * s - s * L = 0 := by
  constructor
  · omega
  · rw [Int.mul_comm L s]; omega

/-- Sent bare, as (1, 0), charge does feel it, unless K is nought. -/
theorem bare_feels_it (K s : Int) (h : K ≠ 0) : K * 1 - s * 0 ≠ 0 := by
  rw [Int.mul_one, Int.mul_zero]; omega

/-- Even on each patch gives even on the whole. -/
theorem even_patches_even_whole : ∀ l : List Int, (∀ q ∈ l, q = 0) → l.sum = 0
  | [], _ => rfl
  | q :: l, h => by
    have a := h q (List.mem_cons_self ..)
    have b := even_patches_even_whole l (fun x hx => h x (List.mem_cons_of_mem _ hx))
    rw [List.sum_cons, a, b]; rfl

/-- The other way round fails: one plus here and one minus there are even on the whole and on no patch. -/
theorem even_whole_isnt_even_patches : ∃ l : List Int, l.sum = 0 ∧ ∀ q ∈ l, q ≠ 0 :=
  ⟨[1, -1], by decide, by decide⟩

/-- Six lanes stand for one line and family near the hole (six times hypercharge, members, hand): three run each way.
Far out it is colours times charge: 1 + 2 + 1 = 4. So one in four doesn't get in. -/
def nearby : List (Nat × Int) := [(6, -1), (12, 1), (6, -1), (6, 1), (6, -1)]   -- qL, uR, dR, lL, eR: sixths of a lane, way
def count (way : Int) : Nat := ((nearby.filter (fun x => x.2 == way)).map (·.1)).sum
theorem three_each_way : count 1 = 18 ∧ count (-1) = 18 := by decide
theorem one_in_four (near far : Nat) (a : near = 18 / 6) (b : far = 1 + 3 * 2 / 3 + 3 * 1 / 3) : 4 * (far - near) = far := by
  subst a; subst b; decide

/-- A street that carries no charge may still carry a list: two states with like charge can differ. -/
theorem like_charge_unlike_list : ∃ a b : List Int, a.sum = b.sum ∧ a ≠ b :=
  ⟨[1, -1], [-1, 1], by decide, by decide⟩

end CheckChargeReadme1033
