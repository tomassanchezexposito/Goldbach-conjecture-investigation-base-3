"""Validate the exact printed audit targets and their permitted axioms."""
import pathlib
import re
import sys

source, logs = map(pathlib.Path, sys.argv[1:])
modules = {
    "ThreeCaseCoverage": 13,
    "ThreeCaseSieve": 20,
    "ThreeCaseIntersections": 39,
    "ThreeCaseExceptional": 15,
    "AuditStage77": 3,
    "ThreeCaseObstruction": 9,
    "ThreeCaseResidualCounting": 26,
    "ThreeCaseSignedBalance": 10,
    "ThreeCaseBalanceDeficit": 10,
    "ThreeCaseBalanceCoverage": 12,
    "ThreeCaseRefinedBalance": 21,
    "ThreeCaseFactorCounting": 23,
    "ThreeCaseWheel": 11,
    "ThreeCaseMomentTransfer": 8,
    "ThreeCaseContinuousDensity": 5,
    "ThreeCaseExactConvolution": 11,
}
allowed = {"propext", "Classical.choice", "Quot.sound"}
pattern = re.compile(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)")
count = 0
for mod, expected_count in modules.items():
    text = (source / (mod + ".lean")).read_text()
    names = re.findall(r"^#print axioms\s+(\S+)", text, re.M)
    expected = [n if "." in n else f"{mod}.{n}" for n in names]
    rows = pattern.findall((logs / (mod + ".log")).read_text())
    actual = [name for name, _ in rows]
    if len(expected) != expected_count or sorted(expected) != sorted(actual):
        raise SystemExit(f"{mod}: audit target mismatch: expected {expected}, got {actual}")
    for name, dependencies in rows:
        axioms = {s.strip() for s in dependencies.split(",") if s.strip()}
        if not axioms <= allowed:
            raise SystemExit(f"{name}: unexpected axioms {axioms - allowed}")
    count += len(rows)
    print(f"{mod}: {len(rows)} audits PASS")
if count != 236:
    raise SystemExit(f"Unexpected audit total: {count}")
print(f"PASS: {count} audits; only {', '.join(sorted(allowed))} permitted.")
