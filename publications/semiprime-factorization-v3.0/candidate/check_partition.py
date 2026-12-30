"""Independent SMT proof of partition boundaries in the bounded index model."""
import z3
n=z3.Int('n'); checks=0
for w in (1,2,4,8,12,16,20):
 for k in range(w):
    lo=n*k/w;hi=n*(k+1)/w
    s=z3.Solver();s.set(timeout=10000);s.add(n>=0,n<=1000000)
    goals=[lo>=0,lo<=hi,hi<=n,n*(k+1)<2**64]
    if k==0:goals.append(lo==0)
    if k==w-1:goals.append(hi==n)
    s.add(z3.Not(z3.And(*goals)));ans=s.check();print(w,k,ans,flush=True)
    if ans!=z3.unsat:raise RuntimeError('partition bound not certified by solver')
    checks+=1
print('partition_obligations',checks)
