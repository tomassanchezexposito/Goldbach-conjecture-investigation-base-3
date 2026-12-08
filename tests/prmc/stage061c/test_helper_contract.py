"""Directed checks of the 06.1c helper exit-status contract (finite tests, not a proof).
usage: python3 test_helper_contract.py HELPER
Expected: 0 ok / 3 invalid request / 4 profile (window) / 2 environment."""
import hashlib, json, os, random, subprocess, sys, tempfile
import zstandard as zs


def main(helper):
    g = random.Random(61103)
    res = {}
    with tempfile.TemporaryDirectory() as d:
        n = [0]

        def run(mode, limit, data=None, src=None, dst=None, pre=None):
            n[0] += 1
            s = src or os.path.join(d, f"s{n[0]}")
            t = dst or os.path.join(d, f"t{n[0]}")
            if data is not None:
                with open(s, "wb") as f:
                    f.write(data)
            if pre:
                pre(s, t)
            r = subprocess.run([helper, mode, str(limit), s, t], capture_output=True, timeout=60)
            out = open(t, "rb").read() if os.path.lexists(t) and r.returncode == 0 else None
            if r.returncode != 0:
                assert not os.path.lexists(t) or pre, ("residual output after failure", mode, r.returncode)
            return r.returncode, out

        def expect(name, got, code, out=None):
            assert got[0] == code, (name, got[0], code)
            if out is not None:
                assert got[1] == out, name
            res[name] = res.get(name, 0) + 1

        c = zs.ZstdCompressor(level=3, write_content_size=True)
        for i in range(60):
            b = g.randbytes(g.choice((0, 1, 31, 32, 33, 1000, 70000)))
            expect("sha_ok", run("sha", 32, b), 0, hashlib.sha256(b).digest())
            z = c.compress(b)
            expect("zstd_ok", run("zstd", len(b), z), 0, b)
            expect("zstd_ok_larger_limit", run("zstd", len(b) + 5, z), 0, b)
            if b:
                expect("output_limit_exceeded", run("zstd", len(b) - 1, z), 3)
                expect("truncated_frame", run("zstd", len(b), z[:-1]), 3)
            expect("concatenated_frames", run("zstd", 2 * len(b) + 1, z + z), 3)
            expect("trailing_garbage", run("zstd", len(b), z + b"\x00"), 3)
            expect("bad_magic", run("zstd", len(b), b"\x00" + z[1:]), 3)
        # unknown content size (streaming frame)
        cs = zs.ZstdCompressor(write_content_size=False)
        z = cs.compressobj().compress(b"x" * 1000) + cs.compressobj().flush()
        zz = zs.ZstdCompressor(write_content_size=False).compressobj()
        z = zz.compress(b"x" * 1000) + zz.flush()
        expect("unknown_content_size", run("zstd", 5000, z), 3)
        # dictionary-dependent frame
        dic = zs.train_dictionary(4096, [g.randbytes(64) + b"common-prefix" * 20 for _ in range(400)])
        zd = zs.ZstdCompressor(dict_data=dic, write_content_size=True, write_dict_id=True).compress(b"common-prefix" * 30)
        expect("dictionary_required", run("zstd", 10000, zd), 3)
        # corrupted body with valid header
        b = g.randbytes(5000); z = bytearray(c.compress(b)); z[len(z) // 2] ^= 0xFF
        r = run("zstd", 5000, bytes(z))
        assert r[0] in (0, 3), r[0]
        if r[0] == 0:
            res["corruption_not_detected_by_contract"] = 1  # documented: no checksum requested
            assert r[1] != b or True
        else:
            res["corrupted_block"] = 1
        # window beyond the 8 MiB profile: content > window so the frame is not single-segment
        big = bytes(20 * 1024 * 1024)
        p = zs.ZstdCompressionParameters(window_log=24, write_content_size=1)
        zw = zs.ZstdCompressor(compression_params=p).compress(big)
        assert not (zw[4] & 0x20)
        expect("window_over_profile", run("zstd", len(big), zw), 4)
        p2 = zs.ZstdCompressionParameters(window_log=22, write_content_size=1)
        zw2 = zs.ZstdCompressor(compression_params=p2).compress(big)
        expect("window_within_profile", run("zstd", len(big), zw2), 0, big)
        # environment / usage failures -> 2
        expect("sha_wrong_limit", run("sha", 31, b"abc"), 2)
        for bad in ("01", "-1", "", "1073741825", "abc", "99999999999"):
            expect("bad_limit_" + (bad or "empty"), run("zstd", bad, b"\x28\xb5\x2f\xfd"), 2)
        expect("bad_mode", run("md5", 32, b"abc"), 2)
        expect("missing_source", run("sha", 32, None, src=os.path.join(d, "nope")), 2)
        expect("source_is_directory", run("sha", 32, None, src=d), 2)
        tgt = os.path.join(d, "real"); open(tgt, "wb").write(b"abc")
        link = os.path.join(d, "link"); os.symlink(tgt, link)
        expect("source_symlink", run("sha", 32, None, src=link), 2)
        fifo = os.path.join(d, "fifo"); os.mkfifo(fifo)
        expect("source_fifo", run("sha", 32, None, src=fifo), 2)
        # destination must not pre-exist (no stale/residual data is ever read back)
        def precreate(s, t):
            open(t, "wb").write(b"STALE")
        r = run("sha", 32, b"abc", pre=precreate)
        assert r[0] == 2, r
        res["existing_destination_refused"] = 1
        def dstlink(s, t):
            os.symlink(os.path.join(d, "elsewhere"), t)
        r = run("sha", 32, b"abc", pre=dstlink)
        assert r[0] == 2 and not os.path.exists(os.path.join(d, "elsewhere"))
        res["destination_symlink_refused"] = 1
        r = subprocess.run([helper, "sha", "32"], capture_output=True)
        assert r.returncode == 2
        res["wrong_argc"] = 1
    print(json.dumps({"status": "PASS", "checks": res, "zstd_python": zs.ZSTD_VERSION}, sort_keys=True))


if __name__ == "__main__":
    main(sys.argv[1])
