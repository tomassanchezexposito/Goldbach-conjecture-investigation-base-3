# Proposed ledger delta — Stage 07.3 (append only)

Date: 2026-12-09. Level L1. Base PR #80: `16e5e693f0e4a198779757948120e10ffa9af381`. Evidence baseline: `6fb7665d300b1e6ec9217ac385d5e5e9bbbed11c`. Historical recovery commit: `d9e0ac05247f2f220423c444d30561645c747c4c`. Local candidates only; no branch or commit created. Existing IDs and statuses preserved unless explicitly qualified below. Hashes of all evidence files are in SHA256SUMS; revised artifact hashes below.

| ID | Evidence label | Statement and boundary | Dependencies |
|---|---|---|---|
| PUB073-01 | Computational observation | Exact independent sieve verifies 35,947 H targets up to 100,000; min R=2 at 16, no zero. Finite only. | evidence/checks.py, results.json |
| PUB073-02 | Computational observation | 28 size-only Zstd round-trips, wheel 30030 control 709338 B vs archived PRMC 716892 B; no general compression superiority or comparable access performance. | checks.py; original matched CI artifact; 10 wrapper sizes estimated |
| PUB073-03 | Computational observation | 126 records/42 medians and industrial bytes reproduced; API 4+4 PASS archived, no new platform execution. | checks.py; 3 CI artifacts |
| PUB073-04 | Known-theorem input; analytical consequence pending human review | K86.1 citation repaired via Salmensuu Thm 1.4; no promotion of old proof or pointwise consequence. | Sánchez v1.4 §7; DOI 10.1093/qmath/haac008 |
| PUB073-05 | Computational observation | Exact finite rough semiprime counts through 10^7, ratio 374867/664579; no asymptotic proof from experiment. | rough_semiprime_check.py, rough_semiprime.json |
| PUB073-06 | Provenance verification | 271/271 exact pinned tree blobs, 13 additional historical sources; no proof certification by hash. | repository_tree.json; recovered_source_manifest.json |
| PUB073-07 | Open obligation | O78.1 and O75.1 unchanged; G75.0 scoped no-go retained. No repeated proof attempt. | canonical LEDGER, historical sources |
| PUB073-08 | Open obligation | Fresh Lean and platform checks, query-ready benchmarks, human referee and release/publisher gates. | F-11,14–16,24 |

## Revised artifact identities (SHA-256)
- `5c2de2abc08d054a0e109827555d20d5cc3cc2ce3bb45da184b54b842d8aa6c9`  `Arquitectura_del_Infinito_ES_Stage_07_3.docx`
- `67f745e855a529f2b22a082214f8d4053834b6da0394ac4b6a6b2b383099c056`  `Architecture_of_Infinity_EN_Stage_07_3.docx`
- `517bf37cbf01227e2d2a1851f8c80b4fddba9b394968c785c3e1152cc737699e`  `PRMC_manuscript_v0.3.md`
- `0774acc5f16374e46791be8bb3e1dc14de3f7297caddca9ad581e0c872900b2d`  `Sanchez_Conjecture_v1.4.md`
