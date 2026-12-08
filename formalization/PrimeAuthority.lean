import PrimeWireContracts

/-! Executable PRMC v1 reference. The external functions are parameters.
This is not a proof of the historical Python implementation. -/
namespace PrimeAuthority
open PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement PrimeWireContracts

def maxInt : Nat := 2^256-1
def maxFile : Nat := 2^30
def maxBlock : Nat := 2^20
def maxCount : Nat := 100000000

structure Header where
  W : Nat
  B : Nat
  count : Nat
  ne : Nat
  nb : Nat
  span : Nat
  N : Option Nat
  digest : Bytes
  deriving Repr

def readHeader (xs : Bytes) : Option (Header × Bytes) := do
  if xs.take 5 != [80,82,77,67,1] then none else
    let flag ← (xs.drop 5).head?
    if flag > 1 then none else
      let (W,s) ← bounded 30030 (xs.drop 6)
      let (B,s) ← bounded maxBlock s
      if W = 0 ∨ B = 0 then none else
        let (count,s) ← bounded maxCount s
        let (ne,s) ← bounded count s
        let (nb,s) ← bounded (count-ne) s
        let (span,s) ← bounded (maxInt+1) s
        let (N,s) ← if flag = 1 then
          (bounded maxInt s).map (fun p => (some p.1,p.2))
          else some (none,s)
        if s.length < 32 then none else
          pure (⟨W,B,count,ne,nb,span,N,s.take 32⟩,s.drop 32)

def residues (h : Header) : List Nat :=
  (List.range h.W).filter (fun r =>
    Nat.gcd r h.W == 1 && (match h.N with
      | none => true
      | some n => Nat.gcd ((n%h.W+h.W-r)%h.W) h.W == 1))

def value (W : Nat) (R : Array Nat) (u : Nat) : Nat :=
  W*(u/R.size)+R[u%R.size]!

def lower (N : Option Nat) (x : Nat) : Bool :=
  match N with | none => true | some n => 2*x < n

structure Envelope where
  h : Header
  R : Array Nat
  exceptions : List Nat
  entries : List DirEntry
  payloads : List Bytes
  deriving Repr

def directoryValid (h : Header) (es : List DirEntry) : Bool :=
  (es.foldl (fun n e => n+e.count) 0 == h.count-h.ne) &&
  es.all (fun e => e.key*h.B < h.span) &&
  (match es.getLast? with
   | none => h.span == 0
   | some e => (h.span-1)/h.B == e.key)

def parseEnvelope (hash : Digest) (xs : Bytes) : Option Envelope := do
  if xs.length < 70 ∨ xs.length > maxFile ∨ !(xs.all (· < 256)) then none else
    let body := xs.take (xs.length-32)
    if hash body != xs.drop (xs.length-32) then none else
      let (h,s) ← readHeader body
      let R := (residues h).toArray
      if R.isEmpty then none else
        -- Counts are bounded by remaining bytes before building lists.
        if h.ne + 4*h.nb > s.length then none else
          let (ds,s) ← fields (List.replicate h.ne maxInt) s
          let ex ← exceptionValues maxInt ds
          if !(ex.all (fun x => !(R.contains (x%h.W)) && lower h.N x)) then none else
            let (es,s) ← readDirectory h.B (maxInt+1) maxFile h.nb 0 s
            if !directoryValid h es then none else
              let (ps,tail) ← splitPayloads (es.map DirEntry.length) s
              if !tail.isEmpty then none else
                pure ⟨h,R,ex,es,ps⟩

def decodePayloads (expand : Expand) (h : Header) (R : Array Nat) :
    List DirEntry → List Bytes → Option (List Nat)
  | [], [] => some []
  | e::es, p::ps => do
    let lim := if e.mode < 2 then (h.B+7)/8 else 3*e.count
    if e.mode%2 = 0 ∧ p.length > lim then none else
      let os ← rawBlock expand h.B e.count e.mode p
      let last ← os.getLast?
      let u := e.key*h.B+last
      if u ≥ h.span ∨ (es.isEmpty ∧ u+1 ≠ h.span) then none else
        let vs := os.map (fun o => value h.W R (e.key*h.B+o))
        if !(vs.all (fun x => x ≤ maxInt && lower h.N x)) then none else
          let rest ← decodePayloads expand h R es ps
          pure (vs ++ rest)
  | _, _ => none

def candidate (expand : Expand) (e : Envelope) : Option (List Nat) := do
  let vs ← decodePayloads expand e.h e.R e.entries e.payloads
  pure ((e.exceptions ++ vs).mergeSort)

def finish (hash : Digest) (expand : Expand) (e : Envelope) : Option (Option Nat × List Nat) := do
  let xs ← candidate expand e
  let ys ← checkOutput maxInt e.h.count e.h.N hash canonicalBytes e.h.digest xs
  pure (e.h.N,ys)

def decodeFile (hash : Digest) (expand : Expand) (bytes : Bytes) :
    Option (Option Nat × List Nat) := do
  let e ← parseEnvelope hash bytes
  finish hash expand e

theorem finish_sound {hash expand e N xs}
    (h : finish hash expand e = some (N,xs)) :
    N = e.h.N ∧ candidate expand e = some xs ∧
    OutputValid maxInt e.h.count N hash canonicalBytes e.h.digest xs := by
  cases hc : candidate expand e with
  | none => simp [finish,hc] at h
  | some vs =>
    cases hv : checkOutput maxInt e.h.count e.h.N hash canonicalBytes e.h.digest vs with
    | none => simp [finish,hc,hv] at h
    | some ys =>
      have he : (e.h.N,ys) = (N,xs) := by simpa [finish,hc,hv] using h
      have hn : e.h.N = N := congrArg Prod.fst he
      have hy : ys = xs := congrArg Prod.snd he
      subst N
      subst xs
      obtain ⟨hvs,hvalid⟩ := output_sound hv
      exact ⟨rfl,congrArg some hvs.symm,hvalid⟩

theorem finish_complete {hash expand e xs}
    (hc : candidate expand e = some xs)
    (hv : OutputValid maxInt e.h.count e.h.N hash canonicalBytes e.h.digest xs) :
    finish hash expand e = some (e.h.N,xs) := by
  simp [finish,hc,output_complete hv]

theorem file_sound {hash expand bytes N xs}
    (h : decodeFile hash expand bytes = some (N,xs)) :
    ∃ e, parseEnvelope hash bytes = some e ∧ N = e.h.N ∧
      candidate expand e = some xs ∧
      OutputValid maxInt e.h.count N hash canonicalBytes e.h.digest xs := by
  cases he : parseEnvelope hash bytes with
  | none => simp [decodeFile,he] at h
  | some e =>
    have hf : finish hash expand e = some (N,xs) := by simpa [decodeFile,he] using h
    exact ⟨e,rfl,finish_sound hf⟩

theorem file_complete {hash expand bytes e xs}
    (he : parseEnvelope hash bytes = some e)
    (hc : candidate expand e = some xs)
    (hv : OutputValid maxInt e.h.count e.h.N hash canonicalBytes e.h.digest xs) :
    decodeFile hash expand bytes = some (e.h.N,xs) := by
  simp [decodeFile,he,finish_complete hc hv]

theorem file_pairs {hash expand bytes N xs}
    (h : decodeFile hash expand bytes = some (some N,xs)) :
    ∀ p ∈ xs, p < N-p ∧ p+(N-p)=N := by
  obtain ⟨e,he,hn,hc,hv⟩ := file_sound h
  intro p hp
  exact fixed_sum_member ((hv.2.2.1 p hp).2 N (by simp))

#print axioms finish_sound
#print axioms finish_complete
#print axioms file_sound
#print axioms file_complete
#print axioms file_pairs
end PrimeAuthority
