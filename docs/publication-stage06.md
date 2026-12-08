# PRMC publication candidate (research reference, 2026-12-08)

PRMC v1 is a lossless representation of sorted unique unsigned integers (0..2^256-1) or strictly lower members of fixed-sum ordered pairs. It combines periodic residue ranks, tagged exceptions, independent blocks, raw/Zstd bitmaps or deltas and a directory. It is not a primality test. The complete specification and durable evidence package accompany the author review; no production/security certification is claimed. No code license is assigned by this proposal.

## Reproduce
Python >=3.10, system libzstd, no Python -O for tests. The CLI verifies all blocks before queries; direct Archive queries on already verified resident compressed bytes are the ones timed in Stage 04.
```sh
export PYTHONPATH=src/prmc
python3 tests/prmc/release_checks.py
python3 experiments/publication-stage05/replay.py
python3 src/prmc/cli.py --help
```

## Evidence
- Lean 4.36.0, Mathlib fc4f59e577feb1a4956671bc04ac18aaaf8cd842: [run 48016665504](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/48016665504), 13 added abstract declarations, 112 and 236 audits (overlap). Not a byte-parser proof.
- [Native matrix](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/48021802545) and [matched comparison](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/48023788185): 150 successful cells, not 150 independent experiments. Original workflows remain pinned to commits be0856608f8aabbf3d6b287f6da14480091bec16 and 43a96cfa5b5f46e75587a82e8be1c817a245c673.
- 2M primes: PRMC 716892 B complete; CRoaring 779008 B bare / 779080 B accounted; 10M: 3807681 vs 4309800 bare / 4309872 accounted. Query latency worse in Python. Native envelope allowance is not a serialized file. No universal superiority.
- [Applications](https://github.com/tomassanchezexposito/Goldbach-conjecture-investigation-base-3/actions/runs/48033432741): fixed-sum data and table queries reproduced; deterministic distributed filter descriptor wins; reflection identity fails as a standalone integrity oracle; telemetry synthetic only.

## Gates
First missing theorem: concrete byte decoder refines the abstract Lean representation for all well-formed files; resource-bounded malformed-input rejection and native port remain open. No original AR-SIEVE replication, no industrial deployment validation. Goldbach, RH, O78.1 and giant-prime certification remain open; the three-case assertion is weaker than strong Goldbach. No cryptographic entropy claim. Do not merge automatically. Stage 06 is an evidence consolidation, not a production release.
