# Reversible Modular Coordinates and Reflected Integer Sets: A Reproducible Codec with a Conditional Lean Reference

Tomás Sánchez Expósito — editorial candidate, 9 December 2026  
Stage 07.2 consolidated editorial candidate for author and referee review; not a submitted or accepted manuscript. Evidence snapshot: `6fb7665d300b1e6ec9217ac385d5e5e9bbbed11c`.

## Abstract
A modular wheel may be used not only to skip composite candidates but also to encode ordered integer sets by reversible coordinates. We describe PRMC v1, a research archive format combining a periodic coordinate map, explicit exceptions, block-local bitmap or delta representations, and integrity checks. The same representation accommodates lower members of fixed-sum pairs without implying primality. We report previously executed, controlled comparisons with native CRoaring and SDSL Elias–Fano, distinguishing exact sequence reconstruction from cryptographic integrity and from conditional formal acceptance. In the historical two-million-prime workload, a matched projected PRMC archive occupies 716,892 bytes, compared with 779,142 and 1,142,547 bytes for the corresponding wrapped baselines. On a real industrial event-index workload, bitmap plus Zstandard outperforms PRMC. A reconstructed reflected search is slower than a direct bounded primality-test baseline on its specified first-witness task. The study therefore reports a bounded engineering contribution rather than universal compression, search-speed or Goldbach claims. The Lean reference has explicit foreign-function and operating-system assumptions; an offline signed attestation is an experiment, not a production authorization service.

**Keywords:** wheel coordinates; monotone integer sets; lossless compression; rank/select; reflected sieve; Lean; reproducibility.

## 1. Motivation and related work
A coordinate change is useful if it preserves the object and makes a specified operation less costly. The odd progression $3+2a$ provides a simple example. An odd prime $r=3+2a$ has its square at index $(r^2-3)/2$; subsequent odd multiples advance by $r$ in index space. This is a square-start Eratosthenes sieve in different coordinates, not an invention of sieving. Wheel factorization and segmented sieving are established techniques [1]. Monotone sequence compression, including Elias–Fano and quasi-succinct indices [2], and block-adaptive bitmap indexes such as Roaring [3], are direct antecedents. Zstandard provides a general-purpose lossless compression component [4]. The candidate contribution is the particular combination, archive contract, conditional reference, and explicitly matched measurements, not a novelty claim about any primitive. A comprehensive priority review remains pending.

This article is a computational companion to the author's earlier three-case and exact reflected-sieve work [5]. It does not duplicate its analytical claims. For even $N$, the identity $N-2p=2q-N=q-p$ merely restates $p+q=N$. If $p=3+2a$ and $q=3+2b$, then $a+b=N/2-3$. A prime plus one is not a two-prime representation. Strong Goldbach remains open; its published finite verification through $4\cdot10^{18}$ [6] is not a universal proof.

## 2. Representation and reconstruction
Let the input be a strictly increasing set of distinct integers in $[0,2^{256}-1]$. In pair mode, store only the lower member $p$ of $(p,N-p)$ with $2p<N$ and the same unsigned bound on $N$. Fix an integer wheel $1\le W\le30030$. Define an ordered residue list $R$ by $\gcd(r,W)=1$, and in pair mode also by $\gcd(N-r,W)=1$, for $0\le r<W$. Require $t=|R|>0$ (the identity wheel $W=1$ is available). For a regular input write $x=Wk+R[j]$, with $0\le j<t$, and store $u=tk+j$. Reconstruction is
$$x=W\lfloor u/t\rfloor+R[u\bmod t].$$
These are inverse maps by Euclidean division and uniqueness of the residue index. Nonregular elements are encoded separately as exceptions; they are not discarded. Ordered reconstruction merges the disjoint regular and exception sets. The identity itself does not prove a new statement about primes and holds with arbitrary admissible sets.

For block size $1\le B\le2^{20}$, the block key and offset are respectively $\lfloor u/B\rfloor$ and $u\bmod B$. Empty blocks are omitted. Each block chooses a bitmap or increasing-offset deltas, either raw or Zstandard-compressed, by encoded payload and length-field cost. The wire format uses canonical unsigned LEB128, a directory, bounds on lengths and counts, and two SHA-256 digests (archive bytes and canonical decoded content). The detailed contract is [7]. It preserves sets, not arbitrary order or multiplicity. Membership, rank (strictly below a value), and zero-based select refer to stored members; pair queries reconstruct complements. The archive is opened from resident compressed bytes, not a disk-backed random-access service. Opening hashes the stream; full verification checks all blocks and recomputes the decoded digest.

## 3. Evaluation protocol
The primary comparison is the corrected Stage 06.3 run [8]. It uses identical unsigned 32-bit sets or lower pair members, real serialized wrappers including metadata and two hashes, one pinned CPU per runner, three fresh-process repeats per configuration, and randomized execution order. Historical datasets are compared at both W=1 and W=30030; synthetic sets use W=1. The native baselines are CRoaring 0.2.66 and SDSL 2.1.1, not claimed to be their latest versions. FastPFor was not tested in this corrected matrix. They anchor the first projected coordinate. The 42 configurations generated 126 build/access pairs and 258,048 exact membership/rank/select checks; an untimed full sequence comparison against the input followed measured access in every worker. Baseline readers consume trusted self-produced files. The PRMC implementation supports wider arithmetic; this comparison does not establish a 256-bit competitor result. Timings include timer overhead and are not pooled across processor models. Each build/access pair used 512 positive membership queries, 512 negative membership queries, 512 rank queries and 512 select queries (126 × 2,048 = 258,048); negative queries used the first missing integer after sampled members, not uniform sampling of absent values. The recorded seed was 63026. Build time includes serialization and hashing but excludes dataset generation, query preparation and output-file writing; verified open includes reading the input file. PRMC uses exact 256-bit arithmetic, unlike the narrower baseline arithmetic. See the protocol in `docs/publication-stage063-protocol.md`.

The initial high-water RSS measurement using getrusage was invalid because inherited pre-exec high water could mask the worker's own peak. The corrected run reads Linux VmHWM from procfs. It is process RSS, not an aggregate cgroup bound. Historical measurements are preserved, not pooled into the primary sample.

## 4. Results and negative controls
All figures below are inherited computational observations from the cited runs, not newly executed experiments.

| Dataset, W=30030 | PRMC (B) | CRoaring (B) | SDSL EF (B) |
|---|---:|---:|---:|
| Historical 2M primes | 716,892 | 779,142 | 1,142,547 |
| 3,458 lower pair members | 1,880 | 7,060 | 2,704 |

PRMC was smallest on three of five tested datasets; CRoaring won the clustered case and Elias–Fano the uniform case. The earlier global prototype (709,274 bytes for the historical two-million-prime experiment, a reported 52.23% reduction against the historical wheel-210 delta baseline) is a different experiment and must not be conflated with the self-contained archive or treated as a general lower bound.

| 2M primes, corrected AMD EPYC runner | Eager PRMC | CRoaring | SDSL EF |
|---|---:|---:|---:|
| Verified open (ms) | 311.645 | 299.276 | 322.097 |
| Scan (ms) | 6.81327 | 12.8275 | 43.3248 |
| Rank (ns) | 590.146 | 1316.98 | 326.297 |
| Select (ns) | 298.902 | 1392.1 | 254.277 |
| Access VmHWM (KiB) | 18,488 | 11,128 | 13,816 |

Times are medians of three run averages (queries) or three run values. Scan computes a checksum, not textual materialization. A lazy-one-block PRMC configuration recorded 10,796 KiB access VmHWM. No one method dominates the reported measurements. These access timings must not be confused with formal authorization. A separate Linux authority experiment used 12 fresh kernel-limited cgroups; for the two-million-prime archive the recorded medians of two observations were 0.949 s for native reconstruction and materialized output, 27.789 s for the Lean guard, and 28.691 s for the gate. The corresponding live kernel memory.peak values were 240.89, 1145.62 and 1147.66 MiB. The inconsistent systemd end summaries are not used as peak measurements (run 48121061256).

An industrial extension [9] used the 35,040-row UCI Steel Industry Energy Consumption dataset [10], deriving five sets of row indices for three load categories, Usage_kWh >= 50, and Lagging_Current_Power_Factor < 90. Across those sets the recorded sizes were 253,725 bytes (wrapped uint32), 6,262 (PRMC), and 4,125 (bitmap + Zstandard). PRMC does not win this comparison. These are event indexes, not compression of continuous sensor values.

AR-SIEVE v2 is a reconstruction, not the unavailable original timed executable [9,11]. Its explicit policy starts with 256 odd indices per window, doubles to at most 16,384, filters to the cube-root cutoff, retains exceptions, and uses a deterministic bounded seven-base Miller–Rabin test in uint64. Exact trial division served as an independent test oracle. The reported tests cover 20 family first-witness cases and 1,080 complete pair-list cases. For the matched first-witness task, the reconstruction's median was 0.556411 ms, versus 0.0034675 ms for direct bounded MR. The earlier 7.46 ms / 5,646 B claim was not replicated and is not a result of this experiment. Search can exhaust all candidate indices. No universal sublinear bound or guaranteed prime-pair existence follows.

## 5. Formal reference and trust boundary
The verified arithmetic reference addresses coordinates, exceptions, block reconstruction and fixed-sum reconstruction. The grammar/Reach and foreign-interface results apply under their stated conditions, not as a proof of universal equivalence to Python, C++, Zstandard, SHA-256 or operating systems. Stage 06.4 records 129 distinct audited Lean declarations in its integrated regression; do not add them to the historical mathematical audit count. Native replay on three x86-64 configurations yielded 423 exact decodes, 46,512 queries and 270 invalid-file rejections [9]. Those are finite observations. Stage 06.5 records four real accepted and four denial cases under the checked Linux cgroup wrapper [12]. The historical large replay used 2,003,458 members across the two archives. The supported reference authority is Linux only, with trusted operator paths/commands, an explicit 16 MiB authority input profile and foreign-function assumptions. The wire size limit of 1 GiB is distinct.

An offline signed exchange binds a request digest, status, mode, fixed sum, count and canonical stream digest using a 174-byte response (110-byte body and 64-byte Ed25519 signature) [9,13]. In the historical two-million-prime exchange, serialized response bytes fell from 17,246,046 to 174; request plus response fell from 17,962,982 to 717,110. This is not a network throughput measurement. Equality of digests does not logically prove equality of arbitrary sequences. Assurance requires a trusted honest backend, authentic public key, collision resistance, signature security and immutable input/output handling. The full local Windows and macOS authorities each passed five controlled cases but failed the large archive: Windows exhausted the configured 8 GiB commit budget, and macOS exceeded its time budget and failed the cleanup wait. The tested Darwin RLIMIT_AS configurations were rejected. Apple Silicon was not validated. Key management, replay/expiry policy, hostile paths, aggregate client resource limits and concurrency quotas remain open. No production service is claimed.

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

The bounded evidence supports a reversible representation and concrete tradeoffs; it does not support universal performance superiority. Independent reviewers should reproduce the corrected matrix and inspect the formal trust assumptions. The article does not require bundling third-party code or data. The exact original-source subset granted Apache-2.0 comprises 26 Git blobs; 21 reviewed paths are withheld. The complete reference authority and reproducibility bundle are not yet cleared for redistribution. The source-only candidate is not a release. Cite the pinned evidence snapshot, not an unissued DOI.

**Disclosure draft for author confirmation:** AI-assisted research organization, editorial drafting, code assistance and audit support were used; the author must review the final manuscript, verify its claims and take responsibility before submission. No human peer-review acceptance is asserted. Disclose overlap with earlier mathematical preprints and the book; do not assume any publisher permissions. Funding and competing-interest statements require author confirmation.

## References and evidence
1. Pritchard-style wheel factorization and segmented sieve, primesieve algorithm notes: https://github.com/kimwalisch/primesieve/blob/master/doc/ALGORITHMS.md .
2. S. Vigna, Quasi-succinct indices, WSDM 2013, 83–92, https://doi.org/10.1145/2433396.2433409 .
3. S. Chambi, D. Lemire, O. Kaser, R. Godin, Better bitmap performance with Roaring bitmaps, Software: Practice and Experience 46 (2016), https://doi.org/10.1002/spe.2325 .
4. Zstandard format, RFC 8878, https://www.rfc-editor.org/rfc/rfc8878.html .
5. Sánchez Expósito, The Sánchez Conjecture, v1.3, `publications/2026-12-01-sanchez-v1.3/manuscript.md`, GitHub research preprint; no SSRN posting inferred.
6. T. Oliveira e Silva, S. Herzog, S. Pardi, Empirical verification of the even Goldbach conjecture and computation of prime gaps up to 4·10^18, Math. Comp. 83 (2014), https://doi.org/10.1090/S0025-5718-2013-02787-1 .
7. `src/prmc/FORMAT.md`, PRMC v1 contract at the pinned snapshot.
8. `docs/LEDGER_DELTA_PROPOSED_063.md`, corrected CI run [48121850981](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/48121850981), archive SHA-256 72ae24877d2990a5c34b7c4c72064fdb8cad6de1484c2de056d090811124deb6; authority run 48121061256.
9. `docs/LEDGER_DELTA_PROPOSED_064_FINAL.md`; native runs 48126302129/48145670517, industrial 48126896466/48127235680, AR 48140879236, compact 48160812632.
10. V E, S., Shin, C., & Cho, Y. (2021). Steel Industry Energy Consumption [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C52G8C ; CC BY 4.0. Transformed into five row-index sets as described above; raw dataset not included.
11. `src/ar_sieve/README.md`; `docs/PUBLICATION_066.md` claim map.
12. `docs/LEDGER_DELTA_PROPOSED_065_FINAL.md`, real API run 48168541763; artifact SHA-256 a2f8796a46c2b61afc18b439ad05052fea33b092cd496be6313539843ea63623.
13. RFC 8032, https://www.rfc-editor.org/rfc/rfc8032.html ; `docs/publication-stage064compact.md`.
14. `LICENSE_SCOPE.json`, `NOTICE.md`, `docs/LEDGER_DELTA_PROPOSED_066.md`, and scoped-license CI 48248114112.

All evidence paths refer to the pinned evidence snapshot identified above unless a distinct commit is explicitly provided. This December editorial version is aligned with the revised Spanish and English book manuscripts; the book itself is not part of this software license or repository distribution. CI artifacts may expire; independent durable evidence deposit remains a release obligation. This draft is not final submission metadata.
