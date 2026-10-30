# A simple R4-to-native separator extension cannot separate the proposed point

Use the accepted five-indicator R4 fiber with scalar s, E s=1/2, square u, indicator means(1/4,1/4,1/4,1/2,3/4), products(0,1/4,1/4,1/12,5/12), and exact indicator count2 in its shared Gram kernel. The old row is

    Q=s²+31/16-47s/16-y1+2s*y1
           -15(y4+y5)/16+(3/2)s*y4+(15/16)s*y5>=0

on its BINARY count<=2 source. Its expectation at the fixed fiber is u-7/16. The accepted expanded candidate permits u in[31/72,1/2]; this is accepted prior, not a new discovery or a general lift barrier.

Add a continuous pool leaf z0=s and set H=d=B=1,F=3+s. There are six non-slack leaves(z0,y1,...,y5), and its physical support is sum y=2+s-z0. Appending z0=s and F=3+s to the old shared matrix gives a continuous-diagonal candidate completion with physical kernel. Normalize the projective measure by factor2/7 so integral F=1. The native observations are determined by the retained old moments. This supplies a CANDIDATE embedding, not native nonmembership: actual native laws may use continuous y and need not keep sum y=2 or z0=s pointwise.

A proposed entire-domain extension was

    Q_ext=Q+L(s)(sum y-2)+k P(s,z0),
    L affine, k>=0,
    P=s²-2s*z0+z0=(1-z0)s²+z0(1-s)²>=0.

It is a legitimate retained-coordinate quadratic on the physical domain. The L correction has expectation zero at the embedded Gram point, while E P=1/2-u. But validity forces k>=9/64, too large to retain the old gap.

Here is the necessary lower bound. At z0=0,sum y=2+s, the minimum Q near s=0 is(5/2)s²-(15/16)s. Hence validity requires L(0)>=15/16. At z0=1,sum y=1+s, the minimum Q near s=1 is(1-s)², forcing L(1)<=0. At z0=0,s=1 it gives L(1)+k>=0. Finally at z0=1,s=1/4, the minimum Q is27/64, so

    L(1/4)<=9/16+3k/4.

Affine L and the endpoint bounds also give

    L(1/4)>=45/64-k/4.

Together k>=9/64. At u=69/160, E Q_ext>=-1/160+(9/64)(11/160)=7/2048>0. At u=31/72 it is at least13/4608>0. For all u in[31/72,1/2], the same affine expression is positive; if k>1 its minimum is instead at u=1/2 and equals1/16. Thus this entire simple extension family cannot separate that embedded point.

This does not prove the embedded native target physical, nor rule out a different valid native separator. It precisely closes this attempted old-cut-plus-affine-multiplier-plus-P shortcut. No full candidate or general lift barrier follows.
