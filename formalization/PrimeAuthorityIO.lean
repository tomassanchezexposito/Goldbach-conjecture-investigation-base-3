import PrimeAuthority
open PrimeAuthority PrimeArchiveRefinement PrimeWireContracts

/-! No foreign symbols in the Lean interpreter. The helper is an explicit
trusted oracle for SHA-256 and one-frame Zstd, not for PRMC parsing. -/
def toBytes (b : ByteArray) : Bytes := b.data.toList.map UInt8.toNat
def fromBytes (b : Bytes) : ByteArray := ⟨(b.map UInt8.ofNat).toArray⟩

def externalBytes (helper : String) (dir : System.FilePath)
    (mode : String) (limit : Nat) (bs : Bytes) : IO (Option Bytes) := do
  let src := dir / "source.bin"
  let dst := dir / "result.bin"
  IO.FS.writeBinFile src (fromBytes bs)
  let r ← IO.Process.output {cmd := helper, args := #[mode,toString limit,src.toString,dst.toString]}
  if r.exitCode != 0 then return none
  let result ← IO.FS.readBinFile dst
  if result.size > limit then return none
  if mode == "sha" && result.size != 32 then return none
  return some (toBytes result)

structure Expanded where
  limit : Nat
  payload : Bytes
  raw : Bytes

def lookupExpansion (records : List Expanded) (limit : Nat) (bs : Bytes) : Option Bytes :=
  (records.find? (fun r => r.limit == limit && r.payload == bs)).map Expanded.raw

def runAuthority (helper : String) (bytes : Bytes) : IO (Option (Option Nat × List Nat)) :=
  IO.FS.withTempDir fun dir => do
    if bytes.length < 70 || bytes.length > maxFile then return none
    let body := bytes.take (bytes.length-32)
    let some outer ← externalBytes helper dir "sha" 32 body | return none
    let some e := parseEnvelope (fun b => if b == body then outer else []) bytes | return none
    let mut records : List Expanded := []
    for (entry,payload) in e.entries.zip e.payloads do
      if entry.mode % 2 == 1 then
        let lim := if entry.mode < 2 then (e.h.B+7)/8 else 3*entry.count
        let some raw ← externalBytes helper dir "zstd" lim payload | return none
        records := ⟨lim,payload,raw⟩ :: records
    let expand := lookupExpansion records
    let some xs := candidate expand e | return none
    let canon := canonicalBytes e.h.N xs
    let some inner ← externalBytes helper dir "sha" 32 canon | return none
    if body == canon && outer != inner then return none
    let hash : Digest := fun b => if b == body then outer else if b == canon then inner else []
    -- The final decision and output are produced by the actual proved Lean function.
    return decodeFile hash expand bytes

def main (args : List String) : IO UInt32 := do
  match args with
  | [helper,input] =>
    try
      let b ← IO.FS.readBinFile input
      match ← runAuthority helper (toBytes b) with
      | none => IO.eprintln "REJECT"; return 2
      | some (N,xs) =>
        IO.println (match N with | none => "set" | some n => "pair " ++ toString n)
        for x in xs do IO.println x
        return 0
    catch _ =>
      IO.eprintln "REJECT: authority I/O error"
      return 2
  | _ => IO.eprintln "usage: lean --run PrimeAuthorityIO.lean HELPER FILE"; return 2
