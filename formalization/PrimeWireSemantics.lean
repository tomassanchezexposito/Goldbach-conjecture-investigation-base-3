import PrimeWireStructure

/-! Block semantics and safety invariants of the wire model.
External decompression and digest equality are explicit trust boundaries. -/
namespace PrimeWireSemantics
open PrimeWireVar PrimeWireStructure

theorem gaps_order {B next ds os} (h : Gaps B next ds os) :
    os.Pairwise (· < ·) := by
  induction h with
  | nil _ => simp
  | cons hd hb hg ih =>
    apply List.pairwise_cons.mpr
    refine ⟨?_,ih⟩
    intro x hx
    have hh := (gaps_bounds hg).2 x hx
    omega

theorem raw_delta_sound {B count xs os} (h : rawDeltas B count xs = some os) :
    ∃ ds, Fields (List.replicate count B) xs ds [] ∧ Gaps B 0 ds os := by
  cases hf : fields (List.replicate count B) xs with
  | none => simp [rawDeltas,hf] at h
  | some p =>
    rcases p with ⟨ds,rest⟩
    cases rest with
    | nil =>
      have hg : gaps B 0 ds = some os := by
        simpa [rawDeltas,hf] using h
      exact ⟨ds,fields_sound hf,gaps_sound hg⟩
    | cons b bs => simp [rawDeltas,hf] at h

theorem raw_delta_invariants {B count xs os} (h : rawDeltas B count xs = some os) :
    os.length = count ∧ os.Pairwise (· < ·) ∧ ∀ o ∈ os, o < B := by
  obtain ⟨ds,hf,hg⟩ := raw_delta_sound h
  have hc := fields_count hf
  have hd := gaps_bounds hg
  refine ⟨?_,gaps_order hg,fun o ho => (hd.2 o ho).2⟩
  simpa using hd.1.trans hc

def bitmapOffsets (xs : List ℕ) : List ℕ :=
  (List.range (8*xs.length)).filter
    (fun o => ((xs[o/8]?.getD 0)/2^(o%8))%2 == 1)

/-- Performance refinement (06.1c): the specification `bitmapOffsets` indexes a `List`
(quadratic in the bitmap length). This implementation indexes an `Array`; the `csimp`
theorem proves the two functions equal, so compiled code uses this one with no change
in meaning. -/
def bitmapOffsetsFast (xs : List ℕ) : List ℕ :=
  let a := xs.toArray
  (List.range (8*xs.length)).filter
    (fun o => ((a[o/8]?.getD 0)/2^(o%8))%2 == 1)

@[csimp] theorem bitmapOffsets_eq_fast : @bitmapOffsets = @bitmapOffsetsFast := by
  funext xs
  simp [bitmapOffsets, bitmapOffsetsFast]

theorem bitmap_membership (xs : List ℕ) (o : ℕ) :
    o ∈ bitmapOffsets xs ↔ o < 8*xs.length ∧ ((xs[o/8]?.getD 0)/2^(o%8))%2 = 1 := by
  simp [bitmapOffsets]

/-- Named validation proposition: no local let binder hides the conditional. -/
def BitmapValid (B count : ℕ) (xs : List ℕ) : Prop :=
  xs.length = (B+7)/8 ∧ (∀ b ∈ xs, b < 256) ∧
  (bitmapOffsets xs).length = count ∧ (∀ o ∈ bitmapOffsets xs, o < B)

instance (B count : ℕ) (xs : List ℕ) : Decidable (BitmapValid B count xs) := by
  unfold BitmapValid
  infer_instance

def rawBitmap (B count : ℕ) (xs : List ℕ) : Option (List ℕ) :=
  if BitmapValid B count xs then some (bitmapOffsets xs) else none

theorem raw_bitmap_complete {B count xs}
    (hl : xs.length = (B+7)/8) (hb : ∀ b ∈ xs, b < 256)
    (hc : (bitmapOffsets xs).length = count)
    (hp : ∀ o ∈ bitmapOffsets xs, o < B) :
    rawBitmap B count xs = some (bitmapOffsets xs) := by
  have hv : BitmapValid B count xs := ⟨hl,hb,hc,hp⟩
  unfold rawBitmap
  split
  · rfl
  · rename_i hn
    exact (hn hv).elim

theorem raw_bitmap_sound {B count xs os} (h : rawBitmap B count xs = some os) :
    os = bitmapOffsets xs ∧ xs.length = (B+7)/8 ∧
    (∀ b ∈ xs, b < 256) ∧ os.length = count ∧ (∀ o ∈ os, o < B) := by
  unfold rawBitmap at h
  split at h
  · rename_i hv
    have he := Option.some.inj h
    subst os
    exact ⟨rfl,hv⟩
  · contradiction

/-- All four modes; expansion is a supplied function, not an axiom about Zstd. -/
def rawBlock (expand : ℕ → List ℕ → Option (List ℕ))
    (B count mode : ℕ) (xs : List ℕ) : Option (List ℕ) :=
  match mode with
  | 0 => rawBitmap B count xs
  | 1 => do
    let raw ← expand ((B+7)/8) xs
    rawBitmap B count raw
  | 2 => rawDeltas B count xs
  | 3 => do
    let raw ← expand (3*count) xs
    if raw.length ≤ 3*count then rawDeltas B count raw else none
  | _ => none

theorem block_bounds (expand : ℕ → List ℕ → Option (List ℕ))
    {B count mode xs os} (h : rawBlock expand B count mode xs = some os) :
    os.length = count ∧ ∀ o ∈ os, o < B := by
  match mode with
  | 0 =>
    have hh := raw_bitmap_sound h
    exact ⟨hh.2.2.2.1,hh.2.2.2.2⟩
  | 1 =>
    cases he : expand ((B+7)/8) xs with
    | none => simp [rawBlock,he] at h
    | some raw =>
      have hr : rawBitmap B count raw = some os := by simpa [rawBlock,he] using h
      have hh := raw_bitmap_sound hr
      exact ⟨hh.2.2.2.1,hh.2.2.2.2⟩
  | 2 =>
    have hh := raw_delta_invariants h
    exact ⟨hh.1,hh.2.2⟩
  | 3 =>
    cases he : expand (3*count) xs with
    | none => simp [rawBlock,he] at h
    | some raw =>
      by_cases hl : raw.length ≤ 3*count
      · have hr : rawDeltas B count raw = some os := by simpa [rawBlock,he,hl] using h
        have hh := raw_delta_invariants hr
        exact ⟨hh.1,hh.2.2⟩
      · simp [rawBlock,he,hl] at h
  | mode+4 => simp [rawBlock] at h

/-- Exception stream: first value absolute; later positive gaps. -/
def exceptionValues (limit : ℕ) (ds : List ℕ) : Option (List ℕ) :=
  match ds with
  | [] => some []
  | x::rest => if x ≤ limit then do
    let ys ← gaps (limit+1) (x+1) rest
    pure (x::ys)
    else none

theorem exception_invariants {limit ds xs} (h : exceptionValues limit ds = some xs) :
    xs.length = ds.length ∧ xs.Pairwise (· < ·) ∧ ∀ x ∈ xs, x ≤ limit := by
  cases ds with
  | nil =>
    have he : [] = xs := Option.some.inj h
    subst xs
    simp
  | cons x ds =>
    by_cases hx : x ≤ limit
    · cases hg : gaps (limit+1) (x+1) ds with
      | none => simp [exceptionValues,hx,hg] at h
      | some ys =>
        have he : x::ys = xs := by simpa [exceptionValues,hx,hg] using h
        subst xs
        have hr := gaps_sound hg
        have hb := gaps_bounds hr
        refine ⟨by simp [hb.1],List.pairwise_cons.mpr ⟨?_,gaps_order hr⟩,?_⟩
        · intro y hy
          have hh := (hb.2 y hy).1
          omega
        · intro y hy
          rcases List.mem_cons.mp hy with hy|hy
          · rwa [hy]
          · have hh := (hb.2 y hy).2
            omega
    · simp [exceptionValues,hx] at h

theorem regular_exception_disjoint (w : PrimeCodecCore.Wheel) (u x : ℕ)
    (hx : ¬ PrimeCodecCore.Regular w x) :
    PrimeCodecCore.decode w u ≠ x := by
  intro h
  exact hx (h ▸ PrimeCodecCore.decode_regular w u)

theorem decoded_coordinate_injective (w : PrimeCodecCore.Wheel) {u v : ℕ}
    (h : PrimeCodecCore.decode w u = PrimeCodecCore.decode w v) : u=v := by
  have he := congrArg (PrimeCodecCore.encode w) h
  simpa only [PrimeCodecCore.encode_decode] using he

theorem fixed_sum_member {N p : ℕ} (h : 2*p < N) :
    p < N-p ∧ p+(N-p)=N := by omega

#print axioms bitmapOffsets_eq_fast
#print axioms gaps_order
#print axioms raw_delta_sound
#print axioms raw_delta_invariants
#print axioms bitmap_membership
#print axioms raw_bitmap_complete
#print axioms raw_bitmap_sound
#print axioms block_bounds
#print axioms exception_invariants
#print axioms regular_exception_disjoint
#print axioms decoded_coordinate_injective
#print axioms fixed_sum_member
end PrimeWireSemantics
