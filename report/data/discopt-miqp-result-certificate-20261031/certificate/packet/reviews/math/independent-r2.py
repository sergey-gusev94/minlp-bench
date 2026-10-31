"""Affected-only r2 exact-data recheck; no author or archived execution."""
from pathlib import Path
from fractions import Fraction as Q
import hashlib
import json
import math

OUT=Path(__file__).resolve().parent
BASE=OUT.parent.parent
EXPECTED="092c03c5865cdc6ab32cc81716c45eb20ed5b3243815989a7789f5cf9453c9b0"
checks=[]
def require(name,ok):
    if not ok:raise AssertionError(name)
    checks.append(name)
def digest(path):return hashlib.sha256(path.read_bytes()).hexdigest()
subject_path=BASE/"REVIEW-SUBJECT-r2.json"
require("r2_subject_hash",digest(subject_path)==EXPECTED)
subject=json.loads(subject_path.read_text())
for item in subject["files"]:
    path=BASE/item["path"]
    require("binding:"+item["path"],path.stat().st_size==item["bytes"] and digest(path)==item["sha256"])
old=json.loads((BASE/"history/review-subject-r1/math-checks.json").read_text())
new=json.loads((BASE/"math-checks.json").read_text())
old_checks={c["name"]:c for c in old["checks"]}
new_checks={c["name"]:c for c in new["checks"]}
added={
 "max_witness_normalized_once","max_exact_public_pair",
 "reviewer_sign_counterexample_floor","reviewer_double_sign_would_close_false",
 "reviewer_normalized_once_stays_open","min_exact_public_pair",
 "inverted_exact_pair_refused","exact_optimum_can_have_nonzero_delivered_gap",
 "zero_gap_does_not_reconstruct_endpoint","positive_absolute_gap_can_close"}
require("ten_new_assertions",new_checks.keys()-old_checks.keys()==added)
require("unchanged_prior_assertion_data",all(new_checks[k]==v for k,v in old_checks.items()))
require("new_record_count",new["named_assertions"]==len(new["checks"])==len(new_checks)==803)
require("new_record_pass_flags",all(c["passed"] is True for c in new["checks"]))

def directed(v,up):
    n=float(v)
    if (Q.from_float(n)<v if up else Q.from_float(n)>v):
        n=math.nextafter(n,math.inf if up else -math.inf)
    return Q.from_float(n)
def pair(sigma,L,v):
    if L>v:return "refused"
    return sigma*directed(v,True),sigma*directed(L,False)

normalized_floor=Q(1)-2-5
require("max_normalized_floor_and_witness",normalized_floor==-6)
require("max_public_pair",pair(-1,normalized_floor,normalized_floor)==(6,6))
require("min_public_pair",pair(1,-6,Q(-6))==(-6,-6))
require("inverted_pair_refusal",pair(1,1,Q(0))=="refused")
reviewer_floor=Q(0)-1
require("counterexample_price_floor",reviewer_floor==-1)
require("counterexample_bad_double_sign",pair(-1,reviewer_floor,Q(-1))==(1,1))
require("counterexample_correct_normalized_value",pair(-1,reviewer_floor,Q(1))==(-1,1))
v=1-Q(1,2**54)
down,up=directed(v,False),directed(v,True)
require("nonrepresentable_exact_equality_delivered_width",up-down==Q(1,2**53))
require("zero_tolerance_open",up-down>0)
require("positive_absolute_tolerance_closes",up-down<=Q(1,2**53))
for sign in (-1,1):
    for value in [Q(-1,3),Q(1,3),v,-v,Q(0)]:
        objective,bound=pair(sign,value,value)
        if sign==1:require("min_enclosure_"+str(len(checks)),bound<=value<=objective)
        else:require("max_enclosure_"+str(len(checks)),objective<=-value<=bound)
        require("sense_preserves_endpoint_gap_"+str(len(checks)),abs(objective-bound)==directed(value,True)-directed(value,False))
text=(BASE/"report-theory.tex").read_text()
require("fixed_report_definition",r"v=f(z)=\sigma f_{\mathrm{original}}(z)" in text)
require("fixed_report_primal_export",r"U=D_+(v)" in text)
require("fixed_report_consistency_guard",r"$L>v$" in text)
require("wrong_definition_removed",r"q=\sigma f(z)" not in text)
require("delivered_endpoint_gap",r"B=D_-(L)" in text and r"\Delta=U-B" in text)
require("zero_tolerance_rule",r"Zero tolerances require $U=B$" in text)
require("exact_and_float_gap_checks",r"\Delta\le\epsilon_a" in text and r"\Delta\le\epsilon_rH" in text and "floating returned-pair stopping test" in text)
readback=" ".join((BASE/"build-r7/readback.txt").read_text().split())
require("readback_has_corrected_definition","foriginal" in readback and "v = f (z)" in readback)
require("readback_has_interval_gap","Zero tolerances require" in readback and "exact optimum can therefore leave an open delivered interval" in readback)
result={"subject_sha256":EXPECTED,"checks_passed":len(checks),"files_verified":len(subject["files"]),"r1_unchanged_math_reused":True,"r1_new_sign_finding":"resolved","author_programs_executed":0,"archived_programs_executed":0,"native_solver_calls":0,"checks":checks}
(OUT/"independent-r2-results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="checks"},indent=2))
