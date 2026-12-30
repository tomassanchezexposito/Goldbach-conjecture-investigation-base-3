# Stage 14 — independent external audit report

**Subject:** Sánchez v3.0 RC, Opt12 frozen implementation, Stage 13 handoff and Stage 13 LOCAL model replay.
**Auditor:** Claude (AI model), at the request of Tomás Sánchez Expósito. **Date:** 2026-12-30. **Level:** L1.
**Scope:** computational validation and model formalization. Nothing was modified, merged or published. No claim to resolve Goldbach.

**What this audit is and is not.** The analysis, scripts and reruns below were produced by a single AI auditor in one session. That is independent of the author-side campaign, but it is not peer review and it is not a second human reviewer. Every script I wrote is included so that a human can rerun it.

---

## 1. Headline verdicts

| Workstream | Verdict | Severity of open items |
|---|---|---|
| Provenance and reproduction | **PASS** | one medium provenance observation (F-07) |
| A — mathematical and algorithmic soundness | **PASS** | two low, two nits |
| B — formal model linkage | **PASS (qualified)** | one qualification: full `import Mathlib` not buildable here |
| C — computational evidence | **PASS** | none |
| D — implementation | **PASS** | one low, one nit |
| E — statistics and publication | **PASS with required corrections** | one low (F-02), two nits |

**No critical defect was found. No unsound result was produced by any binary, in any test I ran.** I found no case in which a status 1 certificate was wrong, a status 2 was composite, a status 3 was in fact a semiprime, or a status 4 was presented as non-existence.

**Gates closed by this audit that the author-side package recorded as SKIPPED or pending:**

- the **portable CI gate** (`ci_portable.sh`): ran to completion, **PASS**, 11,398 cases per module, bundled and rebuilt WASM outputs identical, and byte-identical to the handoff CI's own CSVs;
- the **browser UI acceptance** (`browser_test.py`): 7 functional scenarios, 0 page errors;
- a **ThreadSanitizer** build and 16 concurrency runs, which are not part of the author's suite.

**Gate that remains SKIPPED:** GitHub Actions run 52798862490. The GitHub REST API is not enabled for this session (HTTP 403), so neither completion nor cancellation could be inspected. This is not a PASS.

**Publication recommendation:** the computational and model evidence supports publishing Opt12 as an *engineering validation artifact* with its present disclaimers, after the three corrections in §8 are applied and after a human reviewer repeats at least the provenance and workstream C checks. Do not publish any formal-verification claim beyond "three model lemmas and six SMT obligations"; whole-executable refinement remains OPEN.

---

## 2. Archive identities and tools

Outer ZIP `Sanchez_Stage14_External_Audit.zip`
`83685df818792db0691e31fcf0ef40d0a0c09ca66abf422d0007814cfd5e4d8d`

| Manifest | Result |
|---|---|
| outer `SHA256SUMS.txt` | 7/7 OK |
| `Sanchez_WSL_Opt12/SHA256SUMS.txt` | 49/49 OK |
| `Resultados_Sanchez_WSL_Opt12/results/SHA256SUMS.txt` | 125/125 OK |
| `Sanchez_Stage13_CI_Handoff/STAGE13_SHA256SUMS.txt` | 191/191 OK |
| `…_Handoff/source/SHA256SUMS.txt` | 49/49 OK |
| `Sanchez_Stage13_LOCAL/SHA256SUMS.txt` | 7/7 OK |
| `Resultados_Sanchez_Stage13_LOCAL/results/SHA256SUMS.txt` | 20/20 OK |

Each archive was extracted into its own directory and the originals were made read-only before any work.

- **Opt12 source vs Stage 13 handoff `source/`: 29/29 files byte-identical**, `evidence/` identical, no extra file on either side.
- `Sanchez_WSL_Opt12/SHA256SUMS.txt` = `results/input.sha256` = handoff `source/SHA256SUMS.txt`, all three `ac51cae37702dbc5d0452ca2f5b477c66fa760f52860590b2369433c8569946c`. The handoff's claim that the original source manifest equals the archived input manifest is correct.
- The four pinned Git blob SHA-1 values were recomputed from the file bytes and **matched at commit `c9770a26c72971b69d5b17e04d9c7d4443731174`** of the canonical repository, which I fetched read-only. All four live under `validation/stage13/`.

| File | Blob |
|---|---|
| `source/ParallelValidationDraft.lean` | `36aa244cf79c02cfe5a8f33e85adaa11c8a0282a` |
| `source/PortableArithmeticDraft.lean` | `5b1def947786829a899ece8fe537827740c95580` |
| `source/audit_lean.py` | `1c018f06c7ffef95dd7cc06574448f3e8513542d` |
| `checks/model13.py` | `0d2d37cdf5221a2fcf9464cbc8e967b6d96e3a1c` |

**Tools.** gcc 13.3.0, clang 18.1.3, LLD 18.1.3, Node v22.24.0, Python 3.13.18, sympy 1.14.0, z3-solver 4.13.3, Valgrind 3.22.0, Lean 4.36.0 (`611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9`), Mathlib `fc4f59e577feb1a4956671bc04ac18aaaf8cd842`. Host: 2 vCPU Xeon @2.60 GHz, 15 GiB. The author's WSL had clang 18.1.3 and gcc 13.3.0 — the **same compiler versions** — on 20 CPUs. Commands and exit codes: `provenance/commands.txt`.

---

## 3. Workstream B — formal model linkage · PASS (qualified)

**Lean.** Both modules compile under the pinned Lean and Mathlib, three declarations total, **no `sorry`, no `sorryAx`**, and each reports exactly `[propext, Quot.sound]`. The axiom lines are **character-identical** to the archived logs, and the author's own `audit_lean.py` passes on my logs (expecting 1 and 2 declarations). The two `if_pos`/`if_neg` deprecation warnings reproduce as well.

**Qualification (not a defect in the package).** `cache.mathlib.org` is blocked by this session's network policy, so the prebuilt Mathlib could not be downloaded and `import Mathlib` (9,117 modules) could not be built on two cores. I replaced that single line with `import Mathlib.Tactic.Linarith`; **every other byte of both files is unchanged**, verified by diff. The theorem statements and proofs are therefore exactly the pinned ones, but the import line is not. A human reviewer with cache access should repeat this on the untouched files; the installed `stage13-model.yml` workflow already does precisely that (it runs `lake exe cache get`).

**SMT.** All replays reproduce **byte-identically** to the archived logs:

| Check | Obligations | Result |
|---|---|---|
| `model13.py` (pinned blob, Stage 13 LOCAL) | 6 | all `unsat`, log identical to `z3.log` |
| `model13.py` (handoff variant, ctypes libz3 path) | 6 | all `unsat` |
| `check_partition.py` | 63 | all `unsat`, log identical |
| `check_portable_z3.py` | 2 | all `unsat`, log identical |

**Independent SMT review (`scripts/independent_smt.py`), written from the C sources rather than from the author's scripts:**

- **Non-vacuity.** An `unsat` is only meaningful if the premises are satisfiable on their own. I checked the premise set of each of the six obligations separately: **all six are `sat`.** None of the six is vacuously discharged.
- **Machine arithmetic, not `Int`.** `model13.py` models `addmod` over unbounded `Int`, which cannot express uint64 wraparound. I restated it over `BitVec(64)` and proved against a 128-bit ground truth that the C expression `a>=n-b ? a-(n-b) : a+b` equals `(a+b) mod n` for all `a,b<n, n≠0`, and that the untaken branch never overflows 64 bits. Both `unsat`. `check_portable_z3.py` already does the bitvector version; `model13.py` alone would not have caught a wraparound bug.
- **The real partition arithmetic.** `check_partition.py` models the index split over `Int`. I restated it over `BitVec(64)`, exactly as `native_app.cpp` and `list10lib.cpp` compute it (`size*k/workers`), proving the bounds, the endpoint conditions, the absence of `size_t` overflow, and — which the author's version does not state — **exact coverage**: every index belongs to exactly one worker's half-open range, for each of the seven worker counts 1/2/4/8/12/16/20. All `unsat`. (My first attempt returned `unknown` for 20 workers at a 60 s budget; at 240 s it is `unsat` in 78 s. An `unknown` is my solver timing out, not a counterexample.)

**Premises checked against the actual calling paths.** `short_delta_bound` assumes `t ≤ 2^32`, `d < 2t`, `k ≤ 63`. In `portable.c` these are tight and correct: for `M = 2^64-1`, `sqrt64` returns `2^32-1`, the correction `if(m*m<M)++m` yields exactly `m = 2^32`, and the loop runs `k = 0..63`. I verified the delicate consequence empirically — see §5.

**Uncovered obligations (the gap to the first missing theorem).** The three Lean lemmas and the six SMT queries together cover: one modular-addition identity, one interval-splitting lemma, and one linear bound on the short-Fermat delta. They do **not** cover: `prime64`/`portable_prime` correctness, `root`/`root128`/`sqrt64` exactness, the wheel residue filter's soundness, the `(M+9)/6` stopping bound, the uniqueness argument that licenses status 3, `mulmod`/`powmod`, input parsing, memory ownership, thread creation and joining, `_Thread_local` cache coherence, cancellation, or any native/portable/JS equivalence. The first missing theorem — that the actual executable refines the status/factor/work-bound specification for every representable `M` and valid immutable list — **remains OPEN and was not narrowed by this replay**. The historical cumulative model count stays at 56; this audit adds no theorem.

---

## 4. Workstream C — computational evidence · PASS

`review12.py` rerun on the extracted results: **`independent semantic/digest checks 606258 multiprecision rows 3840`**, identical to both the author's log and the handoff CI's.

### 4.1 The two reported counts, derived from first principles

| Component | Count |
|---|---|
| 8 no-list cohorts × 7 variants × 512 entries × 15 rounds | 430,080 |
| 3 list cohorts × 1 variant × 512 × 15 rounds | 23,040 |
| `small` 50,001 × 3 variants | 150,003 |
| `prime` 1,029 × 3 variants | 3,087 |
| `boundary` 16 × 3 variants | 48 |
| **total** | **606,258** |

**606,258 is a count of consistency checks, not of distinct inputs.** It is `entry × variant × round`. The underlying fixtures are **56,678 rows over 56,669 distinct values of M**. Likewise **3,840 = 192 products × 2 variants × 10 rounds**, over **192 distinct products**. The audit request's instruction to distinguish calls from unique inputs is therefore satisfied, and the package's own wording ("This is number of calls, not number of distinct inputs") is accurate.

### 4.2 Independent recomputation (`scripts/independent_oracle.py`)

Primality is decided by a **Baillie-PSW test I wrote for this audit** (deterministic Miller-Rabin base 2 plus a strong Lucas test with Selfridge parameters) — not sympy, and not the witness set used by the audited C. It agrees with exhaustive trial division on every integer in 0..199,999.

| Check | Result |
|---|---|
| Fixture rows re-derived from scratch (14 groups) | **56,678 rows, 0 failures** |
| Stored solver output rows rechecked | **183,346 rows, 0 disagreements** |
| Status 1 certificates re-verified (product **and** independent primality) | **60,457, all valid** |
| Status 3 rows given an independent non-semiprimality witness | all, via factorisation or the recorded divisor |
| Status 4 (inconclusive) rows | 1,813, **none** in the exhaustive `small`/`prime` groups |
| Multiprecision products, offsets and roots recomputed in Python big integers | 192 products, 3,840 rows, 0 failures |

### 4.3 Fixtures regenerate byte-for-byte

Running `prepare12.py` with the declared seed 2026123012 **reproduced all 22 fixture files byte-identically**, and `preparation.log` identically, on Python 3.13.18 with sympy 1.14.0 — a different interpreter and library version from the author's Python 3.12.3. This is strong independent confirmation that the stored fixtures are exactly what the script generates and were not hand-edited.

### 4.4 No factor leakage into the solver

I read every path that feeds the solvers. `factor10.cpp` passes `solve(mode, fs[i].M)`; `validate12.py` writes only `f'{r[0]}\n'`; `list10lib.cpp` calls `solve(8, fs[i].M, L, BUDGET)`; `validate_wasm12.cjs` calls `solveInput(w, M, v)`. Fixture factors appear **only** in the post-hoc `verify`/assert functions. **No leakage.**

### 4.5 Above 64 bits

`big.txt` holds 192 products at 80/128/192/256 bits. The campaign is a **known-pair split benchmark**: `big11.cpp` verifies each result against the supplied pair and the recorded offset. Primality above 64 bits rests on sympy's probable-prime test, which is **not** a certificate — the package says so. Rerunning `build/big 10` on this host reproduced `big_outputs.csv` **byte-identically** (3,840 rows). Nothing here certifies factorization of an arbitrary 256-bit semiprime, and the package does not claim it.

---

## 5. Workstream A — mathematical and algorithmic soundness · PASS

### 5.1 Exact quantified domains

- **Input domain:** `M ∈ [0, 2^64-1]`. `M < 4` → status 0 in every backend (native, portable, JS).
- **Wheel:** `solve64` accepts only `wheel ∈ {4, 60, 420, 4620, 60060}`; every shipped call site uses 420, and `adapt` can only *reduce* the index, so the running wheel is always in `{4, 60, 420}`.
- **Search interval:** `m` from `ceil(sqrt(M))` to `upper = floor((M+9)/6)` inclusive. This bound is exactly right **because the accepted split requires `p ≥ 3`**: with `p ≥ 3`, `q ≤ M/3`, so `m = (p+q)/2 ≤ (3 + M/3)/2 = (M+9)/6`. For `p = 3` the true midpoint equals `upper`, and the loop condition `m <= upper` includes it.
- **Parity:** `par = [M ≡ 1 (mod 4)]` is the correct parity of `m`, and `d` carries the opposite parity. Since every wheel is even, reduction mod the wheel preserves parity, so the residue table is exact.
- **Budgets (confirmed as not interchangeable):** native `MID_CAP = 20,000` midpoints, `RHO_CAP = 200,000` evaluations, `PORT_CAP = 128`; auto portfolio 8 Fermat + 32 wheel-filtered + Brent; portable 64 Fermat positions + 200,000 Brent evaluations; list mode ≤ 20,000 divisor checks; multiprecision 20,000 positions, ≤ 256 bits.
- **Lists:** strictly increasing distinct primes; ≤ 1,000,000 entries native, ≤ 200,000 entries and 8 MB text in the browser; both factors must be in the list. Workers 1..20; batch ≤ 1,000,000 native, ≤ 1,000 browser.

### 5.2 Soundness of the filters and of status 3

The wheel residue set keeps every `m ≡ par (mod 2)` for which `m² − M` is congruent to a square of the correct parity class; the true midpoint always satisfies this, so **no solution is skipped**. The `extra` filter (moduli 9, 16, 13) keeps `m` only when `m² − M` is a quadratic residue, a necessary condition. Both filters are therefore sound.

Status 3 is licensed by a uniqueness argument: the loop reports the **most balanced** split first, and a semiprime has exactly one split with `1 < p ≤ q`. So a split with a composite member proves non-semiprimality. In `portable.c` the same conclusion is drawn from any non-trivial divisor found by Brent, which is also sound. I checked this claim empirically rather than only on paper.

### 5.3 Direct probe of `engine.c`

I built a harness that calls `solve64` **and** the file-static `baseline_solve64` across **all five wheels and all four flag combinations**, including the wheel 4620 and 60060 paths and the `malloc` fallback that the shipped binaries never reach. Oracle: independent factorisation plus my BPSW test.

**466,580 solver invocations over 23,329 distinct values of M — zero invariant violations.** Status histogram: 80 × 0, 133,020 × 1, 45,900 × 2, 267,572 × 3, 20,008 × 4. Verified for each: status range; status 0 only for `M < 4`; every status 1 certificate correct and equal to the true balanced split; every status 2 prime; no status 3 on a prime or semiprime; status 4 only at the budget; `roots ≤ tested`; the wheel unchanged when `adapt = 0`; and `solve64` identical to `baseline_solve64` on status, factors and effective wheel in all 466,580 cases. A subset of 92,100 invocations was rerun under ASan and UBSan with no diagnostic.

The test population covered 0..20,000 exhaustively, all products of primes below 400, prime squares, cubes and fourth powers, `2^64-1` and its neighbours, `2^63`, `2^32±1`, the classic strong pseudoprimes (561, 1105, 1729, 3215031751, 3825123056546413051, …) and 1,600 random values.

### 5.4 Primitives

- **`prime64`** agrees with my independent BPSW on **300,018 values** across the full 64-bit range, including the strong pseudoprimes above and 20,000 prime squares: **0 disagreements**. The 7-base witness set is the standard deterministic set for the whole uint64 range.
- **`root128`** agrees with Python's `math.isqrt` on **150,386 values over the complete 128-bit range**, including every power of two, `(2^64-1)²`, `2^128-1` and 30,000 perfect squares: **0 disagreements**. Its saturation at `UINT64_MAX` is exact rather than approximate.
- **`sqrt64`** (portable) is exercised indirectly through the WASM module; prime squares are returned with `p = q` correctly.

### 5.5 Status 4 never means non-existence

Confirmed three ways: in the sources, every status 4 return is a budget exhaustion that carries no claim; `review12.py` and `validate12.py` accept status 4 in place of 1, 3 or 5 but **forbid** it for the exhaustive `small` and `prime` groups; and empirically, of 1,813 status-4 rows in the stored outputs, **none** is in those groups, and every one sits on an input whose true answer the fixture records. The README's "Never interpret 4 as non-existence" is implemented, not merely asserted.

### 5.6 Prior art

Both citations resolve exactly as printed. R. P. Brent, *An improved Monte Carlo factorization algorithm*, BIT 20 (1980), 176-184 — the linked ANU PDF is that paper, and volume, year and page range all match. M. Hittmeir, *Integer factorization as subset-sum problem*, Journal of Number Theory 249 (August 2023), 93-118, DOI 10.1016/j.jnt.2023.02.010 — volume, year, pages and DOI all match; the paper is also on arXiv as 2205.10074. The Hittmeir paper is apt prior art here: its abstract describes improving special-purpose factorization algorithms for integers composed of divisors with small difference, which is precisely the balanced-semiprime regime this implementation targets. The package claims no novelty over either, correctly.

---

## 6. Workstream D — implementation · PASS

Native C/C++, portable C/WASM and the JS layer were inspected and tested separately.

### 6.1 Portable gate — closed, PASS

`ci_portable.sh` ran to completion on a fresh extraction: fixtures regenerated, `portable.wasm` rebuilt with `clang --target=wasm32` and `wasm-ld`, both the bundled and the rebuilt module driven over the sampled fixtures, and the complete CSVs compared.

- **11,398 cases per module**, matching the declared count.
- `cmp results/wasm_bundled.csv results/wasm_local.csv` → identical.
- My `wasm_bundled.csv` and `wasm_local.csv` are **byte-identical to the handoff CI's own files**, which were produced on a different clang and Node.
- Final line: `PASS: bundled and rebuilt portable backends agree on complete outputs.` Exit status 0.

This closes the gate the author's WSL recorded as `SKIPPED: Node unavailable` and `clang: error: unable to execute command: Executable "wasm-ld-18" doesn't exist!`.

### 6.2 Builds, sanitizers and concurrency

Four builds from identical sources: clang -O3, gcc -O3, clang ASan+UBSan (`-fno-sanitize-recover=all`), and a **ThreadSanitizer build that the author's suite does not include**.

| Test | Result |
|---|---|
| Valgrind, native, 4 workers | 0 errors, 0 leaks, all heap freed |
| Valgrind, list mode | 0 errors, 0 leaks |
| TSan, 16 runs over workers 2/4/8/16/20 and the list path | **0 warnings** |
| Output determinism across 2/4/8/16/20 workers | identical for every cohort tested |
| Cross-build semantic equality at 20 workers | clang, gcc, ASan and TSan builds all agree |

Valgrind's allocation counts differ slightly from the archived run (41 vs 77 in list mode) because `choose_workers` reads `hardware_concurrency()`, which is 2 here and 20 on the author's machine — a benign environment difference, not a discrepancy.

**Ownership and race review.** The wheel cache in `engine.c` is `_Thread_local`; worker lambdas write disjoint indices of a pre-sized vector; failure is signalled through `std::atomic<bool>`; `ts.reserve(workers)` prevents reallocation, and partially created thread sets are joined on an exception. `requested_workers` and `validation_ns` are globals written only by the coordinating thread before any worker starts. I found no data race by inspection and none by TSan.

### 6.3 Adversarial parsing and resource caps

`scripts/adversarial.sh` — **138/138 as specified**, on each of the three builds. Refused with exit 2 and empty stdout: `-1`, `1x`, `18446744073709551616`, `0x11`, `+5`, `1e5`, `5.0`, `0b11`, a 26-digit value, `nan`, the Arabic-Indic digit `١٥`, `4294967296abc`, an embedded NUL, `--workers 0/21/-1/99999999999999999999`, a missing option value, `--mode bogus`, an unknown flag, a positional argument, a missing list file, a directory as the list file, `--list` with `--mode brent`, `--list` with `--workers 4`, and the malformed lists `3 3`, `5 3`, `3 9`, `1`, `0`, `-1`, `18446744073709551616`, `1x`, `2 2`, `9223372036854775807`, `4 6 8`. Accepted correctly: valid input, empty input, whitespace-only input, leading zeros, an empty list file, a valid list, `--workers 20`, `--mode brent`. **Caps enforced:** a 1,000,002-entry batch and a 1,000,001-entry prime list are both rejected with exit 2.

### 6.4 JS layer

`scripts/js_adversarial.cjs` — **51/51**. `parse64` rejects non-strings, 21-digit values, hex, binary, unicode digits, signs, decimals, whitespace padding and values above `2^64-1`. `prepareList` rejects non-increasing input, duplicates, composites, `1`, `0`, text over 8 MB and lists over 200,000 elements, and returns a frozen array. `solveInput` returns 0 for `M < 4`, 5 for an empty list, 1 with both factors in the list, 5 on a miss, and keeps list work at or below 20,000. Notably, **the JS layer's own certificate guard fires**: given a deliberately tampered module that reports a found status with bogus factors, `solveInput` throws `Output certificate mismatch`, and given factors with a non-found status it throws `Unexpected factors`. The browser does not trust the WASM module blindly.

### 6.5 What the browser actually runs — positive provenance finding

The HTML embeds both the WASM (base64) and a copy of the JS core, while the test suite loads `portable.wasm` and `browser_core.js` from disk. These could have drifted. They have not:

- embedded WASM SHA-256 `da8fd405c19479bdd485364e933aba1bfd4468454a0a12a721b5a4309aaba39c` = the bundled file, byte-identical, 3,164 bytes;
- the inlined JS core matches `browser_core.js` exactly, with only the worker `onmessage` handler appended.

The page therefore runs exactly the code the suite validates. The author's scripts do not check this; I recommend adding it (§8).

### 6.6 Browser UI acceptance — closed, PASS

`browser_test.py` ran under Playwright with `executable_path` pointed at `google-chrome` (this host has no `/usr/bin/chromium`; that one path is the only change): **7 functional scenarios passed, 0 page errors**, including the list-rejection path, the uint64 overflow message, **cancellation** mid-run, and the CSV download.

### 6.7 Native versus WASM — equivalence still not established

The package states there is no full native-to-WASM port. I measured the gap rather than assuming it.

- On the **identical 11,398-case sample**: native and portable agree on status, p and q in **11,398 of 11,398** cases — 0 divergences.
- On **360 semiprimes I constructed** with controlled midpoint offset `k`, probing the band between the two Fermat budgets: **2 divergences, both in `k = 64..300`**. Example: `M = 17043945857519438083` (`k = 214`) — native returns status 1 after 25 midpoints because its wheel-filtered candidates skip ahead, while portable exhausts its 64 unit-step positions and then its 200,000 Brent evaluations, returning status 4. Both answers are sound; they differ in strength.

This is exactly the behaviour the README predicts ("distinct work budgets and may have different inconclusive results"). Agreement on a sample is not equivalence, and should not be reported as such.

### 6.8 The uint64 wraparound window

The portable short-Fermat loop computes `m*m - M` in uint64 while `m*m` itself can exceed `2^64`; a code comment asserts the subtraction compensates exactly. For `M ∈ ((2^32-1)², 2^64-1]` the start midpoint is exactly `2^32`, so `m*m` wraps on **every** iteration. I built semiprimes inside that window with offsets `k = 0,1,2,3,4,8,16,32,48,62,63,64,70,100`:

- `k = 63` is found at **step 64**, the last position, confirming the Lean premise `k ≤ 63` is tight rather than loose;
- `k = 64, 70, 100` exhaust all 64 positions (`steps = 64`) and are then resolved by Brent;
- all 14 results agree with independent factorisation; **0 unsound results**, and the endpoints `2^64-1`, `2^64-2`, `(2^32-1)²` and `2^32(2^32-1)` all return status 3 correctly.

The comment is accurate. It is also fragile, and depends on a bound that only the Lean lemma records.

---

## 7. Workstream E — statistics and publication · PASS with required corrections

### 7.1 Paired comparisons are correctly gated

`validate12.py` computes a ratio only when the variant's complete semantic digest equals the baseline's: `if b and b[0]['digest']==rs[0]['digest']`. I verified this holds in the data. Of 59 summary rows, **10 carry no ratio, and they are exactly the 10 whose digest differs** — `balanced/hybrid` (485 of 512 inconclusive), `unequal/hybrid` and `tiny/hybrid` (512 of 512), `composite/hybrid`, `near/brent`, `square/brent`, `upper64/brent`, and the three list cohorts (which have no `auto` baseline). **Censored cases are not compared.** This is the single most important statistical requirement and it is met.

Repeated rounds are checked for exact output equality, and worker variants are asserted equal to `auto`, so the "equivalent outputs" premise is enforced rather than assumed.

### 7.2 F-02 — the published ratio is measured on the wrong clock (low, correctable)

`summary.csv` publishes `paired_wall_ratio`, computed from `wall_ns`, which is the **whole subprocess**: fork/exec, fixture reading, list loading and validation. The same rows also record `search_ns`, the solver time. The fixed overhead dominates several cohorts:

| cohort (auto) | median wall | median search | share outside the search |
|---|---:|---:|---:|
| `list_high64` | 22.79 ms | 2.35 ms | **89.7 %** |
| `list_sparse` | 13.23 ms | 2.00 ms | 84.9 % |
| `even` | 5.66 ms | 1.89 ms | 66.6 % |
| `near` | 4.62 ms | 1.67 ms | 63.7 % |
| `composite` | 2.35 ms | 0.93 ms | 60.4 % |
| `balanced` | 221.87 ms | 218.96 ms | 1.3 % |

Recomputing the same paired ratios from `search_ns` (same rows, same bootstrap) raises them by a median factor of **1.23×**, up to **3.56×** for `composite/brent`, and **six comparisons move from inconclusive to clearly positive**, among them `square/w4` (wall `[0.997, 1.274]` → search `[1.556, 2.176]`) and `upper64/w16` (wall `[0.884, 1.318]` → search `[1.497, 2.027]`).

The error is **conservative** — it understates the author's own results — so no published number is inflated. But the headline metric mixes a large constant with the quantity of interest, and the fix costs nothing because `search_ns` is already stored. Report both columns, or report `search_ns` and label it.

### 7.3 Nits

- **Bootstrap percentiles.** `boot[99]` and `boot[3900]` of 4,000 resamples give roughly the 2.48th and 97.52nd percentiles — a nominal ~95.05 % interval, slightly asymmetric. Use indices 100 and 3899, or state the convention.
- **Sample size.** Each interval is a percentile bootstrap of the median of **15** paired ratios. That is thin for a 95 % interval; the intervals should be read as descriptive, which is what the README already says.
- **Multiple comparisons.** 49 rows carry an interval, of which 8 are `auto` self-comparisons, leaving **41 non-trivial intervals**, reported uncorrected. The README discloses this ("not corrected for multiple comparisons"). No correction is needed for descriptive use, but the disclosure must travel with any quoted figure.
- **Cold rounds.** Round 0 is 1.25×–1.71× the warm median in 8 of 59 cells, though the overall median cold/warm ratio is 0.982, so there is no systematic bias in the 15-round medians.

### 7.4 Scope of the speedups

The worker-count results are strongly workload-dependent and must not be generalised: `balanced` reaches 4.83× at 20 workers (CI `[4.44, 5.37]`, excludes 1), `unequal` 3.03×, while **`composite` is significantly *slower*** at 0.82× (CI `[0.69, 0.92]`, also excludes 1), and `even`, `near`, `square` and `upper64` sit near 1.0–1.2×. Both directions are reported in `summary.csv`, which is correct practice. The hardware is a single 10-core/20-thread CPU; nothing here supports a claim about other machines, and the README does not make one.

### 7.5 Multiprecision claim

Reproducing the 256-bit campaign on this host: positions are equal by construction (1,600,054 in both arms), roots are 55,085 filtered versus 1,600,054 unfiltered, and the unfiltered/filtered wall ratio is **8.08 here against 9.29 in the archived WSL run** — hardware-dependent, as expected for the same fixed position budget. The ledger's `OPT11-MP` figure of 9.3194 belongs to the Opt11 campaign and should keep its hardware qualifier. The ratio measures **skipped root extractions at an equal position budget**, not a general speedup, and must not be quoted as one.

### 7.6 Public claims — review

I checked the README, the handoff README and the HTML against the evidence. The disclaimers are accurate and, in several places, stricter than they needed to be: "not a proof of Goldbach, universal factorization, or executable refinement"; "This is number of calls, not number of distinct inputs"; "SymPy above 64 bits provides probable-prime evidence, not formal certificates"; "a local skip is not clearance"; "Exit 0 does not close these gates"; and the HTML's "Experimental candidate, not full formal verification". The handoff is equally candid that its portable gate was "a new execution on the author-side environment, not a remote GitHub Actions run or an independent external audit". **I found no overstatement requiring retraction.** The three corrections in §8 are additions and clarifications, not withdrawals.

---

## 8. Findings

Severity: **Medium** = should be resolved before release; **Low** = correct but imprecise or untested; **Nit** = cosmetic.

| ID | Sev. | Area | Finding | Evidence | Recommended action |
|---|---|---|---|---|---|
| **F-01** | Low | `reference_opt6.cpp`, `native_app.cpp` | In list mode a prime `M` and a non-semiprime `M` both return **status 5**, while the no-list path correctly returns 2 and 3. Verified: `97` → 5, `18446744073709551557` → 5, `45`/`27`/`1001` → 5; `M<4` → 0 in both. Status 5 is true in each case, so this is not unsound. The README presents one global status table that does not record the collapse. The three list cohorts contain **only semiprimes with expected status 1 or 5**, so statuses 0/2/3 are **never exercised in list mode** by the suite. | `workstream_a/list_mode_status.txt` | Document the list-mode mapping; add a handful of prime, non-semiprime and `M<4` entries to the list cohorts. |
| **F-02** | Low | `validate12.py:65` | `paired_wall_ratio` is computed on `wall_ns`, which is up to 89.7 % constant process overhead for fast cohorts. Understates improvements by a median 1.23× (max 3.56×); six comparisons flip from inconclusive to positive on `search_ns`. | §7.2, `workstream_e/wall_vs_search_ratios.txt` | Publish the `search_ns` ratio beside the wall ratio, or label the metric end-to-end. |
| **F-03** | Low | `portable.c:18` | `portable_solve` returns **status 0 for both** `M < 4` (documented "invalid domain") and `cap > 200000` (an API misuse). Confirmed from JS: `solveInput(w, 15n, null, 200001)` → 0. | `workstream_d/js_adversarial.log` | Separate the two, or document that 0 also covers an out-of-range cap. |
| **F-04** | Low | `engine.c` | In the shipped binaries the wheel-60060 branch, `baseline_solve64`, the `malloc` fallback and the `#ifdef VECTOR` AVX2 path are **unreachable**: every call site passes wheel 420 and `adapt` can only reduce the index. They are therefore untested by the campaign. I exercised them directly — 466,580 invocations, 0 violations — so they are correct today, but nothing in the suite would catch a regression. | `workstream_a/engine_invariants.json`, `scripts/engine_probe.c` | Either add a regression target that calls the wide wheels, or mark the branch as unused. |
| **F-05** | Nit | `engine.c:48-51` | The thread-local wheel cache keys on `(wheel, M % wheel)` but **not** on `par`, although `build()` depends on `par`. This is sound **only** because every wheel is divisible by 4, so `M % wheel` determines `M % 4`. The invariant is undocumented and would break silently if a wheel not divisible by 4 were ever added. | source review | Add a comment or a static assertion. |
| **F-06** | Nit | `reference_opt6.cpp:18` | `static bool validate(...)` is declared and never defined in that translation unit; it only links as part of `list10lib.cpp`. Compiling the file alone emits `-Wundefined-internal`. | build log | Note the intended inclusion order, or move the declaration. |
| **F-07** | Medium | provenance | The pinned commit `c9770a26…` is **not an ancestor of `main`** and no remote branch I could see contains it; it is reachable only by SHA. At that commit the repository carries a workflow named **`stage13-model.yml`** (jobs `smt` and `lean`, pinned Z3 4.13.3.0, elan + Mathlib `fc4f59e5`, `lake exe cache get`, `audit_lean.py`) — **not** the handoff's broader draft `stage13.yml` (native + portable + `review12.py`), which is not installed. Run **52798862490 could not be inspected** (GitHub API disabled for this session), so whatever it ran, and whether it finished, remains unevidenced. | `provenance/commands.txt`, §2 | When attaching remote identifiers to the ledger, name the workflow file actually installed, and state the branch or ref from which `c9770a26` is reachable. |
| **F-08** | Low | portable build reproducibility | `portable.wasm` rebuilds **byte-identically** under clang 17.0.0 / LLD 17 (handoff CI) but to a **different binary** under clang 18.1.3 (`831a16b0…` vs `da8fd405…`), with identical outputs on all 11,398 cases. `ci_portable.sh` compares *outputs*, which is the right choice, and `wasm_hashes.txt` records hashes without asserting equality, so nothing false is claimed. | `env/archive_hashes.txt`, `workstream_d/wasm_hashes.txt` | Record the toolchain under which the bundled module is bit-reproducible. |
| **F-09** | Nit | `big11.cpp:10` | For even `M`, `solve` returns `p = 2, q = M/2` with **no primality check**; it is safe only because the harness verifies every result against a known pair. Disclosed in the README as a known-pair benchmark. | source review | Keep the disclaimer attached to any reuse of this file. |
| **F-10** | Nit | `checks/model13.py` | Two copies exist: the pinned 1,197-byte blob requires the `z3` Python module with no fallback, while the 2,078-byte handoff variant adds a ctypes `libz3` path. The six obligations are textually identical and both return `unsat` here. | `formal/z3_model13_local.log`, `formal/z3_handoff.log` | Keep one copy, or state which is canonical. |
| **F-11** | Nit | both workflows | `actions/checkout@v4`, `setup-python@v5`, `setup-node@v4`, `upload-artifact@v4` and the elan installer from `…/elan/master/elan-init.sh` are mutable refs. The Mathlib checkout *is* pinned to `fc4f59e5`. The handoff README already flags this. | `/tmp/repo_stage13.yml`, `ci-opt12.yml` | Pin upstream SHAs before release, as the handoff itself recommends. |

**Positive findings worth recording:** the embedded WASM and inlined JS in the HTML are byte-identical to the tested artifacts (§6.5); the JS certificate guard rejects a tampered module (§6.4); fixtures regenerate byte-for-byte from the declared seed (§4.3); and the paired-comparison gating on semantic digests is correctly implemented (§7.1).

---

## 9. Acceptance criteria

| Criterion | Status |
|---|---|
| No unresolved critical defect | **Met.** None found. |
| All required reproducibility gates evidenced | **Met for every gate that could run here**, including the portable gate and the browser UI, which the package recorded as skipped. The GitHub Actions run remains **SKIPPED**, explicitly not a PASS. |
| Formal and empirical claims explicitly scoped | **Met.** §3 states what the three lemmas and six obligations do and do not cover. |
| A skipped gate is not a PASS | **Honoured.** `cache.mathlib.org` and the GitHub API were unreachable; both are reported as limitations, not as passes. |
| Goldbach strong and the original universal three-case remain OPEN | **Unchanged.** Confirmed on `main`: LEDGER.md blob `aa634f1a…` still records "strong Goldbach OPEN; original universal three-case OPEN". |
| Scoped deletion-stable Type II line remains NO-GO | **Unchanged.** G75.0 still recorded as a scoped NO-GO on `main`. |
| Whole-executable refinement remains OPEN | **Unchanged**, and not narrowed by this audit. |
| No theorem count increase from replay | **Honoured.** 56 historical model theorems; this audit adds none. |
| Human review remains pending | **Still pending.** This report is an AI audit; it does not substitute for the human review the ledger awaits. |
| No `main`/ledger mutation | **Verified.** `main` HEAD `a44b3ef3…`, LEDGER.md unchanged at 35,644 bytes with **zero** Stage 13/Stage 14/OPT12/ST13 identifiers. Nothing was written to the repository. |

---

## 10. Limitations of this audit

- **One AI auditor, one session.** The scripts, the oracle and the reasoning are all mine; none has been reviewed by a second party. Self-review is not external verification, and this report does not close that requirement.
- **`import Mathlib` was replaced** by a single narrower import because `cache.mathlib.org` is blocked. The theorem text is byte-identical; the import line is not.
- **GitHub Actions run 52798862490 was not inspected.** The API is disabled for this session.
- **Hardware is not comparable.** 2 vCPU against the author's 20. No timing claim of the author's was re-measured for agreement, only for internal consistency; §7.5 shows the expected hardware drift. Thread scaling beyond 2 cores could not be reproduced at all.
- **Coverage is finite.** 466,580 engine invocations, 300,018 primality comparisons, 150,386 root comparisons, 183,346 output rows and 11,398 portable cases are a large but finite sample. None of it proves refinement.
- **Not re-run:** the full 453,120-entry timed campaign (hardware-bound and not meaningful here), and the historical Opt11 evidence reachable through `evidence/audit11.py`, which needs its own extracted roots.
- **Native-to-WASM equivalence was measured, not established** (§6.7), and I exhibited counterexamples to equivalence-by-sample.
- `playwright` was available but `/usr/bin/chromium` was not; the browser test ran against `google-chrome`.

---

## 11. What a human reviewer should do next, in order

1. Repeat §2 (manifests, cross-archive byte identity, Git blobs) and §4 (`review12.py` plus `scripts/independent_oracle.py`) — these are cheap and carry most of the weight.
2. Rerun the two Lean modules **unmodified**, with Mathlib cache access, and confirm the same three axiom reports.
3. Apply F-02 (publish the `search_ns` ratio) and F-01 (document and test the list-mode status mapping) before quoting any performance figure.
4. Resolve F-07 by attaching, to any future ledger row, the branch or ref from which `c9770a26` is reachable and the name of the workflow actually installed.
5. Dispatch the installed `stage13-model.yml` and capture the run id, job ids, logs and artifact hashes; a queued run is not a result.

---

## Resumen en español

- **Integridad y procedencia: correctas.** 7/7 en el manifiesto exterior y 49/49, 125/125, 191/191, 49/49, 7/7 y 20/20 en los anidados. Las 29 fuentes de Opt12 son idénticas byte a byte a las del handoff, y los cuatro blobs de Git coinciden exactamente con el commit `c9770a26`, que verifiqué contra el repositorio.
- **Ningún defecto crítico.** En ninguna de las pruebas se produjo un resultado no sólido: ningún certificado de estado 1 erróneo, ningún estado 2 compuesto, ningún estado 3 que fuese semiprimo, y el estado 4 nunca se presenta como inexistencia.
- **Cerré dos pasarelas que el paquete daba por omitidas:** la portable (`ci_portable.sh`, 11 398 casos por módulo, salidas idénticas al CI del handoff) y la aceptación de la interfaz en navegador (7 escenarios). Añadí además ThreadSanitizer, que no estaba en la batería original.
- **Queda SKIPPED** la ejecución 52798862490 de GitHub Actions: la API no está habilitada en esta sesión. Un gate omitido no es un PASS.
- **Verificación independiente:** 466 580 invocaciones del motor sin violar invariantes, 300 018 comparaciones de primalidad y 150 386 de raíz cuadrada sin discrepancias, 183 346 filas de salida revisadas con mi propio test BPSW y 0 desacuerdos, y los 22 ficheros de fixtures regenerados byte a byte con la semilla declarada.
- **Corrección principal pendiente (F-02):** la razón publicada se mide sobre el tiempo total del proceso, del que hasta un 90 % es sobrecarga fija. El error es conservador —infravalora las mejoras del propio autor—, y basta con publicar también la columna `search_ns`, que ya está guardada.
- **Siguen abiertas** la refinación del ejecutable completo, Goldbach fuerte y la conjetura universal de tres casos; G75.0 sigue siendo un NO-GO acotado. El ledger de `main` está intacto y este trabajo no añade ningún teorema.
- **Falta la revisión humana.** Esta es una auditoría hecha por una IA y no la sustituye.
