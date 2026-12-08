"""Guard/interface robustness tests with a FAKE authority (finite tests, Linux).
usage: python3 test_guard.py SRC_PRMC_DIR"""
import dataclasses, json, os, sys, tempfile, time
sys.path[:0] = sys.argv[1].split(os.pathsep)
import authority_guard as g
import prmc

HERE = os.path.dirname(os.path.abspath(__file__))
FAKE = [sys.executable, os.path.join(HERE, "fake_authority.py")]
P = dataclasses.replace(g.PRODUCTION, name="test", wall_seconds=4, cpu_seconds=2, max_members=1000,
                        address_space=1 << 30, max_temp_file=8 << 20)


def main():
    res = {}
    with tempfile.TemporaryDirectory() as d:
        good = os.path.join(d, "good.prmc")
        open(good, "wb").write(prmc.encode([3, 5, 7], 1, 32))

        def check(name, mode, outcome, path=good, profile=P, **kw):
            t = time.monotonic()
            r = g.run_authority(path, [*FAKE, mode], profile)
            assert r.outcome == outcome, (name, r)
            for k, v in kw.items():
                assert getattr(r, k) == v, (name, k, getattr(r, k))
            res[name] = dict(outcome=r.outcome, seconds=round(time.monotonic() - t, 2))
            return r

        r = check("accept", "accept", g.Outcome.ACCEPTED, N=None, values=(3, 5, 7))
        assert r.output_sha256 == g.values_sha256([3, 5, 7])
        check("accept_pair", "accept_pair", g.Outcome.ACCEPTED, N=20, values=(3, 7))
        for m in ("empty", "truncated", "bad_mode", "nonincreasing", "leading_zero", "pair_not_lower", "too_big"):
            check("malformed_" + m, m, g.Outcome.UNAVAILABLE)
        check("stdout_flood", "flood_stdout", g.Outcome.RESOURCE_LIMIT)
        check("stderr_flood", "flood_stderr", g.Outcome.RESOURCE_LIMIT)
        r = check("timeout", "sleep", g.Outcome.RESOURCE_LIMIT)
        assert r.reason.startswith("wall-clock")
        for i in range(3):
            r = check(f"closed_pipes_deadline_{i}", "closed_pipes_sleep", g.Outcome.RESOURCE_LIMIT,
                  profile=dataclasses.replace(P, wall_seconds=0.6))
            assert r.reason.startswith("wall-clock")
        r = check("member_limit", "accept", g.Outcome.RESOURCE_LIMIT,
              profile=dataclasses.replace(P, max_members=2))
        assert r.reason == "member budget exceeded"
        check("timeout_with_grandchild", "grandchild_sleep", g.Outcome.RESOURCE_LIMIT)
        r = check("orphan_grandchild_rejected_and_killed", "orphan_grandchild", g.Outcome.UNAVAILABLE)
        check("cpu_limit", "cpu", g.Outcome.RESOURCE_LIMIT)
        r = check("aggregate_rss_limit", "rss", g.Outcome.RESOURCE_LIMIT,
                  profile=dataclasses.replace(P, max_tree_rss_kib=200 << 10))
        assert r.reason.startswith("aggregate anonymous RSS"), r.reason
        check("memory_limit", "memory", g.Outcome.UNAVAILABLE)   # MemoryError -> exit 1, never Invalid
        r = check("temp_file_limit_enforced", "write_big_file", g.Outcome.UNAVAILABLE)
        assert "File too large" in r.reason  # RLIMIT_FSIZE enforced; Python sees EFBIG, never Invalid
        check("exit2_invalid", "exit2", g.Outcome.INVALID)
        check("exit3_resource", "exit3", g.Outcome.RESOURCE_LIMIT)
        check("exit4_unavailable", "exit4", g.Outcome.UNAVAILABLE)
        check("exit1_unavailable", "exit1", g.Outcome.UNAVAILABLE)
        check("signal_unavailable", "segv", g.Outcome.UNAVAILABLE)
        # input-side conditions (authority never launched)
        check("directory_input", "accept", g.Outcome.UNAVAILABLE, path=d)
        link = os.path.join(d, "link"); os.symlink(good, link)
        check("symlink_input", "accept", g.Outcome.UNAVAILABLE, path=link)
        fifo = os.path.join(d, "fifo"); os.mkfifo(fifo)
        check("fifo_input", "accept", g.Outcome.UNAVAILABLE, path=fifo)
        big = os.path.join(d, "big.prmc"); open(big, "wb").truncate(P.max_file + 1)
        check("oversized_input_not_read", "accept", g.Outcome.RESOURCE_LIMIT, path=big)
        check("missing_input", "accept", g.Outcome.UNAVAILABLE, path=os.path.join(d, "none"))
        r = g.run_authority(good, ["/nonexistent/authority"], P)
        assert r.outcome == g.Outcome.UNAVAILABLE; res["authority_missing"] = r.outcome
        # strict APIs never return non-authorized data
        for m in ("exit2", "empty", "sleep", "mismatch"):
            try:
                if m == "mismatch":
                    g.decode_checked_file(good, [*FAKE, m], P)
                else:
                    g.decode_authorized_file(good, [*FAKE, m], P)
            except g.AuthorityError as e:
                res["strict_api_raises_" + m] = e.result.outcome
            else:
                raise AssertionError("authority bypass " + m)
        assert g.decode_checked_file(good, [*FAKE, "accept"], P) == (None, (3, 5, 7))
        res["checked_api_agreement"] = "Accepted"
        # Simulate replacement of the original path after Lean has accepted.
        # Cross-check must use the private snapshot, not reopen a new FIFO.
        original_run = g.run_authority
        def swap_after_authority(path, command, profile):
            assert path != good
            result = original_run(path, command, profile)
            os.unlink(good); os.mkfifo(good)
            return result
        g.run_authority = swap_after_authority
        try:
            assert g.decode_checked_file(good, [*FAKE, "accept"], P) == (None, (3, 5, 7))
        finally:
            g.run_authority = original_run
            os.unlink(good)
        res["snapshot_survives_path_replacement"] = "Accepted immutable snapshot"
        # no process from the test survives
        time.sleep(0.2)
        def survivors():
            out = []
            for pid in filter(str.isdigit, os.listdir("/proc")):
                try:
                    cmd = open(f"/proc/{pid}/cmdline", "rb").read()
                    state = open(f"/proc/{pid}/stat", "rb").read().rsplit(b")", 1)[1].split()[0]
                except OSError:
                    continue
                if b"fake_authority.py" in cmd and state != b"Z":
                    out.append(pid)
            return out
        for _ in range(50):          # killed processes may take a moment to disappear
            left = survivors()
            if not left:
                break
            time.sleep(0.1)
        assert not left, [(p, open(f"/proc/{p}/cmdline","rb").read(), open(f"/proc/{p}/stat").read()[:120]) for p in left]
        res["no_surviving_processes"] = True
    print(json.dumps({"status": "PASS", "checks": res}, sort_keys=True, indent=1))


if __name__ == "__main__":
    main()
