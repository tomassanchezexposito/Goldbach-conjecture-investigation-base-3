"""Run the REAL Lean authority on the original fixtures through the guard (06.1c, obligation C).
usage: python3 run_fixtures.py SRC_PATHS FIXTURE_DIR OUT_DIR PROFILE AUTHORITY_ARGV_JSON HELPER
Writes OUT_DIR/<fixture>.txt with the authority's exact stdout (reconstructed and checked
against the SHA-256 of the raw stdout) and OUT_DIR/fixtures_lean.jsonl with metrics."""
import dataclasses, hashlib, json, os, sys
sys.path[:0] = sys.argv[1].split(os.pathsep)
import authority_guard as g

fixdir, out, prof_name, argv, helper = sys.argv[2], sys.argv[3], sys.argv[4], json.loads(sys.argv[5]), sys.argv[6]
os.makedirs(out, exist_ok=True)
prof = getattr(g, prof_name)
rows = json.load(open(os.path.join(fixdir, "expected_python_observation.json")))
ok = True
with open(os.path.join(out, "fixtures_lean.jsonl"), "w") as log:
    for row in rows:
        path = os.path.join(fixdir, row["file"])
        r = g.run_authority(path, [*argv, helper], prof)
        rec = dict(file=row["file"], profile=dataclasses.asdict(prof), outcome=r.outcome, reason=r.reason,
                   exit_status=r.exit_status, input_sha256=r.input_sha256, N=r.N, count=len(r.values),
                   output_sha256_decimal_lf=r.output_sha256, stdout_sha256=r.stdout_sha256,
                   wall_seconds=r.wall_seconds, peak_tree_rss_kib=r.peak_tree_rss_kib,
                   peak_tree_anon_kib=r.peak_tree_anon_kib,
                   max_child_rss_kib=r.max_child_rss_kib)
        good = (r.accepted and r.input_sha256 == row["sha256"] and r.N == row["N"]
                and len(r.values) == row["count"] and r.output_sha256 == row["sequence_sha256_decimal_lf"])
        if r.accepted:
            text = ("set\n" if r.N is None else f"pair {r.N}\n") + "".join(f"{v}\n" for v in r.values)
            data = text.encode("ascii")
            good = good and hashlib.sha256(data).hexdigest() == r.stdout_sha256
            open(os.path.join(out, row["file"] + ".txt"), "wb").write(data)
        rec["matches_expected_metadata"] = good
        ok = ok and good
        log.write(json.dumps(rec, sort_keys=True) + "\n")
        print(json.dumps(rec, sort_keys=True), flush=True)
sys.exit(0 if ok else 1)
