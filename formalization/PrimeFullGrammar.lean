import PrimeIndependentGrammar
import PrimeHeaderGrammar

/-! Composition of the independent byte grammar with the actual pure authority.
Soundness/completeness are conditional on the specified foreign functions,
not on the correctness of Python, the runtime, or a resource guarantee. -/
namespace PrimeFullGrammar
open PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement PrimeWireContracts PrimeAuthority PrimeIndependentGrammar PrimeHeaderGrammar

theorem fields_iff {limits bs ns tail} :
    fields limits bs = some (ns,tail) ↔ Fields limits bs ns tail :=
  ⟨fields_sound,fields_complete⟩

theorem exceptions_iff {limit ds xs} :
    exceptionValues limit ds = some xs ↔ ExceptionGrammar limit ds xs :=
  ⟨exception_grammar_sound,exception_grammar_complete⟩

theorem framing_iff {ns bs ps tail} :
    splitPayloads ns bs = some (ps,tail) ↔ Framed ns bs ps tail :=
  ⟨framing_sound,framing_complete⟩

def DirectoryCondition (h : Header) (es : List DirEntry) : Prop :=
  es.foldl (fun n e => n+e.count) 0 = h.count-h.ne ∧
  (∀ e ∈ es, e.key*h.B < h.span) ∧
  (match es.getLast? with
   | none => h.span = 0
   | some e => (h.span-1)/h.B = e.key)

theorem directory_condition_iff (h : Header) (es : List DirEntry) :
    directoryValid h es = true ↔ DirectoryCondition h es := by
  cases he : es.getLast? <;> simp [directoryValid,DirectoryCondition,he,and_assoc]

/-- Relation on the original byte sequence, not on the result of parseEnvelope.
The lower bound on remaining bytes is the explicit parser's early check. -/
def EnvelopeGrammar (spec : Digest) (bs : Bytes) (out : Envelope) : Prop :=
  70 ≤ bs.length ∧ bs.length ≤ maxFile ∧ (∀ b ∈ bs, b < 256) ∧
  spec (bs.take (bs.length-32)) = bs.drop (bs.length-32) ∧
  ∃ h : Header, ∃ s : Bytes,
    HeaderGrammar (bs.take (bs.length-32)) (h,s) ∧
    let R := (residues h).toArray
    R.isEmpty = false ∧ h.ne + 4*h.nb ≤ s.length ∧
    ∃ ds rest : Bytes, Fields (List.replicate h.ne maxInt) s ds rest ∧
    ∃ ex : List Nat, ExceptionGrammar maxInt ds ex ∧
      (∀ x ∈ ex, R.contains (x%h.W) = false ∧ lower h.N x = true) ∧
    ∃ es : List DirEntry, ∃ rest2 : Bytes,
      DirectoryGrammar h.B (maxInt+1) maxFile h.nb 0 rest es rest2 ∧
      DirectoryCondition h es ∧
    ∃ ps : List Bytes, Framed (es.map DirEntry.length) rest2 ps [] ∧
      (⟨h,R,ex,es,ps⟩ : Envelope) = out

theorem envelope_grammar_iff (hash : Digest) (bs : Bytes) (out : Envelope) :
    parseEnvelope hash bs = some out ↔ EnvelopeGrammar hash bs out := by
  simp [parseEnvelope,EnvelopeGrammar,Option.bind_eq_some_iff,Prod.exists,
    header_grammar_iff,fields_iff,exceptions_iff,directory_grammar_iff,
    directory_condition_iff,framing_iff,and_assoc]

def FileGrammar (spec : Digest) (frame : Bytes → Bytes → Prop)
    (bs : Bytes) (N : Option Nat) (xs : List Nat) : Prop :=
  ∃ e : Envelope, ∃ vs : List Nat,
    EnvelopeGrammar spec bs e ∧
    PayloadGrammar frame e.h e.R e.entries e.payloads vs ∧
    N = e.h.N ∧ xs = (e.exceptions ++ vs).mergeSort ∧
    OutputValid maxInt e.h.count N spec canonicalBytes e.h.digest xs

theorem candidate_grammar_iff {expand frame e xs}
    (hs : ZstdSound expand frame) (hc : ZstdComplete expand frame) :
    candidate expand e = some xs ↔
      ∃ vs, PayloadGrammar frame e.h e.R e.entries e.payloads vs ∧
        xs = (e.exceptions ++ vs).mergeSort := by
  constructor
  · intro h
    cases hv : decodePayloads expand e.h e.R e.entries e.payloads with
    | none => simp [candidate,hv] at h
    | some vs =>
      have he : (e.exceptions ++ vs).mergeSort = xs := by simpa [candidate,hv] using h
      exact ⟨vs,payload_grammar_sound hs hv,he.symm⟩
  · rintro ⟨vs,hv,rfl⟩
    simp [candidate,payload_grammar_complete hc hv]

theorem file_grammar_iff {hash spec expand frame bs N xs}
    (hh : HashCorrect hash spec)
    (hs : ZstdSound expand frame) (hc : ZstdComplete expand frame) :
    decodeFile hash expand bs = some (N,xs) ↔ FileGrammar spec frame bs N xs := by
  have heq : hash = spec := funext hh
  subst hash
  constructor
  · intro h
    obtain ⟨e,he,hn,hc',ho⟩ := file_sound h
    obtain ⟨vs,hv,hx⟩ := (candidate_grammar_iff hs hc).mp hc'
    exact ⟨e,vs,(envelope_grammar_iff spec bs e).mp he,hv,hn,hx,ho⟩
  · rintro ⟨e,vs,he,hv,hn,hx,ho⟩
    subst N
    exact file_complete ((envelope_grammar_iff spec bs e).mpr he)
      ((candidate_grammar_iff hs hc).mpr ⟨vs,hv,hx⟩) ho

theorem file_reject_iff {hash spec expand frame bs}
    (hh : HashCorrect hash spec)
    (hs : ZstdSound expand frame) (hc : ZstdComplete expand frame) :
    decodeFile hash expand bs = none ↔
      ¬ ∃ N xs, FileGrammar spec frame bs N xs := by
  constructor
  · intro h
    rintro ⟨N,xs,hg⟩
    have he := (file_grammar_iff hh hs hc).mpr hg
    rw [h] at he
    contradiction
  · intro h
    cases he : decodeFile hash expand bs with
    | none => rfl
    | some p =>
      rcases p with ⟨N,xs⟩
      exact (h ⟨N,xs,(file_grammar_iff hh hs hc).mp he⟩).elim

#print axioms fields_iff
#print axioms exceptions_iff
#print axioms framing_iff
#print axioms directory_condition_iff
#print axioms envelope_grammar_iff
#print axioms candidate_grammar_iff
#print axioms file_grammar_iff
#print axioms file_reject_iff
end PrimeFullGrammar
