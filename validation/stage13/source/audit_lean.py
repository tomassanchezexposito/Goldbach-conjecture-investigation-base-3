import re,sys,pathlib
s=pathlib.Path(sys.argv[1]).read_text();expected=int(sys.argv[2]);reports=re.findall(r"'([^']+)' (?:depends on axioms: \[(.*?)\]|does not depend on any axioms)",s)
assert len(reports)==expected and len({n for n,_ in reports})==expected,reports
for n,a in reports:assert {x.strip() for x in a.split(',') if x.strip()}<={'propext','Classical.choice','Quot.sound'},(n,a)
