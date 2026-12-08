import PrimeWireSemantics

/-! Composition layer. Explicit external interfaces, no foreign-code correctness
axiom, no claim of equivalence to the Python interpreter. -/
namespace PrimeArchiveRefinement
open PrimeWireVar PrimeWireStructure PrimeWireSemantics

abbrev Bytes := List ℕ
abbrev Expand := ℕ → Bytes → Option Bytes
abbrev Digest := Bytes → Bytes

/-- External Zstd contract: the relation is supplied independently of the
decoder; success implies a single supported frame and its exact bounded output. -/
def ZstdSound (expand : Expand) (frame : Bytes → Bytes → Prop) : Prop :=
  ∀ limit src raw, expand limit src = some raw →
    frame src raw ∧ raw.length ≤ limit ∧ ∀ b ∈ raw, b < 256

/-- Functional hash contract; no injectivity or authentication assumption. -/
def HashCorrect (hash spec : Digest) : Prop :=
  ∀ bytes, hash bytes = spec bytes

structure BlockInput where
  key : ℕ
  count : ℕ
  mode : ℕ
  payload : Bytes
  deriving Repr

def decodeBlocks (expand : Expand) (B : ℕ) :
    List BlockInput → Option (List ℕ)
  | [] => some []
  | b::bs => do
    let os ← rawBlock expand B b.count b.mode b.payload
    let us ← decodeBlocks expand B bs
    pure (os.map (fun o => o+B*b.key) ++ us)

inductive Blocks (expand : Expand) (B : ℕ) :
    List BlockInput → List ℕ → Prop
  | nil : Blocks expand B [] []
  | cons {b bs os us} (h : rawBlock expand B b.count b.mode b.payload = some os)
      (hs : Blocks expand B bs us) :
      Blocks expand B (b::bs) (os.map (fun o => o+B*b.key) ++ us)

theorem blocks_complete {expand B bs us} (h : Blocks expand B bs us) :
    decodeBlocks expand B bs = some us := by
  induction h with
  | nil => rfl
  | cons h _ ih => simp [decodeBlocks,h,ih]

theorem blocks_sound {expand B bs us} (h : decodeBlocks expand B bs = some us) :
    Blocks expand B bs us := by
  induction bs generalizing us with
  | nil =>
    have he : [] = us := Option.some.inj h
    subst us
    exact Blocks.nil
  | cons b bs ih =>
    cases hb : rawBlock expand B b.count b.mode b.payload with
    | none => simp [decodeBlocks,hb] at h
    | some os =>
      cases hs : decodeBlocks expand B bs with
      | none => simp [decodeBlocks,hb,hs] at h
      | some vs =>
        have he : os.map (fun o => o+B*b.key) ++ vs = us := by
          simpa [decodeBlocks,hb,hs] using h
        subst us
        exact Blocks.cons hb (ih hs)

def totalCount : List BlockInput → ℕ
  | [] => 0
  | b::bs => b.count + totalCount bs

theorem blocks_count {expand B bs us} (h : Blocks expand B bs us) :
    us.length = totalCount bs := by
  induction h with
  | nil => rfl
  | cons hb _ ih =>
    have hc := (block_bounds expand hb).1
    simp [totalCount,hc,ih]

theorem blocks_coordinate_origin {expand B bs us} (h : Blocks expand B bs us) :
    ∀ u ∈ us, ∃ b ∈ bs, ∃ o < B, u = o+B*b.key := by
  induction h with
  | nil => simp
  | cons hb _ ih =>
    intro u hu
    rcases List.mem_append.mp hu with hm|hm
    · obtain ⟨o,ho,he⟩ := List.mem_map.mp hm
      exact ⟨_,List.mem_cons_self, o,(block_bounds expand hb).2 o ho,he.symm⟩
    · obtain ⟨b,hb',o,ho,he⟩ := ih u hm
      exact ⟨b,List.mem_cons_of_mem _ hb',o,ho,he⟩

/-- Global output specification for a fully checked archive.
Digest equality describes what is checked, not authenticity. -/
def OutputValid (maxValue count : ℕ) (N : Option ℕ)
    (hash : Digest) (serialize : Option ℕ → List ℕ → Bytes)
    (expected : Bytes) (xs : List ℕ) : Prop :=
  xs.length = count ∧ xs.Pairwise (· < ·) ∧
  (∀ x ∈ xs, x ≤ maxValue ∧ ∀ n ∈ N, 2*x < n) ∧
  hash (serialize N xs) = expected

instance (maxValue count : ℕ) (N : Option ℕ)
    (hash : Digest) (serialize : Option ℕ → List ℕ → Bytes)
    (expected : Bytes) (xs : List ℕ) :
    Decidable (OutputValid maxValue count N hash serialize expected xs) :=
  -- 06.1c performance refinement: strict order is decided by the linear `IsChain` check,
  -- equivalent to `Pairwise (· < ·)` (transitive); the generic `Pairwise` decision is quadratic.
  decidable_of_iff (xs.length = count ∧ xs.IsChain (· < ·) ∧
      (∀ x ∈ xs, x ≤ maxValue ∧ ∀ n ∈ N, 2*x < n) ∧ hash (serialize N xs) = expected)
    (by unfold OutputValid; rw [List.isChain_iff_pairwise])

def checkOutput (maxValue count : ℕ) (N : Option ℕ)
    (hash : Digest) (serialize : Option ℕ → List ℕ → Bytes)
    (expected : Bytes) (xs : List ℕ) : Option (List ℕ) :=
  if OutputValid maxValue count N hash serialize expected xs then some xs else none

theorem output_sound {maxValue count N hash serialize expected xs ys}
    (h : checkOutput maxValue count N hash serialize expected xs = some ys) :
    ys = xs ∧ OutputValid maxValue count N hash serialize expected ys := by
  unfold checkOutput at h
  split at h
  · rename_i hv
    have he := Option.some.inj h
    subst ys
    exact ⟨rfl,hv⟩
  · contradiction

theorem output_complete {maxValue count N hash serialize expected xs}
    (h : OutputValid maxValue count N hash serialize expected xs) :
    checkOutput maxValue count N hash serialize expected xs = some xs := by
  unfold checkOutput
  split
  · rfl
  · rename_i hn
    exact (hn h).elim

theorem hash_check_spec {hash spec : Digest} (hc : HashCorrect hash spec)
    {maxValue count N serialize expected xs}
    (h : OutputValid maxValue count N hash serialize expected xs) :
    spec (serialize N xs) = expected := by
  rw [← hc]
  exact h.2.2.2

/-- Merge by sorting is a reference operation, not a proof of heapq.merge. -/
def reconstruct (w : PrimeCodecCore.Wheel) (exceptions us : List ℕ) : List ℕ :=
  (exceptions ++ us.map (PrimeCodecCore.decode w)).mergeSort

theorem reconstructed_membership (w : PrimeCodecCore.Wheel) (exceptions us : List ℕ)
    (x : ℕ) : x ∈ reconstruct w exceptions us ↔
      x ∈ exceptions ∨ ∃ u ∈ us, PrimeCodecCore.decode w u = x := by
  simp [reconstruct,List.mem_mergeSort]

/-- End-to-end of the semantic composition layer, not a raw-file parser. -/
def decodeChecked (expand : Expand) (w : PrimeCodecCore.Wheel)
    (B maxValue count : ℕ) (N : Option ℕ) (hash : Digest)
    (serialize : Option ℕ → List ℕ → Bytes) (expected : Bytes)
    (exceptions : List ℕ) (bs : List BlockInput) : Option (List ℕ) := do
  let us ← decodeBlocks expand B bs
  checkOutput maxValue count N hash serialize expected (reconstruct w exceptions us)

theorem checked_sound {expand w B maxValue count N hash serialize expected exceptions bs xs}
    (h : decodeChecked expand w B maxValue count N hash serialize expected exceptions bs = some xs) :
    ∃ us, Blocks expand B bs us ∧ xs = reconstruct w exceptions us ∧
      OutputValid maxValue count N hash serialize expected xs := by
  cases hd : decodeBlocks expand B bs with
  | none => simp [decodeChecked,hd] at h
  | some us =>
    have hh : checkOutput maxValue count N hash serialize expected
        (reconstruct w exceptions us) = some xs := by
      simpa [decodeChecked,hd] using h
    exact ⟨us,blocks_sound hd,(output_sound hh).1,(output_sound hh).2⟩

theorem checked_complete {expand w B maxValue count N hash serialize expected exceptions bs us}
    (hb : Blocks expand B bs us)
    (hv : OutputValid maxValue count N hash serialize expected (reconstruct w exceptions us)) :
    decodeChecked expand w B maxValue count N hash serialize expected exceptions bs =
      some (reconstruct w exceptions us) := by
  simp [decodeChecked,blocks_complete hb,output_complete hv]

theorem checked_pairs {expand w B maxValue count N hash serialize expected exceptions bs xs}
    (h : decodeChecked expand w B maxValue count (some N) hash serialize expected exceptions bs = some xs) :
    ∀ p ∈ xs, p < N-p ∧ p+(N-p)=N := by
  obtain ⟨us,hb,he,hv⟩ := checked_sound h
  intro p hp
  have hh := (hv.2.2.1 p hp).2 N (by simp)
  exact fixed_sum_member hh

#print axioms blocks_complete
#print axioms blocks_sound
#print axioms blocks_count
#print axioms blocks_coordinate_origin
#print axioms output_sound
#print axioms output_complete
#print axioms hash_check_spec
#print axioms reconstructed_membership
#print axioms checked_sound
#print axioms checked_complete
#print axioms checked_pairs
end PrimeArchiveRefinement
