import PrimeArchiveRefinement

/-! Concrete canonical digest input, explicit foreign-frame contracts,
and positive-delta directory grammar. No theorem about CPython execution. -/
namespace PrimeWireContracts
open PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement

def encodeVar : ℕ → ℕ → Bytes
  | 0, _ => []
  | f+1, n => if n < 128 then [n] else (128+n%128)::encodeVar f (n/128)

theorem wire_encode (f n : ℕ) (h : n < 128^(f+1)) (tail : Bytes) :
    Wire (f+1) (encodeVar (f+1) n ++ tail) n tail := by
  induction f generalizing n with
  | zero =>
    have hn : n < 128 := by simpa using h
    simpa [encodeVar,hn] using (Wire.last (f:=0) (bs:=tail) hn)
  | succ f ih =>
    by_cases hn : n < 128
    · simpa [encodeVar,hn] using (Wire.last (f:=f+1) (bs:=tail) hn)
    · have hq : n/128 < 128^(f+1) := by
        rw [pow_succ] at h
        omega
      have hp : 0 < n/128 := by omega
      have hr : n%128 < 128 := Nat.mod_lt _ (by decide)
      have hm := Wire.more (b:=128+n%128) (by omega) (by omega) hp (ih (n/128) hq)
      have he : 128+n%128-128+128*(n/128)=n := by
        have hh := Nat.mod_add_div n 128
        omega
      rw [he] at hm
      simpa [encodeVar,hn] using hm

def uv (n : ℕ) : Bytes := encodeVar 37 n

theorem uv_roundtrip {n limit : ℕ} (hn : n ≤ 2^256) (hl : n ≤ limit) (tail : Bytes) :
    bounded limit (uv n ++ tail) = some (n,tail) := by
  have hc : (2:ℕ)^256 < 128^37 := by decide
  exact bounded_complete (wire_encode 36 n (lt_of_le_of_lt hn hc) tail) hl

theorem uv_length {n : ℕ} (hn : n ≤ 2^256) :
    0 < (uv n).length ∧ (uv n).length ≤ 37 := by
  have hc : (2:ℕ)^256 < 128^37 := by decide
  have hh := consumes (wire_encode 36 n (lt_of_le_of_lt hn hc) [])
  simpa [uv] using hh

def canonicalBytes (N : Option ℕ) (xs : List ℕ) : Bytes :=
  [80,82,77,67,45,100,97,116,97,45,118,49,0] ++
    (match N with | none => [0] | some n => 1::uv n) ++ xs.flatMap uv

theorem canonical_example :
    canonicalBytes (some 20) [3,5] =
      [80,82,77,67,45,100,97,116,97,45,118,49,0,1,20,3,5] := by decide

/-- Completeness is relative to the independently specified supported frame profile. -/
def ZstdComplete (expand : Expand) (frame : Bytes → Bytes → Prop) : Prop :=
  ∀ limit src raw, frame src raw → raw.length ≤ limit →
    (∀ b ∈ raw, b < 256) → expand limit src = some raw

theorem compressed_bitmap_contract {expand frame B count src os}
    (hc : ZstdSound expand frame)
    (h : rawBlock expand B count 1 src = some os) :
    ∃ raw, frame src raw ∧ raw.length ≤ (B+7)/8 ∧
      (∀ b ∈ raw, b < 256) ∧ rawBitmap B count raw = some os := by
  cases he : expand ((B+7)/8) src with
  | none => simp [rawBlock,he] at h
  | some raw =>
    have hh := hc _ _ _ he
    have hr : rawBitmap B count raw = some os := by simpa [rawBlock,he] using h
    exact ⟨raw,hh.1,hh.2.1,hh.2.2,hr⟩

theorem compressed_delta_contract {expand frame B count src os}
    (hc : ZstdSound expand frame)
    (h : rawBlock expand B count 3 src = some os) :
    ∃ raw, frame src raw ∧ raw.length ≤ 3*count ∧
      (∀ b ∈ raw, b < 256) ∧ rawDeltas B count raw = some os := by
  cases he : expand (3*count) src with
  | none => simp [rawBlock,he] at h
  | some raw =>
    have hh := hc _ _ _ he
    have hr : rawDeltas B count raw = some os := by simpa [rawBlock,he,hh.2.1] using h
    exact ⟨raw,hh.1,hh.2.1,hh.2.2,hr⟩

theorem compressed_bitmap_complete {expand frame B count src raw os}
    (hc : ZstdComplete expand frame)
    (hf : frame src raw) (hl : raw.length ≤ (B+7)/8) (hb : ∀ b ∈ raw, b < 256)
    (hr : rawBitmap B count raw = some os) :
    rawBlock expand B count 1 src = some os := by
  simp [rawBlock,hc _ _ _ hf hl hb,hr]

theorem compressed_delta_complete {expand frame B count src raw os}
    (hc : ZstdComplete expand frame)
    (hf : frame src raw) (hl : raw.length ≤ 3*count) (hb : ∀ b ∈ raw, b < 256)
    (hr : rawDeltas B count raw = some os) :
    rawBlock expand B count 3 src = some os := by
  simp [rawBlock,hc _ _ _ hf hl hb,hl,hr]

structure DirEntry where
  key : ℕ
  count : ℕ
  mode : ℕ
  length : ℕ
  deriving Repr, DecidableEq

def readEntry (B maxKey maxFile next : ℕ) (xs : Bytes) : Option (DirEntry × Bytes) := do
  let (ns,tail) ← record B maxKey maxFile xs
  match ns with
  | [d,n,m,l] => pure (⟨next+d-1,n,m,l⟩,tail)
  | _ => none

theorem entry_sound {B maxKey maxFile next xs e tail}
    (h : readEntry B maxKey maxFile next xs = some (e,tail)) :
    ∃ d n m l, 0 < d ∧ 0 < n ∧ 0 < l ∧
      Fields [maxKey,B,3,maxFile] xs [d,n,m,l] tail ∧
      e = ⟨next+d-1,n,m,l⟩ := by
  cases hr : record B maxKey maxFile xs with
  | none => simp [readEntry,hr] at h
  | some p =>
    rcases p with ⟨ns,rest⟩
    obtain ⟨d,n,m,l,hns,hd,hn,hl,hf⟩ := record_sound hr
    subst ns
    have hp : (⟨next+d-1,n,m,l⟩,rest) = (e,tail) := by
      simpa [readEntry,hr] using h
    have he : (⟨next+d-1,n,m,l⟩ : DirEntry) = e := congrArg Prod.fst hp
    have ht : rest = tail := congrArg Prod.snd hp
    subst tail
    exact ⟨d,n,m,l,hd,hn,hl,hf,he.symm⟩

theorem entry_complete {B maxKey maxFile next xs d n m l tail}
    (h : Fields [maxKey,B,3,maxFile] xs [d,n,m,l] tail)
    (hd : 0 < d) (hn : 0 < n) (hl : 0 < l) :
    readEntry B maxKey maxFile next xs = some (⟨next+d-1,n,m,l⟩,tail) := by
  simp [readEntry,record_complete h hd hn hl]

def readDirectory (B maxKey maxFile : ℕ) :
    ℕ → ℕ → Bytes → Option (List DirEntry × Bytes)
  | 0, _, xs => some ([],xs)
  | fuel+1,next,xs => do
    let (e,rest) ← readEntry B maxKey maxFile next xs
    let (es,tail) ← readDirectory B maxKey maxFile fuel (e.key+1) rest
    pure (e::es,tail)

inductive Directory (B maxKey maxFile : ℕ) :
    ℕ → ℕ → Bytes → List DirEntry → Bytes → Prop
  | nil (next : ℕ) (xs : Bytes) : Directory B maxKey maxFile 0 next xs [] xs
  | cons {fuel next xs e rest es tail}
      (h : readEntry B maxKey maxFile next xs = some (e,rest))
      (hs : Directory B maxKey maxFile fuel (e.key+1) rest es tail) :
      Directory B maxKey maxFile (fuel+1) next xs (e::es) tail

theorem directory_complete {B maxKey maxFile fuel next xs es tail}
    (h : Directory B maxKey maxFile fuel next xs es tail) :
    readDirectory B maxKey maxFile fuel next xs = some (es,tail) := by
  induction h with
  | nil _ _ => rfl
  | cons h _ ih => simp [readDirectory,h,ih]

theorem directory_sound {B maxKey maxFile fuel next xs es tail}
    (h : readDirectory B maxKey maxFile fuel next xs = some (es,tail)) :
    Directory B maxKey maxFile fuel next xs es tail := by
  induction fuel generalizing next xs es tail with
  | zero =>
    have hp : ([],xs) = (es,tail) := Option.some.inj h
    have he : [] = es := congrArg Prod.fst hp
    have ht : xs = tail := congrArg Prod.snd hp
    subst es
    subst tail
    exact Directory.nil next xs
  | succ fuel ih =>
    cases he : readEntry B maxKey maxFile next xs with
    | none => simp [readDirectory,he] at h
    | some p =>
      rcases p with ⟨e,rest⟩
      cases hd : readDirectory B maxKey maxFile fuel (e.key+1) rest with
      | none => simp [readDirectory,he,hd] at h
      | some q =>
        rcases q with ⟨vs,suffix⟩
        have hp : (e::vs,suffix) = (es,tail) := by
          simpa [readDirectory,he,hd] using h
        have h1 : e::vs = es := congrArg Prod.fst hp
        have h2 : suffix = tail := congrArg Prod.snd hp
        subst es
        subst tail
        exact Directory.cons he (ih hd)

theorem directory_count {B maxKey maxFile fuel next xs es tail}
    (h : Directory B maxKey maxFile fuel next xs es tail) :
    es.length = fuel := by
  induction h with
  | nil _ _ => rfl
  | cons _ _ ih => simp [ih]

theorem directory_keys {B maxKey maxFile fuel next xs es tail}
    (h : Directory B maxKey maxFile fuel next xs es tail) :
    es.Pairwise (fun a b => a.key < b.key) ∧ ∀ e ∈ es, next ≤ e.key := by
  induction h with
  | nil _ _ => simp
  | cons he _ ih =>
    obtain ⟨d,n,m,l,hd,_,_,_,hk⟩ := entry_sound he
    constructor
    · apply List.pairwise_cons.mpr
      refine ⟨?_,ih.1⟩
      intro b hb
      have hh := ih.2 b hb
      omega
    · intro b hb
      rcases List.mem_cons.mp hb with hh|hh
      · subst b
        rw [hk]
        simp only
        omega
      · have hb' := ih.2 b hh
        have hk' := congrArg DirEntry.key hk
        simp only at hk'
        omega

#print axioms wire_encode
#print axioms uv_roundtrip
#print axioms uv_length
#print axioms canonical_example
#print axioms compressed_bitmap_contract
#print axioms compressed_delta_contract
#print axioms compressed_bitmap_complete
#print axioms compressed_delta_complete
#print axioms entry_sound
#print axioms entry_complete
#print axioms directory_complete
#print axioms directory_sound
#print axioms directory_count
#print axioms directory_keys
end PrimeWireContracts
