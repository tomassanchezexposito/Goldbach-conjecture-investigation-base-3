"""Independent symbolic/numerical checks of continuous fourth-order coefficient."""
import sympy as sp
import mpmath as mp
from fractions import Fraction as F

x=sp.symbols('x'); ell=sp.log(2)
series=sp.series(sp.log(2+3*x)/(1+x),x,0,4).removeO().expand()
assert sp.simplify(series-(ell+(sp.Rational(3,2)-ell)*x+(ell-sp.Rational(21,8))*x*x+(sp.Rational(15,4)-ell)*x**3))==0
mp.mp.dps=45
l=mp.log(2);a=mp.mpf(3)/2-l;b=l-mp.mpf(21)/8;c=mp.mpf(15)/4-l
I21=-6+mp.pi**2/3+2*mp.zeta(3)
q=mp.quad(lambda u:mp.log(u)**2*mp.log(1-u),[0,mp.mpf('.5'),1]);assert abs(q-I21)<mp.mpf('1e-38')
co=[1-l*l,2+3*l-2*l*l,6-mp.pi**2/6-4*l*b-a*a*(2-mp.pi**2/6),12+12*l*c-2*(1+a*b)*I21]
print('Taylor coefficient:',series)
print('Mixed log moment:',mp.nstr(I21,35))
print('Coefficients:',[mp.nstr(v,35) for v in co])
for t in (30,60,120,240):
    t=mp.mpf(t); cutoff_p=mp.exp(-t/2); cutoff_s=mp.exp(-t/3)
    def gp(u):return 1/(t+mp.log(u)) if u>=cutoff_p else 0
    def gs(u):
        if u<cutoff_s:return 0
        v=t+mp.log(u);return mp.log((v-t/3)/(t/3))/v
    def conv(g,k):return t*t*mp.quad(lambda u:g(u)*g(1-u),[k,mp.mpf('.5'),1-k])
    v=conv(gp,cutoff_p)-conv(gs,cutoff_s)
    p3=sum(co[j]/t**j for j in range(3));p4=p3+co[3]/t**3
    print('t',int(t),'third abs error',mp.nstr(abs(v-p3),14),'fourth abs error',mp.nstr(abs(v-p4),14),'scaled fourth residual',mp.nstr(t**4*(v-p4),14))
for eps in [F(1,1000),F(1,100),F(1,20),F(1,8)]:
    rho=F(1,4)-eps/2
    assert 0<rho<F(1,4) and F(1,2)+2*rho<1 and 1-rho<F(3,4)+eps
print('Exact parameter fixtures PASS; numerical quadrature is not interval arithmetic.')
