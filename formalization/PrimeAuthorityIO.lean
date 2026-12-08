import PrimeIORefinement
open PrimeAuthority PrimeArchiveRefinement PrimeWireContracts PrimeIORefinement

/-! IO shell for the PRMC authority (06.1c).

The decision logic is `PrimeIORefinement.run`, a pure request/response machine whose
refinement to `decodeFile spec ideal` (and thus to `FileGrammar`) is proved in
`PrimeIORefinement`. This file only *interprets* that machine:
* `perform` executes one request with the pinned helper and classifies the result as a
  `Resp` (exit 0 → ok, 3 → invalid, 4 → profile, anything else/exception → fail);
* `drive` feeds each response to the continuation, one fresh request at a time.

Trust frontier (assumed, not proved): the Lean compiler/runtime and `IO` primitives,
the OS, the helper binary and libcrypto/libzstd. In particular it is ASSUMED that `drive`
faithfully transcribes the execution model `Reach`, and that the helper honours
`Contract` whenever it exits with status 0 or 3. Exit status 3 is the only status that may
lead to `invalidFile` through an external answer.

Exit status: 0 accepted, 2 invalid file, 3 resource/profile limit, 4 unavailable. -/

def toBytes (b : ByteArray) : Bytes := b.data.toList.map UInt8.toNat
def fromBytes (b : Bytes) : ByteArray := ⟨(b.map UInt8.ofNat).toArray⟩

/-- Production profile (Linux v1). See 03_TESTS_AND_CI/PROFILE.md for the measurements. -/
def production : Profile :=
  { maxFile := 16 * 1024 * 1024, maxMembers := 4000000,
    maxDirectory := 100000, maxRawWork := 128 * 1024 * 1024 }

def perform (helper : String) (dir : System.FilePath) (n : Nat) (r : Req) : IO Resp := do
  let (mode, limit, bs) : String × Nat × Bytes := match r with
    | .sha b => ("sha", 32, b)
    | .zstd l b => ("zstd", l, b)
  let src := dir / s!"req{n}.in"
  let dst := dir / s!"req{n}.out"
  try
    IO.FS.writeBinFile src (fromBytes bs)
    let child ← IO.Process.spawn
      { cmd := helper, args := #[mode, toString limit, src.toString, dst.toString],
        stdin := .null, stdout := .null, stderr := .null }
    let code ← child.wait
    IO.FS.removeFile src
    match code with
    | 0 =>
      let md ← dst.metadata
      if md.type != .file || md.byteSize.toNat > limit then
        (try IO.FS.removeFile dst catch _ => pure ())
        return .fail
      let out ← IO.FS.readBinFile dst
      IO.FS.removeFile dst
      if out.size > limit then return .fail
      if mode == "sha" && out.size != 32 then return .fail
      return .ok (toBytes out)
    | 3 => return .invalid
    | 4 => return .profile
    | _ => return .fail
  catch _ => return .fail

partial def drive (helper : String) (dir : System.FilePath) (n : Nat) : Step → IO Verdict
  | .done v => pure v
  | .ask r k => do
    let resp ← perform helper dir n r
    drive helper dir (n + 1) (k resp)

def authorize (helper input : String) : IO Verdict := do
  let path := System.FilePath.mk input
  let md ← path.metadata
  if md.type != .file then return .unavailable
  -- profile check BEFORE reading the file
  if md.byteSize.toNat > production.maxFile then return .resourceLimit
  let b ← IO.FS.readBinFile path
  if b.size > production.maxFile then return .resourceLimit
  if b.size != md.byteSize.toNat then return .unavailable
  IO.FS.withTempDir fun dir => drive helper dir 0 (run production (toBytes b))

def emit (N : Option Nat) (xs : List Nat) : IO Unit := do
  let out ← IO.getStdout
  out.putStr (match N with | none => "set\n" | some n => "pair " ++ toString n ++ "\n")
  let rec go : List Nat → String → Nat → IO Unit
    | [], acc, _ => out.putStr acc
    | x :: rest, acc, k =>
      if k ≥ 4096 then do out.putStr acc; go rest (toString x ++ "\n") 1
      else go rest (acc ++ toString x ++ "\n") (k + 1)
  go xs "" 0
  out.flush

def main (args : List String) : IO UInt32 := do
  match args with
  | [helper, input] =>
    let v ← try authorize helper input catch _ => pure Verdict.unavailable
    match v with
    | .accepted N xs =>
      try emit N xs; return 0
      catch _ => IO.eprintln "UNAVAILABLE: output error"; return 4
    | .invalidFile => IO.eprintln "REJECT: invalid PRMC file"; return 2
    | .resourceLimit => IO.eprintln "REJECT: resource/profile limit (validity not decided)"; return 3
    | .unavailable => IO.eprintln "UNAVAILABLE: external failure (validity not decided)"; return 4
  | _ => IO.eprintln "usage: prmc-authority HELPER FILE"; return 4
