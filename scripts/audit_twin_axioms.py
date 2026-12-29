import re,sys
from pathlib import Path
allowed={"propext","Classical.choice","Quot.sound"}
expected={
"TwinOrigin3":"coordinates geometry twin_iff_survives exclusion_exact product_identity prime_three_never_divides first_hundred".split(),
"TwinOrigin3Audit":"no_double_divisor plus_anchor plus_progression minus_anchor clipped_intersection finite_survivor residual_iff twin_case_three wheel_period plus_membership minus_membership".split()}
for module,names in expected.items():
    data=(Path(sys.argv[1])/(module+".log")).read_text()
    assert not re.search(r"\berror:|sorryAx|\bsorry\b|\badmit\b",data)
    observed={}
    for name,body in re.findall(r"'([^']+)' depends on axioms: \[(.*?)\]",data,re.S):
        assert name not in observed
        observed[name]={x.strip() for x in body.split(",") if x.strip()}
    for name in re.findall(r"'([^']+)' does not depend on any axioms",data):
        assert name not in observed
        observed[name]=set()
    assert set(observed)=={module+"."+n for n in names},observed
    assert all(v<=allowed for v in observed.values()),observed
    print(f"PASS {module}: {len(names)} expected declarations; allowed axioms only")
