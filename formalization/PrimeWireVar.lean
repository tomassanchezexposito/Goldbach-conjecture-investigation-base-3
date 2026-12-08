import PrimeCodecCore

/-! Bounded canonical unsigned LEB128 reference model.
Natural-number bytes are checked to lie in [0,256).
This is a proof of the scalar wire primitive, not the entire PRMC parser. -/
namespace PrimeWireVar

def parse : ℕ → List ℕ → Option (ℕ × List ℕ)
  | 0, _ => none
  | _+1, [] => none
  | fuel+1, b::bs =>
    if b < 128 then some (b, bs)
    else if b < 256 then
      match parse fuel bs with
      | none => none
      | some (n, tail) =>
        if 0 < n then some (b - 128 + 128*n, tail) else none
    else none

/-- Independent canonical grammar, including the remaining fuel and suffix. -/
inductive Wire : ℕ → List ℕ → ℕ → List ℕ → Prop
  | last {f b : ℕ} {bs : List ℕ} (h : b < 128) :
      Wire (f+1) (b::bs) b bs
  | more {f b n : ℕ} {bs tail : List ℕ}
      (hl : 128 ≤ b) (hu : b < 256) (hn : 0 < n)
      (h : Wire f bs n tail) :
      Wire (f+1) (b::bs) (b-128+128*n) tail

theorem complete {f xs n tail} (h : Wire f xs n tail) :
    parse f xs = some (n,tail) := by
  induction h with
  | last h => simp [parse, h]
  | more hl hu hn _ ih =>
    have hnot : ¬ _ < 128 := Nat.not_lt.mpr hl
    simp [parse, hnot, hu, ih, hn]

theorem sound {f xs n tail} (h : parse f xs = some (n,tail)) :
    Wire f xs n tail := by
  induction f generalizing xs n tail with
  | zero => simp [parse] at h
  | succ f ih =>
    cases xs with
    | nil => simp [parse] at h
    | cons b bs =>
      by_cases hl : b < 128
      · have he : some (b,bs) = some (n,tail) := by
          simpa only [parse, if_pos hl] using h
        have hp := Option.some.inj he
        have hv : b = n := congrArg Prod.fst hp
        have ht : bs = tail := congrArg Prod.snd hp
        subst n
        subst tail
        exact Wire.last hl
      · by_cases hu : b < 256
        · cases hp : parse f bs with
          | none => simp [parse, hl, hu, hp] at h
          | some pair =>
            rcases pair with ⟨v,rest⟩
            by_cases hv : 0 < v
            · have he : some (b-128+128*v,rest) = some (n,tail) := by
                simpa only [parse, if_neg hl, if_pos hu, hp, if_pos hv] using h
              have hh := Option.some.inj he
              have hn : b-128+128*v = n := congrArg Prod.fst hh
              have ht : rest = tail := congrArg Prod.snd hh
              subst n
              subst tail
              exact Wire.more (Nat.le_of_not_gt hl) hu hv (ih hp)
            · simp [parse, hl, hu, hp, hv] at h
        · simp [parse, hl, hu] at h

theorem consumes {f xs n tail} (h : Wire f xs n tail) :
    tail.length < xs.length ∧ xs.length ≤ tail.length + f := by
  induction h with
  | last _ => simp; omega
  | more _ _ _ _ ih => simp only [List.length_cons]; omega

def bounded (limit : ℕ) (xs : List ℕ) : Option (ℕ × List ℕ) :=
  match parse 37 xs with
  | none => none
  | some (n,tail) => if n ≤ limit then some (n,tail) else none

theorem bounded_sound {limit xs n tail}
    (h : bounded limit xs = some (n,tail)) :
    Wire 37 xs n tail ∧ n ≤ limit := by
  cases hp : parse 37 xs with
  | none => simp [bounded, hp] at h
  | some p =>
    rcases p with ⟨v,rest⟩
    by_cases hv : v ≤ limit
    · have he : some (v,rest) = some (n,tail) := by
        simpa only [bounded, hp, if_pos hv] using h
      have hh := Option.some.inj he
      have hn : v = n := congrArg Prod.fst hh
      have ht : rest = tail := congrArg Prod.snd hh
      subst n
      subst tail
      exact ⟨sound hp,hv⟩
    · simp [bounded,hp,hv] at h

theorem bounded_complete {limit xs n tail} (h : Wire 37 xs n tail)
    (hn : n ≤ limit) : bounded limit xs = some (n,tail) := by
  simp [bounded,complete h,hn]

theorem bounded_consumption {limit xs n tail}
    (h : bounded limit xs = some (n,tail)) :
    tail.length < xs.length ∧ xs.length ≤ tail.length + 37 :=
  consumes (bounded_sound h).1

/-- A parsed regular coordinate refines the previously verified abstract rank. -/
def decodeRegular (w : PrimeCodecCore.Wheel) (limit : ℕ) (xs : List ℕ) :
    Option (ℕ × List ℕ) :=
  (bounded limit xs).map (fun p => (PrimeCodecCore.decode w p.1,p.2))

theorem regular_refinement (w : PrimeCodecCore.Wheel) {limit xs u tail}
    (h : Wire 37 xs u tail) (hu : u ≤ limit) :
    decodeRegular w limit xs = some (PrimeCodecCore.decode w u,tail) := by
  simp [decodeRegular,bounded_complete h hu]

theorem regular_roundtrip (w : PrimeCodecCore.Wheel) {limit xs x tail}
    (hx : PrimeCodecCore.Regular w x)
    (h : Wire 37 xs (PrimeCodecCore.encode w x) tail)
    (hu : PrimeCodecCore.encode w x ≤ limit) :
    decodeRegular w limit xs = some (x,tail) := by
  rw [regular_refinement w h hu,PrimeCodecCore.decode_encode w hx]

#print axioms complete
#print axioms sound
#print axioms consumes
#print axioms bounded_sound
#print axioms bounded_complete
#print axioms bounded_consumption
#print axioms regular_refinement
#print axioms regular_roundtrip
end PrimeWireVar
