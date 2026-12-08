# Proposed LEDGER delta — Stage 06.4 checkpoint
Date: 2026-12-08. L1 experimental, inherited L2 conditional authority. Canonical ledger unchanged.

| ID | Statement | Classification | Dependencies | Commit / evidence |
|---|---|---|---|---|
| PUB064-PORT | C++20 unchanged codec compiles and replays 141 exact decodes, 15504 query checks and 90 rejects per platform on Ubuntu 24.04 x86-64 and Windows Server 2025 AMD64; historical two archives independently sieved and matched. | Computational observation | CMake, Boost, Zstd, OpenSSL, deterministic seed 6401 | 2ab4a7ad5e63241685688868096d4b2e0ff41b0d; run 48126302129, Linux and Windows jobs |
| PUB064-IND | UCI steel dataset DOI 10.24432/C52G8C (CC BY 4.0), 35040 original rows, five exact event indexes, 20000 Python and 30000 C++ query checks. Category partition exact. Serialized index totals: PRMC 6262 B, wrapped uint32 253725 B, uint32+Zstd 155413 B, bitmap 22285 B, bitmap+Zstd 4125 B, delta+Zstd 5563 B. Bitmap+Zstd smaller in all five sets. No full signal compression claim. | Computational observation | Original CSV, row IDs, W=1, B=4096, thresholds 50 kWh and 90% lagging factor (not fault labels) | f5467e3c2a8d5b789c8680616e4c376af1302053; run 48126896466 |
| PUB064-AUTH | 129 unchanged Lean declarations recompiled; real guarded authority and exact native gate accepted all five industrial event indexes, compared value by value with CSV. | Computational observation; inherits conditional theorem | Linux cgroup, explicit foreign contracts | 81ca8b9ab1794fd0526b50c733af460418f67652; run 48127235680 |
| PUB064-CALENDAR | Independent local audit: every 2018 timestamp is reproduced by slot(i)=96*floor(i/96)+((i mod 96+1) mod 96). Inverse daily rotation. Exact reconstruction of 35040 timestamps, five chronological index re-encodings and 5000 range-count checks. Chronological PRMC sizes 618,600,626,2267,2263 B (metadata excluded); source-row order not chronological. | Computational observation | Original CSV SHA256, native binary from 06.2 | Independent local audit; calendar_audit.py provided for replay |
| PUB064-WITNESS | For N=60818464996 minimum prime pair is (5,60818464991); p=2 fails by factor 2, p=3 fails by factor 11, q for p=5 has no divisor through 246613. Verified by exhaustive trial division and independent prime sieve, locally and CI. | Computational observation with exact arithmetic | Finite case only | 81ca8b9ab1794fd0526b50c733af460418f67652; run 48127235680 |
| O064-AR | Exact historical AR-SIEVE original code, task definition, environment and original output not recovered; 7.46 ms and 5646 bytes remain unreplicated. Separate published additive-sieve Lean repository is not this benchmark. | Open obligation | Recover original source or explicitly withdraw performance claim | Search of available attachments, historical archive, repository trees incl. frozen 9000, installed sieve repos and Drive |
| O064-MAC | macOS native job queued at checkpoint. | Open obligation | Actual runner and successful replay | run 48126302129 |
| O064-OS | Non-Linux authority containment and deployment not demonstrated; portable native CLI is not authorization. | Open obligation | Platform-specific resource policy and validation | Linux authority remains reference |

Initial industrial job incorrectly passed shell status because tee masked a failed cadence assertion. No telemetry artifact in initial Linux ZIP. Corrected separate workflow uses pipefail and requires nonempty JSON. All subsequent corrected telemetry and authority runs passed. Source contains all 35040 unique timestamps but daily midnight appears last (365 backwards steps); exact original order preserved. Baseline sizes exclude shared timestamp sidecar (595680 B) and other columns; metadata for chronological transform not included. No diagnosis or production deployment claim.

SHA-256 artifacts:
- Linux native: a030395b288752fc01ca7e0d5f6df447f98e7ff760a6d7e61c0f04178db62713.
- Windows native: e156600833e3d2c890bc77a0e46c80f6516d1e592982458bb8cacd9c18a3785a.
- Corrected telemetry: ab3a14a9807a9a4c497cba221de618be06cbcdc2d978a6d79b42c812819ad00d.
- Authority: fd71c3eb7ac05cdab0c484bc5a17ca9afa71e928df0afefb492f9279141689f4.
- Original UCI ZIP: d82d28b33780ff1582507fcf08ae764ff648af459d58234370c551e62aadeaef; CSV: 9b1cee6f9cb9cd9df2b95814ca90a9a2ff15b7f5f1fba0fae3c643e82072eacc.

Decision: partially complete. Do not treat 06.4 as closed while original AR-SIEVE benchmark provenance and macOS replay/non-Linux authority scope remain unresolved. No automatic merge or release. O78.1 remains open: codec applications and finite witnesses do not resolve Goldbach; deletion of prime data leaves the codec logic unchanged.
