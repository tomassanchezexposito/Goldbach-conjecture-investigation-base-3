import PrimeAuthority
import PrimeForeign
open PrimeAuthority PrimeArchiveRefinement

def toBytes (b : ByteArray) : Bytes := b.data.toList.map UInt8.toNat
def fromBytes (b : Bytes) : ByteArray := ⟨(b.map UInt8.ofNat).toArray⟩
def hashBytes (b : Bytes) : Bytes := toBytes (foreignHash (fromBytes b))
def expandBytes (n : Nat) (b : Bytes) : Option Bytes :=
  (foreignExpand n (fromBytes b)).map toBytes

def main (args : List String) : IO UInt32 := do
  match args with
  | [input] =>
    let b ← IO.FS.readBinFile input
    match decodeFile hashBytes expandBytes (toBytes b) with
    | none => IO.eprintln "REJECT"; return 2
    | some (N,xs) =>
      IO.println (match N with | none => "set" | some n => "pair " ++ toString n)
      for x in xs do IO.println x
      return 0
  | _ => IO.eprintln "usage: lean-prmc FILE"; return 2
