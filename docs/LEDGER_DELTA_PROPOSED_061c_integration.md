# Proposed integration delta (not canonical)
- PUB061C-REFINE — Conditional, kernel checked: 25 new PrimeIORefinement declarations establish local-contract coverage, sound acceptance/rejection and completeness inside the core profile; one additional bitmap execution equality. 129 cumulative audits at e30bc1bfc5283079951671101ff95dc8009e3c99, run 48090802847.
- PUB061C-FIXTURES — Computational observation: exact real Lean output for 2,000,000 primes and 3,458 lower members of fixed-sum pairs, independently checked against Eratosthenes and Python.
- PUB061C-GUARD — Follow-up operational fixes and regressions, no changes to formal sources; CI pending at commit creation.
- O061C-IO — Open: formal semantics of drive/perform and external implementations outside the trusted boundary.
- O061C-PY — Open: literal universal equivalence of legacy CPython parser, not required for the authorized Lean architecture.
- O061C-RES — Open: hard aggregate memory enforcement and portability. O78.1 remains open, unrelated.
