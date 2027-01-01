/- Law1031: one law for what can form at position n (item 1031, last part; with 1030, 1035).  Lean 4, core only, no axiom.
   Whole numbers in any fixed steps.  Not in Lean: every number of nature, and the two premises EXITS and RATE themselves. -/
namespace Law1031

/-- What a place has, as pure numbers.  No region, no depth and nobody's light stands in it. -/
structure Place where
  grains : Nat    -- STOCK: how many of what the list names
  reach  : Nat    -- JOIN: how far the joining pull reaches, in atom lengths
  ways   : Nat    -- WAYS to go over the thing's width
  step   : Nat    -- WHOLE: how many light grains balance one step of a core
  core   : Nat    -- LAST: how hard the cores are pressed
  light  : Nat    -- LIGHT: the light grain beside the lightest core
  warm   : Nat    -- STAND: warmth,
  weight : Nat    --        own weight,
  growth : Nat    --        and the sky's growth, each as the share it takes of what a join bears
  beats  : Nat    -- TIME: how long the place lasts
  pace   : Nat    -- PACE: where its relations lie

/-- What a README states of itself. -/
structure Readme where
  grains : Nat
  reach  : Nat
  ways   : Nat
  names  : List Nat
  core   : Nat
  light  : Nat
  bears  : Nat
  beats  : Nat
  lo     : Nat
  hi     : Nat

/-- Weight presses and growth tears: what is left of the two. -/
def pull (n : Place) : Nat := (n.weight - n.growth) + (n.growth - n.weight)

/-- The nine conditions. -/
inductive Cond where
  | STOCK | JOIN | WAYS | WHOLE | LAST | LIGHT | STAND | TIME | PACE

def holds (n : Place) (s : Readme) : Cond → Bool
  | .STOCK => Nat.ble s.grains n.grains
  | .JOIN => Nat.ble s.reach n.reach
  | .WAYS => Nat.beq n.ways s.ways
  | .WHOLE => s.names.all fun z => Nat.beq (z % n.step) 0
  | .LAST => Nat.ble n.core s.core
  | .LIGHT => Nat.ble n.light s.light
  | .STAND => Nat.ble (n.warm + pull n) s.bears
  | .TIME => Nat.ble s.beats n.beats
  | .PACE => Nat.ble s.lo n.pace && Nat.ble n.pace s.hi

def Law (n : Place) (s : Readme) : Prop := ∀ i, holds n s i = true

/-- Needed and enough, on two premises: EXITS, each open way out breaks one of the nine; RATE, a broken one opens a way out. -/
theorem needed_and_enough {Way : Type} (opens : Way → Prop) (n : Place) (s : Readme)
    (exits : ∀ w, opens w → ∃ i, holds n s i = false) (rate : ∀ i, holds n s i = false → ∃ w, opens w) :
    (∀ w, ¬ opens w) ↔ Law n s :=
  ⟨fun h i => match e : holds n s i with
    | true => rfl
    | false => let ⟨w, hw⟩ := rate i e; absurd hw (h w),
   fun h w hw => let ⟨i, e⟩ := exits w hw; Bool.noConfusion ((h i).symm.trans e)⟩

/-- Without EXITS they are needed still, and no more. -/
theorem needed_by_rate {Way : Type} (opens : Way → Prop) (n : Place) (s : Readme)
    (rate : ∀ i, holds n s i = false → ∃ w, opens w) : (∀ w, ¬ opens w) → Law n s :=
  fun h i => match e : holds n s i with
    | true => rfl
    | false => let ⟨w, hw⟩ := rate i e; absurd hw (h w)

theorem not_enough_without_exits : ∃ (Way : Type) (opens : Way → Prop) (n : Place) (s : Readme),
    (∀ i, holds n s i = false → ∃ w, opens w) ∧ Law n s ∧ ∃ w, opens w :=
  ⟨Unit, fun _ => True, ⟨1, 1, 3, 1, 1, 1, 0, 0, 0, 1, 1⟩, ⟨1, 1, 3, [1], 1, 1, 1, 1, 1, 1⟩, fun _ _ => ⟨(), trivial⟩,
    fun i => by cases i <;> rfl, (), trivial⟩

/-- A body's README, in steps, and its home. -/
def body : Readme := ⟨42, 1, 3, [1, 6, 7, 8, 53], 13, 3, 10, 10, 7, 12⟩
def home : Place := ⟨99, 9, 3, 1, 10, 1, 1, 0, 0, 99, 10⟩
theorem home_stands : Law home body := fun i => by cases i <;> rfl

/-- None follows from the others: for each of the nine a place that fails just that one. -/
def lacks : Cond → Place
  | .STOCK => { home with grains := 1 }      -- y(n), as its stock lies
  | .JOIN => { home with reach := 0 }
  | .WAYS => { home with ways := 4 }
  | .WHOLE => { home with step := 2 }        -- a(n)
  | .LAST => { home with core := 14 }
  | .LIGHT => { home with light := 4 }
  | .STAND => { home with growth := 50 }    -- 2.3, kept
  | .TIME => { home with beats := 1 }        -- 2b
  | .PACE => { home with pace := 3 }        -- e(n)
theorem none_follows : ∀ i j, holds (lacks i) body j = false ↔ i = j := fun i j => by
  cases i <;> cases j <;> first | exact ⟨fun _ => rfl, fun _ => rfl⟩ | exact ⟨fun h => Bool.noConfusion h, fun h => Cond.noConfusion h⟩

/-- The three shares, if they are added (a choice, no law): each by itself is borne, and two at once aren't. -/
theorem shares_add : Law { home with warm := 6 } body ∧ Law { home with weight := 6 } body ∧
    ¬ Law { home with warm := 6, weight := 6 } body :=
  ⟨fun i => by cases i <;> rfl, fun i => by cases i <;> rfl, fun h => Bool.noConfusion (h .STAND)⟩
/-- But weight and growth undo each other: each by itself breaks it, and both at once don't. -/
theorem weight_undoes_growth : ¬ Law { home with weight := 50 } body ∧ ¬ Law { home with growth := 50 } body ∧
    Law { home with weight := 50, growth := 50 } body :=
  ⟨fun h => Bool.noConfusion (h .STAND), fun h => Bool.noConfusion (h .STAND), fun i => by cases i <;> rfl⟩

/-- From home: a thing that stands there, and no way out opens in any step between, stands at the far end as well. -/
theorem from_home (stands : Nat → Prop) (h : stands 0) (k : Nat) (step : ∀ i, i < k → stands i → stands (i + 1)) : stands k := by
  induction k with
  | zero => exact h
  | succ k ih => exact step k (Nat.lt_succ_self k) (ih fun i hi => step i (Nat.lt_succ_of_lt hi))

/-- Where a place lies, and what sort of matter it has, makes no odds: like numbers, like answers, for every README. -/
theorem no_region {Region : Type} (at_ : Region → Place) (r r' : Region) (h : at_ r = at_ r') (s : Readme) :
    Law (at_ r) s ↔ Law (at_ r') s := by rw [h]

/-- What asks for less is shared wherever what asks for more is (told for stock; the others go alike). -/
theorem asks_less (n : Place) (s : Readme) (k : Nat) (hk : k ≤ s.grains) (h : Law n s) : Law n { s with grains := k } := fun i =>
  match i with
  | .STOCK => Nat.ble_eq_true_of_le (Nat.le_trans hk (Nat.le_of_ble_eq_true (h .STOCK)))
  | .JOIN => h .JOIN | .WAYS => h .WAYS | .WHOLE => h .WHOLE | .LAST => h .LAST | .LIGHT => h .LIGHT
  | .STAND => h .STAND | .TIME => h .TIME | .PACE => h .PACE

/-- A sky narrower than the thing is no condition of its own for what joins hold: what isn't torn is narrower than its sky. -/
theorem room_follows (growthTimesWidth sound light : Nat) (h : growthTimesWidth ≤ sound) (slower : sound < light) :
    growthTimesWidth < light := Nat.lt_of_le_of_lt h slower

/-- TAKER's three claims.  If sharing says that what has come to stand there stays and behaves, then TAKER needs to claim the first alone. -/
theorem taker_smaller {U : Type} (shares built stays behaves : U → Nat → Prop)
    (can : ∀ u s, shares u s → built u s → stays u s ∧ behaves u s) (taker : ∀ u s, shares u s → built u s) :
    ∀ u s, shares u s → built u s ∧ stays u s ∧ behaves u s := fun u s h => ⟨taker u s h, can u s h (taker u s h)⟩
/-- And it still has to claim that: the CAN by itself builds nothing. -/
theorem taker_stays : ∃ (shares built stays behaves : Nat → Nat → Prop),
    (∀ u s, shares u s → built u s → stays u s ∧ behaves u s) ∧ (∃ u s, shares u s) ∧ ¬ ∀ u s, shares u s → built u s :=
  ⟨fun _ _ => True, fun _ _ => False, fun _ _ => False, fun _ _ => False, fun _ _ _ h => h.elim, ⟨0, 0, trivial⟩, fun h => h 0 0 trivial⟩

/-- [Second reader] One list stands in a warm body and in the same one stopped by cold.  If TAKER gives the list alone, then sharing, which
    speaks of what is there as warm as its list tells, doesn't give that it behaves: so «as warm as its list tells» stays in TAKER. -/
theorem list_alone_isnt_enough : ∃ (name : Nat × Bool → Nat) (behaves : Nat × Bool → Prop),
    (∀ y, y.2 = true → behaves y) ∧ ∃ y, name y = 7 ∧ ¬ behaves y :=
  ⟨fun y => y.1, fun y => y.2 = true, fun _ h => h, (7, false), rfl, fun h => Bool.noConfusion h⟩
/-- [Second reader] With the warmth in TAKER it does. -/
theorem warm_list_is {Body : Type} (name : Body → Nat) (warm behaves : Body → Prop) (share : ∀ y, name y = s → warm y → behaves y)
    (y : Body) (taker : name y = s ∧ warm y) : behaves y := share y taker.1 taker.2
/-- [Second reader] Where the sky slows its growth presses as weight does: nothing is undone, and each by itself is borne and both aren't. -/
theorem slowing_adds : ∃ weight growth bears : Nat, weight ≤ bears ∧ growth ≤ bears ∧ ¬ weight + growth ≤ bears ∧
    (weight - growth) + (growth - weight) ≤ bears := ⟨6, 6, 10, by decide, by decide, by decide, by decide⟩

end Law1031
#print axioms Law1031.needed_and_enough
#print axioms Law1031.needed_by_rate
#print axioms Law1031.not_enough_without_exits
#print axioms Law1031.home_stands
#print axioms Law1031.none_follows
#print axioms Law1031.shares_add
#print axioms Law1031.weight_undoes_growth
#print axioms Law1031.from_home
#print axioms Law1031.no_region
#print axioms Law1031.asks_less
#print axioms Law1031.room_follows
#print axioms Law1031.taker_smaller
#print axioms Law1031.taker_stays
#print axioms Law1031.list_alone_isnt_enough
#print axioms Law1031.warm_list_is
#print axioms Law1031.slowing_adds
