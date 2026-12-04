"""Rational enclosure of the rough-composite density constant, no floating-point proof."""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from math import floor,ceil
S=10**14

def log_bounds(x,k=24):
    assert x>=1
    z=(x-1)/(x+1); z2=z*z; power=z; lo=F(0)
    for i in range(k):
        lo+=2*power/(2*i+1);power*=z2
    return lo,lo+2*power/((2*k+1)*(1-z2))

def density_bounds(t,n=4096):
    a,b=log_bounds((1-t)/t); h=(F(1,3)-t)/n
    # integrand decreases on [t,1/3]: numerator log((1-2v)/v) decreases,
    # denominator v(1-v) increases. Lower right and upper left Riemann sums.
    lower=upper=0
    for i in range(n+1):
        v=t+i*h; lo,hi=log_bounds((1-2*v)/v)
        if i:lower+=floor(S*lo/(v*(1-v)))
        if i<n:upper+=ceil(S*hi/(v*(1-v)))
    return a,b,a+h*F(lower,S),b+h*F(upper,S),h*F(lower,S),h*F(upper,S)

def decimal(x):
    with localcontext() as c:
        c.prec=19
        return str(Decimal(x.numerator)/Decimal(x.denominator))

if __name__=='__main__':
    for t in (F(1,4),F(7,25),F(28043,100000),F(28045,100000),F(9,32),F(2,7),F(1,3)):
        a,b,l,u,g,h=density_bounds(t)
        print(str(t), 'c2',decimal(a),decimal(b),'c3',decimal(g),decimal(h),'total',decimal(l),decimal(u))
        if t in (F(1,4),F(7,25),F(28043,100000)):assert l>1
        else:assert u<1
    print('PASS: rational enclosure establishes unique crossing in (0.28043,0.28045)')
    # Cover the full parameter square with monotonic interval bounds.
    m=128
    ts=[F(1,4)+F(i,12*m) for i in range(m+1)]
    vals=[density_bounds(t,n=256) for t in ts]
    gap,i,j=min(((1+vals[i+1][2])*(1+vals[j+1][2])-2*(vals[i][1]+vals[j][1]),i,j) for i in range(m) for j in range(m))
    assert gap>F(1,20)
    print('ideal linear-sieve gap:',decimal(gap),'cells:',m*m,'worst cell:',i,j,'PASS > 1/20')
    for t in (F(5,16),F(1,3)):
        l,u=density_bounds(t)[2:4]; qlo,qhi=density_bounds(F(1,4))[2:4]
        assert qhi*u<1
        print('asymmetric product quarter +',str(t),decimal(qlo*l),decimal(qhi*u),'PASS < 1')
    # Abstract nested-cutoff model without PP: core is the deepest retained set.
    gl,gu=1+vals[-1][2],1+vals[-1][3]
    # g_core * g(theta) - g_core^2/2 >= lower expression below.
    modelgap,i=min((gl*(1+vals[i+1][2])-gu**2/2-2*vals[i][1],i) for i in range(m))
    assert modelgap>F(1,100)
    print('nested marginal countermodel gap:',decimal(modelgap),'intervals:',m,'worst interval:',i,'PASS > 1/100')
