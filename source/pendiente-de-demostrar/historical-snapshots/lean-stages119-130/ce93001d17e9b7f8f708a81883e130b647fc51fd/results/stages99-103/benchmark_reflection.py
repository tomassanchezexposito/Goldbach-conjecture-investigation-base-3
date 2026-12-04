"""Independent equal-output benchmark of a prefiltered endpoint list.
Both methods reuse the same exact SPF and Eratosthenes tables; list construction
is charged to the reflection mode on each repetition. No asymptotic claim.
"""
from verify_wheel import tables, cutoff, enumerate_pairs, inv
from bisect import bisect_left
from collections import Counter
from hashlib import sha256
from statistics import median
from time import perf_counter


def reflection_batch(targets,F):
    groups={}
    for N in targets:
        z=cutoff(N)
        groups[z]=max(N,groups.get(z,0))
    # Only the smaller endpoint needs a list. Membership of the complement
    # is tested by its exact factor table. Build per-cutoff lists within each batch.
    start=perf_counter()
    eligible={z:[x for x in range(3,top//2,2)
                 if len(F[x])==2 and F[x][0]>z and F[x][0]!=F[x][1]]
              for z,top in groups.items()}
    setup=perf_counter()-start
    d=sha256();visits=count=0
    for N in targets:
        z=cutoff(N);xs=eligible[z];out=set()
        for i in range(bisect_left(xs,N//2)):
            x=xs[i];y=N-x;visits+=1;f,g=F[x],F[y]
            if len(g)==2 and g[0]>z and g[0]!=g[1] and f[0]!=g[0] and f[0]!=g[1] and f[1]!=g[0] and f[1]!=g[1]:
                out.add((x,y))
        count+=len(out);d.update((str(N)+':'+str(sorted(out))+'\n').encode())
    return d.hexdigest(),count,visits,setup


def modular_batch(targets,P,primes):
    d=sha256();count=0;stats=Counter();inv.cache_clear()
    for N in targets:
        out=enumerate_pairs(N,cutoff(N),P,primes,'prune',stats)
        count+=len(out);d.update((str(N)+':'+str(sorted(out))+'\n').encode())
    return d.hexdigest(),count,stats['visited'],0.0

if __name__=='__main__':
    P,F,primes=tables(1000000)
    for targets,expected in [(list(range(8,10001,2)),'c7fb76556d9dd4deb7d945e542f15319921200e4befffb83a332e85c4c2c10a7'),([100000,200000,500000,1000000],'67bf8f2d66276c4276cf64147b2dc0e2dc9d4d09b6fefeff933b6316f2361e9a')]:
        times={'modular':[],'reflection':[]};setups=[];results={}
        for i in range(3):
            order=['modular','reflection'] if i%2==0 else ['reflection','modular']
            for m in order:
                start=perf_counter()
                r=modular_batch(targets,P,primes) if m=='modular' else reflection_batch(targets,F)
                times[m].append(perf_counter()-start);assert r[0]==expected
                results[m]=r
                if m=='reflection':setups.append(r[3])
        print('Reflection comparison:',targets[0],targets[-1],len(targets),'targets, identical record',expected)
        for m in times:print(m,'visits',results[m][2],'count',results[m][1],'seconds',[round(t,6) for t in times[m]],'median',round(median(times[m]),6))
        print('Reflection setup median',round(median(setups),6),'ratio modular/reflection',round(median(times['modular'])/median(times['reflection']),3))
