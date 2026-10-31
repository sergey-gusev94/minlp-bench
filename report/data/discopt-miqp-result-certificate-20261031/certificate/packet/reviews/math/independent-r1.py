"""Independent stdlib exact-data review. Never executes author/archived code.

Only synthetic finite-domain arithmetic is enumerated. Source fixtures use
closed-form arithmetic and specified witnesses, never source-model search.
"""
from pathlib import Path
from fractions import Fraction as Q
import hashlib
import json
import math

OUT = Path(__file__).resolve().parent
BASE = OUT.parent.parent
SUBJECT_HASH = "2d61138ac011321bb8615afbb986699e111a751eeb3a16d254fffe8327844c3d"
checks = []

def require(name, predicate, **data):
    if not predicate:
        raise AssertionError(name)
    checks.append({"name": name, **data})

def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

subject_path = BASE / "REVIEW-SUBJECT-r1.json"
require("subject_exact_hash", sha(subject_path) == SUBJECT_HASH)
subject = json.loads(subject_path.read_text())
for item in subject["files"]:
    path = BASE / item["path"]
    if path.stat().st_size != item["bytes"] or sha(path) != item["sha256"]:
        path = BASE / "history/review-subject-r1" / item["path"]
    require("subject_file:" + item["path"],
            path.stat().st_size == item["bytes"] and sha(path) == item["sha256"])

prior = json.loads((BASE / "inputs/fixtures/prior-complete-source-review.json").read_text())
prior_bindings = {s["name"]: s for s in prior["source_bindings"]}
for item in json.loads((BASE / "fixture-bindings.json").read_text()):
    path = BASE / item["path"]
    require("fixture_binding:" + item["path"],
            path.stat().st_size == item["bytes"] and sha(path) == item["sha256"])

def ceil(x):
    return -((-x.numerator) // x.denominator)

def coordinate(q, r, lo=None, hi=None, integer=False,
               binary=False, lower_open=False, upper_open=False):
    q, r = Q(q), Q(r)
    lo, hi = (None if lo is None else Q(lo)), (None if hi is None else Q(hi))
    if lo is not None and hi is not None:
        if lo > hi or (lo == hi and (lower_open or upper_open)):
            return "empty"
    if binary:
        candidates = [Q(t) for t in (0, 1)
                      if (lo is None or (t > lo if lower_open else t >= lo))
                      and (hi is None or (t < hi if upper_open else t <= hi))]
        return min((q*t*t+r*t for t in candidates), default="empty")
    if integer:
        lo = None if lo is None else Q(lo.numerator // lo.denominator + 1 if lower_open else ceil(lo))
        hi = None if hi is None else Q(ceil(hi)-1 if upper_open else hi.numerator // hi.denominator)
        if lo is not None and hi is not None and lo > hi:
            return "empty"
    def phi(t):
        return q*t*t+r*t
    if q > 0:
        v = -r/(2*q)
        if not integer:
            if lo is not None and v < lo:
                v = lo
            if hi is not None and v > hi:
                v = hi
            return phi(v)
        k = v.numerator // v.denominator
        candidates = [Q(k), Q(k+1)]
        for i, t in enumerate(candidates):
            if lo is not None and t < lo:
                candidates[i] = lo
            if hi is not None and candidates[i] > hi:
                candidates[i] = hi
        return min(map(phi, candidates))
    if q < 0:
        return "minus_infinity" if lo is None or hi is None else min(phi(lo), phi(hi))
    if r == 0:
        return Q(0)
    t = lo if r > 0 else hi
    return "minus_infinity" if t is None else phi(t)

# Independent finite synthetic lattice oracle and binary-domain oracle.
synthetic_lattice_cases = 0
for q in (-3, -1, 0, 1, 4):
    for r in (-7, -1, 0, 3, 8):
        for lo, hi in [(Q(-7, 4), Q(13, 4)), (Q(0), Q(2)),
                       (Q(3, 4), Q(9, 4)), (Q(1,4), Q(3,4)),
                       (Q(-2), Q(-2))]:
            for lower_open, upper_open in [(False, False), (True, False), (False, True), (True, True)]:
                candidates = [Q(k) for k in range(-3,5)
                              if (k > lo if lower_open else k >= lo)
                              and (k < hi if upper_open else k <= hi)]
                expected = min((q*t*t+r*t for t in candidates), default="empty")
                got = coordinate(q,r,lo,hi,True,lower_open=lower_open,upper_open=upper_open)
                require("synthetic_lattice_"+str(synthetic_lattice_cases), got == expected)
                synthetic_lattice_cases += 1
                cont = coordinate(q,r,lo,hi,lower_open=lower_open,upper_open=upper_open)
                if got != "empty":
                    require("integer_subset_"+str(synthetic_lattice_cases), got >= cont)
for q,r in [(1,-1),(-1,0),(0,0),(0,1),(0,-1)]:
    for lo,hi in [(None,None),(Q(1,4),Q(7,4)),(Q(0),Q(1)),(Q(2),Q(3)),(Q(0),Q(0))]:
        for lower_open,upper_open in [(False,False),(True,False),(False,True),(True,True)]:
            candidates = [Q(k) for k in (0,1)
                          if (lo is None or (k>lo if lower_open else k>=lo))
                          and (hi is None or (k<hi if upper_open else k<=hi))]
            expected = min((q*t*t+r*t for t in candidates), default="empty")
            require("binary_domain_"+str(len(checks)), coordinate(q,r,lo,hi,binary=True,lower_open=lower_open,upper_open=upper_open)==expected)
for integer in (False,True):
    for lo,hi in [(None,None),(None,Q(3)),(Q(-2),None)]:
        require("convex_absent_"+str(len(checks)),coordinate(2,-4,lo,hi,integer)==-2)
        require("zero_absent_"+str(len(checks)),coordinate(0,0,lo,hi,integer)==0)
        require("concave_absent_"+str(len(checks)),coordinate(-1,2,lo,hi,integer)=="minus_infinity")
    require("linear_lower_absent_"+str(len(checks)),coordinate(0,1,None,3,integer)=="minus_infinity")
    require("linear_upper_absent_"+str(len(checks)),coordinate(0,-1,-2,None,integer)=="minus_infinity")
    require("linear_one_side_lower_"+str(len(checks)),coordinate(0,2,Q(1,4),None,integer)==(2 if integer else Q(1,2)))
    require("linear_one_side_upper_"+str(len(checks)),coordinate(0,-2,None,Q(15,4),integer)==(-6 if integer else Q(-15,2)))
require("strict_unattained_continuous",coordinate(1,0,0,1,lower_open=True)==0)
require("integer_half_tie",coordinate(1,-1,0,2,True)==0)
require("negative_vertex_tie",coordinate(1,3,-5,5,True)==-2)
require("empty_continuous",coordinate(1,0,2,1)=="empty")
require("singleton_all_curvatures",all(coordinate(q,3,2,2)==4*q+6 for q in (-2,0,2)))
for q in (Q(1,3),Q(2),Q(7,4)):
    for r in (Q(-7),Q(0),Q(5)):
        for k in (-2,0,3):
            phi=lambda t:q*t*t+r*t
            require("difference_identity_"+str(len(checks)),phi(k+1)-phi(k)==q*(2*k+1)+r)
            if q*(2*k+1)+r>=0:
                require("lower_difference_guard_"+str(len(checks)),coordinate(q,r,k,k+3,True)==phi(k))
            if q*(2*k-1)+r<=0:
                require("upper_difference_guard_"+str(len(checks)),coordinate(q,r,k-3,k,True)==phi(k))

# Source maps are reused only after matching both their authenticated hashes.
models = {}
for name in ("st_miqp3","st_miqp2","st_miqp1","ex2_1_1"):
    path = BASE / "inputs/fixtures" / (name+".json")
    data = json.loads(path.read_text())
    bind = prior_bindings[name]
    require(name+"_prior_complete_map",bind["all_original_body_records_and_maps_independently_checked"]
            and sha(path)==bind["decoded_sha256"]
            and sha(path.with_suffix(".nl"))==bind["original_sha256"]
            and data["source_binding"]["sha256"]==bind["original_sha256"]
            and data["complete_decode"])
    n=data["n"]
    q,c,d=[Q(0) for _ in range(n)],[Q(0) for _ in range(n)],Q(0)
    for term in data["objective"]["polynomial"]:
        columns,value=term["columns"],Q(term["q"])
        if not columns:d+=value
        elif len(columns)==1:c[columns[0]]+=value
        else:
            require(name+"_diagonal_"+str(len(checks)),len(columns)==2 and columns[0]==columns[1])
            q[columns[0]]+=value
    boxes=[(Q(v["lower"]) if v["lower"] is not None else None,Q(v["upper"]) if v["upper"] is not None else None) for v in data["variables"]]
    rows=[]
    for row in data["rows"]:
        a,constant=[Q(0) for _ in range(n)],Q(0)
        for term in row["polynomial"]:
            require(name+"_affine_"+str(len(checks)),len(term["columns"])<=1)
            if term["columns"]:a[term["columns"][0]]+=Q(term["q"])
            else:constant+=Q(term["q"])
        lo,hi=row["bounds"]["lower"],row["bounds"]["upper"]
        if lo is not None:rows.append(([-v for v in a],constant-Q(lo)))
        if hi is not None:rows.append((a,Q(hi)-constant))
    models[name]=(q,c,d,boxes,rows,[v["type"] for v in data["variables"]])

def price_floor(name,prices,continuous=False):
    q,c,d,boxes,rows,types=models[name]
    r=[c[j]+sum(p*a[j] for p,(a,b) in zip(prices,rows)) for j in range(len(q))]
    return d-sum(p*b for p,(a,b) in zip(prices,rows))+sum(coordinate(qj,rj,*box,integer=(not continuous and typ!="continuous"),binary=(not continuous and typ=="binary")) for qj,rj,box,typ in zip(q,r,boxes,types))

def value(name,z):
    q,c,d,boxes,rows,types=models[name]
    require(name+"_specified_witness_domain",all(lo<=x<=hi and (typ=="continuous" or x.denominator==1) and (typ!="binary" or x in (0,1)) for x,(lo,hi),typ in zip(z,boxes,types)))
    require(name+"_specified_witness_rows",all(sum(a*x for a,x in zip(row,z))<=b for row,b in rows))
    return d+sum(qj*x*x+cj*x for qj,cj,x in zip(q,c,z))

require("st_miqp3_lambda3",price_floor("st_miqp3",[Q(3)])==-6)
require("st_miqp3_continuous_same",price_floor("st_miqp3",[Q(3)],True)==-6)
require("st_miqp3_original_witness",value("st_miqp3",list(map(Q,[1,4])))==-6)
require("st_miqp3_zero_original",price_floor("st_miqp3",[Q(0)])==-3*10**15)
require("st_miqp3_projection_zero",coordinate(6,0,0,3,True)+coordinate(0,-3,0,12,True)==-36)
require("st_miqp2_zero_integer",price_floor("st_miqp2",[Q(0)]*3)==-12)
require("st_miqp2_zero_continuous",price_floor("st_miqp2",[Q(0)]*3,True)==Q(-209,16))
means=list(map(Q,[1,4]))+[Q(1,10),Q(1,5)]
require("st_miqp2_mixture_rows",all(sum(a*x for a,x in zip(row,means))==b for row,b in models["st_miqp2"][4]))
mixture_value=Q(4)-3+2*16-40+4*Q(1,10)+5*Q(1,5)
require("st_miqp2_all_price_ceiling",mixture_value==Q(-28,5))
# For arbitrary prices the sum of expected tilted costs minus p*b equals
# this same constant because all expected row residuals are zero. Every
# coordinate infimum <= that coordinate expectation by the definition of inf.
block0=min(Q(0),4+coordinate(4,-9,0,10,True))
block1=min(Q(0),5+coordinate(2,-16,0,20,True))
require("st_miqp2_disjoint_block_minima",(block0,block1)==(-1,-27))
require("st_miqp2_disjoint_floor",30+block0+block1==2)
require("st_miqp2_original_witness",value("st_miqp2",list(map(Q,[1,4,1,1])))==2)
require("st_miqp1_zero_floor",price_floor("st_miqp1",[Q(0)])==0)
require("st_miqp1_binary_square_identity",all(lo==0 and hi==1 and typ=="integer" for (lo,hi),typ in zip(models["st_miqp1"][3],models["st_miqp1"][5])))
require("ex2_concave_zero_floor",price_floor("ex2_1_1",[Q(0)])==Q(-49,2))
require("ex2_all_one_not_witness",any(sum(a for a in row)>b for row,b in models["ex2_1_1"][4]))

# Directed delivery is independently checked around both signs, cancellation,
# the lower admitted range, zero, and nonrepresentable values.
def directed(v,upper):
    nearest=float(v)
    exact=Q.from_float(nearest)
    if upper and exact<v:return math.nextafter(nearest,math.inf)
    if not upper and exact>v:return math.nextafter(nearest,-math.inf)
    return nearest
for v in [Q(1,3),Q(-1,3),1-Q(1,2**54),-1+Q(1,2**54),Q(0),Q(1,2**125),Q(-1,2**125)]:
    down,up=Q.from_float(directed(v,False)),Q.from_float(directed(v,True))
    require("directed_enclosure_"+str(len(checks)),down<=v<=up)
    require("max_public_enclosure_"+str(len(checks)),-up<=-v<=-down)
limit=2**126-1
require("bounded_intermediate_cancellation",2**64<=limit and (2**64)**2>limit and Q((2**64)**2,2**64)==2**64)
require("boundary_avoids_vertex",2*Q(1,2**125)*0+2**20>0 and coordinate(Q(1,2**125),2**20,0,1)==0 and abs(-Q(2**20)/(2*Q(1,2**125)))>limit)
require("tiny_nonzero_linear_unbounded",coordinate(0,Q(1,2**125),None,1)=="minus_infinity")
require("witness_gap_not_exact_equality",Q.from_float(directed(Q(1,3),False))<Q.from_float(directed(Q(1,3),True)))
require("free_equality_price_sign",-Q(-2)*1+coordinate(1,-2,0,2)==1)
require("negative_inequality_price_unsound",1+coordinate(0,-1,0,1)==0 and 1+coordinate(0,-1,0,0)==1)
# Concrete r1 defect: maximize original F=-x over [0,1], row x<=1.
# Normalized f=x, lambda=1 gives L=-1. z=1 has normalized value +1.
# The report's second sigma incorrectly gives q=-1, closes, and publishes +1.
floor=coordinate(0,2,0,1)-1
require("r1_max_counterexample",floor==-1 and -(-1)==1 and Q(0)<Q(1))
require("r1_correct_q_does_not_close",Q(1)-floor==2)

record=json.loads((BASE/"history/review-subject-r1/math-checks.json").read_text())
names=[c["name"] for c in record["checks"]]
require("author_record_count",record["named_assertions"]==len(names)==793 and len(set(names))==793)
require("author_record_all_pass_flags",all(c["passed"] is True for c in record["checks"]))
require("author_record_scope",record["inequality_grid_comparisons"]==660 and record["source_fixture_count"]==4 and record["source_models_optimized"]==record["solver_native_calls"]==record["archived_programs_executed"]==0 and record["ready_for_code"] is False)
result={"subject_sha256":SUBJECT_HASH,"independent_checks_passed":len(checks),"subject_files_verified":len(subject["files"]),"synthetic_lattice_cases":synthetic_lattice_cases,"source_fixture_count":4,"author_program_executed":False,"archived_programs_executed":0,"solver_native_calls":0,"source_models_searched_or_optimized":0,"all_checks":checks}
(OUT/"independent-r1-results.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({k:v for k,v in result.items() if k!="all_checks"},indent=2))
