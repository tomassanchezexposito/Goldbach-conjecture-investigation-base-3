"""Check exact licensed-file scope and preservation of original source bytes."""
import json,subprocess,sys
from pathlib import Path
root=Path(__file__).resolve().parents[1]
def git(*args):
    return subprocess.check_output(["git",*args],cwd=root,text=True).strip()
def need(x,msg):
    if not x: raise SystemExit(msg)
s=json.loads((root/"LICENSE_SCOPE.json").read_text())
inv=json.loads((root/"docs/PUBLICATION_066_INVENTORY.json").read_text())
allrows=s["licensed"]+s["withheld"]
need(len(allrows)==len({x["path"] for x in allrows})==47,"scope overlap or missing path")
need({x["path"]:x["git_blob"] for x in allrows}=={x["path"]:x["git_blob"] for x in inv["proposed_source_selection"]},"candidate set mismatch")
for x in allrows:
    need(git("rev-parse","HEAD:"+x["path"])==x["git_blob"]==git("rev-parse",s["source_commit"]+":"+x["path"]),"source changed: "+x["path"])
for x in s["licensed"]:
    need(x["license"]=="Apache-2.0" and not x["path"].startswith(("publications/","experiments/publication-stage063/","results/")),"unexpected scope")
need(git("rev-parse","HEAD:"+s["license_text_path"])==s["license_text_git_blob"],"license text mismatch")
need(not (root/"LICENSE").exists() and not (root/"LICENSE.txt").exists(),"blanket root license")
need(not any(l.strip().startswith("license:") for l in (root/"CITATION.cff").read_text().splitlines()),"global CFF license")
need(s["publication_allowed"] is False,"release gate must remain blocked")
need("Copyright 2026 Tomás Sánchez Expósito" in (root/"NOTICE.md").read_text(),"missing attached notice")
changes=set(git("diff","--name-only",s["preparation_commit"],"HEAD").splitlines())
expected={"LICENSE_SCOPE.json","LICENSES/Apache-2.0.txt","NOTICE.md","README.md","docs/LEDGER_DELTA_PROPOSED_066.md","tools/check_scoped_license_066.py",".github/workflows/publication-stage066-license.yml",".github/workflows/publication-stage066.yml"}
need(changes==expected,"unexpected changes: "+str(changes^expected))
out={"status":"PASS","licensed":len(s["licensed"]),"withheld":len(s["withheld"]),"unchanged_source_blobs":len(allrows),"publication_allowed":False,"head":git("rev-parse","HEAD"),"scope":"Git identity and scope only; no independent legal opinion"}
print(json.dumps(out,indent=2))
if len(sys.argv)>1:Path(sys.argv[1]).write_text(json.dumps(out,indent=2)+"\n")
