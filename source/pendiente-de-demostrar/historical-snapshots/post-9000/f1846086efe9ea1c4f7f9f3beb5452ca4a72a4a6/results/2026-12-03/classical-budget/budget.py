"""Certified Buchstab factor-density and classical linear-sieve coefficient intervals.
No floating point used for bounds or comparisons. u=log X/log y.
"""
from fractions import Fraction as F
from decimal import Decimal, localcontext
from array import array
import sys
S=10**14

def intervals(m,U):
    n=U*m
    lo=[array('q',[0])*(n+1) for _ in range(U)]
    hi=[array('q',[0])*(n+1) for _ in range(U)]
    for i in range(m,n+1):lo[1][i]=hi[1][i]=S
    for k in range(2,U):
        a,b=lo[k],hi[k];p,q=lo[k-1],hi[k-1]
        for i in range(k*m+1,n+1):
            a[i]=a[i-1]+p[i-m-1]//(i-m)
            b[i]=b[i-1]+(q[i-m]+(i-m-1)-1)//(i-m-1)
    return lo,hi

def mass(a,i,parity=None):
    return sum(a[k][i] for k in range(1,len(a)) if parity is None or k%2==parity)

def fmt(x):
    with localcontext() as c:
        c.prec=15
        return str(Decimal(x.numerator)/Decimal(x.denominator))

def bounds(m,lo,hi,u,delta):
    i=u*m; j=delta*u*m
    # monotone, enclose off-grid values using floor/ceiling
    il=i.numerator//i.denominator; ih=-(-i.numerator//i.denominator)
    jl=j.numerator//j.denominator; jh=-(-j.numerator//j.denominator)
    c0=F(mass(lo,il)-S,S);c1=F(mass(hi,ih)-S,S)
    l0=F(2*mass(lo,jl,0),S)/delta;l1=F(2*mass(hi,jh,0),S)/delta
    return c0,c1,l0,l1

def main(m):
    U=12; lo,hi=intervals(m,U)
    print('grid',m,'scale',S)
    # g(u)/u >= 14/25 for u in [4,5], then all larger u by the recurrence
    assert all(25*m*mass(lo,i)>=14*S*(i+1) for i in range(4*m,5*m))
    print('PASS: omega>=0.56 on [4,5], hence u>=4')
    # f(s)<=1 and exp(-gamma)<0.562 (external classical bound, see report)
    # for u>=12, ratio <= (0.562*u)/(0.56*u-1) <= 6.744/5.72
    tail=F(562,1000)*12/(F(14,25)*12-1)
    print('tail ratio upper u>=12',fmt(tail))
    for u in [F(4),F(5),F(6),F(7),F(8),F(9),F(10),F(12)]:
        c0,c1,l0,l1=bounds(m,lo,hi,u,F(1,2))
        print('u',u,'c',fmt(c0),fmt(c1),'L',fmt(l0),fmt(l1),'ratio',fmt(l0/c1),fmt(l1/c0), 'even',fmt(F(mass(lo,int(u*m),0),S)),fmt(F(mass(hi,int(u*m),0),S)))
    for d in [F(1,2),F(19101,32000),F(5,8)]:
        # gap strictly increasing on u in [4,6] for these d (see report)
        neg=[];pos=[]
        for i in range(4*m,6*m+1):
            u=F(i,m); c0,c1,l0,l1=bounds(m,lo,hi,u,d)
            if l1<c0:neg.append(u)
            if l0>c1:pos.append(u)
        print('delta',d,'last negative',str(max(neg)) if neg else None,'first positive',str(min(pos)) if pos else None)
    # Global max ratio for ideal endpoint delta=1/2; for u<=4, L=0.
    # In each cell, E at right / c at left upper; E at left / c at right lower.
    best=(F(0),0); maximum=(F(0),0)
    for i in range(4*m,12*m+1):
        c0=mass(lo,i)-S;c1=mass(hi,i)-S
        l0=4*mass(lo,i//2,0); l1=4*mass(hi,(i+1)//2,0)
        lower=F(l0,c1)
        if lower>best[0]:best=(lower,i)
        if i<12*m:
            upper=F(4*mass(hi,(i+2)//2,0),c0)
            if upper>maximum[0]:maximum=(upper,i)
    assert best[0]>tail
    feasible=[]
    for i in range(4*m,12*m):
        if F(4*mass(hi,(i+2)//2,0),mass(lo,i)-S)>=best[0]:feasible.append(i)
    print('global max ratio lower',fmt(best[0]),'at',fmt(F(best[1],m)),'upper',fmt(maximum[0]),'cell',fmt(F(maximum[1],m)))
    print('all possible maximizers in',fmt(F(min(feasible),m)),fmt(F(max(feasible)+1,m)))
    # Interior maximum requires zero derivative; use rational derivative intervals
    # on the only cells surviving the global ratio bound.
    stationary=[]
    for i in feasible:
        a=F(i,m); b=F(i+1,m); j=i//2; k=(i+2)//2
        C0=F(mass(lo,i)-S,S);C1=F(mass(hi,i+1)-S,S)
        L0=F(4*mass(lo,j,0),S);L1=F(4*mass(hi,k,0),S)
        Cp0=F(mass(lo,i-m),S)/(b-1);Cp1=F(mass(hi,i+1-m),S)/(a-1)
        Lp0=F(2*mass(lo,j-m,1),S)/(b/2-1);Lp1=F(2*mass(hi,k-m,1),S)/(a/2-1)
        low=Lp0*C0-L1*Cp1;high=Lp1*C1-L0*Cp0
        if low<=0<=high:stationary.append(i)
    assert stationary
    print('all possible maximizers after derivative gate',fmt(F(min(stationary),m)),fmt(F(max(stationary)+1,m)))
    # explicit single missing upper at u=8, no distribution beyond BV
    c0,c1,l0,l1=bounds(m,lo,hi,F(8),F(1,2)); assert c1<F(7,2) and l0>F(439,100)
    # independently check u=4 interval against the earlier exact quadrature.
    sys.path.insert(0,'../_daily11')
    from certify_constant import density_bounds,log_bounds
    d=F(49,100); assert 2*log_bounds(8*d-1)[0]/d>F(437,100)
    print('PASS: L(8,0.49)>4.37 by rational logarithm')
    x,y=density_bounds(F(1,4),n=8192)[2:4]
    a,b,_,_=bounds(m,lo,hi,F(4),F(1,2));assert a<=y and x<=b
    print('PASS prior density interval overlap; u=8 conditional budget L>4.39, c<3.5')

if __name__=='__main__': main(int(sys.argv[1]) if len(sys.argv)>1 else 20000)
