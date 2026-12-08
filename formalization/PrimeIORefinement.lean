import PrimeFullGrammar

/-!
PrimeIORefinement -- refinement of the authority IO bridge (obligation A of 06.1c).

Design.  The executable is a *request/response state machine* `run : Profile → Bytes → Step`
defined here. The IO shell (`PrimeAuthorityIO.lean`) only interprets `Step`: for
`.ask r k` it performs request `r` with the external helper, classifies the outcome as a
`Resp`, and continues with `k resp`; for `.done v` it prints `v`. There is no second
implementation of the decision logic in IO.

The refinement theorems relate every execution trace whose responses satisfy the local
per-request contracts (`Reach`) to `decodeFile spec ideal`, which `file_grammar_iff`
connects to `FileGrammar`.

Trust frontier (NOT proved): the helper binary, libcrypto/libzstd, the Lean runtime, the OS.
Their behaviour enters only through the per-query hypotheses `Contract`, `ShaOk` below.
No axiom is introduced; hypotheses are explicit theorem arguments.
-/
namespace PrimeIORefinement
open PrimeWireVar PrimeWireStructure PrimeWireSemantics PrimeArchiveRefinement
  PrimeWireContracts PrimeAuthority PrimeFullGrammar

/-! ## 1. Queries and record lookup -/

structure Expanded where
  limit : Nat
  payload : Bytes
  raw : Bytes

def lookupExpansion (records : List Expanded) (limit : Nat) (bs : Bytes) : Option Bytes :=
  (records.find? (fun r => r.limit == limit && r.payload == bs)).map Expanded.raw

def blockLimit (h : Header) (e : DirEntry) : Nat :=
  if e.mode < 2 then (h.B + 7) / 8 else 3 * e.count

def isCompressed (e : DirEntry) : Bool := e.mode % 2 == 1

/-- Exact `(limit, bytes)` pairs the executable asks the external expander about.
Both components are part of the key. Alignment of entries and payloads is by recursion,
so a length mismatch yields no queries (and `decodePayloads` rejects it). -/
def queries (h : Header) : List DirEntry → List Bytes → List (Nat × Bytes)
  | e :: es, p :: ps =>
      if isCompressed e then (blockLimit h e, p) :: queries h es ps else queries h es ps
  | _, _ => []

theorem lookup_covered {records : List Expanded} {ideal : Expand} {limit : Nat} {bs : Bytes}
    (hcons : ∀ r ∈ records, ideal r.limit r.payload = some r.raw)
    (hcov : ∃ r ∈ records, r.limit = limit ∧ r.payload = bs) :
    lookupExpansion records limit bs = ideal limit bs := by
  obtain ⟨r0, hr0, hl0, hp0⟩ := hcov
  have hex : (records.find? (fun r => r.limit == limit && r.payload == bs)).isSome = true := by
    rw [List.find?_isSome]
    exact ⟨r0, hr0, by simp [hl0, hp0]⟩
  cases hf : records.find? (fun r => r.limit == limit && r.payload == bs) with
  | none => simp [hf] at hex
  | some r =>
    have hmem := List.mem_of_find?_eq_some hf
    have hp := List.find?_some hf
    simp at hp
    obtain ⟨hl, hpl⟩ := hp
    have := hcons r hmem
    rw [hl, hpl] at this
    simp [lookupExpansion, hf, this]

/-! ## 2. Congruence of decoding with respect to the expander -/

theorem rawBlock_congr {e1 e2 : Expand} {B count mode : Nat} {xs : Bytes}
    (h : mode % 2 = 1 →
      e1 (if mode < 2 then (B + 7) / 8 else 3 * count) xs =
      e2 (if mode < 2 then (B + 7) / 8 else 3 * count) xs) :
    rawBlock e1 B count mode xs = rawBlock e2 B count mode xs := by
  match mode, h with
  | 0, _ => rfl
  | 1, h =>
    have h1 := h (by decide)
    simp at h1
    simp [rawBlock, h1]
  | 2, _ => rfl
  | 3, h =>
    have h1 := h (by decide)
    simp at h1
    simp [rawBlock, h1]
  | n + 4, _ => simp [rawBlock]

theorem decodePayloads_congr (e1 e2 : Expand) (h : Header) (R : Array Nat) :
    ∀ (es : List DirEntry) (ps : List Bytes),
      (∀ q ∈ queries h es ps, e1 q.1 q.2 = e2 q.1 q.2) →
      decodePayloads e1 h R es ps = decodePayloads e2 h R es ps
  | [], [], _ => rfl
  | [], _ :: _, _ => rfl
  | _ :: _, [], _ => rfl
  | e :: es, p :: ps, hq => by
    have hb : rawBlock e1 h.B e.count e.mode p = rawBlock e2 h.B e.count e.mode p := by
      apply rawBlock_congr
      intro hodd
      have hc : isCompressed e = true := by simp [isCompressed, hodd]
      have := hq (blockLimit h e, p) (by simp [queries, hc])
      simpa [blockLimit] using this
    have hr : decodePayloads e1 h R es ps = decodePayloads e2 h R es ps := by
      apply decodePayloads_congr
      intro q hq'
      apply hq
      by_cases hc : isCompressed e = true <;> simp [queries, hc, hq']
    simp only [decodePayloads, hb, hr]

theorem candidate_congr {e1 e2 : Expand} (e : Envelope)
    (h : ∀ q ∈ queries e.h e.entries e.payloads, e1 q.1 q.2 = e2 q.1 q.2) :
    candidate e1 e = candidate e2 e := by
  simp only [candidate, decodePayloads_congr e1 e2 e.h e.R e.entries e.payloads h]

/-- If some query the executable makes is rejected by the ideal expander, decoding fails. -/
theorem decodePayloads_none_of_query_none (ideal : Expand) (h : Header) (R : Array Nat) :
    ∀ (es : List DirEntry) (ps : List Bytes) (q : Nat × Bytes),
      q ∈ queries h es ps → ideal q.1 q.2 = none →
      decodePayloads ideal h R es ps = none
  | [], [], q, hq, _ => by simp [queries] at hq
  | [], _ :: _, q, hq, _ => by simp [queries] at hq
  | _ :: _, [], q, hq, _ => by simp [queries] at hq
  | e :: es, p :: ps, q, hq, hn => by
    by_cases hc : isCompressed e = true
    · simp only [queries, hc, ite_true, List.mem_cons] at hq
      rcases hq with rfl | hq'
      · -- the head block's expansion is rejected
        have hodd : e.mode % 2 = 1 := by simpa [isCompressed] using hc
        have hraw : rawBlock ideal h.B e.count e.mode p = none := by
          match hm : e.mode, hodd with
          | 1, _ =>
            have hn' : ideal ((h.B + 7) / 8) p = none := by simpa [blockLimit, hm] using hn
            simp [rawBlock, hn']
          | 3, _ =>
            have hn' : ideal (3 * e.count) p = none := by simpa [blockLimit, hm] using hn
            simp [rawBlock, hn']
          | n + 4, _ => simp [rawBlock]
          | 0, hodd => simp at hodd
          | 2, hodd => simp at hodd
        simp [decodePayloads, hraw]
      · have ih := decodePayloads_none_of_query_none ideal h R es ps q hq' hn
        cases hrb : rawBlock ideal h.B e.count e.mode p with
        | none => simp [decodePayloads, hrb]
        | some os =>
          cases hl : os.getLast? with
          | none => simp [decodePayloads, hrb, hl]
          | some last => simp [decodePayloads, hrb, ih]
    · have hq' : q ∈ queries h es ps := by simpa [queries, hc] using hq
      have ih := decodePayloads_none_of_query_none ideal h R es ps q hq' hn
      cases hrb : rawBlock ideal h.B e.count e.mode p with
      | none => simp [decodePayloads, hrb]
      | some os =>
        cases hl : os.getLast? with
        | none => simp [decodePayloads, hrb, hl]
        | some last => simp [decodePayloads, hrb, ih]

/-! ## 3. Congruence with respect to the hash -/

/-- The hash table the executable builds from its two SHA responses. -/
def ioHash (body outer canon inner : Bytes) : Digest :=
  fun b => if b == body then outer else if b == canon then inner else []

theorem ioHash_body (spec : Digest) (body canon inner : Bytes) :
    ioHash body (spec body) canon inner body = spec body := by
  simp [ioHash]

theorem ioHash_canon (spec : Digest) (body canon : Bytes) :
    ioHash body (spec body) canon (spec canon) canon = spec canon := by
  unfold ioHash
  by_cases h : (canon == body) = true
  · have := eq_of_beq h
    subst this
    simp
  · simp [h]

theorem parseEnvelope_congr {h1 h2 : Digest} (bs : Bytes)
    (h : h1 (bs.take (bs.length - 32)) = h2 (bs.take (bs.length - 32))) :
    parseEnvelope h1 bs = parseEnvelope h2 bs := by
  simp only [parseEnvelope, h]

theorem checkOutput_congr {h1 h2 : Digest} {maxValue count : Nat} {N : Option Nat}
    {serialize : Option Nat → List Nat → Bytes} {expected : Bytes} {xs : List Nat}
    (h : h1 (serialize N xs) = h2 (serialize N xs)) :
    checkOutput maxValue count N h1 serialize expected xs =
    checkOutput maxValue count N h2 serialize expected xs := by
  have hv : OutputValid maxValue count N h1 serialize expected xs ↔
      OutputValid maxValue count N h2 serialize expected xs := by
    simp only [OutputValid, h]
  unfold checkOutput
  by_cases hc : OutputValid maxValue count N h1 serialize expected xs
  · rw [ite_eq_left_of_eq_true _ _ (eq_true hc), ite_eq_left_of_eq_true _ _ (eq_true (hv.mp hc))]
  · rw [ite_eq_right_of_eq_false _ _ (eq_false hc),
      ite_eq_right_of_eq_false _ _ (eq_false (fun h' => hc (hv.mpr h')))]

theorem finish_congr {h1 h2 : Digest} {e1 e2 : Expand} (e : Envelope) (xs : List Nat)
    (hc1 : candidate e1 e = some xs) (hc2 : candidate e2 e = some xs)
    (hh : h1 (canonicalBytes e.h.N xs) = h2 (canonicalBytes e.h.N xs)) :
    finish h1 e1 e = finish h2 e2 e := by
  unfold finish
  rw [hc1, hc2]
  exact congrArg (fun o => Option.bind o (fun ys => some (e.h.N, ys))) (checkOutput_congr hh)

/-! ## 4. Interaction semantics: requests, responses, verdicts, machine -/

inductive Req where
  | sha (b : Bytes)
  | zstd (limit : Nat) (b : Bytes)

/-- Classified outcome of one external call (by the IO shell, from the helper exit status).
`invalid` : helper reports a *format* rejection of the exact request (exit 3).
`profile` : well-formed request beyond the deployment window profile (exit 4).
`fail`    : anything environmental: exit 2/other, signal, timeout, I/O or read error,
            missing/oversized/residual output. -/
inductive Resp where
  | ok (b : Bytes)
  | invalid
  | profile
  | fail

inductive Verdict where
  | accepted (N : Option Nat) (xs : List Nat)
  | invalidFile
  | resourceLimit
  | unavailable
  deriving DecidableEq

inductive Step where
  | ask (r : Req) (k : Resp → Step)
  | done (v : Verdict)

/-- Deployment profile, checked by the core (file size before reading is checked again by
the shell). Limits never decide validity: exceeding one gives `resourceLimit`. -/
structure Profile where
  maxFile : Nat
  maxMembers : Nat
  maxDirectory : Nat
  maxRawWork : Nat

def rawWork (e : Envelope) : Nat :=
  (e.entries.map (blockLimit e.h)).sum

def withinProfile (p : Profile) (e : Envelope) : Bool :=
  decide (e.h.count ≤ p.maxMembers) && decide (e.h.ne + e.h.nb ≤ p.maxDirectory) &&
  decide (rawWork e ≤ p.maxRawWork)

def expandAll : List (Nat × Bytes) → List Expanded → (List Expanded → Step) → Step
  | [], acc, k => k acc
  | q :: qs, acc, k => .ask (.zstd q.1 q.2) fun r =>
    match r with
    | .ok raw =>
      if raw.length ≤ q.1 ∧ raw.all (· < 256) = true then
        expandAll qs (⟨q.1, q.2, raw⟩ :: acc) k
      else .done .unavailable
    | .invalid => .done .invalidFile
    | .profile => .done .resourceLimit
    | .fail => .done .unavailable

/-- Final phase after all expansions: canonical hash request and final decision by the
already-certified `decodeFile`, evaluated on the finite tables built from the responses. -/
def finalPhase (bs body outer : Bytes) (e : Envelope) (recs : List Expanded) : Step :=
  match candidate (lookupExpansion recs) e with
  | none => .done .invalidFile
  | some xs =>
    let canon := canonicalBytes e.h.N xs
    .ask (.sha canon) fun r =>
      match r with
      | .ok inner =>
        if inner.length ≠ 32 then .done .unavailable
        else if body = canon ∧ outer ≠ inner then .done .unavailable
        else
          match decodeFile (ioHash body outer canon inner) (lookupExpansion recs) bs with
          | none => .done .invalidFile
          | some (N, ys) => .done (.accepted N ys)
      | .invalid => .done .unavailable
      | .profile => .done .unavailable
      | .fail => .done .unavailable

def outerTable (body outer : Bytes) : Digest := fun b => if b == body then outer else []

def run (p : Profile) (bs : Bytes) : Step :=
  if bs.length < 70 then .done .invalidFile
  else if p.maxFile < bs.length then .done .resourceLimit
  else
    let body := bs.take (bs.length - 32)
    .ask (.sha body) fun r =>
      match r with
      | .ok outer =>
        if outer.length ≠ 32 then .done .unavailable
        else
          match parseEnvelope (outerTable body outer) bs with
          | none => .done .invalidFile
          | some e =>
            if withinProfile p e = false then .done .resourceLimit
            else expandAll (queries e.h e.entries e.payloads) [] (finalPhase bs body outer e)
      | .invalid => .done .unavailable
      | .profile => .done .unavailable
      | .fail => .done .unavailable

/-! ## 5. Local contracts and reachable outcomes -/

/-- Per-request contract of a conforming helper. `fail`/`profile` carry no semantic claim. -/
def Contract (spec : Digest) (ideal : Expand) : Req → Resp → Prop
  | .sha b, .ok d => d = spec b
  | .zstd l b, .ok raw => ideal l b = some raw
  | .zstd l b, .invalid => ideal l b = none
  | _, _ => True

/-- Outcomes reachable by some execution whose every response obeys `Contract`. This is the
execution model of the IO shell: one response per request, in order, no answer reused. -/
inductive Reach (spec : Digest) (ideal : Expand) : Step → Verdict → Prop where
  | done (v : Verdict) : Reach spec ideal (.done v) v
  | ask {r : Req} {k : Resp → Step} {v : Verdict} (resp : Resp) :
      Contract spec ideal r resp → Reach spec ideal (k resp) v → Reach spec ideal (.ask r k) v

/-- The honest oracle: every external operation terminates and answers as specified. -/
def honest (spec : Digest) (ideal : Expand) : Req → Resp
  | .sha b => .ok (spec b)
  | .zstd l b => match ideal l b with
    | some raw => .ok raw
    | none => .invalid

def eval (o : Req → Resp) : Step → Verdict
  | .done v => v
  | .ask r k => eval o (k (o r))

theorem honest_contract (spec : Digest) (ideal : Expand) (r : Req) :
    Contract spec ideal r (honest spec ideal r) := by
  cases r with
  | sha b => simp [honest, Contract]
  | zstd l b =>
    cases h : ideal l b <;> simp [honest, Contract, h]

theorem eval_reach (spec : Digest) (ideal : Expand) :
    ∀ s : Step, Reach spec ideal s (eval (honest spec ideal) s)
  | .done v => .done v
  | .ask r k => .ask (honest spec ideal r) (honest_contract spec ideal r)
      (eval_reach spec ideal (k (honest spec ideal r)))

/-- Expansion phase: any reachable outcome either comes from the continuation with a
consistent, covering table, or is a classified early stop. -/
theorem expandAll_reach {spec : Digest} {ideal : Expand} {k : List Expanded → Step} {v : Verdict} :
    ∀ (qs : List (Nat × Bytes)) (acc : List Expanded),
      Reach spec ideal (expandAll qs acc k) v →
      (∃ recs, Reach spec ideal (k recs) v ∧
        (∀ r ∈ recs, r ∈ acc ∨ ideal r.limit r.payload = some r.raw) ∧
        (∀ r ∈ acc, r ∈ recs) ∧
        (∀ q ∈ qs, ∃ r ∈ recs, r.limit = q.1 ∧ r.payload = q.2)) ∨
      v = .unavailable ∨ v = .resourceLimit ∨
      (v = .invalidFile ∧ ∃ q ∈ qs, ideal q.1 q.2 = none)
  | [], acc, h => Or.inl ⟨acc, by simpa [expandAll] using h, fun r hr => Or.inl hr,
      fun r hr => hr, by simp⟩
  | q :: qs, acc, h => by
    simp only [expandAll] at h
    cases h with
    | ask resp hc hk =>
      cases resp with
      | ok raw =>
        by_cases hg : raw.length ≤ q.1 ∧ raw.all (· < 256) = true
        · simp only [hg, and_self, ite_true] at hk
          have hq : ideal q.1 q.2 = some raw := hc
          rcases expandAll_reach qs _ hk with ⟨recs, hr, hcons, hacc, hcov⟩ | hstop
          · left
            refine ⟨recs, hr, ?_, ?_, ?_⟩
            · intro r hrm
              rcases hcons r hrm with h1 | h1
              · simp at h1
                rcases h1 with rfl | h1
                · exact Or.inr hq
                · exact Or.inl h1
              · exact Or.inr h1
            · intro r hrm
              exact hacc r (by simp [hrm])
            · intro q' hq'
              simp at hq'
              rcases hq' with rfl | hq'
              · exact ⟨⟨q'.1, q'.2, raw⟩, hacc _ (by simp), rfl, rfl⟩
              · exact hcov q' hq'
          · right
            rcases hstop with h1 | h1 | ⟨h1, q', hq', hn⟩
            · exact Or.inl h1
            · exact Or.inr (Or.inl h1)
            · exact Or.inr (Or.inr ⟨h1, q', by simp [hq'], hn⟩)
        · simp only [hg, ite_false] at hk
          cases hk
          exact Or.inr (Or.inl rfl)
      | invalid =>
        cases hk
        exact Or.inr (Or.inr (Or.inr ⟨rfl, q, by simp, hc⟩))
      | profile =>
        cases hk
        exact Or.inr (Or.inr (Or.inl rfl))
      | fail =>
        cases hk
        exact Or.inr (Or.inl rfl)

/-! ## 6. Refinement theorems -/

theorem decodeFile_short {hash : Digest} {expand : Expand} {bs : Bytes} (h : bs.length < 70) :
    decodeFile hash expand bs = none := by
  simp [decodeFile, parseEnvelope, h]

theorem parse_outer {spec : Digest} (bs : Bytes) :
    parseEnvelope (outerTable (bs.take (bs.length - 32)) (spec (bs.take (bs.length - 32)))) bs =
    parseEnvelope spec bs :=
  parseEnvelope_congr bs (by simp [outerTable])

/-- Core lemma: with a consistent covering table and correct hash answers, the executable's
final call to `decodeFile` coincides with the ideal one. -/
theorem final_agrees {spec : Digest} {ideal : Expand} {bs : Bytes} {e : Envelope}
    {recs : List Expanded}
    (he : parseEnvelope spec bs = some e)
    (hcons : ∀ r ∈ recs, ideal r.limit r.payload = some r.raw)
    (hcov : ∀ q ∈ queries e.h e.entries e.payloads, ∃ r ∈ recs, r.limit = q.1 ∧ r.payload = q.2) :
    candidate (lookupExpansion recs) e = candidate ideal e ∧
    ∀ xs, candidate ideal e = some xs →
      decodeFile (ioHash (bs.take (bs.length - 32)) (spec (bs.take (bs.length - 32)))
          (canonicalBytes e.h.N xs) (spec (canonicalBytes e.h.N xs)))
        (lookupExpansion recs) bs = decodeFile spec ideal bs := by
  have hc : candidate (lookupExpansion recs) e = candidate ideal e :=
    candidate_congr e (fun q hq => lookup_covered hcons (hcov q hq))
  refine ⟨hc, fun xs hx => ?_⟩
  have hp : parseEnvelope (ioHash (bs.take (bs.length - 32)) (spec (bs.take (bs.length - 32)))
      (canonicalBytes e.h.N xs) (spec (canonicalBytes e.h.N xs))) bs = parseEnvelope spec bs :=
    parseEnvelope_congr bs (ioHash_body spec _ _ _)
  unfold decodeFile
  rw [hp, he]
  exact finish_congr e xs (hc.trans hx) hx (ioHash_canon spec _ _)

/-- Classification of every outcome reachable under the local contracts. -/
theorem run_cases {spec : Digest} {ideal : Expand} {p : Profile} {bs : Bytes} {v : Verdict}
    (h : Reach spec ideal (run p bs) v) :
    v = .unavailable ∨ v = .resourceLimit ∨
    (v = .invalidFile ∧ decodeFile spec ideal bs = none) ∨
    (∃ N xs, v = .accepted N xs ∧ decodeFile spec ideal bs = some (N, xs)) := by
  unfold run at h
  by_cases h70 : bs.length < 70
  · rw [ite_eq_left_of_eq_true _ _ (eq_true h70)] at h
    cases h
    exact Or.inr (Or.inr (Or.inl ⟨rfl, decodeFile_short h70⟩))
  rw [ite_eq_right_of_eq_false _ _ (eq_false h70)] at h
  by_cases hmax : p.maxFile < bs.length
  · rw [ite_eq_left_of_eq_true _ _ (eq_true hmax)] at h
    cases h
    exact Or.inr (Or.inl rfl)
  rw [ite_eq_right_of_eq_false _ _ (eq_false hmax)] at h
  cases h with
  | ask resp hc hk =>
    cases resp with
    | invalid => cases hk; exact Or.inl rfl
    | profile => cases hk; exact Or.inl rfl
    | fail => cases hk; exact Or.inl rfl
    | ok outer =>
      have ho : outer = spec (bs.take (bs.length - 32)) := hc
      subst ho
      simp only at hk
      by_cases h32 : (spec (bs.take (bs.length - 32))).length = 32
      swap
      · rw [ite_eq_left_of_eq_true _ _ (eq_true h32)] at hk
        cases hk
        exact Or.inl rfl
      rw [ite_eq_right_of_eq_false _ _ (eq_false (not_not.mpr h32)), parse_outer] at hk
      cases he : parseEnvelope spec bs with
      | none =>
        rw [he] at hk
        cases hk
        exact Or.inr (Or.inr (Or.inl ⟨rfl, by simp [decodeFile, he]⟩))
      | some e =>
        rw [he] at hk
        simp only at hk
        by_cases hw : withinProfile p e = false
        · rw [ite_eq_left_of_eq_true _ _ (eq_true hw)] at hk
          cases hk
          exact Or.inr (Or.inl rfl)
        rw [ite_eq_right_of_eq_false _ _ (eq_false hw)] at hk
        rcases expandAll_reach _ _ hk with ⟨recs, hr, hcons, -, hcov⟩ | h1 | h1 | ⟨h1, q, hq, hn⟩
        · have hcons' : ∀ r ∈ recs, ideal r.limit r.payload = some r.raw := by
            intro r hrm
            rcases hcons r hrm with h2 | h2
            · simp at h2
            · exact h2
          obtain ⟨hceq, hfin⟩ := final_agrees he hcons' hcov
          unfold finalPhase at hr
          rw [hceq] at hr
          cases hci : candidate ideal e with
          | none =>
            rw [hci] at hr
            cases hr
            exact Or.inr (Or.inr (Or.inl ⟨rfl, by simp [decodeFile, he, finish, hci]⟩))
          | some xs =>
            rw [hci] at hr
            simp only at hr
            cases hr with
            | ask resp2 hc2 hk2 =>
              cases resp2 with
              | invalid => cases hk2; exact Or.inl rfl
              | profile => cases hk2; exact Or.inl rfl
              | fail => cases hk2; exact Or.inl rfl
              | ok inner =>
                have hi : inner = spec (canonicalBytes e.h.N xs) := hc2
                subst hi
                simp only at hk2
                by_cases hl : (spec (canonicalBytes e.h.N xs)).length = 32
                swap
                · rw [ite_eq_left_of_eq_true _ _ (eq_true hl)] at hk2
                  cases hk2
                  exact Or.inl rfl
                rw [ite_eq_right_of_eq_false _ _ (eq_false (not_not.mpr hl))] at hk2
                by_cases hb : bs.take (bs.length - 32) = canonicalBytes e.h.N xs ∧
                    spec (bs.take (bs.length - 32)) ≠ spec (canonicalBytes e.h.N xs)
                · rw [ite_eq_left_of_eq_true _ _ (eq_true hb)] at hk2
                  cases hk2
                  exact Or.inl rfl
                rw [ite_eq_right_of_eq_false _ _ (eq_false hb), hfin xs hci] at hk2
                cases hd : decodeFile spec ideal bs with
                | none =>
                  rw [hd] at hk2
                  cases hk2
                  exact Or.inr (Or.inr (Or.inl ⟨rfl, rfl⟩))
                | some r =>
                  obtain ⟨N, ys⟩ := r
                  rw [hd] at hk2
                  cases hk2
                  exact Or.inr (Or.inr (Or.inr ⟨N, ys, rfl, rfl⟩))
        · exact Or.inl h1
        · exact Or.inr (Or.inl h1)
        · have hnone : candidate ideal e = none := by
            simp [candidate, decodePayloads_none_of_query_none ideal e.h e.R e.entries e.payloads q hq hn]
          exact Or.inr (Or.inr (Or.inl ⟨h1, by simp [decodeFile, he, finish, hnone]⟩))

/-- Soundness of acceptance: every accepting execution obeying the local contracts returns
exactly what the specification decoder returns. -/
theorem run_accept_sound {spec : Digest} {ideal : Expand} {p : Profile} {bs : Bytes}
    {N : Option Nat} {xs : List Nat}
    (h : Reach spec ideal (run p bs) (.accepted N xs)) :
    decodeFile spec ideal bs = some (N, xs) := by
  rcases run_cases h with h1 | h1 | ⟨h1, _⟩ | ⟨N', xs', h1, h2⟩
  · cases h1
  · cases h1
  · cases h1
  · cases h1
    exact h2

/-- Soundness of rejection: an `invalidFile` verdict is never caused by the environment. -/
theorem run_invalid_sound {spec : Digest} {ideal : Expand} {p : Profile} {bs : Bytes}
    (h : Reach spec ideal (run p bs) .invalidFile) :
    decodeFile spec ideal bs = none := by
  rcases run_cases h with h1 | h1 | ⟨_, h2⟩ | ⟨N', xs', h1, _⟩
  · cases h1
  · cases h1
  · exact h2
  · cases h1

/-! ## 7. Completeness for conforming terminating helpers -/

/-- The verdict the specification assigns, including the deployment profile. -/
def idealVerdict (p : Profile) (spec : Digest) (ideal : Expand) (bs : Bytes) : Verdict :=
  if bs.length < 70 then .invalidFile
  else if p.maxFile < bs.length then .resourceLimit
  else
    match parseEnvelope spec bs with
    | none => .invalidFile
    | some e =>
      if withinProfile p e = false then .resourceLimit
      else
        match decodeFile spec ideal bs with
        | none => .invalidFile
        | some (N, xs) => .accepted N xs

theorem eval_expandAll {spec : Digest} {ideal : Expand} {k : List Expanded → Step}
    (hsz : ∀ l b raw, ideal l b = some raw → raw.length ≤ l ∧ raw.all (· < 256) = true) :
    ∀ (qs : List (Nat × Bytes)) (acc : List Expanded),
      (eval (honest spec ideal) (expandAll qs acc k) = .invalidFile ∧
        ∃ q ∈ qs, ideal q.1 q.2 = none) ∨
      ∃ recs, eval (honest spec ideal) (expandAll qs acc k) = eval (honest spec ideal) (k recs) ∧
        (∀ r ∈ recs, r ∈ acc ∨ ideal r.limit r.payload = some r.raw) ∧
        (∀ r ∈ acc, r ∈ recs) ∧
        (∀ q ∈ qs, ∃ r ∈ recs, r.limit = q.1 ∧ r.payload = q.2)
  | [], acc => Or.inr ⟨acc, by simp [expandAll], fun r hr => Or.inl hr, fun r hr => hr, by simp⟩
  | q :: qs, acc => by
    cases hq : ideal q.1 q.2 with
    | none =>
      left
      refine ⟨?_, q, by simp, hq⟩
      simp [expandAll, eval, honest, hq]
    | some raw =>
      have hg : raw.length ≤ q.1 ∧ raw.all (· < 256) = true := hsz _ _ _ hq
      rcases eval_expandAll hsz qs (⟨q.1, q.2, raw⟩ :: acc) with ⟨h1, q', hq', hn⟩ | ⟨recs, h1, hcons, hacc, hcov⟩
      · left
        refine ⟨?_, q', by simp [hq'], hn⟩
        simp only [expandAll, eval, honest, hq]
        rw [ite_eq_left_of_eq_true _ _ (eq_true hg)]
        exact h1
      · right
        refine ⟨recs, ?_, ?_, ?_, ?_⟩
        · simp only [expandAll, eval, honest, hq]
          rw [ite_eq_left_of_eq_true _ _ (eq_true hg)]
          exact h1
        · intro r hr
          rcases hcons r hr with h2 | h2
          · simp at h2
            rcases h2 with rfl | h2
            · exact Or.inr hq
            · exact Or.inl h2
          · exact Or.inr h2
        · intro r hr
          exact hacc r (by simp [hr])
        · intro q' hq'
          simp at hq'
          rcases hq' with rfl | hq'
          · exact ⟨⟨q'.1, q'.2, raw⟩, hacc _ (by simp), rfl, rfl⟩
          · exact hcov q' hq'

/-- Completeness: when every external operation terminates and answers according to its
contract (`honest`, which is itself a `Reach` trace by `eval_reach`), the machine returns
exactly the specification verdict. Hypotheses: SHA answers are 32 bytes, Zstd answers
respect the requested bound and are bytes (both follow from the external contracts). -/
theorem run_complete {spec : Digest} {ideal : Expand} {p : Profile} {bs : Bytes}
    (hspec : ∀ b, (spec b).length = 32)
    (hsz : ∀ l b raw, ideal l b = some raw → raw.length ≤ l ∧ raw.all (· < 256) = true) :
    eval (honest spec ideal) (run p bs) = idealVerdict p spec ideal bs := by
  unfold run idealVerdict
  by_cases h70 : bs.length < 70
  · simp [h70, eval]
  by_cases hmax : p.maxFile < bs.length
  · simp [h70, hmax, eval]
  rw [ite_eq_right_of_eq_false _ _ (eq_false h70), ite_eq_right_of_eq_false _ _ (eq_false h70),
    ite_eq_right_of_eq_false _ _ (eq_false hmax), ite_eq_right_of_eq_false _ _ (eq_false hmax)]
  simp only [eval, honest]
  rw [ite_eq_right_of_eq_false _ _ (eq_false (not_not.mpr (hspec _))), parse_outer]
  cases he : parseEnvelope spec bs with
  | none => simp [eval]
  | some e =>
    simp only
    by_cases hw : withinProfile p e = false
    · simp [hw, eval]
    rw [ite_eq_right_of_eq_false _ _ (eq_false hw), ite_eq_right_of_eq_false _ _ (eq_false hw)]
    rcases eval_expandAll (k := finalPhase bs (bs.take (bs.length - 32))
        (spec (bs.take (bs.length - 32))) e) hsz (queries e.h e.entries e.payloads) []
      with ⟨h1, q, hq, hn⟩ | ⟨recs, h1, hcons, -, hcov⟩
    · rw [h1]
      have hnone : candidate ideal e = none := by
        simp [candidate, decodePayloads_none_of_query_none ideal e.h e.R e.entries e.payloads q hq hn]
      simp [decodeFile, he, finish, hnone]
    · rw [h1]
      have hcons' : ∀ r ∈ recs, ideal r.limit r.payload = some r.raw := by
        intro r hrm
        rcases hcons r hrm with h2 | h2
        · simp at h2
        · exact h2
      obtain ⟨hceq, hfin⟩ := final_agrees he hcons' hcov
      unfold finalPhase
      rw [hceq]
      cases hci : candidate ideal e with
      | none => simp [eval, decodeFile, he, finish, hci]
      | some xs =>
        simp only [eval, honest]
        rw [ite_eq_right_of_eq_false _ _ (eq_false (not_not.mpr (hspec _)))]
        have hb : ¬ (bs.take (bs.length - 32) = canonicalBytes e.h.N xs ∧
            spec (bs.take (bs.length - 32)) ≠ spec (canonicalBytes e.h.N xs)) := by
          rintro ⟨h2, h3⟩
          exact h3 (by rw [h2])
        rw [ite_eq_right_of_eq_false _ _ (eq_false hb), hfin xs hci]
        cases hd : decodeFile spec ideal bs with
        | none => simp [eval]
        | some r =>
          obtain ⟨N, ys⟩ := r
          simp [eval]

/-! ## 8. Connection to the independent grammar (`FileGrammar`) -/

theorem sizes_of_sound {ideal : Expand} {frame : Bytes → Bytes → Prop}
    (hs : ZstdSound ideal frame) :
    ∀ l b raw, ideal l b = some raw → raw.length ≤ l ∧ raw.all (· < 256) = true := by
  intro l b raw h
  obtain ⟨-, h1, h2⟩ := hs l b raw h
  exact ⟨h1, by simpa using h2⟩

/-- A conforming accepting execution yields exactly a `FileGrammar` witness. -/
theorem run_accept_grammar {spec : Digest} {ideal : Expand} {frame : Bytes → Bytes → Prop}
    {p : Profile} {bs : Bytes} {N : Option Nat} {xs : List Nat}
    (hs : ZstdSound ideal frame) (hc : ZstdComplete ideal frame)
    (h : Reach spec ideal (run p bs) (.accepted N xs)) :
    FileGrammar spec frame bs N xs :=
  (file_grammar_iff (hash := spec) (fun _ => rfl) hs hc).mp (run_accept_sound h)

/-- A conforming `invalidFile` execution certifies that no grammar witness exists. -/
theorem run_invalid_grammar {spec : Digest} {ideal : Expand} {frame : Bytes → Bytes → Prop}
    {p : Profile} {bs : Bytes}
    (hs : ZstdSound ideal frame) (hc : ZstdComplete ideal frame)
    (h : Reach spec ideal (run p bs) .invalidFile) :
    ¬ ∃ N xs, FileGrammar spec frame bs N xs :=
  (file_reject_iff (hash := spec) (fun _ => rfl) hs hc).mp (run_invalid_sound h)

/-- Completeness w.r.t. the grammar, inside the profile. -/
theorem run_complete_grammar {spec : Digest} {ideal : Expand} {frame : Bytes → Bytes → Prop}
    {p : Profile} {bs : Bytes} {N : Option Nat} {xs : List Nat}
    (hspec : ∀ b, (spec b).length = 32)
    (hs : ZstdSound ideal frame) (hc : ZstdComplete ideal frame)
    (hmax : bs.length ≤ p.maxFile)
    (hprof : ∀ e, parseEnvelope spec bs = some e → withinProfile p e = true)
    (hg : FileGrammar spec frame bs N xs) :
    eval (honest spec ideal) (run p bs) = .accepted N xs := by
  have hd := (file_grammar_iff (hash := spec) (fun _ => rfl) hs hc).mpr hg
  rw [run_complete hspec (sizes_of_sound hs)]
  obtain ⟨e, he, -⟩ := file_sound hd
  have h70 : ¬ bs.length < 70 := by
    intro h
    rw [decodeFile_short h] at hd
    cases hd
  simp [idealVerdict, h70, Nat.not_lt.mpr hmax, he, hprof e he, hd]

#print axioms lookup_covered
#print axioms rawBlock_congr
#print axioms decodePayloads_congr
#print axioms candidate_congr
#print axioms decodePayloads_none_of_query_none
#print axioms ioHash_body
#print axioms ioHash_canon
#print axioms parseEnvelope_congr
#print axioms checkOutput_congr
#print axioms finish_congr
#print axioms honest_contract
#print axioms eval_reach
#print axioms expandAll_reach
#print axioms decodeFile_short
#print axioms parse_outer
#print axioms final_agrees
#print axioms run_cases
#print axioms run_accept_sound
#print axioms run_invalid_sound
#print axioms eval_expandAll
#print axioms run_complete
#print axioms sizes_of_sound
#print axioms run_accept_grammar
#print axioms run_invalid_grammar
#print axioms run_complete_grammar
end PrimeIORefinement
