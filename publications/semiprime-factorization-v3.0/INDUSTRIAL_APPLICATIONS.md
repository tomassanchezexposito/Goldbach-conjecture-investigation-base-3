# Industrial applications and technology-transfer roadmap

All applications below are proposals supported by finite engineering experiments, not validated commercial installations.

| Application | Candidate contribution | Pilot acceptance criteria |
|---|---|---|
| Scientific computing and batch classification | Adaptive Fermat / modular search / Pollard–Brent portfolio; workload-sensitive worker count | Equivalent complete outputs; throughput, p50/p95 latency, CPU and peak RSS versus established baselines |
| Prime catalogue processing | Exact validated immutable lists, segmented or parallel validation | Acceptance/rejection agreement, preparation and query latency measured separately, memory and amortization |
| Arithmetic library quality assurance | Boundary tests, independent primality oracle, exact integer roots, sanitizer and model checks | Zero observed certificate errors; reproducible regressions; explicit inconclusive states |
| Multiprecision arithmetic | Necessary modular filters before square-root extraction | Equal position budget and same answers; root count, wall time, memory; independent products and factor certificates |
| Offline web tools | Portable WASM and local browser processing | Browser compatibility, resource limits, cancellation, certificate checking, semantic comparison under documented budgets |

## Limitations
Native and portable backends are not universally equivalent; the audit found two budget-dependent divergences in 360 constructed cases. Above 64 bits the known-pair benchmark uses probable-prime evidence, not certified primality. The audited hardware is not representative of all deployment targets. No claim is made of breaking modern RSA, accelerating arbitrary large semiprimes, or providing production security guarantees. ECM benchmarking and whole-executable refinement remain open.
