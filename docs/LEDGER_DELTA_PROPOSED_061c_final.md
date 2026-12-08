# Proposed LEDGER delta — 06.1c closure (not canonical)
Date: 2026-12-08. Scope: L0–L2, PRMC v1 authorized Lean reference on Linux. No novelty claim for standard cgroups, SHA-256 or Zstd.

| ID | Statement | Classification | Dependencies | Commit / evidence |
|---|---|---|---|---|
| PUB061C-REFINE | Conforming Reach acceptance implies FileGrammar; conforming invalidFile implies no grammar witness; honest evaluation is complete inside the core profile. | Conditional; kernel checked | PrimeFullGrammar, PrimeIORefinement, local contracts, fixed hash length and profile for completeness | 640aaeb37df29a8505b33e1da4ec4a080722f236; run 48108568242; 129 declarations |
| PUB061C-HARDEN | Immutable input snapshot, closed-pipe deadline and explicit cardinality regression; 40 guard cases and 61 directed bridge cases pass. | Computational observation | Linux guard, frozen Lean sources | same commit and run, guard run 48108568466 |
| PUB061C-CGROUP | Non-root transient systemd service checks memory.max, memory.swap.max, pids.max, memory.oom.group; independent aggregate OOM and runtime timeout probes rejected. | Computational observation | Linux cgroup v2, systemd, trusted operator | dbdde7a61407dab4f5778d7b78a8de6e663d0c63; run 48114601202 policy job |
| PUB061C-REPLAY | Both historical archives accepted by real Lean in the kernel-limited service, exact outputs compared with independent sieve and Python; all 129 declarations recompiled. | Computational observation | same profile, exact fixture bytes, Lean 4.36.0, mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842 | same commit and run, fixtures job |
| O061C-PY | Literal universal equivalence of historical CPython decoder. | Open obligation, outside authorized reference architecture | Python semantics | Not claimed |
| O061C-IO | Formal OS/interpreter proof of drive/perform and external library implementations. | Open trust-boundary obligation, not a theorem of this scope | IO/runtime, Zstd/SHA contracts | Not claimed |
| O061C-PORT | Non-Linux containment and production service provisioning. | Open obligation, 06.4 | Platform-specific mechanisms | Not claimed |

Artifacts SHA-256:
- Hardened full: 1752ca297d9ad5597b7e51ae8f0f3eb287b067220a6e223b9cdf1baa052f4139 (16192180000).
- Kernel policy: a2e709d00c916ff3ba7870ef1514f07abd81edac1e867df721b82de090ec43ac (16192886464).
- Kernel fixtures: c3d3d1387a545de8845b02acb0887f4f0f0f8ce2a17a6a18ecbdf4ce6a28f063 (16192201811).

Decision: CLOSED within A–D and explicit trusted Linux profile; no claim of unconditional verified IO/OS/Python or universal physical memory bound. Kernel memory.max is a charged-memory enforcement threshold, may be exceeded temporarily, and is not summed RSS. The full-service log reports a memory peak of 2.1M, inconsistent with the sampled anonymous tree RSS (up to 895648 KiB) and not used as a credible workload peak. Retain the raw log; further accounting instrumentation in 06.3. The 128 MiB aggregate OOM probe does supply separate evidence of enforcement. The cgroup fixture job exercises the guard through run_fixtures.py, not a full native deployment or a standalone CLI benchmark. Draft PRs #65–67, no merge/release; canonical main unchanged.

First missing theorem for the broader formal-trust scope: semantics-preserving implementation of drive/perform under a formal IO model; no need to reprove 129 declarations in 06.2. First missing implementation obligation in 06.2: native C++ decoder with exact PRMC v1 semantics and authority-mediated acceptance, replay and adversarial cross-check. O78.1/Goldbach unchanged; deletion of primes does not affect the codec proof and cannot establish Goldbach.
