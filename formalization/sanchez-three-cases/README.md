# Lean formalization of the three-case statement

Status: **the universal conjecture is OPEN.** It is stated in `SanchezThreeCases/Open.lean`
with a `sorry` on purpose. CI passing does not prove it.

## What is verified

- `Defs.lean`: definitions of elementary primality and of the three cases.
- `Algebra.lean`: the reflected-double identity `N - 2p = 2q - N ⇔ p + q = N` (fully proved, no `sorry`).

## What is not verified

- No finite check is included yet. A finite check is not a proof of the universal statement.
- The Lean toolchain was not compiled locally before this commit: the first CI run is the first build.

## Build

    lake build

The toolchain is pinned in `lean-toolchain`. CI runs the same build on each push to `lean/**`.
