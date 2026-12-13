"""V28 amendment evidence: PLAN-VP-MONO (amended definition, scripts/plan_qc.py) on v07, variant B and the two
rims-dark diagnostic renders. Runs plan_qc.v08_checks with a recording stub and keeps only PLAN-VP-MONO.
python3 stages/blocking/v08/diag/vp_mono_amend.py  (from productions/micaf_ident01)"""
import sys
from pathlib import Path
sys.path.insert(0, "scripts")
import plan_qc as Q

class Rep:
    def __init__(self): self.rows = []
    def check(self, cid, val, op, lim, why): self.rows.append((cid, val, op, lim, why))
    def note(self, s): pass

D = Path("stages/blocking/v08/diag")
for label, vdir in (("v07", Path("stages/blocking/v07")), ("variant B (cB)", D / "cB"),
                    ("variant B, rims dark (cBr)", D / "cBr"), ("v07, rims dark (c07r)", D / "c07r")):
    r = Rep()
    try:
        Q.v08_checks(r, vdir, (320, 180))
    except Exception as e:                       # later checks may need frames a splice does not have
        pass
    for cid, val, op, lim, why in r.rows:
        if cid == "PLAN-VP-MONO":
            print(f"| {label} | {val} | {op} {lim} | {why[:400]} |")
