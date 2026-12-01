# Proposed next block — Stages 94–98

Budget: five bounded tasks; stop a task at two independent failures at the same proof step or when its first missing theorem is already closed. No direct existence attempt while O78.1 remains the only target.

94 (L0): formalize the remaining quotient bijection and uniqueness of the common prime in shared SS, if not already certified. First missing theorem: exact count of shared SS by the restricted smaller-target pair sets.
95 (L0): formalize the at-most-two eligible odd prime divisors lemma and explicit N/(z+1) bound, if not covered by 94. No analytic positivity implication.
96 (L1): benchmark dependency caching / preflight tooling using pinned Mathlib and source hashes; compare measured install and build times, never change the strict final clean verifier. Do not enable billable runners or enlarge cache beyond included allocation. Evaluate local lean-lsp-mcp/LeanExplore on a persistent Lean environment; no external AI API keys.
97 (L1): audit published analytic derivations K85.1/K86.1 independently, particularly the almost-all weighted asymptotic and cutoffs; require citations and check normalization, no upgrade absent independent review.
98 (L1–L2): consolidate reproducibility and open obligations, with a novelty gate for any proposed genuinely pointwise arithmetic input. Close duplicate routes; do not rename a sufficient condition as progress toward a proof. Publish only with authorization.

Tools to evaluate: official lean-action GitHub caching and separate Mathlib cache; Lean LSP MCP (https://github.com/oOo0oOo/lean-lsp-mcp), LeanExplore (https://github.com/lean-explore/lean-explore), Lean official tool list (https://lean-lang.org/learn/). Local tools are not currently connected to this chat. A local agent may consume its own AI quota; compiler and open source software do not require a separate model API. No speedup claimed without measurement.
