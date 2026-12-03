#!/usr/bin/env python3
"""Fail-closed POST-9400 gate. No research or deployment performed here."""
import argparse
import json
from pathlib import Path
import sys

def decision(policy, action):
    if policy.get("id") != "POST9400-ADMISSION" or policy.get("mode") != "STOP_AND_ESCALATE":
        return False
    if policy.get("human_review_status") != "PENDING" or policy.get("new_candidate_status") != "NONE":
        return False
    allowed = {"recover_sources", "review_existing_proofs", "archived_regression",
               "pinned_formal_rebuild", "prepare_review_dossier", "integrity_audit"}
    return (action in allowed and action in policy.get("allowed_actions", [])
            and action not in policy.get("blocked_actions", []))

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action")
    parser.add_argument("--policy", type=Path,
                        default=Path(__file__).resolve().parents[1] / "review/POST_9400_ADMISSION.json")
    args = parser.parse_args()
    try:
        policy = json.loads(args.policy.read_text(encoding="utf-8"))
        ok = isinstance(policy, dict) and decision(policy, args.action)
    except (OSError, ValueError, TypeError):
        ok = False
    print(json.dumps({"action": args.action, "decision": "ALLOW" if ok else "DENY",
                      "scope": "admission check only; no action executed"}))
    return 0 if ok else 2

if __name__ == "__main__":
    sys.exit(main())
