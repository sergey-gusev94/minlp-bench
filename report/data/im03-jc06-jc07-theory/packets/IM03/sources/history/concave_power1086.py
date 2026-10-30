"""Directed-MPFR component powers for the C8 concave-resource deductions.

Supports exact rational exponents0<p<1, including an explicitly converted
binary64 exponent. Fraction(3,5) and Fraction.from_float(.6) are NOT conflated.
Bits denotes relative MPFR precision here, unlike the absolute dyadic grid
used by the specialized integer-square-root kernel.
"""
from fractions import Fraction as Q
import gmpy2 as g
from concave_resource1073 import rational,precision,Interval
from concave_shifted1079 import ShiftedSqrtBudget


def _context(bits,rounding):
    return g.context(precision=max(2,bits),round=rounding,emax=1073741823,emin=-1073741823,
                     subnormalize=False,trap_overflow=True,trap_invalid=True,trap_divzero=True,
                     allow_complex=False)


def _q(x):return g.mpq(x.numerator,x.denominator)


def _fraction(v):
    if not g.is_finite(v):raise ArithmeticError('Nonfinite power enclosure; no certificate')
    n,d=v.as_integer_ratio();return Q(int(n),int(d))


def concave_power_interval(a,x,p,bits=96):
    """Enclose a*x**p using monotonicity on the input/exponent rectangle."""
    a,x,p=map(rational,(a,x,p));bits=precision(bits)
    if a<=0 or x<0 or not 0<p<1:raise ValueError('Require a>0,x>=0,0<p<1')
    if x==0:return Interval(Q(0),Q(0))
    with _context(bits,g.RoundDown):al=g.mpfr(_q(a));xl=g.mpfr(_q(x));pl=g.mpfr(_q(p))
    with _context(bits,g.RoundUp):au=g.mpfr(_q(a));xu=g.mpfr(_q(x));pu=g.mpfr(_q(p))
    with _context(bits,g.RoundDown):
        # At x<1, increasing the exponent decreases the power.
        lo=g.mpfr(0) if xl==0 else al*(xl**(pu if xl<=1 else pl))
    with _context(bits,g.RoundUp):hi=au*(xu**(pl if xu<=1 else pu))
    return Interval(_fraction(lo),_fraction(hi))


class ConcavePowerBudget(ShiftedSqrtBudget):
    """Separable powers (possibly differing), with shifted nonnegative boxes.

    All resource/dominance/subset formulas come from C8's general concave
    proof. Only certified original component evaluations are overridden.
    """
    def __init__(self,a,c,lower,d,budget,exponents):
        super().__init__(a,c,lower,d,budget)
        self.exponents=tuple(map(rational,exponents))
        if len(self.exponents)!=self.n or any(not 0<p<1 for p in self.exponents):
            raise ValueError('One strictly concave positive power per component required')

    def _eval(self,i,increment,bits):
        return concave_power_interval(self.a[i],self.lower[i]+increment/self.c[i],self.exponents[i],bits)
