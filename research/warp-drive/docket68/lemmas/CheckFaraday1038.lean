/- Second reader of item 1038.  Core only; whole numbers stand for counts of lines and amounts of pull.
   cross t: magnetic lines across the hole's edge along our plane at beat t, in and out counted alike.
   net t: lines out less lines in.   through t: lines that only run through (counted where they cross). -/
namespace CheckFaraday1038

/-- LOADED in its offered words, for as long (T) as the row that uses it asks: enough lines cross, and no more than it bears. -/
def Crossed (least most T : Nat) (cross : Nat → Nat) : Prop := ∀ t, t ≤ T → least ≤ cross t ∧ cross t ≤ most

/-- The approved words, read as net lines, give the offered ones: with no pole in or out the net count keeps (row MB). -/
theorem approved_gives_offered (least most T : Nat) (net : Nat → Int) (cross : Nat → Nat) (kept : ∀ t, net (t + 1) = net t)
    (on : least ≤ (net 0).natAbs ∧ (net 0).natAbs ≤ most) (only : ∀ t, cross t = (net t).natAbs) : Crossed least most T cross := by
  intro t _
  have h : ∀ t, net t = net 0 := by
    intro t; induction t with
    | zero => rfl
    | succ n ih => rw [kept n, ih]
  rw [only t, h t]; exact on

/-- They are weaker: they can hold for as long as one likes with no net line at all. -/
theorem offered_is_weaker (T : Nat) : ∃ (net : Nat → Int) (cross : Nat → Nat), (∀ t, net t = 0) ∧ Crossed 1 1 T cross :=
  ⟨fun _ => 0, fun _ => 1, fun _ => rfl, fun _ _ => ⟨Nat.le_refl 1, Nat.le_refl 1⟩⟩

/-- Longer gives shorter, and not the other way: a field taken away when the README is in does for the write (OURS, clause (K))
    and not for a hole that has to stay till its end (E1us, E1u). -/
theorem longer_gives_shorter (least most T T' : Nat) (cross : Nat → Nat) (h : T' ≤ T) (c : Crossed least most T cross) :
    Crossed least most T' cross := fun t ht => c t (Nat.le_trans ht h)
theorem write_isnt_the_end : ∃ cross : Nat → Nat, Crossed 1 1 5 cross ∧ ¬ Crossed 1 1 6 cross :=
  ⟨fun t => if t ≤ 5 then 1 else 0, fun t ht => by simp [ht], fun h => absurd (h 6 (Nat.le_refl 6)).1 (by decide)⟩

/-- Taken away, the hold is over, if the hole has no net line. -/
theorem let_go (least T : Nat) (net : Nat → Int) (through cross : Nat → Nat) (pos : 0 < least) (none : ∀ t, net t = 0)
    (sum : ∀ t, cross t = (net t).natAbs + through t) (off : ∀ t, T < t → through t = 0) : ∀ t, T < t → cross t < least := by
  intro t ht; rw [sum t, none t, off t ht]; simpa using pos

/-- What the hold needs is only this: whatever draws the hole back goes by what crosses. -/
theorem holds_while_crossed (least most T : Nat) (cross : Nat → Nat) (held : Nat → Prop) (draw : ∀ t, least ≤ cross t → held t)
    (c : Crossed least most T cross) : ∀ t, t ≤ T → held t := fun t ht => draw t (c t ht).1

/-- A still way of a given width asks for a pull `need` along it. Lines give t1, as much as they weigh. If that is less than
    asked, a hair of anything else isn't enough: the rest has to pull the whole difference, and still weigh less than it pulls. -/
theorem a_hair_isnt_enough (need t1 w1 t2 w2 : Int) (lines : t1 = w1) (still : t1 + t2 = need) (opens : w1 + w2 < t1 + t2)
    (few : t1 < need) : t2 = need - t1 ∧ 0 < t2 ∧ w2 < need - t1 := by omega

/- JOIN
/-- The theorem's own proof with the offered words in LOADED's place: nothing else in it changes. -/
theorem the_statement_runs {Obj Ours State : Type} (same : Obj → Obj → Prop) (name : Obj → Nat) (size : Nat → Nat)
    (code : ∀ a b, name a = name b ↔ same a b) (stands : Nat → Prop)
    (gathered : Nat → Prop) (room inn out : Nat → Nat) (ours : Nat → Ours) (atN : Nat → State)
    (least most T : Nat → Nat) (cross : Nat → Nat → Nat) (drawn : Nat → Nat → Prop)
    (loaded : ∀ s, gathered s → Crossed (least s) (most s) (T s) (cross s))
    (draw : ∀ s t, least s ≤ cross s t → drawn s t)
    (gather : ∀ s, gathered s) (arrival : ∀ s, gathered s → size s ≤ room s)
    (write : ∀ s, (∀ t, t ≤ T s → drawn s t) → inn s = size s ∧ inn s ≤ out s)
    (kept : ∀ s s', (ours s, atN s) = (ours s', atN s') → s = s')
    (pairs : ∀ s, Statement998.Tells atN s) (turn : State → Obj)
    (taker : ∀ s, stands s → Statement998.Tells atN s → name (turn (atN s)) = s) (o : Obj) (walls : stands (name o)) :
    (size (name o) ≤ room (name o) ∧ (∀ t, t ≤ T (name o) → drawn (name o) t) ∧ size (name o) ≤ out (name o)) ∧
    (∀ s s', (ours s, atN s) = (ours s', atN s') → s = s') ∧ (name (turn (atN (name o))) = name o ∧ same (turn (atN (name o))) o) :=
  Statement998.the_statement same name size code stands gathered room inn out (fun s => ∀ t, t ≤ T s → drawn s t) ours atN
    gather arrival (fun s g => holds_while_crossed _ _ _ _ _ (draw s) (loaded s g)) write kept pairs turn taker o walls
JOIN -/
end CheckFaraday1038
