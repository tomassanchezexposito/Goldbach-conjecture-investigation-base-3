# Proposed LEDGER delta — Stage 06.4 consolidation
Date: 2026-12-08. Scope L1 computational and L0 arithmetic; inherited conditional Lean authority. Canonical ledger unchanged.

| ID | Statement | Classification | Dependencies | Commit / evidence |
|---|---|---|---|---|
| PUB064-PORT-FINAL | Native PRMC exact replay on Ubuntu 24.04, Windows Server 2025 and macOS 15 Intel: 141 decodes, 15504 query checks and 90 rejects per platform; exact historical fixture bytes. | Computational observation | C++20, Boost, Zstd, OpenSSL, seed 6401; x86-64/AMD64 only | 48126302129 Linux/Windows; 48143391010 macOS Intel at 4f17d784463430015ea40d7023b89d67a1d4835a |
| PUB064B-AR | Reconstructed AR-SIEVE v2; 1080 complete pair lists, 249 tiny-window cases, 20 family minimum witnesses, 5004 primality vectors, 1009 cube checks; four arithmetic Lean declarations verified, no sorryAx. | Computational observation and kernel-checked arithmetic (separate claims) | Prior delta 064bis; not a recovered original program | 126a45e96211f140005c56a76e7bc83f8737470b; 48140879236 |
| PUB064B-PERF | Median minimum-witness timings: reconstructed cold setup 0.556411 ms, direct MR 0.0034675 ms. No speed advantage for reconstruction on this family. | Computational observation | Fixed-order preliminary repeats, same runner; not historical replication | 48140879236 |
| PUB064-WINJOB | Six directed Windows Job Object tests passed: normal, explicit child invalid, closed-pipe timeout, denied aggregate allocation, surviving descendant, denied process creation. Atomic job assignment, configured 128 MiB commit policy in probe. PeakJobMemoryUsed 187588608 bytes exceeds configured limit in allocation denial probe; not a verified hard peak bound or RSS benchmark. | Computational observation | Trusted commands, Windows Server 2025, no breakaway, discard output on nonzero | d1caa9331d57672e1d63ae646e871a7671465def; 48143260466 |
| PUB064-LINUX-REG | Existing Linux guard regression passes after platform strategy extraction. | Computational observation | unchanged formalization, default Linux profile | 6321e5252aebfef8dab99135a0d5fc1598b43ebc; 48144252797 linux-regression job |
| O064-WINAUTH | Candidate Windows snapshot/output worker and Win32 helper port plus unchanged Lean core. Full real authority CI not finished at checkpoint; no acceptance claim, worker must be launched by trusted job supervisor. | Open obligation | 11eb6e049ac681f32e35098a6a9914a0b49012dc | 48143849886 |
| O064-MACAUTH | Candidate Darwin CPU/file/process-group wall controls and sampled total RSS; no hard aggregate memory cap. Real Lean replay unfinished at checkpoint. | Open obligation | 6321e5252aebfef8dab99135a0d5fc1598b43ebc; experimental opt-in only | 48144252797 mac-authority job |
| O064-AR-PROVENANCE | Original historical code unavailable; 7.46 ms and 5646 bytes not reproduced. Withdraw from validated performance claims, retain history. | Open provenance obligation; replacement experiment available | 064bis delta | no further search without new evidence |

Artifact SHA-256:
- macOS native: f70e32da138ea8b4423fbb43e05d6b56ca6b5e9a45745840c577a9269f6af52e
- Windows job: 19d9baae4640c1758d47337234727273be701d785458c9c44ce590a652cfbeb1
- Linux regression: 10b45059744c21910e73c0c9fe59ec032fbd1f4f837378b75737a4fc88462b35
- AR-SIEVE replay: 75e61da52d8a8b53389287f3420db62c4ba4c5984ba1bad3159fc46d3db08e23
- AR-SIEVE Lean: 6bb611a41eb12a56bc12f3856d54b471217447ef1819f6831dfbdcfcf5c6e7eb

Decision: native compatibility and AR reconstruction checkpoints closed in tested scope. Strict production authority remains Linux cgroup v2; do not advertise cross-platform production authority or hard Darwin memory enforcement. Entire 06.4 cannot be marked closed under original strict criteria without further evidence, or explicit adoption of narrower release scope. No merge or release. O78.1/Goldbach unchanged. First missing implementation task: actual completed cross-platform authority replays and resource guarantees; do not repeat historical source searches or arithmetic proofs.