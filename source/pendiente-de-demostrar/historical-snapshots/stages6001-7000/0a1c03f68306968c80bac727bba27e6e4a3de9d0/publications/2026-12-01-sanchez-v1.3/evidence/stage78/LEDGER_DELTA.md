# Stage 78 ledger delta

Date: 1 December 2026. Scope: L0–L1 exact certification, no new analytic existence argument.
Historical repository files and certified Stage 77 files are unchanged. This delta is local only.

| ID | Classification | Result and boundary |
|---|---|---|
| K78.1 | Known theorem | The origin-3 sieve is the odd-only Eratosthenes sieve in affine coordinates. Square-start deletion and the small-prime-factor cutoff are established mathematics; no literature novelty is asserted. |
| T78.1 | Formally verified theorem | `forbidden_iff`, `prime_iff_survives`, `prime_iff_finite_sieve`: exact progression membership, primality equivalence, and square cutoff for every natural index. |
| T78.2 | Formally verified theorem | `reflected_geometry`, `simultaneous_primes_iff`, `finite_cutoff`, `pair_unique_finite_index`: exact reflection, simultaneous sieve survival, cutoff $r^2\le N-3$, and unique sorted-pair correspondence for even $N\ge8$. |
| T78.3 | Formally verified theorem | `coverage_iff_residual_sieve`: the certified author's inclusive `CoverageConjecture` is equivalent to survivor existence on the certified `Residual` set. Cases $N=4,6$ are covered and not residual. This is an equivalence, not a proof of either conjecture. |
| T78.4 | Formally verified theorem | `cardinality_identity`: $R(N)=|I_N\setminus C_N|$ for even $N\ge8$, with sorted distinct prime pairs and the exact union of forbidden/reflected positions (`Removed`). |
| C78.1 | Computational observation | Exact independent algorithms agree on complete pair sets for all 4,997 even targets from 8 through 10,000: 425,082 pairs, 3,211 residual targets, 284,299 residual pairs, zero discrepancies or residual counterexamples. Finite scope only. |
| H78.1 | Conditional result | Proving the residual survivor assertion would prove the author's conjecture by T78.3. No such premise is assumed or proved here. |
| Q78.1 | Conjecture | Universal inclusive three-case coverage remains unproved. Strong Goldbach remains separately unproved; the certified boundary condition is still needed for the converse implication. |
| R78.1 | Refuted claim | The inference “an exact sieve identity or a successful finite check proves universal survivor existence” is invalid. No counterexample to either genuine-prime conjecture is claimed. |
| O78.1 | Open obligation | First missing theorem: for every $N\in H$, $I_N\setminus C_N$ is nonempty. This is the unchanged actual-prime existence obligation, now expressed by an exact certified sieve. The stronger sufficient signed-margin obligation O75.1 is not solved or claimed equivalent in strength. |

Novelty gate: the named repository is checked out at Stage 69. Later results were inspected read-only through existing local worktrees and refs: Stage 73 proof ledger, Stage 74/75 deltas, G75.0, O75.1, the dependency audit and Stage 76 closure. No root canonical LEDGER exists in the inspected chain (also recorded by Stage 76). `REG-LOG-3CASE` and `REG-LOG-GOLDBACH` were not found in local Markdown files or any local repository head/remote-tracking ref. Their exact entries could not be audited; the certified Stage 77 statements and available logical-closure records supply the explicit local definitions used here.

G75.0 remains closed. The deletion countermodels concern modified prime subsets under specified preserved coarse data; they are not impossibility results for genuine primes. The exact sieve characterization supplies no lower bound for its complement. No new existence argument was proposed, so no closed Type II proof attempt was restarted. Stop at O78.1.

Audit: all 20 new theorems and all 13 baseline audit targets compile with exit status 0. Printed dependencies are confined to `propext`, `Classical.choice`, and `Quot.sound`; no unproved number-theoretic axiom is introduced. There was no independent human or external-agent review. The separate Python algorithm is computational cross-validation only. No commit, push, GitHub publication, or historical deletion was performed.
