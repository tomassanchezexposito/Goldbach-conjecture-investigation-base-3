"""Authorized CLI; run the whole Python guard in the Linux resource envelope.
Exit 0 is the only success; callers must discard output on nonzero status."""
import sys
import argparse
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/"src/prmc"))
from authority_guard import run_authority, PRODUCTION, Outcome

def main():
    p=argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("authority",nargs="+",help="trusted pinned argv prefix")
    a=p.parse_args()
    r=run_authority(a.input,a.authority,PRODUCTION)
    if not r.accepted:
        print(r.outcome+": "+r.reason,file=sys.stderr)
        return {Outcome.INVALID:2,Outcome.RESOURCE_LIMIT:3}.get(r.outcome,4)
    print("set" if r.N is None else f"pair {r.N}")
    for v in r.values:
        print(v)
    return 0
if __name__=="__main__":sys.exit(main())
