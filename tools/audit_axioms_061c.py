#!/usr/bin/env python3
"""Axiom/escape audit for the 06.1c closure (Lean logs produced with #print axioms).
usage: audit_axioms_061c.py SRC_DIR LOG_DIR
Checks, per module: every `#print axioms X` in the source has exactly one log row,
dependencies are a subset of {propext, Classical.choice, Quot.sound}, the expected count
matches, and no source contains sorry/admit/native_decide/unsafe/axiom/implemented_by/extern."""
import pathlib, re, sys

EXPECTED = {
    "PrimeCodecCore": 13, "PrimeWireVar": 8, "PrimeWireStructure": 16,
    "PrimeWireSemantics": 12,          # 11 certified + bitmapOffsets_eq_fast (06.1c)
    "PrimeArchiveRefinement": 11, "PrimeWireContracts": 14, "PrimeAuthority": 5,
    "PrimeIndependentGrammar": 13, "PrimeHeaderGrammar": 4, "PrimeFullGrammar": 8,
    "PrimeIORefinement": 25,           # new (06.1c)
}
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}
FORBIDDEN = re.compile(r"\b(sorry|admit|native_decide|unsafe|implemented_by|extern)\b|^\s*axiom\s", re.M)


def strip_comments(t):
    t = re.sub(r"/-.*?-/", "", t, flags=re.S)
    return re.sub(r"--[^\n]*", "", t)


def main(src, logs):
    src, logs = pathlib.Path(src), pathlib.Path(logs)
    total = 0
    for mod, count in EXPECTED.items():
        text = (src / f"{mod}.lean").read_text()
        bad = FORBIDDEN.findall(strip_comments(text))
        assert not bad, (mod, "forbidden token", bad)
        names = re.findall(r"^#print axioms\s+(\S+)", text, re.M)
        ns = re.search(r"^namespace\s+(\S+)", text, re.M)
        full = sorted((ns.group(1) + "." + n) if ns and "." not in n else n for n in names)
        log = (logs / f"{mod}.log").read_text()
        assert "error" not in log.lower().replace("errors", ""), (mod, "error in log")
        rows = re.findall(r"'([^']+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)", log)
        assert len(names) == count, (mod, len(names), count)
        assert sorted(n for n, _ in rows) == full, (mod, "log/source mismatch")
        for n, d in rows:
            deps = {x.strip() for x in d.split(",") if x.strip()}
            assert deps <= ALLOWED, (mod, n, deps)
        total += count
        print(f"PASS: {mod} {count}")
    io = (src / "PrimeAuthorityIO.lean").read_text()
    bad = FORBIDDEN.findall(strip_comments(io))
    assert not bad, ("PrimeAuthorityIO", bad)
    print(f"TOTAL: {total}")


if __name__ == "__main__":
    main(*sys.argv[1:3])
