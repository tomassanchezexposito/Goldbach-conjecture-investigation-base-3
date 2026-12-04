# Lean formalization of the three-case statement

The universal three-case proposition and strong Goldbach remain OPEN.
Open.lean declares propositions as definitions, not proved theorems or axioms.
There are no intentionally unfinished proof terms in this project.

Definitions use the core Lean Nat and Int types. Composite means at least two
and not prime. The residual set H includes the even-target and composite
conditions. The algebra module establishes the two case equivalences, the
logical reduction to H, the implication from strong Goldbach, and the three
reflected-double identities over Int. It does not establish the universal
existence of a prime pair.

Build with the pinned Lean toolchain using lake build. The CI workflow
compiles, checks warnings strictly, and checks the transitive axiom lists of
all eight named theorems against the standard Lean axiom allowlist.
Actual CI evidence, not this README, determines the verification status.
The separate Python verifier checks a finite range and is not a Lean theorem
or a universal proof.

Historical note: the original branch included an open proof placeholder and
its first Actions run (47148046014) failed without returned jobs. The repair
preserves the conjecture as a proposition, without introducing an assumption.
No main merge or research-stage promotion is authorised by this build.
