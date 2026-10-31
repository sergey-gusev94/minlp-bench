"""Fresh stdlib mathematical fixtures; no solver imports or archived execution."""
from fractions import Fraction as F
from pathlib import Path
import json
import math

checks = []

def check(name, condition, facts):
    assert condition, name
    checks.append({"name": name, "pass": True, "facts": facts})

def sequential_float_sum(xs):
    acc = 0.0
    for x in xs:
        acc = acc + x
    return acc

def exact_sum(xs):
    return sum((F(x) for x in xs), F(0))

big = 2**53
for suffix, want in [([-1], 0), ([], 1), ([1], 2)]:
    xs = [float(big), 1.0, -float(big), *suffix]
    exact, numeric = exact_sum(xs), sequential_float_sum(xs)
    check(f"cancellation-{want}", exact == want and F(numeric) != exact,
          {"terms": xs, "exact": str(exact), "numeric": numeric})

u, v = F(1) + F(1, 2**52), F(1) - F(1, 2**52)
check("rounded-product-before-collection", u*v - 1 == -F(1, 2**104)
      and float(u)*float(v)-1 == 0,
      {"exact": str(u*v-1), "numeric": float(u)*float(v)-1})

check("nonexportable-coefficient", F(float(big+1)) != F(big+1),
      {"exact": str(big+1), "nearest": float(big+1)})
check("non-dyadic-coefficient", F(float(F(1, 3))) != F(1, 3),
      {"exact": "1/3", "nearest": float(F(1, 3))})
check("bounded-intermediate-refusal", 2**125 < 2**126-1
      and 2**125*8 > 2**126-1 and F(2**125*8,8) == 2**125,
      {"meaning": "A representable final rational does not authorize an unchecked overflowing intermediate."})

# Independent arithmetic illustration of the old implied-bound formula.
# Exact x+y-2^53*z=0 admits x=0,y=2^53,z=1 on the stated box.
act_lo = (0.0 + float(big)) - float(big)
act_hi = (1.0 + float(big)) - float(big)
rest_lo, rest_hi = act_lo-0.0, act_hi-1.0
bad_x_lo, bad_x_hi = -rest_hi, -rest_lo
check("activity-minus-own-exclusion", bad_x_lo == 1 and bad_x_hi == 0
      and F(0)+F(big)-F(big) == 0,
      {"float_activity": [act_lo, act_hi], "float_rest": [rest_lo, rest_hi],
       "old_inferred_x": [bad_x_lo,bad_x_hi], "exact_feasible_x": "0"})

# Row projection uses direct exclusion sums, avoiding total-minus-own.
def projection(a, box, rhs, sense, index):
    lo=hi=F(0)
    for j,c in enumerate(a):
        if j == index:
            continue
        ends=[c*box[j][0], c*box[j][1]]
        lo += min(ends)
        hi += max(ends)
    c=a[index]
    low = None if sense == "<=" else (rhs-hi)/c
    high = None if sense == ">=" else (rhs-lo)/c
    if c < 0:
        low,high=high,low
    return low,high

a=[F(1),F(1),F(-big)]; box=[(F(0),F(1)),(F(big),F(big)),(F(1),F(1))]
check("exact-projection-preserves-feasible", projection(a,box,F(0),"==",0)==(F(0),F(0)),
      {"exact_x": "[0,0]"})
a=[F(-1),F(1)];box=[(F(0),F(10)),(F(0),F(1))]
check("negative-projection-direction", projection(a,box,F(-3),">=",0)==(None,F(4)),
      {"necessary_x_upper": "4"})

third=F(1,3); rounded=F(float(third))
check("equality-no-nearest-fixing", rounded != third,
      {"exact_equality_x": "1/3", "binary64_x": str(rounded)})
down=float(third)
if F(down)>third:
    down=math.nextafter(down,-math.inf)
up=float(third)
if F(up)<third:
    up=math.nextafter(up,math.inf)
check("outward-bound-directions", F(down)<=third<=F(up),
      {"down":down,"up":up})

# Numerical tolerance acceptance is not exact feasibility or a primal bound.
z=F(0); rhs=F(1,2**50); coeff=F(1,2**30); objective=F(2**40)
true_x=rhs/coeff; true_opt=objective*true_x
check("tolerance-does-not-imply-objective-bound", abs(coeff*z-rhs)<F(1,10**7)
      and coeff*z != rhs and true_opt == 2**20 and objective*z == 0,
      {"residual":str(abs(coeff*z-rhs)),"point_objective":"0","true_optimum":str(true_opt)})

# A fixed-integer repair solves a restricted problem, so its optimum is not a
# lower bound for the original minimization problem.
full_min=min(x for x in [0,1]); restricted_min=1
check("fixed-integer-lp-not-global-bound", restricted_min > full_min,
      {"original_min":full_min,"fixed_integer_min":restricted_min})

# Clipping weakens a valid lower bound, but cannot authenticate its premises.
check("clipping-only-weakens", min(F(3),F(-2))<=F(3)<=F(4),
      {"qualified_lower":"3","arbitrary_clip":"-2","true_optimum":"4"})

def reciprocal_domain(x):
    return x != 0

check("zero-times-partial-child-keeps-domain", not reciprocal_domain(F(0))
      and reciprocal_domain(F(1)),
      {"meaning":"At x=0, 1/x is undefined; neither 0*(1/x) nor (1/x)-(1/x) is a total zero identity. This is a domain-premise check, not a native evaluator test."})

result={"scope":"Fresh mathematical/data checks only, no solver implementation validation",
        "assertions":len(checks),"checks":checks,"ready_for_code":False}
Path(__file__).with_name("independent-math.json").write_text(json.dumps(result,indent=2)+"\n")
print(json.dumps({"assertions":len(checks),"pass":True}))
