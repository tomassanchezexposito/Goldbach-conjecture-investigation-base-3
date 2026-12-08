import PrimeAuthority

/-! Independent relations for directory records, exception sequences and all four
block modes. None of the relations below calls the corresponding parser.
Foreign frame semantics is a parameter, not a claim about a foreign implementation. -/
namespace PrimeIndependentGrammar
open PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement PrimeWireContracts PrimeAuthority

inductive DirectoryGrammar (B maxKey maxFile : Nat) :
    Nat → Nat → Bytes → List DirEntry → Bytes → Prop
  | nil (next : Nat) (xs : Bytes) :
      DirectoryGrammar B maxKey maxFile 0 next xs [] xs
  | cons {fuel next d n m l : Nat} {xs rest tail : Bytes} {es : List DirEntry}
      (hf : Fields [maxKey,B,3,maxFile] xs [d,n,m,l] rest)
      (hd : 0 < d) (hn : 0 < n) (hl : 0 < l)
      (hs : DirectoryGrammar B maxKey maxFile fuel (next+d-1+1) rest es tail) :
      DirectoryGrammar B maxKey maxFile (fuel+1) next xs
        (⟨next+d-1,n,m,l⟩ :: es) tail

theorem directory_grammar_sound {B maxKey maxFile fuel next xs es tail}
    (h : Directory B maxKey maxFile fuel next xs es tail) :
    DirectoryGrammar B maxKey maxFile fuel next xs es tail := by
  induction h with
  | nil next xs => exact DirectoryGrammar.nil next xs
  | cons he _ ih =>
    obtain ⟨d,n,m,l,hd,hn,hl,hf,hk⟩ := entry_sound he
    subst_vars
    exact DirectoryGrammar.cons hf hd hn hl ih

theorem directory_grammar_complete {B maxKey maxFile fuel next xs es tail}
    (h : DirectoryGrammar B maxKey maxFile fuel next xs es tail) :
    Directory B maxKey maxFile fuel next xs es tail := by
  induction h with
  | nil next xs => exact Directory.nil next xs
  | cons hf hd hn hl _ ih =>
    exact Directory.cons (entry_complete hf hd hn hl) ih

theorem directory_grammar_iff {B maxKey maxFile fuel next xs es tail} :
    readDirectory B maxKey maxFile fuel next xs = some (es,tail) ↔
      DirectoryGrammar B maxKey maxFile fuel next xs es tail :=
  ⟨fun h => directory_grammar_sound (directory_sound h),
    fun h => directory_complete (directory_grammar_complete h)⟩

inductive ExceptionGrammar (limit : Nat) : List Nat → List Nat → Prop
  | nil : ExceptionGrammar limit [] []
  | cons {x : Nat} {ds ys : List Nat} (hx : x ≤ limit)
      (hg : Gaps (limit+1) (x+1) ds ys) :
      ExceptionGrammar limit (x::ds) (x::ys)

theorem exception_grammar_sound {limit ds xs}
    (h : exceptionValues limit ds = some xs) :
    ExceptionGrammar limit ds xs := by
  cases ds with
  | nil =>
    have he : [] = xs := Option.some.inj h
    subst xs
    exact ExceptionGrammar.nil
  | cons x ds =>
    by_cases hx : x ≤ limit
    · cases hg : gaps (limit+1) (x+1) ds with
      | none => simp [exceptionValues,hx,hg] at h
      | some ys =>
        have he : x::ys = xs := by simpa [exceptionValues,hx,hg] using h
        subst xs
        exact ExceptionGrammar.cons hx (gaps_sound hg)
    · simp [exceptionValues,hx] at h

theorem exception_grammar_complete {limit ds xs}
    (h : ExceptionGrammar limit ds xs) :
    exceptionValues limit ds = some xs := by
  cases h with
  | nil => rfl
  | cons hx hg => simp [exceptionValues,hx,gaps_complete hg]

def BitmapGrammar (B count : Nat) (raw os : Bytes) : Prop :=
  os = bitmapOffsets raw ∧ raw.length = (B+7)/8 ∧
  (∀ b ∈ raw, b < 256) ∧ os.length = count ∧ (∀ o ∈ os, o < B)

def DeltaGrammar (B count : Nat) (raw os : Bytes) : Prop :=
  ∃ ds, Fields (List.replicate count B) raw ds [] ∧ Gaps B 0 ds os

theorem bitmap_grammar_iff {B count raw os} :
    rawBitmap B count raw = some os ↔ BitmapGrammar B count raw os := by
  constructor
  · exact raw_bitmap_sound
  · rintro ⟨he,hl,hb,hc,hp⟩
    subst os
    exact raw_bitmap_complete hl hb hc hp

theorem delta_grammar_iff {B count raw os} :
    rawDeltas B count raw = some os ↔ DeltaGrammar B count raw os := by
  constructor
  · exact raw_delta_sound
  · rintro ⟨ds,hf,hg⟩
    exact raw_delta_complete hf hg

/-- Separate foreign-frame relation, no calls to the executable expander. -/
inductive BlockGrammar (frame : Bytes → Bytes → Prop) (B count : Nat) :
    Nat → Bytes → Bytes → Prop
  | bitmap {raw os} (h : BitmapGrammar B count raw os) :
      BlockGrammar frame B count 0 raw os
  | compressedBitmap {src raw os}
      (hf : frame src raw) (hl : raw.length ≤ (B+7)/8)
      (hb : ∀ b ∈ raw, b < 256) (h : BitmapGrammar B count raw os) :
      BlockGrammar frame B count 1 src os
  | delta {raw os} (h : DeltaGrammar B count raw os) :
      BlockGrammar frame B count 2 raw os
  | compressedDelta {src raw os}
      (hf : frame src raw) (hl : raw.length ≤ 3*count)
      (hb : ∀ b ∈ raw, b < 256) (h : DeltaGrammar B count raw os) :
      BlockGrammar frame B count 3 src os

theorem block_grammar_sound {expand frame B count mode src os}
    (hc : ZstdSound expand frame)
    (h : rawBlock expand B count mode src = some os) :
    BlockGrammar frame B count mode src os := by
  match mode with
  | 0 => exact BlockGrammar.bitmap (bitmap_grammar_iff.mp h)
  | 1 =>
    obtain ⟨raw,hf,hl,hb,hr⟩ := compressed_bitmap_contract hc h
    exact BlockGrammar.compressedBitmap hf hl hb (bitmap_grammar_iff.mp hr)
  | 2 => exact BlockGrammar.delta (delta_grammar_iff.mp h)
  | 3 =>
    obtain ⟨raw,hf,hl,hb,hr⟩ := compressed_delta_contract hc h
    exact BlockGrammar.compressedDelta hf hl hb (delta_grammar_iff.mp hr)
  | mode+4 => simp [rawBlock] at h

theorem block_grammar_complete {expand frame B count mode src os}
    (hc : ZstdComplete expand frame)
    (h : BlockGrammar frame B count mode src os) :
    rawBlock expand B count mode src = some os := by
  cases h with
  | bitmap h => exact bitmap_grammar_iff.mpr h
  | compressedBitmap hf hl hb h =>
    exact compressed_bitmap_complete hc hf hl hb (bitmap_grammar_iff.mpr h)
  | delta h => exact delta_grammar_iff.mpr h
  | compressedDelta hf hl hb h =>
    exact compressed_delta_complete hc hf hl hb (delta_grammar_iff.mpr h)

theorem block_grammar_iff {expand frame B count mode src os}
    (hs : ZstdSound expand frame) (hc : ZstdComplete expand frame) :
    rawBlock expand B count mode src = some os ↔ BlockGrammar frame B count mode src os :=
  ⟨block_grammar_sound hs,block_grammar_complete hc⟩

/-- Relational grammar for the payload sequence. All per-block checks in the
current executable are represented here, without invoking decodePayloads. -/
inductive PayloadGrammar (frame : Bytes → Bytes → Prop) (h : Header) (R : Array Nat) :
    List DirEntry → List Bytes → List Nat → Prop
  | nil : PayloadGrammar frame h R [] [] []
  | cons {e : DirEntry} {es : List DirEntry} {p : Bytes} {ps : List Bytes}
      {os : List Nat} {last : Nat} {vs : List Nat}
      (hlen : e.mode%2 = 0 → p.length ≤ (if e.mode < 2 then (h.B+7)/8 else 3*e.count))
      (hb : BlockGrammar frame h.B e.count e.mode p os)
      (hlast : os.getLast? = some last)
      (hspan : e.key*h.B+last < h.span)
      (hfinal : es.isEmpty = true → e.key*h.B+last+1 = h.span)
      (hv : ∀ x ∈ os.map (fun o => value h.W R (e.key*h.B+o)),
        x ≤ maxInt ∧ lower h.N x = true)
      (hr : PayloadGrammar frame h R es ps vs) :
      PayloadGrammar frame h R (e::es) (p::ps)
        (os.map (fun o => value h.W R (e.key*h.B+o)) ++ vs)

theorem payload_grammar_sound {expand frame h R es ps xs}
    (hc : ZstdSound expand frame)
    (hr : decodePayloads expand h R es ps = some xs) :
    PayloadGrammar frame h R es ps xs := by
  induction es generalizing ps xs with
  | nil =>
    cases ps with
    | nil =>
      have he : [] = xs := Option.some.inj hr
      subst xs
      exact PayloadGrammar.nil
    | cons p ps => simp [decodePayloads] at hr
  | cons e es ih =>
    cases ps with
    | nil => simp [decodePayloads] at hr
    | cons p ps =>
      let lim := if e.mode < 2 then (h.B+7)/8 else 3*e.count
      by_cases hbad : e.mode%2 = 0 ∧ p.length > lim
      · simp [decodePayloads,lim,hbad] at hr
      · cases hb : rawBlock expand h.B e.count e.mode p with
        | none => simp [decodePayloads,lim,hbad,hb] at hr
        | some os =>
          cases hl : os.getLast? with
          | none => simp [decodePayloads,lim,hbad,hb,hl] at hr
          | some last =>
            by_cases hspan : e.key*h.B+last ≥ h.span ∨
                (es.isEmpty ∧ e.key*h.B+last+1 ≠ h.span)
            · simp [decodePayloads,lim,hbad,hb,hl,hspan] at hr
            · let vs := os.map (fun o => value h.W R (e.key*h.B+o))
              by_cases hv : vs.all (fun x => x ≤ maxInt && lower h.N x) = true
              · cases hd : decodePayloads expand h R es ps with
                | none => simp [decodePayloads,lim,hbad,hb,hl,hspan,vs,hv,hd] at hr
                | some rest =>
                  have he : vs ++ rest = xs := by
                    simpa [decodePayloads,lim,hbad,hb,hl,hspan,vs,hv,hd] using hr
                  subst xs
                  apply PayloadGrammar.cons (last:=last) (os:=os)
                  · intro hm
                    exact Nat.le_of_not_gt (fun hn => hbad ⟨hm,hn⟩)
                  · exact block_grammar_sound hc hb
                  · exact hl
                  · exact Nat.lt_of_not_ge (fun hn => hspan (Or.inl hn))
                  · intro hem
                    by_contra hn
                    exact hspan (Or.inr ⟨hem,hn⟩)
                  · intro x hx
                    have hh := List.all_eq_true.mp hv x hx
                    simpa using hh
                  · exact ih hd
              · simp [decodePayloads,lim,hbad,hb,hl,hspan,vs,hv] at hr

theorem payload_grammar_complete {expand frame h R es ps xs}
    (hc : ZstdComplete expand frame)
    (hg : PayloadGrammar frame h R es ps xs) :
    decodePayloads expand h R es ps = some xs := by
  induction hg with
  | nil => rfl
  | @cons e es p ps os last vs hlen hb hlast hspan hfinal hv hr ih =>
    have hn : ¬ (e.mode%2 = 0 ∧
        p.length > (if e.mode < 2 then (h.B+7)/8 else 3*e.count)) :=
      fun hh => (Nat.not_lt_of_ge (hlen hh.1)) hh.2
    have hs : ¬ (e.key*h.B+last ≥ h.span ∨
        (es.isEmpty ∧ e.key*h.B+last+1 ≠ h.span)) := by
      intro hh
      rcases hh with hh|hh
      · exact (Nat.not_le_of_gt hspan) hh
      · exact hh.2 (hfinal hh.1)
    have ha : (os.map (fun o => value h.W R (e.key*h.B+o))).all
        (fun x => x ≤ maxInt && lower h.N x) = true := by
      apply List.all_eq_true.mpr
      intro x hx
      simpa using hv x hx
    simp [decodePayloads,hn,block_grammar_complete hc hb,hlast,hs,ha,ih]

theorem payload_grammar_iff {expand frame h R es ps xs}
    (hs : ZstdSound expand frame) (hc : ZstdComplete expand frame) :
    decodePayloads expand h R es ps = some xs ↔ PayloadGrammar frame h R es ps xs :=
  ⟨payload_grammar_sound hs,payload_grammar_complete hc⟩

#print axioms directory_grammar_sound
#print axioms directory_grammar_complete
#print axioms directory_grammar_iff
#print axioms exception_grammar_sound
#print axioms exception_grammar_complete
#print axioms bitmap_grammar_iff
#print axioms delta_grammar_iff
#print axioms block_grammar_sound
#print axioms block_grammar_complete
#print axioms block_grammar_iff
#print axioms payload_grammar_sound
#print axioms payload_grammar_complete
#print axioms payload_grammar_iff
end PrimeIndependentGrammar
