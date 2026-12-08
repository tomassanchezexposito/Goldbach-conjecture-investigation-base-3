# Proposed LEDGER delta — Stage 06.2 native implementation
Date: 2026-12-08. Scope L1 (reproducible algorithms), inherited L2 conditional authority. Canonical LEDGER not modified.

| ID | Statement | Label | Dependencies | Commit / evidence |
|---|---|---|---|---|
| PUB062-NATIVE | PRMC v1 C++20 encoder and eager/lazy decoder implement the four wire modes, exact integer arithmetic through 256-bit values, both digests, exceptions, and contains/rank/select. | Computational observation | Wire contract, Boost cpp_int, Zstd, OpenSSL | 6249870a1a3c83d8be8692aa45c910db4e8dc305; run 48117947828 |
| PUB062-CROSS | 504 valid generated archive decodes, 1512 additional lazy decodes, 250 byte-identical encoder comparisons (same Zstd), 12628 eager and 37884 lazy query checks; 1024 alterations, 1020 rejected and four accepted with unchanged semantics. | Computational observation | Seed 62026, exact Python/reference outputs | same commit and run |
| PUB062-SAN | Reduced corpus (84 eager, 252 lazy, 4608 query checks, 128 mutations) passes ASan/UBSan; no universal memory-safety proof. | Computational observation | Clang sanitizer build | same commit and run |
| PUB062-CACHE | Historical 2M-prime archive offset-vector capacity immediately after verified open: 7999992 bytes eager, 2555676 with cache 32, 77508 with cache 1 or scratch-only. Not total RSS or peak memory. | Computational observation | Identical archive, lazy block cache | same commit and run |
| PUB062-AUTH | 129 unchanged Lean declarations recompiled; actual authority-mediated C++ exact cross-check accepts 14 positive cases, rejects native disagreement and never runs native after Lean rejection (2 negative cases). Includes both historical archives and independent sieve. | Computational observation; inherits conditional Lean theorem | PrimeIORefinement, PrimeFullGrammar, native_gate, Linux cgroup profile | same commit; run 48117948083 |
| O062-EQUIV | Universal equivalence of native implementation to grammar is not established; native alone is not authoritative. | Open obligation outside conditional Lean authority scope | C++ semantics, foreign contracts | Not claimed |
| O063-PERF | Matched native benchmark, total resident/peak memory, verification and authority overhead, resolve previous systemd measurement discrepancy. | Open obligation for 06.3 | Same workloads, controlled environment | First missing implementation task |
| O064-PORT | Non-Linux resource controls, original AR-SIEVE replication, industrial telemetry. | Open obligation for 06.4 | Actual platforms and data | Not claimed |

Artifacts (SHA-256):
- Final native run 48117947828, artifact 16194292184: da0ab04c0fbfe8ab331578a2e0723a2e5af03da906394fd8edff89ef6d7a651f.
- Final authority run 48117948083, artifact 16192389029: 35ad698ec376f107c85b0c7aee226214a99e43d130392aee717f56d56c9781e1.
- Baseline 48117050514 and lazy/sanitizer 48117643007 are earlier revisions; do not sum overlapping observations as independent evidence.
- Both final workflows green at the same technical commit. Local independent GCC 14.2 reduced replay and exact comparison of native outputs to prior Lean outputs and Eratosthenes also passed.

Decision: close 06.2 for the tested native port and reference integration, not universal C++ proof or speed superiority. Native CLI is not a security sandbox; gate compares actual values, not hashes, after Lean authorization. Retains the historical format; no license assigned, merge or release. O78.1 remains open: codec semantics do not use primality, and the deletion test cannot prove Goldbach. Next: 06.3, not another proof of the same conditional grammar.
