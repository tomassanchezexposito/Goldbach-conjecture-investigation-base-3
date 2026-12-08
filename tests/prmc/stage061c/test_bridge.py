"""Directed tests of the REAL Lean authority through the 06.1c guard (finite tests).
usage: python3 test_bridge.py SRC_PATHS AUTHORITY_ARGV_JSON HELPER [MUTATIONS]
AUTHORITY_ARGV_JSON is the argv prefix WITHOUT the helper, e.g.
  '["lean","--run","PrimeAuthorityIO.lean"]'  or  '["/path/prmc-authority"]'
Results are computational observations; theorems are in PrimeIORefinement.lean."""
import dataclasses, hashlib, json, os, random, sys, tempfile, time
sys.path[:0] = sys.argv[1].split(os.pathsep)
import authority_guard as g
import prmc

AUTH = json.loads(sys.argv[2])
HELPER = os.path.abspath(sys.argv[3])
MUT = int(sys.argv[4]) if len(sys.argv) > 4 else 64
HERE = os.path.dirname(os.path.abspath(__file__))
PROF = dataclasses.replace(g.DEVELOPMENT, wall_seconds=float(os.environ.get("PRMC_TEST_WALL", "600")),
                           address_space=int(os.environ.get("PRMC_TEST_AS", str(8 << 30))))
ENV = {k: os.environ[k] for k in ("LEAN_PATH", "LD_LIBRARY_PATH") if k in os.environ}
A, I, R, U = g.Outcome.ACCEPTED, g.Outcome.INVALID, g.Outcome.RESOURCE_LIMIT, g.Outcome.UNAVAILABLE


def signed(body):
    return bytes(body) + hashlib.sha256(bytes(body)).digest()


def build(values, W, B, blocks, N=None, exceptions=(), count=None, span=None, digest=None):
    """Explicit wire construction (bypasses the encoder's choices)."""
    flag = b"\x00" if N is None else b"\x01"
    cnt = len(values) if count is None else count
    if span is None:
        span = max((k * B + o for k, offs, _, _ in blocks for o in offs), default=-1) + 1
    head = prmc.MAGIC + flag + b"".join(map(prmc.uv, [W, B, cnt, len(exceptions), len(blocks), span]))
    if N is not None:
        head += prmc.uv(N)
    head += digest if digest is not None else prmc.canonical_hash(values, N)
    ex, prev = b"", None
    for x in exceptions:
        ex += prmc.uv(x if prev is None else x - prev); prev = x
    d, pay, pk = b"", b"", -1
    for key, offs, mode, payload in blocks:
        d += prmc.uv(key - pk) + prmc.uv(len(offs)) + bytes([mode]) + prmc.uv(len(payload))
        pay += payload; pk = key
    return signed(head + ex + d + pay)


def mode_payload(offs, B, mode):
    return prmc.payloads(offs, B, 3)[mode]


def big_window(frame, window_log=24):
    """Rewrite a single-segment frame header as non-single-segment with a declared window of
    2**window_log bytes and a 4-byte frame content size (RFC 8878 3.1.1.1)."""
    fhd = frame[4]
    assert fhd & 0x20 and fhd & 0x03 == 0
    fcs_flag = fhd >> 6
    size = {0: 1, 1: 2, 2: 4, 3: 8}[fcs_flag]
    v = int.from_bytes(frame[5:5 + size], "little") + (256 if size == 2 else 0)
    wd = bytes([(window_log - 10) << 3])
    return frame[:4] + bytes([0x80]) + wd + v.to_bytes(4, "little") + frame[5 + size:]


def python_view(blob):
    try:
        a = prmc.Archive(blob, 0)
        if not a.verify():
            return ("reject",)
        return ("accept", a.N, tuple(a.values()))
    except (prmc.FormatError, ValueError, OverflowError, MemoryError) as e:
        return ("reject",)


def main():
    rows, failures = [], []
    t_all = time.monotonic()
    with tempfile.TemporaryDirectory() as d:
        def run(name, blob, expect, helper=None, compare_python=True, path=None):
            p = path or os.path.join(d, f"case{len(rows)}.prmc")
            if path is None:
                open(p, "wb").write(blob)
            hp = helper or [HELPER]
            r = g.run_authority(p, [*AUTH, *hp], PROF, env=ENV)
            row = dict(case=name, expected=expect, outcome=r.outcome, seconds=r.wall_seconds,
                       peak_tree_rss_kib=r.peak_tree_rss_kib, count=len(r.values), reason=r.reason[:160])
            ok = r.outcome == expect
            if compare_python and blob is not None:
                pv = python_view(blob)
                row["python"] = pv[0]
                if r.outcome == A:
                    ok = ok and pv == ("accept", r.N, r.values)
                elif r.outcome == I:
                    ok = ok and pv == ("reject",)
            row["status"] = "PASS" if ok else "FAIL"
            rows.append(row)
            if not ok:
                failures.append(row)
            return r

        # --- the 16 + 3 historical replay cases, on the new exit-status contract
        cases = [([], 1, 64, None), ([0, 2, 17, 1001, prmc.MAX_INT], 210, 64, None), ([3, 5, 7, 9], 210, 64, 100),
                 (list(range(0, 512, 2)), 1, 512, None)]
        gr = random.Random(6108)
        for i in range(8):
            cases.append((sorted({gr.randrange(1024) for _ in range(30)}), gr.choice([1, 30, 210]), gr.choice([32, 128]), None))
        for i, (xs, W, B, N) in enumerate(cases):
            r = run(f"replay_valid_{i}", prmc.encode(xs, W, B, N), A)
        for mode in range(4):
            xs, B = [1, 3, 7], 16
            run(f"replay_mode_{mode}", build(xs, 1, B, [(0, xs, mode, mode_payload(xs, B, mode))]), A)
        b = prmc.encode([3, 5, 7], 1, 32)
        run("replay_invalid_truncated", b[:-1], I)
        run("replay_invalid_outer_digest", b[:-1] + bytes([b[-1] ^ 1]), I)
        body = bytearray(b[:-32]); c = prmc.Cursor(body); c.take(6)
        for _ in range(6): c.var()
        body[c.pos] ^= 1
        run("replay_invalid_inner_digest_resigned", signed(body), I)

        # --- directed format cases
        good = prmc.encode([3, 5, 7, 11, 13], 30, 32)
        for cut in (0, 1, 5, 40, 69, len(good) - 33, len(good) - 1):
            run(f"truncated_at_{cut}", good[:cut], I)
        run("cardinality_inflated", build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 0, mode_payload([1, 3, 7], 16, 0))], count=4), I)
        run("span_wrong", build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 0, mode_payload([1, 3, 7], 16, 0))], span=9), I)
        p0 = mode_payload([1], 16, 0)
        run("duplicate_block_key", build([1, 17], 1, 16, [(0, [1], 0, p0), (0, [1], 0, p0)], span=18), I)
        run("regular_exception", build([1, 2], 2, 16, [(0, [0], 0, mode_payload([0], 16, 0))], exceptions=[1], span=1), I)
        run("exceptions_only", build([0, 2, 4], 2, 16, [], exceptions=[0, 2, 4], span=0), A)
        run("empty_set", prmc.encode([], 1, 16), A)
        run("w1_identity", prmc.encode(list(range(50)), 1, 8), A)
        run("max_int_member", prmc.encode([prmc.MAX_INT], 1, 16), A)
        run("pair_max_N", prmc.encode([1, 3], 1, 16, prmc.MAX_INT), A)
        over = prmc.MAX_INT + 1
        run("exception_2_256", build([over], 2, 16, [], exceptions=[over], span=0), I)
        pb = bytearray(mode_payload([1], 12, 0)); pb[-1] |= 0x80   # unused bitmap bit set
        run("bitmap_padding_bit", build([1], 1, 12, [(0, [1], 0, bytes(pb))]), I)
        z = prmc.compress(mode_payload([1, 3, 7], 16, 0))
        run("zstd_bitmap_ok", build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 1, z)]), A)
        run("zstd_concatenated", build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 1, z + z)]), I)
        run("zstd_truncated", build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 1, z[:-1])]), I)
        zbig = prmc.compress(bytes(3))   # 3 raw bytes > ceil(16/8)=2 output limit
        run("zstd_output_limit", build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 1, zbig)]), I)
        # well-formed frame whose window exceeds the 8 MiB profile -> ResourceLimit, not Invalid
        run("zstd_window_over_profile", build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 1, big_window(z))]), R,
            compare_python=False)
        # duplicate queries: identical (limit, bytes) for several blocks
        Bd = 64; zb = prmc.compress(mode_payload([5], Bd, 0))
        vals = [k * Bd + 5 for k in range(40)]
        run("duplicate_queries", build(vals, 1, Bd, [(k, [5], 1, zb) for k in range(40)]), A)
        # cumulative raw-work budget (historical stress fixture, valid but beyond profile)
        Bs, n = 1 << 20, 1025
        ps = prmc.compress(b"\x01" + bytes(Bs // 8 - 1))
        vs = [i * Bs for i in range(n)]
        run("raw_work_over_profile", build(vs, 1, Bs, [(i, [0], 1, ps) for i in range(n)]), R, compare_python=False)

        # --- environment / helper failures: never Invalid unless the format contract says so
        def fake(kind):
            """single-path executable wrapper (the authority takes exactly one helper path)"""
            w = os.path.join(d, "helper_" + kind.replace(":", "_"))
            with open(w, "w") as f:
                f.write(f"#!{sys.executable}\nimport os, sys\n"
                        f"os.execv({sys.executable!r}, [{sys.executable!r}, "
                        f"{os.path.join(HERE, 'fake_helper.py')!r}, {kind!r}, {HELPER!r}, *sys.argv[1:]])\n")
            os.chmod(w, 0o755)
            return [w]
        zf = build([1, 3, 7], 1, 16, [(0, [1, 3, 7], 1, z)])
        run("helper_fail_outer_sha", zf, U, helper=fake("fail_nth:0"), compare_python=False)
        run("helper_fail_zstd", zf, U, helper=fake("fail_nth:1"), compare_python=False)
        run("helper_fail_inner_sha", zf, U, helper=fake("fail_nth:2"), compare_python=False)
        run("helper_short_sha", zf, U, helper=fake("short_sha"), compare_python=False)
        run("helper_oversized_zstd_output", zf, U, helper=fake("long_zstd"), compare_python=False)
        run("helper_no_output", zf, U, helper=fake("no_output"), compare_python=False)
        run("helper_signal", zf, U, helper=fake("signal"), compare_python=False)
        run("helper_sha_exit3_is_not_invalid", zf, U, helper=fake("invalid_sha"), compare_python=False)
        run("helper_profile_exit4", zf, R, helper=fake("profile_zstd"), compare_python=False)
        run("helper_missing", zf, U, helper=["/nonexistent/helper"], compare_python=False)
        # outside the contract: a lying helper is NOT detectable (documented trust frontier)
        r = run("helper_lies_outer_sha_OUTSIDE_CONTRACT", zf, I, helper=fake("lie_sha"), compare_python=False)
        r = run("helper_lies_inner_sha_OUTSIDE_CONTRACT", zf, I, helper=fake("lie_sha_inner"), compare_python=False)
        old = PROF
        globals()["PROF"] = dataclasses.replace(PROF, wall_seconds=30)
        run("helper_timeout", zf, R, helper=fake("sleep"), compare_python=False)
        globals()["PROF"] = old
        # --- input-side
        run("input_directory", None, U, path=d, compare_python=False)
        fifo = os.path.join(d, "fifo"); os.mkfifo(fifo)
        run("input_fifo", None, U, path=fifo, compare_python=False)
        big = os.path.join(d, "big.prmc"); open(big, "wb").truncate(16 * 1024 * 1024 + 1)
        run("input_over_16MiB", None, R, path=big, compare_python=False)

        # --- seeded re-signed mutation campaign (Lean vs Python, classified)
        gm = random.Random(610320)
        corpus = [prmc.encode(sorted({gm.randrange(4096) for _ in range(gm.randrange(1, 40))}),
                              gm.choice([1, 6, 30, 210]), gm.choice([16, 64, 256]),
                              gm.choice([None, 8194])) for _ in range(16)]
        corpus = [c for c in corpus if python_view(c)[0] == "accept"]
        stats = dict(rejected_both=0, accepted_same=0, accepted_semantically_equivalent=0, disagreement=0)
        for i in range(MUT):
            base = corpus[i % len(corpus)]
            body = bytearray(base[:-32]); pos = gm.randrange(len(body)); body[pos] ^= 1 << gm.randrange(8)
            blob = signed(body)
            p = os.path.join(d, f"mut{i}.prmc"); open(p, "wb").write(blob)
            r = g.run_authority(p, [*AUTH, HELPER], PROF, env=ENV)
            pv = python_view(blob)
            ov = python_view(base)
            if r.outcome == I and pv == ("reject",):
                stats["rejected_both"] += 1
            elif r.outcome == A and pv == ("accept", r.N, r.values):
                key = "accepted_same" if pv == ov else "accepted_semantically_equivalent"
                stats[key] += 1
            else:
                stats["disagreement"] += 1
                failures.append(dict(case=f"mutation_{i}", pos=pos, lean=r.outcome, python=pv[0], reason=r.reason[:200]))
        rows.append(dict(case="mutation_campaign", seed=610320, mutations=MUT, **stats,
                         status="PASS" if stats["disagreement"] == 0 else "FAIL"))
    out = dict(status="PASS" if not failures else "FAIL", failures=failures, cases=rows,
               seconds=round(time.monotonic() - t_all, 1))
    print(json.dumps(out, indent=1))
    sys.exit(0 if not failures else 1)


if __name__ == "__main__":
    main()
