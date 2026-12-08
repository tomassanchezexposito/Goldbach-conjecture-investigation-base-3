import PrimeWireVar

/-! Composition of bounded wire fields and payload framing. This module is
an executable reference model; it does not verify the Python implementation,
Zstandard, SHA-256, or all archive invariants. -/
namespace PrimeWireStructure

open PrimeWireVar

def fields : List ℕ → List ℕ → Option (List ℕ × List ℕ)
  | [], xs => some ([],xs)
  | limit::limits, xs => do
    let (n, rest) ← bounded limit xs
    let (ns, tail) ← fields limits rest
    pure (n::ns,tail)

inductive Fields : List ℕ → List ℕ → List ℕ → List ℕ → Prop
  | nil (xs : List ℕ) : Fields [] xs [] xs
  | cons {limit n : ℕ} {limits xs rest ns tail : List ℕ}
      (h : Wire 37 xs n rest) (hn : n ≤ limit)
      (hs : Fields limits rest ns tail) :
      Fields (limit::limits) xs (n::ns) tail

theorem fields_complete {limits xs ns tail} (h : Fields limits xs ns tail) :
    fields limits xs = some (ns,tail) := by
  induction h with
  | nil xs => rfl
  | cons h hn _ ih => simp [fields, bounded_complete h hn, ih]

theorem fields_sound {limits xs ns tail}
    (h : fields limits xs = some (ns,tail)) : Fields limits xs ns tail := by
  induction limits generalizing xs ns tail with
  | nil =>
    have hp : ([],xs) = (ns,tail) := Option.some.inj h
    have hn : [] = ns := congrArg Prod.fst hp
    have ht : xs = tail := congrArg Prod.snd hp
    subst ns
    subst tail
    exact Fields.nil xs
  | cons limit limits ih =>
    cases h1 : bounded limit xs with
    | none => simp [fields,h1] at h
    | some p =>
      rcases p with ⟨n,rest⟩
      cases h2 : fields limits rest with
      | none => simp [fields,h1,h2] at h
      | some q =>
        rcases q with ⟨vs,suffix⟩
        have hp : (n::vs,suffix) = (ns,tail) := by
          simpa [fields,h1,h2] using h
        have hn : n::vs = ns := congrArg Prod.fst hp
        have ht : suffix = tail := congrArg Prod.snd hp
        subst ns
        subst tail
        exact Fields.cons (bounded_sound h1).1 (bounded_sound h1).2 (ih h2)

theorem fields_count {limits xs ns tail} (h : Fields limits xs ns tail) :
    ns.length = limits.length := by
  induction h with
  | nil _ => rfl
  | cons _ _ _ ih => simp [ih]

theorem fields_consumption {limits xs ns tail} (h : Fields limits xs ns tail) :
    tail.length + limits.length ≤ xs.length ∧
      xs.length ≤ tail.length + 37 * limits.length := by
  induction h with
  | nil _ => simp
  | cons h _ _ ih =>
    have hc := consumes h
    simp only [List.length_cons]
    omega

/-- A record uses a positive key delta, positive count, mode 0..3 and positive length.
The mode is read as a bounded canonical scalar, which is exactly a single byte
for values 0..3 (proved separately below). -/
def record (B maxKey maxFile : ℕ) (xs : List ℕ) : Option (List ℕ × List ℕ) := do
  let (ns,tail) ← fields [maxKey,B,3,maxFile] xs
  match ns with
  | [d,n,m,l] => if 0 < d ∧ 0 < n ∧ 0 < l then some ([d,n,m,l],tail) else none
  | _ => none

theorem small_wire {f xs n tail} (h : Wire f xs n tail) (hn : n < 128) :
    xs = n::tail := by
  cases h with
  | last _ => rfl
  | more _ _ hp _ => omega

theorem record_complete {B maxKey maxFile xs d n m l tail}
    (h : Fields [maxKey,B,3,maxFile] xs [d,n,m,l] tail)
    (hd : 0 < d) (hn : 0 < n) (hl : 0 < l) :
    record B maxKey maxFile xs = some ([d,n,m,l],tail) := by
  simp [record,fields_complete h,hd,hn,hl]

theorem record_sound {B maxKey maxFile xs ns tail}
    (h : record B maxKey maxFile xs = some (ns,tail)) :
    ∃ d n m l, ns = [d,n,m,l] ∧ 0 < d ∧ 0 < n ∧ 0 < l ∧
      Fields [maxKey,B,3,maxFile] xs ns tail := by
  cases hf : fields [maxKey,B,3,maxFile] xs with
  | none => simp [record,hf] at h
  | some p =>
    rcases p with ⟨vs,rest⟩
    have hg := fields_sound hf
    have hc := fields_count hg
    cases vs with
    | nil => simp at hc
    | cons d vs =>
      cases vs with
      | nil => simp at hc
      | cons n vs =>
        cases vs with
        | nil => simp at hc
        | cons m vs =>
          cases vs with
          | nil => simp at hc
          | cons l vs =>
            cases vs with
            | nil =>
              by_cases hp : 0 < d ∧ 0 < n ∧ 0 < l
              · have he : ([d,n,m,l],rest) = (ns,tail) := by
                  simpa [record,hf,hp] using h
                have hns : [d,n,m,l] = ns := congrArg Prod.fst he
                have ht : rest = tail := congrArg Prod.snd he
                subst ns
                subst tail
                exact ⟨d,n,m,l,rfl,hp.1,hp.2.1,hp.2.2,hg⟩
              · simp [record,hf,hp] at h
            | cons x vs => simp at hc

/-- Exact framing of a sequence of positive-length block payloads.
A suffix is returned; the caller must require it to be empty. -/
def splitPayloads : List ℕ → List ℕ → Option (List (List ℕ) × List ℕ)
  | [], xs => some ([],xs)
  | n::ns, xs =>
    if n ≤ xs.length then do
      let (ps,tail) ← splitPayloads ns (xs.drop n)
      pure (xs.take n :: ps,tail)
    else none

inductive Framed : List ℕ → List ℕ → List (List ℕ) → List ℕ → Prop
  | nil (xs : List ℕ) : Framed [] xs [] xs
  | cons {n : ℕ} {ns p xs : List ℕ} {ps : List (List ℕ)} {tail : List ℕ}
      (h : p.length = n) (hs : Framed ns xs ps tail) :
      Framed (n::ns) (p++xs) (p::ps) tail

theorem framing_complete {ns xs ps tail} (h : Framed ns xs ps tail) :
    splitPayloads ns xs = some (ps,tail) := by
  induction h with
  | nil _ => rfl
  | cons h _ ih =>
    subst_vars
    simp [splitPayloads,ih]

theorem framing_sound {ns xs ps tail} (h : splitPayloads ns xs = some (ps,tail)) :
    Framed ns xs ps tail := by
  induction ns generalizing xs ps tail with
  | nil =>
    have hp : ([],xs) = (ps,tail) := Option.some.inj h
    have hv : [] = ps := congrArg Prod.fst hp
    have ht : xs = tail := congrArg Prod.snd hp
    subst ps
    subst tail
    exact Framed.nil xs
  | cons n ns ih =>
    by_cases hn : n ≤ xs.length
    · cases hr : splitPayloads ns (xs.drop n) with
      | none => simp [splitPayloads,hn,hr] at h
      | some p =>
        rcases p with ⟨vs,rest⟩
        have hp : (xs.take n::vs,rest) = (ps,tail) := by
          simpa [splitPayloads,hn,hr] using h
        have hv : xs.take n::vs = ps := congrArg Prod.fst hp
        have ht : rest = tail := congrArg Prod.snd hp
        subst ps
        subst tail
        have hl : (xs.take n).length = n := by simp [Nat.min_eq_left hn]
        have hf := Framed.cons hl (ih hr)
        simpa [List.take_append_drop] using hf
    · simp [splitPayloads,hn] at h

theorem framing_lengths {ns xs ps tail} (h : Framed ns xs ps tail) :
    ps.map List.length = ns ∧ ps.flatten ++ tail = xs := by
  induction h with
  | nil _ => simp
  | cons h _ ih =>
    constructor
    · simp [h,ih.1]
    · simp only [List.flatten_cons]
      rw [List.append_assoc,ih.2]

theorem framing_exact {ns xs ps} (h : splitPayloads ns xs = some (ps,[])) :
    ps.map List.length = ns ∧ ps.flatten = xs := by
  have hh := framing_lengths (framing_sound h)
  simpa using hh

/-- Positive gaps reconstruct an ordered sequence with an explicit upper bound.
The accumulator is one greater than the previous offset; initially zero. -/
def gaps (B : ℕ) : ℕ → List ℕ → Option (List ℕ)
  | _, [] => some []
  | next, d::ds =>
    if 0 < d ∧ next + d ≤ B then do
      let rest ← gaps B (next+d) ds
      pure ((next+d-1)::rest)
    else none

inductive Gaps (B : ℕ) : ℕ → List ℕ → List ℕ → Prop
  | nil (next : ℕ) : Gaps B next [] []
  | cons {next d : ℕ} {ds os : List ℕ} (hd : 0 < d)
      (hb : next+d ≤ B) (h : Gaps B (next+d) ds os) :
      Gaps B next (d::ds) ((next+d-1)::os)

theorem gaps_complete {B next ds os} (h : Gaps B next ds os) :
    gaps B next ds = some os := by
  induction h with
  | nil _ => rfl
  | cons hd hb _ ih => simp [gaps,hd,hb,ih]

theorem gaps_sound {B next ds os} (h : gaps B next ds = some os) :
    Gaps B next ds os := by
  induction ds generalizing next os with
  | nil =>
    have he : [] = os := Option.some.inj h
    subst os
    exact Gaps.nil next
  | cons d ds ih =>
    by_cases hp : 0 < d ∧ next+d ≤ B
    · cases hr : gaps B (next+d) ds with
      | none => simp [gaps,hp,hr] at h
      | some vs =>
        have he : (next+d-1)::vs = os := by
          simpa [gaps,hp,hr] using h
        subst os
        exact Gaps.cons hp.1 hp.2 (ih hr)
    · simp [gaps,hp] at h

theorem gaps_bounds {B next ds os} (h : Gaps B next ds os) :
    os.length = ds.length ∧ ∀ o ∈ os, next ≤ o ∧ o < B := by
  induction h with
  | nil _ => simp
  | cons hd hb _ ih =>
    constructor
    · simp [ih.1]
    · intro o ho
      rcases List.mem_cons.mp ho with he|he
      · subst o
        omega
      · have hh := ih.2 o he
        omega

/-- Raw delta payload reader: exactly count bounded positive deltas and no suffix. -/
def rawDeltas (B count : ℕ) (xs : List ℕ) : Option (List ℕ) := do
  let (ds,tail) ← fields (List.replicate count B) xs
  if tail.isEmpty then gaps B 0 ds else none

theorem raw_delta_complete {B count xs ds os}
    (hf : Fields (List.replicate count B) xs ds [])
    (hg : Gaps B 0 ds os) :
    rawDeltas B count xs = some os := by
  simp [rawDeltas,fields_complete hf,gaps_complete hg]

theorem block_coordinate_unique {B k l i j : ℕ}
    (hi : i < B) (hj : j < B) (h : i+B*k = j+B*l) :
    i=j ∧ k=l := by
  obtain ⟨h1,h2⟩ := PrimeCodecCore.radix_parts (k := k) hi
  obtain ⟨h3,h4⟩ := PrimeCodecCore.radix_parts (k := l) hj
  rw [h] at h1 h2
  exact ⟨h2.symm.trans h4,h1.symm.trans h3⟩

#print axioms fields_complete
#print axioms fields_sound
#print axioms fields_count
#print axioms fields_consumption
#print axioms small_wire
#print axioms record_complete
#print axioms record_sound
#print axioms framing_complete
#print axioms framing_sound
#print axioms framing_lengths
#print axioms framing_exact
#print axioms gaps_complete
#print axioms gaps_sound
#print axioms gaps_bounds
#print axioms raw_delta_complete
#print axioms block_coordinate_unique
end PrimeWireStructure
