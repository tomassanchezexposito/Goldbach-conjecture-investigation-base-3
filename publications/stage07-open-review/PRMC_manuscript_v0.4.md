# Reversible Modular Coordinates and Reflected Integer Sets: A Reproducible Codec with a Conditional Lean Reference

Tomás Sánchez Expósito — Independent researcher, 9 December 2026  
Stage 07.4 open-review research preprint (v0.4); not a submitted or accepted manuscript. Evidence snapshot: `6fb7665d300b1e6ec9217ac385d5e5e9bbbed11c`.

## Abstract
A modular wheel may be used not only to skip composite candidates but also to encode ordered integer sets by reversible coordinates. We describe PRMC v1, a research archive format combining a periodic coordinate map, explicit exceptions, block-local bitmap or delta representations, and integrity checks. The same representation accommodates lower members of fixed-sum pairs without implying primality. We report previously executed, controlled comparisons with native CRoaring and SDSL Elias–Fano, distinguishing exact sequence reconstruction from cryptographic integrity and from conditional formal acceptance. In the historical two-million-prime workload, a matched projected PRMC archive occupies 716,892 bytes, compared with 779,142 and 1,142,547 bytes for the corresponding wrapped baselines. A newly implemented, independently mapped wheel-bitmap plus Zstandard size control, including metadata, exceptions and two SHA-256 digests, occupies 709,338 bytes and reconstructs the exact same prime set. This is smaller than the PRMC archive; no compression advantage beyond wheel plus Zstandard is established. On a real industrial event-index workload, both bitmap plus Zstandard and delta plus Zstandard outperform PRMC. A reconstructed reflected search is slower than a direct bounded primality-test baseline on its specified first-witness task. The study therefore reports a bounded engineering contribution rather than universal compression, search-speed or Goldbach claims. The Lean reference has explicit foreign-function and operating-system assumptions; an offline signed attestation is an experiment, not a production authorization service.

**Keywords:** wheel coordinates; monotone integer sets; lossless compression; rank/select; reflected sieve; Lean; reproducibility.

**AI disclosure:** OpenAI ChatGPT, Codex and Claude assisted research, code, editorial drafting and review. The author must critically verify the manuscript and confirm the disclosure before submission. No human peer review is claimed.

## 1. Motivation and related work
A coordinate change is useful if it preserves the object and makes a specified operation less costly. The odd progression $3+2a$ provides a simple example. An odd prime $r=3+2a$ has its square at index $(r^2-3)/2$; subsequent odd multiples advance by $r$ in index space. This is a square-start Eratosthenes sieve in different coordinates, not an invention of sieving. Wheel factorization and segmented sieving are established techniques [1]. Monotone sequence compression, including Elias–Fano and quasi-succinct indices [2], and block-adaptive bitmap indexes such as Roaring [3], are direct antecedents. Zstandard provides a general-purpose lossless compression component [4]. The candidate contribution is the particular combination, archive contract, conditional reference, and explicitly matched measurements, not a novelty claim about any primitive. A comprehensive priority review remains pending.

This article is a computational companion to the author's earlier three-case and exact reflected-sieve work [5]. It does not duplicate its analytical claims. For even $N$, the identity $N-2p=2q-N=q-p$ merely restates $p+q=N$. If $p=3+2a$ and $q=3+2b$, then $a+b=N/2-3$. A prime plus one is not a two-prime representation. Strong Goldbach remains open; its published finite verification through $4\cdot10^{18}$ [6] is not a universal proof.

## 2. Representation and reconstruction
Let the input be a strictly increasing set of distinct integers in $[0,2^{256}-1]$. In pair mode, store only the lower member $p$ of $(p,N-p)$ with $2p<N$ and the same unsigned bound on $N$. Fix an integer wheel $1\le W\le30030$. Define an ordered residue list $R$ by $\gcd(r,W)=1$, and in pair mode also by $\gcd(N-r,W)=1$, for $0\le r<W$. Require $t=|R|>0$ (the identity wheel $W=1$ is available). For a regular input write $x=Wk+R[j]$, with $0\le j<t$, and store $u=tk+j$. Reconstruction is
$$x=W\lfloor u/t\rfloor+R[u\bmod t].$$
These are inverse maps by Euclidean division and uniqueness of the residue index. Nonregular elements are encoded separately as exceptions; they are not discarded. Ordered reconstruction merges the disjoint regular and exception sets. The identity itself does not prove a new statement about primes and holds with arbitrary admissible sets.

For block size $1\le B\le2^{20}$, the block key and offset are respectively $\lfloor u/B\rfloor$ and $u\bmod B$. Empty blocks are omitted. Each block chooses a bitmap or increasing-offset deltas, either raw or Zstandard-compressed, by encoded payload and length-field cost. The wire format uses canonical unsigned LEB128, a directory, bounds on lengths and counts, and two SHA-256 digests (archive bytes and canonical decoded content). The detailed contract is [7]. It preserves sets, not arbitrary order or multiplicity. Membership, rank (strictly below a value), and zero-based select refer to stored members; pair queries reconstruct complements. The archive is opened from resident compressed bytes, not a disk-backed random-access service. Opening hashes the stream; full verification checks all blocks and recomputes the decoded digest.

## 3. Evaluation protocol
The primary comparison is the corrected Stage 06.3 run [8]. It uses identical unsigned 32-bit sets or lower pair members, real serialized wrappers including metadata and two hashes, one pinned CPU per runner, three fresh-process repeats per configuration, and randomized execution order. Historical datasets are compared at both W=1 and W=30030; synthetic sets use W=1. The prime workload consists of the first 2,000,000 primes greater than 7 (11 through 32,452,919), verified against an independent Eratosthenes sieve. The shifted workload is a random sample from a shifted interval, not a translated prime sequence. The native baselines are CRoaring 0.2.66 and SDSL 2.1.1, not claimed to be their latest versions. FastPFor was not tested in this corrected matrix. They anchor the first projected coordinate. The 42 configurations generated 126 build/access pairs and 258,048 exact membership/rank/select checks; an untimed full sequence comparison against the input followed measured access in every worker. Baseline readers consume trusted self-produced files. The PRMC implementation supports wider arithmetic; this comparison does not establish a 256-bit competitor result. Timings include timer overhead and are not pooled across processor models. Each build/access pair used 512 positive membership queries, 512 negative membership queries, 512 rank queries and 512 select queries (126 × 2,048 = 258,048); negative queries used the first missing integer after sampled members, not uniform sampling of absent values. The recorded seed was 63026. Build time includes serialization and hashing but excludes dataset generation, query preparation and output-file writing; verified open includes reading the input file. PRMC uses exact 256-bit arithmetic, unlike the narrower baseline arithmetic. See the protocol in `docs/publication-stage063-protocol.md`.

The initial high-water RSS measurement using getrusage was invalid because inherited pre-exec high water could mask the worker's own peak. The corrected run reads Linux VmHWM from procfs. It is process RSS, not an aggregate cgroup bound. Historical measurements are preserved, not pooled into the primary sample.

## 4. Results and negative controls
The original matched timings and sizes below are inherited computational observations from the cited runs. Stage 07.3 independently recomputed the medians of all 126 raw records and separately executed the size-only controls reported below. No new matched timing or platform benchmark is claimed.

| Dataset, W=30030 | PRMC (B) | CRoaring (B) | SDSL EF (B) |
|---|---:|---:|---:|
| Historical 2M primes | 716,892 | 779,142 | 1,142,547 |
| 3,458 lower pair members | 1,880 | 7,060 | 2,704 |

Among the original three native formats, PRMC was smallest on three of five tested datasets; CRoaring won the clustered case and Elias–Fano the uniform case. This ranking does not extend to additional Zstandard controls. The earlier global prototype (709,274 bytes for the historical two-million-prime experiment, a reported 52.23% reduction against the historical wheel-210 delta baseline) is a different experiment and must not be conflated with the self-contained archive or treated as a general lower bound.

| 2M primes, corrected AMD EPYC runner | Eager PRMC | CRoaring | SDSL EF |
|---|---:|---:|---:|
| Build (ms) | 611.776 | 291.797 | 296.484 |
| Build VmHWM (KiB) | 82,256 | 33,172 | 33,132 |
| RSS at verified open (KiB) | 18,360 | 10,992 | 11,772 |
| Positive membership (ns) | 573.156 | 181.135 | 296.672 |
| Negative membership (ns) | 120.287 | 102.195 | 97.7246 |
| Verified open (ms) | 311.645 | 299.276 | 322.097 |
| Scan (ms) | 6.81327 | 12.8275 | 43.3248 |
| Rank (ns) | 590.146 | 1316.98 | 326.297 |
| Select (ns) | 298.902 | 1392.1 | 254.277 |
| Access VmHWM (KiB) | 18,488 | 11,128 | 13,816 |

Times are medians of three run averages (queries) or three run values. Scan computes a checksum, not textual materialization. Eager PRMC has 3.16 times the positive-membership latency, 2.10 times the build time and 1.66 times the access VmHWM of CRoaring in this matrix. A lazy-one-block PRMC configuration recorded 10,796 KiB access VmHWM, but positive membership, rank and select took 112,968, 113,884 and 227,475 ns respectively (about 197, 193 and 761 times eager PRMC; negative membership 198.178 ns). This is a memory/latency trade-off, not an unqualified memory improvement. No one method dominates the reported measurements. These access timings must not be confused with formal authorization. A separate Linux authority experiment used 12 fresh kernel-limited cgroups; for the two-million-prime archive the recorded medians of two observations were 0.949 s for native reconstruction and materialized output, 27.789 s for the Lean guard, and 28.691 s for the gate. The corresponding live kernel memory.peak values were 240.89, 1145.62 and 1147.66 MiB. The inconsistent systemd end summaries are not used as peak measurements (run 48121061256).

### 4.1 Independent size-only controls (Stage 07.3)

The external AI referee reported 709,213 bytes for a W=30030 bitmap compressed with Zstandard, but its submitted executable annex does not contain that compressor or an entropy calculation. We independently constructed the wheel by gcd enumeration, mapped input values, stored exceptional members (11 and 13), encoded a packed bitmap with a coordinate origin, and used Zstandard CLI 1.5.7 at levels 3 and 19. The self-contained control includes a 48-byte little-endian header, raw uint32 exceptions and two 32-byte SHA-256 digests; decoding reconstructs all values and verifies both digests. The best observed control on the prime set is 709,338 B (709,218 B compressed payload), 7,554 B smaller than PRMC. The earlier 52.23% comparison describes a separate prototype against its historical delta baseline only. It is not evidence of an incremental PRMC compression contribution.

| Dataset | PRMC archive (B) | Best tested wheel bitmap + Zstd (B) | uint32 + Zstd (B) | uint32 gaps + Zstd (B) |
|---|---:|---:|---:|---:|
| primes2m | 716,892 | 709,338 (W=30030, level 3) | 2,226,497 | 1,161,269 |
| pairs | 1,880 | 1,897 (W=30030, level 3) | 7,176 | 3,623 |
| clustered | 5,252 | 394 (W=1, level 19) | 151,632 | 193 |
| uniform | 286,390 | 284,046 (W=1, level 19) | 459,523 | 300,476 |
| shifted | 199,295 | 215,494 (W=1, level 19) | 309,939 | 217,417 |

For the uint32 and gap controls the displayed size includes a 76-byte framing allowance (magic, count and two digests); the compressed streams and exact decoded values were checked, but those two wrappers were not materialised. They are size estimates, not measured query-ready files. All wheel-bitmap wrappers were materialised in memory and verified. Neither the global bitmap nor the delta stream supplies PRMC's block directory, rank/select interface or Lean authority. Thus the size comparisons isolate representation cost, not equivalent end-to-end random-access latency. In the pair workload PRMC is slightly smaller than this particular bitmap control; the clustered and uniform workloads have smaller size-only controls. The five workloads and two compression levels were fixed here; no optimality claim is made. The replay script and JSON record accompany this revision. A future benchmark must compare query-ready competitors using independently implemented wheels, equivalent trust/metadata, compressed baselines and all operations. The present stage does not claim that such a timing benchmark was run.

An industrial extension [9] used the 35,040-row UCI Steel Industry Energy Consumption dataset [10], deriving five sets of row indices for three load categories, Usage_kWh >= 50, and Lagging_Current_Power_Factor < 90. Across those sets the recorded sizes were 253,725 bytes (wrapped uint32), 6,262 (PRMC), 4,125 (bitmap + Zstandard), 5,563 (delta + Zstandard), 155,413 (uint32 + Zstandard), and 22,285 (uncompressed bitmap). Stage 07.3 verified the baseline byte counts against the archived files. PRMC does not win this comparison. These are event indexes, not compression of continuous sensor values.

AR-SIEVE v2 is a reconstruction, not the unavailable original timed executable [9,11]. Its explicit policy starts with 256 odd indices per window, doubles to at most 16,384, filters to the cube-root cutoff, retains exceptions, and uses a deterministic bounded seven-base Miller–Rabin test in uint64. Exact trial division served as an independent test oracle. The reported tests cover 20 family first-witness cases and 1,080 complete pair-list cases. For the matched first-witness task, the reconstruction's median was 0.556411 ms, versus 0.0034675 ms for direct bounded MR. The earlier 7.46 ms / 5,646 B claim was not replicated and is not a result of this experiment. Search can exhaust all candidate indices. No universal sublinear bound or guaranteed prime-pair existence follows.

## 5. Formal reference and trust boundary
The verified arithmetic reference addresses coordinates, exceptions, block reconstruction and fixed-sum reconstruction. The grammar/Reach and foreign-interface results apply under their stated conditions, not as a proof of universal equivalence to Python, C++, Zstandard, SHA-256 or operating systems. Stage 06.4 records 129 distinct audited Lean declarations in its integrated PRMC regression; the separate mathematical run contains 99 audits (98 theorems and one definition), and the combined check-axioms.py script expects 112 (99 mathematical + 13 PrimeCodecCore). These are different, overlapping scopes, not additive totals. No Lean compilation was executed in Stage 07.3. Native replay on three x86-64 configurations yielded 423 exact decodes, 46,512 queries and 270 invalid-file rejections [9]. Those are finite observations. Stage 06.5 records four real accepted and four denial cases under the checked Linux cgroup wrapper [12]; inspection of the complete archived real_api.json in Stage 07.3 confirms these eight recorded outcomes (not a fresh execution). The historical large replay used 2,003,458 members across the two archives. The supported reference authority is Linux only, with trusted operator paths/commands, an explicit 16 MiB authority input profile and foreign-function assumptions. The wire size limit of 1 GiB is distinct.

An offline signed exchange binds a request digest, status, mode, fixed sum, count and canonical stream digest using a 174-byte response (110-byte body and 64-byte Ed25519 signature) [9,13]. In the historical two-million-prime exchange, serialized response bytes fell from 17,246,046 to 174; request plus response fell from 17,962,982 to 717,110. This is not a network throughput measurement. Equality of digests does not logically prove equality of arbitrary sequences. Assurance requires a trusted honest backend, authentic public key, collision resistance, signature security and immutable input/output handling. The full local Windows and macOS authorities each passed five controlled cases but failed the large archive: Windows exhausted the configured 8 GiB commit budget, and macOS exceeded its time budget and failed the cleanup wait. The tested Darwin RLIMIT_AS configurations were rejected. Apple Silicon was not validated. A request contains a nonce and the signed response binds its digest, but no timestamp, expiry or used-nonce registry is enforced: replay of a response to the same request remains possible. Key management, replay/expiry policy, hostile paths, aggregate client resource limits and concurrency quotas remain open. No production service is claimed.

## 6. Reproduction and availability

The evidence snapshot is `6fb7665d300b1e6ec9217ac385d5e5e9bbbed11c`; the matched primary matrix is separately identified by source commit `f3af4469f36190ff7568489d99ce6eaa6836d084` and run 48121850981. Readers should inspect the pinned protocol, corrected matrix and archived logs before attempting to reproduce timing. Use the same input sets, wheel, block/cache configuration and competitor versions; compare full decoded sequences as well as query answers. A byte-exact compressed archive may depend on the Zstandard version, whereas its canonical decoded digest must match.

For authorized reviewers with access to the relevant source dependencies, the recorded Linux reproduction environment is Ubuntu 24.04, Python 3, C/C++20, libboost-dev, libssl-dev, libzstd-dev, Lean 4.36.0 and Mathlib commit `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. In the pinned Mathlib checkout the workflow obtains the cache using `lake exe cache get`; from the candidate root the recorded entrypoints are:

```bash
bash tools/replay_native_authority_062.sh /absolute/mathlib /absolute/output
bash tools/replay_real_api_065.sh /absolute/mathlib /absolute/output
```

These entrypoints require the preconfigured, non-root Linux cgroup v2/systemd privilege envelope and trusted operator commands and paths. They are references to the prior verified workflow, not a newly executed build or a claim that the 26 licensed files alone form a runnable distribution. The complete reference bundle has withheld sources, and the direct dependency inventory is not a complete transitive SBOM. Do not execute arbitrary authority commands or redistribute SDSL-linked comparative binaries under an Apache-only grant. Consult the exact license scope and applicable dependency terms. The original industrial dataset is separately obtainable from UCI under CC BY 4.0; this paper does not bundle it.

Selected evidence trace (all inherited):

| Scope | Run | Archived SHA-256 if recorded here |
|---|---|---|
| Corrected matched matrix | 48121850981 | 72ae24877d2990a5c34b7c4c72064fdb8cad6de1484c2de056d090811124deb6 |
| Authority benchmark | 48121061256 | 6f8e86f5b2e8c8c02a53bd1857779515fa202a900c5e5b026cc635a9acce2a57 |
| Integrated Linux regression | 48152676679 | See source_identity_064_final.json |
| Native portability | 48126302129, 48145670517 | See Stage 06.4 record |
| Reconstructed AR-SIEVE | 48140879236 | See Stage 06.4 record |
| Industrial indexes | 48126896466, 48127235680 | See Stage 06.4 record |
| Compact exchange | 48160812632 | See source_identity_064_final.json |
| Real API | 48168541763 | a2f8796a46c2b61afc18b439ad05052fea33b092cd496be6313539843ea63623 |
| Scoped license audit | 48248114112 | c75cc5ba89f5860b4e225aed7af214f7b3cc9164ebdce5a9ff88c1609f591a85 |

GitHub Actions run identifiers refer to `https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/` followed by the identifier. These recorded artifact digests identify archived evidence; they do not prove scientific correctness or imply that the artifacts remain available. Durable evidence deposit is an open publication obligation.

## 7. Limitations, evidence and conclusion
The codec's correctness survives deletion of prime witnesses because it preserves arbitrary supplied sets. Such a deletion can destroy every prime pair for a fixed target in an enlarged model, so codec correctness cannot close the Goldbach parity barrier. The first missing mathematical obligation in the companion project remains O78.1: every even $N\ge4$ with $N-1$ and $N/2$ composite has a distinct genuine-prime pair. No new theorem or independent referee verdict is asserted here.

The bounded evidence supports a reversible representation and concrete tradeoffs; it does not support universal performance superiority or a compression contribution beyond the independent wheel-bitmap control. The external AI review prompted these corrections but does not substitute for a human referee. Independent reviewers should reproduce the corrected matrix and inspect the formal trust assumptions. The article does not require bundling third-party code or data. The exact original-source subset granted Apache-2.0 comprises 26 Git blobs; 21 reviewed paths are withheld. The complete reference authority and reproducibility bundle are not yet cleared for redistribution. The source-only candidate is not a release. Cite the pinned evidence snapshot, not an unissued DOI.

**AI disclosure (for author confirmation):** OpenAI ChatGPT, Codex and an external Claude AI review assisted research organization, mathematical and computational exploration, editorial drafting, code and audit support; the author must review the final manuscript, verify its claims and take responsibility before submission. No human peer-review acceptance is asserted. Disclose overlap with earlier mathematical preprints and the book; do not assume any publisher permissions. Funding and competing-interest statements require author confirmation.

## Invitation to independent review and improvement

Readers, mathematicians, software developers and other researchers are invited to critically review, reproduce, challenge and improve this work. Independent human review and fresh Lean, native-platform and query-ready benchmark verification remain open; they are community research tasks, not completed certifications. Please report the version or commit, exact claim, assumptions, environment, commands, results and any counterexample or negative result via the repository issues or a proposed pull request: https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/issues. Contributions will be assessed on their evidence, with attribution by agreement. This invitation does not enlarge any existing licence or authorise redistribution of withheld material. Neither conjecture is claimed proved.

## References and evidence
1. Pritchard-style wheel factorization and segmented sieve, primesieve algorithm notes: https://github.com/kimwalisch/primesieve/blob/master/doc/ALGORITHMS.md .
2. S. Vigna, Quasi-succinct indices, WSDM 2013, 83–92, https://doi.org/10.1145/2433396.2433409 .
3. S. Chambi, D. Lemire, O. Kaser, R. Godin, Better bitmap performance with Roaring bitmaps, Software: Practice and Experience 46 (2016), https://doi.org/10.1002/spe.2325 .
4. Zstandard format, RFC 8878, https://www.rfc-editor.org/rfc/rfc8878.html .
5. Sánchez Expósito, The Sánchez Conjecture, v1.3 (historical snapshot; revised v1.4 accompanies Stage 07.3), `publications/2026-12-01-sanchez-v1.3/manuscript.md`, GitHub research preprint; no SSRN posting inferred.
6. T. Oliveira e Silva, S. Herzog, S. Pardi, Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18, Math. Comp. 83 (2014), https://doi.org/10.1090/S0025-5718-2013-02787-1 .
7. `src/prmc/FORMAT.md`, PRMC v1 contract at the pinned snapshot.
8. `docs/LEDGER_DELTA_PROPOSED_063.md`, corrected CI run [48121850981](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/48121850981), archive SHA-256 72ae24877d2990a5c34b7c4c72064fdb8cad6de1484c2de056d090811124deb6; authority run 48121061256.
9. `docs/LEDGER_DELTA_PROPOSED_064_FINAL.md`; native runs 48126302129/48145670517, industrial 48126896466/48127235680, AR 48140879236, compact 48160812632.
10. Sathishkumar V E, Changsun Shin, and Yongyun Cho (2021; deposited 13 August 2023). Steel Industry Energy Consumption [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C52G8C ; CC BY 4.0. Transformed into five row-index sets as described above; raw dataset not included.
11. `src/ar_sieve/README.md`; `docs/PUBLICATION_066.md` claim map.
12. `docs/LEDGER_DELTA_PROPOSED_065_FINAL.md`, real API run 48168541763; artifact SHA-256 a2f8796a46c2b61afc18b439ad05052fea33b092cd496be6313539843ea63623.
13. RFC 8032, https://www.rfc-editor.org/rfc/rfc8032.html ; `docs/publication-stage064compact.md`.
14. `LICENSE_SCOPE.json`, `NOTICE.md`, `docs/LEDGER_DELTA_PROPOSED_066.md`, and scoped-license CI 48248114112.

All evidence paths refer to the pinned evidence snapshot identified above unless a distinct commit is explicitly provided. This December editorial version is aligned with the revised Spanish and English book manuscripts; the book itself is not part of this software license or repository distribution. CI artifacts may expire; independent durable evidence deposit remains a release obligation. Submission metadata and author declarations remain subject to author confirmation.

## Appendix A. Complete inherited matched medians

All 42 configurations, three fresh processes each. The columns retain the recorded units. The raw.csv and summary.csv records are from run 48121850981; Stage 07.3 verified every displayed median against raw.csv (rounding tolerance 5e-6). No timings were rerun.

| dataset | W | method | cache | bytes | build_ms | build_hwm_kib | verified_open_ms | open_rss_kib | access_hwm_kib | scan_ms | positive_ns | negative_ns | rank_ns | select_ns |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| clustered | 1 | ef | 0 | 255939 | 31.5209 | 11816 | 33.5704 | 9804 | 10184 | 3.95447 | 339.066 | 122.627 | 126.051 | 96.8945 |
| clustered | 1 | prmc | -1 | 5252 | 62.8824 | 16640 | 36.6747 | 10436 | 10564 | 0.68874 | 373.246 | 212.908 | 198.852 | 177.141 |
| clustered | 1 | prmc | 1 | 5252 | 61.685 | 16604 | 36.0867 | 9600 | 9728 | 6.21052 | 26235.8 | 26349.9 | 26619.0 | 26456.6 |
| clustered | 1 | prmc | 32 | 5252 | 62.9687 | 16624 | 36.2808 | 9792 | 9920 | 5.97077 | 21327.2 | 20820.0 | 21731.2 | 20837.9 |
| clustered | 1 | python | 1 | 5252 | 285.620632 | 22456 | 275.907398 | 21708 | 21768 | 178.644481 | 562553.94140625 | 565543.8046875 | 568445.884765625 | 569742.849609375 |
| clustered | 1 | roaring | 0 | 2998 | 30.5955 | 11760 | 30.4309 | 9336 | 9472 | 1.12747 | 76.1445 | 75.4453 | 250.822 | 438.834 |
| pairs | 1 | ef | 0 | 4428 | 1.61241 | 9480 | 1.61872 | 9360 | 9492 | 0.089865 | 85.6328 | 85.4434 | 90.0332 | 76.3887 |
| pairs | 1 | prmc | -1 | 3678 | 2.59544 | 9908 | 1.74416 | 9732 | 9860 | 0.012489 | 181.479 | 181.645 | 176.779 | 109.16 |
| pairs | 1 | prmc | 1 | 3678 | 2.63358 | 9880 | 1.75126 | 9684 | 9812 | 0.139851 | 19887.5 | 20878.1 | 20047.0 | 19390.1 |
| pairs | 1 | prmc | 32 | 3678 | 2.545 | 9868 | 1.68067 | 9768 | 9896 | 0.012589 | 198.139 | 197.807 | 195.324 | 124.252 |
| pairs | 1 | python | 1 | 3678 | 5.82145 | 21336 | 5.481247 | 21736 | 21804 | 3.137599 | 313176.873046875 | 328987.134765625 | 315065.349609375 | 306069.521484375 |
| pairs | 1 | roaring | 0 | 7106 | 1.52063 | 9444 | 1.47236 | 9372 | 9508 | 0.018377 | 93.8281 | 95.8418 | 100.775 | 55.6328 |
| pairs | 30030 | ef | 0 | 2704 | 3.13064 | 9608 | 3.05435 | 9420 | 9548 | 0.083416 | 113.646 | 58.8145 | 152.443 | 85.2852 |
| pairs | 30030 | prmc | -1 | 1880 | 3.76345 | 10036 | 3.18911 | 9820 | 9948 | 0.012418 | 185.117 | 63.0293 | 236.389 | 170.328 |
| pairs | 30030 | prmc | 1 | 1880 | 3.70464 | 9972 | 3.07262 | 9840 | 9968 | 0.012148 | 182.664 | 63.2441 | 235.072 | 173.121 |
| pairs | 30030 | prmc | 32 | 1880 | 3.82289 | 9972 | 3.11185 | 9844 | 9972 | 0.012218 | 182.225 | 62.0625 | 238.066 | 171.5 |
| pairs | 30030 | python | 1 | 1880 | 8.949336 | 21504 | 7.254906 | 21812 | 21816 | 1.847761 | 1288.93359375 | 385.08984375 | 2493.052734375 | 23266.298828125 |
| pairs | 30030 | roaring | 0 | 7060 | 3.06855 | 9552 | 3.0447 | 9456 | 9592 | 0.018258 | 116.984 | 54.6738 | 158.84 | 52.832 |
| primes2m | 1 | ef | 0 | 1643251 | 291.769 | 33056 | 325.499 | 12620 | 15656 | 44.2327 | 206.533 | 197.285 | 213.713 | 238.891 |
| primes2m | 1 | prmc | -1 | 1144187 | 643.811 | 83444 | 349.994 | 18680 | 18808 | 6.8261 | 437.424 | 439.66 | 461.666 | 208.264 |
| primes2m | 1 | prmc | 1 | 1144187 | 645.953 | 83404 | 345.954 | 10920 | 11048 | 60.2201 | 107763.0 | 107462.0 | 108117.0 | 108787.0 |
| primes2m | 1 | prmc | 32 | 1144187 | 641.034 | 83416 | 346.724 | 11444 | 11584 | 60.6608 | 99200.2 | 97633.1 | 98074.7 | 97111.2 |
| primes2m | 1 | python | 1 | 1144187 | 2856.92019 | 36524 | 2754.10639 | 23624 | 23828 | 1776.885114 | 2300723.0 | 2286855.919921875 | 2308261.841796875 | 2316196.396484375 |
| primes2m | 1 | roaring | 0 | 3923904 | 295.806 | 40328 | 299.643 | 17016 | 17152 | 12.6878 | 238.766 | 243.646 | 942.447 | 1110.3 |
| primes2m | 30030 | ef | 0 | 1142547 | 296.484 | 33132 | 322.097 | 11772 | 13816 | 43.3248 | 296.672 | 97.7246 | 326.297 | 254.277 |
| primes2m | 30030 | prmc | -1 | 716892 | 611.776 | 82256 | 311.645 | 18360 | 18488 | 6.81327 | 573.156 | 120.287 | 590.146 | 298.902 |
| primes2m | 30030 | prmc | 1 | 716892 | 608.932 | 82376 | 308.157 | 10668 | 10796 | 17.6624 | 112968.0 | 198.178 | 113884.0 | 227475.0 |
| primes2m | 30030 | prmc | 32 | 716892 | 613.1 | 82264 | 312.634 | 13124 | 14084 | 17.1033 | 78518.5 | 221.326 | 74860.4 | 74032.0 |
| primes2m | 30030 | python | 1 | 716892 | 2882.435703 | 36488 | 1814.831293 | 23080 | 23096 | 815.601363 | 31949.248046875 | 557.15234375 | 36272.962890625 | 119408.83984375 |
| primes2m | 30030 | roaring | 0 | 779142 | 291.797 | 33172 | 299.276 | 10992 | 11128 | 12.8275 | 181.135 | 102.195 | 1316.98 | 1392.1 |
| shifted | 1 | ef | 0 | 230939 | 40.4046 | 11796 | 42.3412 | 9736 | 10104 | 4.54055 | 115.041 | 114.357 | 122.037 | 102.572 |
| shifted | 1 | prmc | -1 | 199295 | 79.9341 | 17100 | 46.5115 | 10668 | 10796 | 0.692335 | 276.744 | 274.754 | 286.455 | 154.975 |
| shifted | 1 | prmc | 1 | 199295 | 78.3458 | 17064 | 44.7381 | 9964 | 10092 | 6.86975 | 40405.8 | 40797.0 | 40502.1 | 40175.0 |
| shifted | 1 | prmc | 32 | 199295 | 79.7661 | 17064 | 44.8555 | 10148 | 10316 | 6.88912 | 30234.4 | 32141.4 | 31947.7 | 31032.3 |
| shifted | 1 | python | 1 | 199295 | 315.863527 | 22808 | 303.013566 | 22224 | 22372 | 185.615769 | 789515.212890625 | 789919.65234375 | 780830.41796875 | 779025.537109375 |
| shifted | 1 | roaring | 0 | 401358 | 40.3085 | 12304 | 39.9359 | 10152 | 10288 | 1.05668 | 144.484 | 150.289 | 257.164 | 224.953 |
| uniform | 1 | ef | 0 | 256019 | 31.888 | 11808 | 35.8809 | 9792 | 10156 | 4.84805 | 113.396 | 110.779 | 121.725 | 98.4531 |
| uniform | 1 | prmc | -1 | 286390 | 86.3013 | 17364 | 41.6327 | 10900 | 11028 | 0.702592 | 276.572 | 280.619 | 271.857 | 161.85 |
| uniform | 1 | prmc | 1 | 286390 | 87.4791 | 17444 | 42.0828 | 10068 | 10196 | 10.9018 | 20883.9 | 20970.3 | 20778.5 | 20895.7 |
| uniform | 1 | prmc | 32 | 286390 | 87.9078 | 17408 | 41.8001 | 10136 | 10284 | 11.0431 | 18586.9 | 18334.5 | 19346.9 | 19018.1 |
| uniform | 1 | python | 1 | 286390 | 325.642884 | 23216 | 315.66371 | 22504 | 22588 | 216.453998 | 300933.162109375 | 304444.123046875 | 303035.9296875 | 303982.109375 |
| uniform | 1 | roaring | 0 | 404102 | 31.8041 | 12352 | 31.6329 | 10136 | 10272 | 1.06109 | 146.289 | 150.049 | 537.947 | 582.508 |
