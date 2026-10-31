"""Independent bounded arithmetic checks for scoped OT03 review; stdlib only."""
from fractions import Fraction as F
import json

def qmin(lo, hi, slope, error, curvature):
    assert lo <= hi and error >= 0 and curvature >= 0
    points = {lo, hi}
    if lo <= 0 <= hi:
        points.add(F(0))
    if curvature:
        for sign, left, right in ((-1, lo, min(hi,F(0))), (1, max(lo,F(0)), hi)):
            if left <= right:
                vertex = -(slope-sign*error)/curvature
                points.add(max(left,min(right,vertex)))
    return min(slope*d+curvature*d*d/2-error*abs(d) for d in points)

a=(F(1,8),F(0)); box=((F(1,16),F(1,4)),(F(-1,16),F(1,8)))
p=F(129,8192); g=(F(65,256),F(-1,64)); D=(F(1),F(1,2))
linear=p+sum(qmin(l-t,u-t,s,F(0),F(0)) for (l,u),t,s in zip(box,a,g))
quad=p+sum(qmin(l-t,u-t,s,F(0),d) for (l,u),t,s,d in zip(box,a,g,D))
assert linear==F(-17,8192)
assert quad==F(13,8192)
assert F(1,256)>quad>linear
# A nonzero gradient-error interval uses opposite extremal slopes on the two halves.
assert qmin(F(-1),F(1),F(0),F(1,2),F(1))==F(-1,8)
assert qmin(F(-1),F(1),F(0),F(1,2),F(0))==F(-1,2)
# Rejecting regional information merely because the constant floor is low is invalid.
assert qmin(F(-1),F(1),F(0),F(0),F(2))==0
assert qmin(F(1,2),F(1),F(0),F(0),F(2))==F(1,4)
print(json.dumps({'status':'PASS','fixture_tangent':str(linear),'fixture_diagonal':str(quad),'direct_square_propagation':str(F(1,256)),'nonzero_gradient_error':'PASS','zero_curvature':'PASS','constant_floor_nonrefusal':'PASS'},indent=2))
