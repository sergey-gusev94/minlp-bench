# A true native target can require at least three scalar support levels

This is a limitation of a proposed recovery shortcut, NOT a gap in the SDP. Take n=2,B=H=d=1,F in[1,3]. In the normalized projective probability law, use

    (F,z,lambda probability)=(1,(0,0),1/10),
                              (2,(1,0),4/5),
                              (3,(1,1),1/10).

Multiplying these probabilities by F/2 gives the native probabilities1/20,4/5,3/20. Every atom satisfies the actual support F=1+z1+z2, capacities and row2=1. The expected native matrix is

    X=[[1/2,1/10,1/2],[9/20,1/20,1/2]].

It forces m=1/2,T=21/10, q=(19/20,3/20),w=(9/20,1/20). Under the normalized projective probability, E F=2, Var F=1/5, leaf means p=(9/10,1/10), and Cov(F,z1)=Cov(F,z2)=1/10.

Suppose the same native target had only two distinct totals F-=2-a,F+=2+b with a,b>0. The scalar variance forces ab=1/5. For any bounded leaf with mean p_i and covariance c_i, the two conditional means must be p_i-c_i/b and p_i+c_i/a. Leaf1's upper bound requires a>=1, while leaf2's lower bound requires b>=1. Then ab>=1, a contradiction. One total would have zero variance and is also impossible. Allowing arbitrary conditional randomness of z at those two totals does not help, since its conditional means are still in[0,1].

Thus a universal two-total recovery is too restrictive. The full candidate is feasible, supplied by the actual three-atom physical law. Its failure cannot be used as a projected gap. No assertion is made that three totals always suffice.
