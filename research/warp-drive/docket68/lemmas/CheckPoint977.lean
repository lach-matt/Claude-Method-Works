/- CheckPoint977.lean -- second reading of POINT-977 and INOUT-980: the steps that are order or algebra.  Lean 4 core
only.
   Run: lean CheckPoint977.lean   (check_point_977.py --lean also runs six false copies, which have to be refused) -/

/-- a room that swings: 1, 2, 1, 2 ... -/
def swing (k : Nat) : Nat := 1 + k % 2

/-- INOUT 2, 2: "each beat is a step in or a step out, and none is the last" doesn't bring the watch out:
    no beat of this one is idle, it has a next beat for ever, and it never gets past size 2 -/
theorem busy_and_never_out : ∃ size : Nat → Nat, (∀ k, size (k + 1) ≠ size k) ∧ (∀ k, size k ≤ 2) := by
  refine ⟨swing, ?_, ?_⟩
  · intro k; show 1 + (k + 1) % 2 ≠ 1 + k % 2; omega
  · intro k; show 1 + k % 2 ≤ 2; omega

/-- a turn that is alike before and after, with a beat laid evenly across it: that beat is idle -/
theorem even_turn_has_an_idle_beat (size : Int → Int) (alike : ∀ k, size (-k - 1) = size k) :
    size (-1) = size 0 := by have := alike 0; simpa using this

/-- "never stops" is one of the three sayings under row QB and not all: a watch may always have a next beat, and lose -/
theorem never_stops_can_lose : ∃ (step : Bool → Bool) (x z : Bool), x ≠ z ∧ step x = step z :=
  ⟨fun _ => true, false, true, by decide, rfl⟩

/-- what the page's sentences look at in a world -/
structure World where
  axesMore : Nat          -- ways more than ours
  onePlace : Bool         -- light and matter keep to one place there
  runs : Bool             -- gravity runs along them
  farReach : Bool         -- and still reaches far in our sky
  wide : Bool             -- just one is far wider than the small hole
  bare : Bool             -- and near the hole it holds nothing but gravity
  push : Int              -- the push of our place

def Point (w : World) : Prop := 0 < w.axesMore ∧ w.onePlace = true ∧ w.runs = true ∧ w.farReach = true
def InOut (w : World) : Prop := w.wide = true ∧ w.bare = true
/-- section 7: "Space has one axis more than those we walk along ... gravity runs along it" -/
def Sentence (w : World) : Prop := w.axesMore = 1 ∧ w.onePlace = true ∧ w.runs = true

/-- the sentence for M doesn't give POINT and IN/OUT: an endless flat way has it, and there gravity doesn't reach far -/
theorem sentence_too_weak : ∃ w : World, Sentence w ∧ ¬ (Point w ∧ InOut w) :=
  ⟨⟨1, true, true, false, true, true, 0⟩, by simp [Sentence], by simp [Point]⟩

/-- and it shuts out four hidden ways, which POINT and IN/OUT allow -/
theorem sentence_too_strong : ∃ w : World, (Point w ∧ InOut w) ∧ ¬ Sentence w :=
  ⟨⟨4, true, true, true, true, true, 1⟩, by simp [Point, InOut], by simp [Sentence]⟩

/-- POINT by itself says nothing of the sign of our place's push (rows B5a, B5cs, B5c) -/
theorem point_allows_push_below : ∃ w : World, Point w ∧ w.push < 0 :=
  ⟨⟨1, true, true, true, true, true, -2⟩, by simp [Point], by decide⟩

/-- row Z1q: slope k beside us, a steeper one k2 from where the pace squared is 1/A on.  Then q = k times the room is
    (A k2 - (k2 - k))/(A k2): under one, though our sky is as flat and our push as well fitted -/
theorem q_under_one (A k k2 : Int) (steeper : k < k2) : A * k2 - (k2 - k) < A * k2 := by omega

/-- one bend all through gives just one -/
theorem even_bend_gives_one (A k : Int) : A * k - (k - k) = A * k := by omega
