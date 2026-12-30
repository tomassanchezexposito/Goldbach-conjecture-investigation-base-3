from z3 import *
# 64-bit unsigned addition modulo n, as implemented by portable.c.
a,b,n=BitVecs('a b n',64);s=Solver();s.set(timeout=60000)
s.add(n!=0,ULT(a,n),ULT(b,n));v=If(UGE(a,n-b),a-(n-b),a+b)
# Avoid expensive general remainder: under a,b<n the sum is <2n, so subtract at most once.
w=ZeroExt(1,a)+ZeroExt(1,b);nn=ZeroExt(1,n);expected=If(UGE(w,nn),w-nn,w)
s.add(ZeroExt(1,v)!=expected);r=s.check();print('addmod_one_subtraction',r);assert r==unsat
# Bound short Fermat delta: t=ceil(sqrt(M)), base=t*t-M, and k<=63.
# Independently verify the simple interval calculation with linear bounds, not a C refinement.
t,k,d,h=Ints('t k d h');s=Solver();s.set(timeout=60000)
s.add(t>=2,t<=2**32,k>=0,k<=63,d>=0,d<2*t,h>=0,h<=2**32*63)
s.add(d+2*h+63**2>=2**64);r=s.check();print('short_fermat_delta_bound_given_product_bound',r);assert r==unsat
