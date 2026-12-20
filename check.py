"""Check the fixed numerical constants and scaling exponents of CONE.md."""
from fractions import Fraction as Q
from pathlib import Path

def require(condition):
    if not condition:
        raise ArithmeticError('Failed exact check')

g = Q(1,10**6)
c = Q(1,4096)
require(Q(24-3,32) >= Q(5,8))
require(Q(24+3,32) <= Q(7,8))
require(3*32*4*Q(1,3072) + Q(1,16) < Q(1,4))
require(Q(1,3072)-2*g>c)
require(g**2 < (1-g**2)/16)
require(5 < 3**2 and 4-Q(4,4)==3)
require(4+Q(8,4) < 8 and 8**2+6**2 < 12**2)
print("Translated Cartesian tests, high-pair margin, cone inclusion and outward-flux sign verified.")
eta=Q(1,100)
tau=3+Q(3,2)*eta
require(4>=tau+1-3*eta)
require(1-eta-2*eta==1-3*eta)
require(tau-2-eta>0)
require(-2+(tau+1-3*eta)/2 == Q(3,2)-tau/2 == -Q(3,4)*eta)
print("First time window and short-distance Biot–Savart exponents verified.")
q=Q(9,5)
a=Q(9,7)
require(a/q+(3-a)/6==1)
require(2/q-1-eta*(1-1/q)>0)
require((3/q-1-eta)*a+Q(6,7)+2*Q(1,7)==2-eta*a)
require(eta*a/(1-Q(6,7))==9*eta)
tau=Q(5,2)
alpha=Q(1,4)-9*eta
require(-2+(tau+1-9*eta)/2+(1-9*eta)/2==alpha==Q(4,25))
require(min(tau-2-eta,tau-1,Q(3,2)-tau/2,2)>=alpha>0)
print("Local interpolation, pressure scale, critical iteration errors verified. Alpha =",alpha)
print("These are finite arithmetic checks, not a formal PDE proof.")
