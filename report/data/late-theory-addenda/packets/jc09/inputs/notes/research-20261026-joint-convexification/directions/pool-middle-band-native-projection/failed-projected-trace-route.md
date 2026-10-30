# A tempting projected trace witness is not candidate-feasible

Normalize the projective probability and write S=sumz, mean mu, variance v>0, leaf means p_i and covariance c_i=Cov(S,z_i). Any true cube law satisfies the multilinear count inequality

    S²-sum_i z_i²-2kS+k(k+1)>=0

for each integer k: at a cube vertex its value is(S-k)(S-k-1)>=0, and a multi-affine polynomial attains its minimum at vertices. PSD regression also gives E zi²>=p_i²+c_i²/v. Consequently

    mu²+v-2k mu+k(k+1)>=sum_i(p_i²+c_i²/v)

is necessary for an actual native target. A generic clique row without the covariance term collapses to already valid mean/scalar constraints, so does not separate the candidate.

A proposed n3,k1 numerical RATIONAL design used

    p=(99/100,1/2,1/100), mu=3/2, v=1/10,
    c=(-1/100,3/25,-1/100).

The displayed native necessary bound would be violated: its left side is27/20, right side6881/5000, difference131/5000. However this is NOT a feasible candidate point. Write its residual covariance K=Cov(z)-cc^T/v. PSD and the physical row-sum kernel require K PSD and K*ones=0. Pair RLT gives Cov(z1,z2)>=-1/200 and Cov(z2,z3)>=-1/200, whereas c1*c2/v=c2*c3/v=-3/250. Thus K12,K23>=7/1000. The second zero-row-sum equation forces K22<=-7/500, contradicting PSD.

This failed route does not supply a native gap. It shows why checking only separate diagonal/covariance bounds is insufficient. The projected trace inequality itself is valid, but no candidate violation has been found here.
