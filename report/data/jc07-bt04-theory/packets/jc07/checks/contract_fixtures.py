"""Small exact adverse fixtures distinct from arrangement comparisons."""
from fractions import Fraction as F
# Normalized capacities, not the common physical coefficient, determine types.
raw_coeff=[F(1)]*3; caps=[F(24),F(13),F(21)]
assert len(set(raw_coeff))==1 and len({a*b for a,b in zip(raw_coeff,caps)})==3
# A valid lower-only bound can remain useful without an original attainer.
# Domain: sum x=1, x>=0, center fixed; extra original rows x_i<=1/2;
# complete objective 7+z^2-sum x_i^2, 2<=z<=3.
# Containing simplex: sum x_i^2<=1, so F>=7+4-1=10.
# Original: x_i^2<=x_i/2, hence F>=7+4-1/2=21/2, attained.
x=[F(1,2),F(1,2),F(0)];z=F(2)
assert sum(x)==1 and all(0<=v<=F(1,2) for v in x)
assert 7+z*z-sum(v*v for v in x)==F(21,2)>10
# The containing graph attainers are unit vectors, all excluded by extra rows.
assert all(v<=1 for v in x)
# Negative square coefficients cannot extend to arbitrary upward epigraph slack.
x0=F(0);s=F(2);assert s>=x0*x0 and -s<F(-1)
# Outward coefficient-error compensation keeps a rounded row valid on a box.
a=F(1,3);ahat=F(333,1000);l,u=F(-2),F(3);v=F(-2,3)
E=abs(ahat-a)*max(abs(l),abs(u));vhat=v-E
assert min(ahat*l,ahat*u)>=vhat
print('PASS: exact capacity-type normalization, complete-objective lower-only/no-attainer distinction, upward square-slack counterexample and outward row compensation.')
