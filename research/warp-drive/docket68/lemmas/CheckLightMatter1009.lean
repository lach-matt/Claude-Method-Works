/- Second reader of LIGHTMATTER-1009. Lean 4, core only. Counts are of protons and neutrons, an opposite counted as -1;
   energies in units of one of them at home with itself. -/
namespace CheckLightMatter1009

/-- What n has to give: n gave g, o of the opposite kind are left, a body of b stands; each opposite was made with a
    partner, so the light paid for 2 o. Then n gave all but what the light can pay for in pairs. -/
theorem what_n_has_to_give (b g o e : Int) (kept : g + o = b) (pay : 2 * o ≤ e) : 2 * b - e ≤ 2 * g := by omega

/-- So where the light is worth less than the body and its opposite, known law does ask for matter at n beforehand. -/
theorem the_books_ask_for_matter (b g o e : Int) (kept : g + o = b) (pay : 2 * o ≤ e) (poor : e < 2 * b) : 0 < g := by
  omega

/-- 'Whatever the light did' needs a law that keeps the count. If only the count less the light kinds (electrons,
    neutrinos) is kept, a body may stand with n's stock whole and nothing of the opposite kind left. -/
theorem a_law_that_breaks_the_count : ∃ s l s' l' b : Int, s - l = s' - l' ∧ s' = s + b ∧ 0 < b ∧ s = 0 :=
  ⟨0, 0, 3, 3, 3, by decide⟩

/-- Light has whole spins only, an even number of halves, and turning about keeps even even. So a body with an odd number
    of halves never comes of light alone, whatever counts a law may break; a body with its exact opposite may. -/
theorem odd_never_from_light (light body : Int) (whole : ∃ k, light = 2 * k) (turn : ∃ j, body = light + 2 * j) :
    (¬ ∃ m, body = 2 * m + 1) ∧ ∃ m, body + body = 2 * m := by
  obtain ⟨k, hk⟩ := whole; obtain ⟨j, hj⟩ := turn
  exact ⟨fun ⟨m, hm⟩ => by omega, ⟨body, by omega⟩⟩

/-- The swap: light e and n's stock go in, the body and the rest come out. All of e is beside the copy, lent or not, up to
    what the stock weighed more than the body. -/
theorem all_of_it_is_beside (e stock body lent out : Int) (books : (e - lent) + stock + lent = body + out) :
    out = e + (stock - body) := by omega

/-- If an end run back has any part k that isn't light, light alone has less than the whole chance. -/
theorem light_alone_is_under_one (p k : Int) (all : p + k = 1000) (kin : 0 < k) : p < 1000 := by omega

/-- Where n's law is ours, a light that is right for our fields is right for n's. (Nothing in it says that ours is such a
    light.) -/
theorem one_law_ties {S B : Type} (law lawn : S → B) (one : ∀ s, lawn s = law s) (light : S) (own : B)
    (right : law light = own) : lawn light = own := by rw [one]; exact right

/-- 'One of the two ways' leaves the mixed case out: a place where neither the light alone nor the stock alone does it. -/
theorem neither_alone : ∃ turns : Bool → Bool → Bool,
    turns true true = true ∧ turns true false = false ∧ turns false true = false := ⟨fun l s => l && s, by decide⟩

/-- M's sentence at its strongest: where n has no stock of its own, a body that stands was paid for by what came in. -/
theorem bare_needs_the_light (stock came body rest : Int) (books : stock + came = body + rest) (bare : stock = 0)
    (left : 0 ≤ rest) (weighs : 0 < body) : 0 < came ∧ body ≤ came := by omega

end CheckLightMatter1009
