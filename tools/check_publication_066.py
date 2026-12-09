"""Verify the bounded editorial candidate, not legal clearance or a new theorem."""
import hashlib,json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git",*args],cwd=root,text=True).strip()
def require(ok,why):
    if not ok: raise SystemExit(why)
inv=json.loads((root/"docs/PUBLICATION_066_INVENTORY.json").read_text())
cff=(root/"CITATION.cff").read_text()
base=inv["base_commit"]
require(inv["release_allowed"] is False and inv["license_decision"]=="PENDING_RIGHTSHOLDER_APPROVAL","release gate must remain blocked")
require(not (root/"LICENSE").exists(),"unapproved root license")
require("cff-version: 1.2.0" in cff.splitlines() and "type: software" in cff.splitlines() and not any(line.strip().startswith(("license:", "doi:", "version:", "date-released:")) for line in cff.splitlines()),"citation claims")
allowed={"CITATION.cff","docs/PUBLICATION_066_INVENTORY.json","docs/PUBLICATION_066.md","tools/check_publication_066.py",".github/workflows/publication-stage066.yml","docs/LEDGER_DELTA_PROPOSED_066.md"}
changes=set(git("diff","--name-only",base,"HEAD").splitlines())
require(changes==allowed,"unexpected or missing candidate change")
paths=inv["proposed_source_selection"]
require(len(paths)==len({x["path"] for x in paths}),"duplicate proposed source path")
for x in paths:
    p=x["path"]
    require(not p.startswith("experiments/publication-stage063/"),"GPL-linked benchmark source excluded")
    require(git("rev-parse",base+":"+p)==x["git_blob"]==git("rev-parse","HEAD:"+p),"source blob mismatch: "+p)
require(any(x["name"]=="SDSL-lite" and "GPL" in x["license"] for x in inv["components"]),"missing GPL notice")
require(any(x["name"]=="UCI Steel Industry Energy Consumption" and x["license"]=="CC-BY-4.0" for x in inv["components"]),"missing data attribution")
out={"status":"PASS","publication_allowed":False,"base":base,"head":git("rev-parse","HEAD"),"source_blobs":len(paths),"dependency_entries":len(inv["components"]),"changed_paths":sorted(changes),"scope":"metadata and Git identity checks only; no legal clearance, compilation or human review"}
print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+"\n")
