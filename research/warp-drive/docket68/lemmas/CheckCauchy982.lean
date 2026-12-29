/- Second reader of item 982. Core only. A track is a set of events; `T` says which are full tracks.
   A start settles an event if each full track through it meets the start. -/

def Settles {E : Type} (T : (E → Prop) → Prop) (S : E → Prop) (p : E) : Prop :=
  ∀ t, T t → t p → ∃ e, t e ∧ S e

/-- What the whole's start settles on the sheet, its cut with the sheet settles by the sheet alone, as long as no
    track breaks off inside the sheet. So on the sheet the whole's edge never comes later than the sheet's own. -/
theorem sheet_settles_at_least_as_much {E : Type} (W V : (E → Prop) → Prop) (on S : E → Prop)
    (full : ∀ t, V t → W t) (stays : ∀ t, V t → ∀ e, t e → on e) (p : E) (h : Settles W S p) :
    Settles V (fun e => S e ∧ on e) p := by
  intro t ht hp
  obtain ⟨e, he, hs⟩ := h t (full t ht) hp
  exact ⟨e, he, hs, stays t ht e he⟩

/-- Turned round: where the sheet's own start fails, the whole's has failed already. -/
theorem whole_fails_no_later {E : Type} (W V : (E → Prop) → Prop) (on S : E → Prop)
    (full : ∀ t, V t → W t) (stays : ∀ t, V t → ∀ e, t e → on e) (p : E)
    (h : ¬ Settles V (fun e => S e ∧ on e) p) : ¬ Settles W S p :=
  fun k => h (sheet_settles_at_least_as_much W V on S full stays p k)

/-- The premise is needed: a sheet with a track that breaks off is worse off than the whole. Events 0, 1; the whole's
    one track holds both, the sheet has a stump at 1. -/
theorem a_torn_sheet : ∃ (W V : (Bool → Prop) → Prop) (S : Bool → Prop) (p : Bool), Settles W S p ∧ ¬ Settles V S p :=
  ⟨fun t => ∀ e, t e, fun t => ∀ e, t e ↔ e = true, fun e => e = false, true,
    fun _ ht _ => ⟨false, ht false, rfl⟩,
    fun h => by
      obtain ⟨e, he, hs⟩ := h (fun e => e = true) (fun _ => Iff.rfl) rfl
      rw [he] at hs; exact Bool.noConfusion hs⟩

/-- Any part of any start has an edge: one full track through the event that misses the part is enough. It asks for no
    hole. -/
theorem any_part_has_an_edge {E : Type} (T : (E → Prop) → Prop) (A t : E → Prop) (p : E) (ht : T t) (hp : t p)
    (miss : ∀ e, t e → ¬ A e) : ¬ Settles T A p := by
  intro h
  obtain ⟨e, he, ha⟩ := h t ht hp
  exact miss e he ha

/-- Two watchers, all of one's moments before all of the other's: no one moment (no two events of it in order) meets
    both. So where a turn joins an outside to a later one, no moment settles all. -/
theorem no_moment_for_both {E : Type} (before : E → E → Prop) (S a b : E → Prop)
    (order : ∀ p q, a p → b q → before p q) (level : ∀ p q, S p → S q → ¬ before p q)
    (ha : ∃ p, a p ∧ S p) : ¬ ∃ q, b q ∧ S q := by
  intro ⟨q, hq, hs⟩
  obtain ⟨p, hp, hr⟩ := ha
  exact level p q hr hs (order p q hp hq)

/-- A law that runs back loses nothing from one moment to the next... -/
theorem nothing_lost {X : Type} (f g : X → X) (back : ∀ x, g (f x) = x) (x y : X) (h : f x = f y) : x = y := by
  rw [← back x, ← back y, h]

/-- ...but told from a part of the later moment it can be lost. First: outside; second: inside. -/
theorem lost_from_outside : ∃ f : Bool × Bool → Bool × Bool, (∀ x, f (f x) = x) ∧
    ∃ x y, x ≠ y ∧ (f x).1 = (f y).1 :=
  ⟨fun x => (x.2, x.1), fun _ => rfl, (true, false), (false, false), by decide, rfl⟩

/-- Later light never has an earlier count: what leaves the sheet after the first heat falls in after it. -/
theorem after_the_first_heat (heat leaves falls : Int) (h : heat ≤ leaves) (k : leaves ≤ falls) : heat ≤ falls := by
  omega
