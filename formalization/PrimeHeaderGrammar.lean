import PrimeAuthority

/-! Independent header relation using the inductive canonical scalar grammar.
The parser is not part of the definition of the relation. -/
namespace PrimeHeaderGrammar
open PrimeWireVar PrimeWireStructure PrimeArchiveRefinement PrimeWireContracts PrimeAuthority

def Scalar (limit : Nat) (bs : Bytes) (p : Nat × Bytes) : Prop :=
  Wire 37 bs p.1 p.2 ∧ p.1 ≤ limit

theorem scalar_iff (limit : Nat) (bs : Bytes) (p : Nat × Bytes) :
    bounded limit bs = some p ↔ Scalar limit bs p := by
  rcases p with ⟨n,tail⟩
  exact ⟨bounded_sound,fun h => bounded_complete h.1 h.2⟩

theorem fail_iff {α : Type} (p : Prop) [Decidable p] (o : Option α) (x : α) :
    (if p then none else o) = some x ↔ ¬p ∧ o = some x := by
  by_cases h : p <;> simp [h]

def SumField (flag : Nat) (bs : Bytes) (p : Option Nat × Bytes) : Prop :=
  if flag = 1 then
    ∃ q : Nat × Bytes, Scalar maxInt bs q ∧ (some q.1,q.2) = p
  else (none,bs) = p

theorem sum_iff (flag : Nat) (bs : Bytes) (p : Option Nat × Bytes) :
    (if flag = 1 then (bounded maxInt bs).map (fun q => (some q.1,q.2))
     else some (none,bs)) = some p ↔ SumField flag bs p := by
  by_cases h : flag = 1
  · simp [SumField,h,Option.map_eq_some_iff,scalar_iff]
  · simp [SumField,h]

def HeaderGrammar (bs : Bytes) (out : Header × Bytes) : Prop :=
  bs.take 5 = [80,82,77,67,1] ∧
  ∃ flag : Nat, (bs.drop 5).head? = some flag ∧ flag ≤ 1 ∧
  ∃ w : Nat × Bytes, Scalar 30030 (bs.drop 6) w ∧
  ∃ b : Nat × Bytes, Scalar maxBlock w.2 b ∧
  (w.1 ≠ 0 ∧ b.1 ≠ 0) ∧
  ∃ c : Nat × Bytes, Scalar maxCount b.2 c ∧
  ∃ ne : Nat × Bytes, Scalar c.1 c.2 ne ∧
  ∃ nb : Nat × Bytes, Scalar (c.1-ne.1) ne.2 nb ∧
  ∃ sp : Nat × Bytes, Scalar (maxInt+1) nb.2 sp ∧
  ∃ n : Option Nat × Bytes, SumField flag sp.2 n ∧
  32 ≤ n.2.length ∧
  (⟨w.1,b.1,c.1,ne.1,nb.1,sp.1,n.1,n.2.take 32⟩,n.2.drop 32) = out

theorem header_grammar_iff (bs : Bytes) (out : Header × Bytes) :
    readHeader bs = some out ↔ HeaderGrammar bs out := by
  simp [readHeader,HeaderGrammar,Option.bind_eq_some_iff,scalar_iff,Prod.exists]
  intro _
  constructor
  · rintro ⟨flag,hflag,hfl,w,s1,hw,b,s2,hb,hwb,c,s3,hc,ne,s4,hne,nb,s5,hnb,sp,s6,hsp,ht⟩
    refine ⟨flag,hflag,hfl,w,s1,hw,b,s2,hb,hwb,c,s3,hc,ne,s4,hne,nb,s5,hnb,sp,s6,hsp,?_⟩
    by_cases hf : flag = 1
    · simp [hf,SumField,Option.bind_eq_some_iff,Option.map_eq_some_iff,scalar_iff,Prod.exists] at ht ⊢
      exact ht
    · simp [hf,SumField] at ht ⊢
      exact ht
  · rintro ⟨flag,hflag,hfl,w,s1,hw,b,s2,hb,hwb,c,s3,hc,ne,s4,hne,nb,s5,hnb,sp,s6,hsp,ht⟩
    refine ⟨flag,hflag,hfl,w,s1,hw,b,s2,hb,hwb,c,s3,hc,ne,s4,hne,nb,s5,hnb,sp,s6,hsp,?_⟩
    by_cases hf : flag = 1
    · simp [hf,SumField,Option.bind_eq_some_iff,Option.map_eq_some_iff,scalar_iff,Prod.exists] at ht ⊢
      exact ht
    · simp [hf,SumField] at ht ⊢
      exact ht
  
#print axioms scalar_iff
#print axioms fail_iff
#print axioms sum_iff
#print axioms header_grammar_iff
end PrimeHeaderGrammar
