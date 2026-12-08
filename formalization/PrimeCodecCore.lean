import Mathlib

/-! Abstract periodic rank codec. This file proves mathematical round trips,
not correctness of a binary parser, Zstd, or a primality test. -/
namespace PrimeCodecCore

structure Wheel where
  period : ℕ
  width : ℕ
  residue : ℕ → ℕ
  rank : ℕ → ℕ
  period_pos : 0 < period
  width_pos : 0 < width
  residue_lt : ∀ j, j < width → residue j < period
  rank_residue : ∀ j, j < width → rank (residue j) = j

def Regular (w : Wheel) (x : ℕ) : Prop :=
  ∃ j, j < w.width ∧ w.residue j = x % w.period

def encode (w : Wheel) (x : ℕ) : ℕ :=
  w.rank (x % w.period) + w.width * (x / w.period)

def decode (w : Wheel) (u : ℕ) : ℕ :=
  w.residue (u % w.width) + w.period * (u / w.width)

theorem radix_parts {b k j : ℕ} (hj : j < b) :
    (j + b * k) / b = k ∧ (j + b * k) % b = j := by
  have hb : 0 < b := by omega
  have hm : (j + b * k) % b = j := by
    simpa [Nat.add_mod, Nat.mod_eq_of_lt hj]
  have h := Nat.mod_add_div (j + b * k) b
  rw [hm] at h
  have he : b * ((j + b * k) / b) = b * k := by omega
  exact ⟨Nat.eq_of_mul_eq_mul_left hb he, hm⟩

theorem decode_encode (w : Wheel) {x : ℕ} (hx : Regular w x) :
    decode w (encode w x) = x := by
  obtain ⟨j, hj, hres⟩ := hx
  have hr : w.rank (x % w.period) = j := by rw [← hres, w.rank_residue j hj]
  obtain ⟨hd, hm⟩ := radix_parts (k := x / w.period) hj
  unfold encode decode
  rw [hr, hm, hd, hres, Nat.mod_add_div]

theorem decode_regular (w : Wheel) (u : ℕ) : Regular w (decode w u) := by
  have hj := Nat.mod_lt u w.width_pos
  obtain ⟨_, hm⟩ := radix_parts (k := u / w.width) (w.residue_lt _ hj)
  refine ⟨u % w.width, hj, ?_⟩
  unfold decode
  exact hm.symm

theorem encode_decode (w : Wheel) (u : ℕ) : encode w (decode w u) = u := by
  have hj := Nat.mod_lt u w.width_pos
  obtain ⟨hd, hm⟩ := radix_parts (k := u / w.width) (w.residue_lt _ hj)
  unfold encode decode
  rw [hm, hd, w.rank_residue _ hj, Nat.mod_add_div]

noncomputable def encodeToken (w : Wheel) (x : ℕ) : Sum ℕ ℕ := by
  classical
  exact if Regular w x then Sum.inl (encode w x) else Sum.inr x

def decodeToken (w : Wheel) : Sum ℕ ℕ → ℕ
  | .inl u => decode w u
  | .inr x => x

def Canonical (w : Wheel) : Sum ℕ ℕ → Prop
  | .inl _ => True
  | .inr x => ¬ Regular w x

theorem decode_encode_token (w : Wheel) (x : ℕ) :
    decodeToken w (encodeToken w x) = x := by
  classical
  by_cases h : Regular w x
  · simp [encodeToken, h, decodeToken, decode_encode w h]
  · simp [encodeToken, h, decodeToken]

theorem encode_decode_token (w : Wheel) (t : Sum ℕ ℕ) (h : Canonical w t) :
    encodeToken w (decodeToken w t) = t := by
  classical
  cases t with
  | inl u => simp [decodeToken, encodeToken, decode_regular w u, encode_decode w u]
  | inr x =>
    have hn : ¬ Regular w x := h
    simp [decodeToken, encodeToken, hn]

def blockSplit (B u : ℕ) : ℕ × ℕ := (u / B, u % B)

def blockJoin (B : ℕ) (a : ℕ × ℕ) : ℕ := a.2 + B * a.1

theorem block_roundtrip (B u : ℕ) : blockJoin B (blockSplit B u) = u :=
  Nat.mod_add_div u B

theorem block_inverse {B k j : ℕ} (hj : j < B) :
    blockSplit B (blockJoin B (k, j)) = (k, j) := by
  obtain ⟨hd, hm⟩ := radix_parts (k := k) hj
  simp [blockSplit, blockJoin, hd, hm]

noncomputable def encodeEntry (w : Wheel) (B x : ℕ) : Sum (ℕ × ℕ) ℕ :=
  match encodeToken w x with
  | .inl u => .inl (blockSplit B u)
  | .inr y => .inr y

def decodeEntry (w : Wheel) (B : ℕ) : Sum (ℕ × ℕ) ℕ → ℕ
  | .inl a => decode w (blockJoin B a)
  | .inr x => x

theorem decode_encode_entry (w : Wheel) (B x : ℕ) :
    decodeEntry w B (encodeEntry w B x) = x := by
  have ht := decode_encode_token w x
  cases h : encodeToken w x with
  | inl u =>
    rw [h] at ht
    simpa [encodeEntry, h, decodeEntry, block_roundtrip, decodeToken] using ht
  | inr y =>
    rw [h] at ht
    simpa [encodeEntry, h, decodeEntry, decodeToken] using ht

theorem list_roundtrip (w : Wheel) (B : ℕ) (xs : List ℕ) :
    (xs.map (encodeEntry w B)).map (decodeEntry w B) = xs := by
  induction xs with
  | nil => rfl
  | cons x xs ih => simp only [List.map_cons, decode_encode_entry, ih]

theorem finite_set_roundtrip (w : Wheel) (B : ℕ) (xs : Finset ℕ) :
    (xs.image (encodeEntry w B)).image (decodeEntry w B) = xs := by
  classical
  ext x
  simp only [Finset.mem_image]
  constructor
  · rintro ⟨t, ⟨y, hy, rfl⟩, h⟩
    rw [decode_encode_entry] at h
    exact h ▸ hy
  · intro hx
    exact ⟨encodeEntry w B x, ⟨x, hx, rfl⟩, decode_encode_entry w B x⟩

noncomputable def encodePair (w : Wheel) (B : ℕ) (pq : ℕ × ℕ) :
    Sum (ℕ × ℕ) ℕ := encodeEntry w B pq.1

def decodePair (w : Wheel) (B N : ℕ) (t : Sum (ℕ × ℕ) ℕ) : ℕ × ℕ :=
  let p := decodeEntry w B t
  (p, N - p)

theorem pair_roundtrip (w : Wheel) (B N : ℕ) (pq : ℕ × ℕ)
    (h : pq.1 + pq.2 = N) :
    decodePair w B N (encodePair w B pq) = pq := by
  rcases pq with ⟨p, q⟩
  change p + q = N at h
  have hq : N - p = q := by omega
  simp [decodePair, encodePair, decode_encode_entry, hq]

theorem pair_list_roundtrip (w : Wheel) (B N : ℕ) (xs : List (ℕ × ℕ))
    (h : ∀ pq ∈ xs, pq.1 + pq.2 = N) :
    (xs.map (encodePair w B)).map (decodePair w B N) = xs := by
  induction xs with
  | nil => rfl
  | cons pq xs ih =>
    have hp := h pq (by simp)
    have ht : ∀ p ∈ xs, p.1 + p.2 = N := fun p hm => h p (by simp [hm])
    simp only [List.map_cons, pair_roundtrip w B N pq hp, ih ht]

#print axioms radix_parts
#print axioms decode_encode
#print axioms decode_regular
#print axioms encode_decode
#print axioms decode_encode_token
#print axioms encode_decode_token
#print axioms block_roundtrip
#print axioms block_inverse
#print axioms decode_encode_entry
#print axioms list_roundtrip
#print axioms finite_set_roundtrip
#print axioms pair_roundtrip
#print axioms pair_list_roundtrip
end PrimeCodecCore
