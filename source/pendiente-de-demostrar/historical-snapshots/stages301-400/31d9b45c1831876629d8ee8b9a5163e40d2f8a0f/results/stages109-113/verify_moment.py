"""Independent exact finite moment fixtures and symbolic density checks.
Not a verification of analytic number theory or universal coverage.
"""
from itertools import product
from fractions import Fraction
import sympy as sp
import mpmath as mp

n=0
for d in range(-20,1):
    for m in range(21):
        assert m*m+d*d <= (d-m)**2
        for c in range(m+1):
            assert c*c <= (d-m)**2
            n+=1
print('Exact scalar moment inequalities:',n,'PASS')
# Vectors with a variable positive margin; all arithmetic exact.
values=[Fraction(i,2) for i in range(-4,5)]
count=0
for ds in product(values,repeat=4):
    ms=[Fraction(1,2),Fraction(1),Fraction(3,2),Fraction(2)]
    bad=[i for i,d in enumerate(ds) if d<=0]
    energy=sum((d-m)**2 for d,m in zip(ds,ms))
    assert len(bad)*min(ms)**2<=energy
    assert sum(ms[i]**2+ds[i]**2 for i in bad)<=energy
    if energy<min(ms)**2:assert not bad
    count+=1
print('Exact rational finite vector fixtures:',count,'PASS')
# One bad target attains the empty-set threshold exactly.
assert sum((d-m)**2 for d,m in [(0,1),(1,1),(1,1)])==1
print('Strict threshold sharpness: PASS')
T,y=sp.symbols('T y',positive=True)
primitive=(sp.log(y)-sp.log(T-y))/(2*T)
assert sp.simplify(sp.diff(primitive,y)-1/(2*y*(T-y)))==0
print('Symbolic antiderivative (SymPy): PASS')
mp.mp.dps=50
n=0
for T in (30,60,120):
    for c in ('0.5','1','2'):
        l=mp.mpf(T)/3+mp.log(mp.mpf(c))
        for v in ('0.001','0.1','0.5','1'):
            h=mp.mpf(T)+mp.log(mp.mpf(v))
            assert h>2*l
            g=mp.log((h-l)/l)/h
            q=mp.quad(lambda y:1/(2*y*(h-y)),[l,h-l])
            assert abs(g-q)<mp.mpf('1e-45')
            n+=1
print('High precision quadrature checks:',n,'PASS')
print('Scope: finite algebra fixtures and symbolic integration only.')
