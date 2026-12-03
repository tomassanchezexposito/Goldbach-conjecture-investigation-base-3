from math import isqrt, gcd

def prime(n):
    return n >= 2 and all(n%d for d in range(2,isqrt(n)+1))

count=0
for p in range(457,100001,2730):
    if not prime(p): continue
    N=4*p*p
    assert p%6==1 and N%2==0 and (N-1)%3==0 and N-1>3 and N//2==2*p*p
    for a,b,q in [(p,N-p,p),(3,N-3,13),(2*p+1,N-2*p-1,5),(p*p+1,N-p*p-1,2),(2*p*p-1,N-2*p*p+1,7)]:
        assert a+b==N and a>1 and b>1
        assert (a>q and a%q==0) or (b>q and b%q==0)
        count+=1
    if count==5:
        witness=next((k,N-k) for k in range(3,N//2,2) if prime(k) and prime(N-k))
        print('first p, N, genuine pair:',p,N,witness)
print('prime parameters:',count//5,'template failures:',count,'PASS')
