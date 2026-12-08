# PRMC v1 wire contract

Research reference (not compatible with PCOMP001). Canonical inputs are strictly increasing distinct unsigned integers in [0,2^256-1], or lower members p of fixed-sum ordered pairs (p,N-p), 2p<N. N has the same unsigned bound. Multiplicity and arbitrary ordering are not preserved. No assertion of primality.

For 1<=W<=30030, R is the increasing list of r in [0,W) with gcd(r,W)=1; pair mode additionally requires gcd(N-r,W)=1. R must be nonempty (use W=1 otherwise). t=|R|, x=Wk+R[j], u=tk+j; inverse x=W floor(u/t)+R[u mod t]. Store all nonregular x as exceptions. For 1<=B<=2^20, block key=floor(u/B), offset=u mod B. Empty blocks omitted. W=1 is identity.

All varints are unsigned canonical LEB128 (low 7 bits per byte, continuation bit 7, no redundant terminal zero group), at most 37 bytes. All values <=2^256-1 except exclusive span and first key delta <=2^256. Byte order of bitmaps is LSB first.

| Field in wire order | Encoding |
|---|---|
| Magic/version | ASCII PRMC then 0x01 |
| Flag | byte 0=set, 1=pair |
| W, B | varint each |
| count, ne, nb | varint each; total <=100,000,000, ne<=count, nb<=count-ne |
| span | varint; 0 if no regular values; otherwise greatest absolute regular u+1 |
| N | varint if pair mode |
| decoded digest | 32-byte SHA-256 over ASCII PRMC-data-v1 followed by NUL, flag, optional varint N, then canonical varint of each stored member in increasing order |
| exceptions | ne varints; first absolute, subsequent positive differences |
| directory | nb records: key delta, count, mode byte, payload length (varints except mode) |
| payloads | concatenated bytes, increasing key |
| outer digest | SHA-256 over all preceding bytes |

Previous key initially -1. Key deltas positive. Block count 1..B. Total directory cardinality + exceptions equals count; payload lengths exactly consume remaining bytes. The last decoded coordinate is span-1. Maximum file size 1 GiB. Exceptions strictly increasing, nonregular, and in domain; pair members satisfy 2p<N. Empty and exception-only inputs supported.

Modes: 0 fixed ceil(B/8) byte bitmap, LSB first; 1 single Zstandard frame of mode 0; 2 positive LEB128 deltas of increasing block offsets (previous offset initially -1); 3 single Zstandard frame of mode 2. Unused bitmap bits zero. For compressed blocks, known frame content size <=ceil(B/8) for bitmap or <=3*count for delta; exactly one standard frame. Check actual cardinality, offset bounds, no trailing delta bytes, span and value bounds. Unknown flags and modes, nonminimal varints, impossible counts and invalid lengths rejected by the reference implementation within its tested scope.

Encoder selects per block by minimum payload length + varint length of that length, ties lower mode; Zstd level 3 default, levels 1..19 supported. Optional finite wheel search selects shortest full archive, ties first wheel. Compressed bytes need not be identical across library versions; decoded digest must match.

Archive opens resident compressed bytes, validates outer digest and header/directory; verify() checks all blocks and recomputes decoded digest. CLI verifies before query; low-level API callers must verify before trusting queries. contains(x) membership, rank(x) count strictly below x, select(k) zero-based ordinal. Pair-mode queries refer to stored lower members. pairs() reconstructs complementary members. Cache 0..32 decoded blocks. Opening hashes the whole compressed stream; no disk-backed random I/O. SHA-256 is integrity against a reliable digest, not authentication or error correction.

Formal scope: abstract coordinate, exception, block and fixed-sum reconstruction in PrimeCodecCore.lean, plus the conditional FileGrammar / conforming Reach acceptance and rejection results and honest evaluation completeness within the core profile in PrimeFullGrammar and PrimeIORefinement. See docs/LEDGER_DELTA_PROPOSED_061c_final.md and docs/LEDGER_DELTA_PROPOSED_064_FINAL.md. The proof does not establish universal equivalence of this Python parser, the C++ implementation, Zstd/SHA implementations or OS/interpreter execution. The Linux Lean authority is used under the checked cgroup envelope with trusted operator commands and explicit foreign contracts. The 1 GiB wire limit is not the 16 MiB production authority input profile; see authority_guard.PRODUCTION. Native compatibility and malformed-file tests are finite observations. No hostile-code sandbox, universal speed/compression, or primality claim.
