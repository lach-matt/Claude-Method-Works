/- INDUCTION-1038: what the old laws of lines say of the hole, as far as whole counts and plain order go.  Core only.
   net t: lines out less lines in at step t.  kept t: lines across the edge that something outside keeps up. -/

def plain (pull weight : Int) : Prop := pull ≤ weight

/-- a line's pull along itself is just its weight, so lines are plain stuff, at its very border -/
theorem lines_are_plain (pull weight : Int) (h : pull = weight) : plain pull weight := by
  unfold plain; omega

/-- lines with any plain stuff beside them never pull harder than they weigh: no throat opens by them -/
theorem never_opens (t1 w1 t2 w2 : Int) (lines : t1 = w1) (rest : plain t2 w2) : ¬ (w1 + w2 < t1 + t2) := by
  unfold plain at rest; omega

/-- and with lines there the least surplus of pull in anything else is enough -/
theorem a_hair_opens (t1 w1 t2 w2 : Int) (lines : t1 = w1) (odd : w2 < t2) : w1 + w2 < t1 + t2 := by omega

/-- but a still way of a given width asks for a pull `need`. If lines give less than that, a hair of anything else isn't enough:
    the rest has to pull the whole difference, and weigh less than it pulls (second reader) -/
theorem a_hair_isnt_enough (need t1 w1 t2 w2 : Int) (lines : t1 = w1) (still : t1 + t2 = need) (opens : w1 + w2 < t1 + t2)
    (few : t1 < need) : t2 = need - t1 ∧ 0 < t2 ∧ w2 < need - t1 := by omega

/-- a still field pushes out as much in all as it weighs, m; its makers hold that by three pulls, none over their weight p -/
theorem makers_weigh_a_third (m p a b c : Int) (held : a + b + c = m) (ha : a ≤ p) (hb : b ≤ p) (hc : c ≤ p) :
    m ≤ 3 * p := by omega

/-- three holds that add up to less than nought: along one way at the least it slides off -/
theorem one_way_slides (a b c : Int) (h : a + b + c < 0) : a < 0 ∨ b < 0 ∨ c < 0 := by omega

/-- the pail: outside shows the sum -/
def shown : List Int → Int
  | [] => 0
  | x :: l => x + shown l

theorem order_is_hidden {a b : List Int} (h : List.Perm a b) : shown a = shown b := by
  induction h with
  | nil => rfl
  | cons x _ ih => simp only [shown]; omega
  | swap x y l => simp only [shown]; omega
  | trans _ _ h1 h2 => exact h1.trans h2

theorem balanced_look_alike (a b : List Int) (ha : shown a = 0) (hb : shown b = 0) : shown a = shown b := by omega

def stays (least : Int) (net kept : Nat → Int) (t : Nat) : Prop := least ≤ net t ∨ least ≤ -net t ∨ least ≤ kept t

theorem never_changes (net : Nat → Int) (h : ∀ t, net (t + 1) = net t) : ∀ t, net t = net 0
  | 0 => rfl
  | t + 1 => (h t).trans (never_changes net h t)

/-- the approved premise, read as net lines, gives the new one for as long as one likes -/
theorem loaded_is_enough (least : Int) (net kept : Nat → Int) (T : Nat) (h : ∀ t, net (t + 1) = net t) (h0 : least ≤ net 0) :
    ∀ t, t ≤ T → stays least net kept t := fun t _ => Or.inl ((never_changes net h t).symm ▸ h0)

/-- so does a field that is kept up so long, and no longer -/
theorem kept_is_enough (least : Int) (net kept : Nat → Int) (T : Nat) (h : ∀ t, t ≤ T → least ≤ kept t) :
    ∀ t, t ≤ T → stays least net kept t := fun t ht => Or.inr (Or.inr (h t ht))

/-- it is weaker: it can hold where there is no net line at all -/
theorem truly_weaker (T : Nat) : ∃ net kept : Nat → Int, (∀ t, net t = 0) ∧ ∀ t, t ≤ T → stays 1 net kept t :=
  ⟨fun _ => 0, fun _ => 1, fun _ => rfl, fun _ _ => Or.inr (Or.inr (Int.le_refl 1))⟩

/-- begun alone and no line's end about: then it says just that the field is kept up -/
theorem alone_it_is_the_field (least : Int) (net kept : Nat → Int) (T : Nat) (p : 0 < least) (h0 : net 0 = 0)
    (h : ∀ t, net (t + 1) = net t) (s : ∀ t, t ≤ T → stays least net kept t) : ∀ t, t ≤ T → least ≤ kept t := by
  intro t ht
  have n := never_changes net h t
  cases s t ht with
  | inl q => omega
  | inr q => cases q with
    | inl q => omega
    | inr q => exact q
