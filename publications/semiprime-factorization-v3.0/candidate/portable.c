/* Portable freestanding C backend; no libc, no float, no compiler 128-bit helpers.
 * Exact unsigned arithmetic. Prime test uses same 64-bit witness set as native.
 * Short Fermat + bounded Brent; not the native wheel engine. */
#include <stdint.h>
typedef uint64_t U;
static U P,Q,steps,evals;
U result_p(void){return P;} U result_q(void){return Q;} U result_steps(void){return steps;} U result_evals(void){return evals;}
static U gcd64(U a,U b){while(b){U t=a%b;a=b;b=t;}return a;}
static U diff64(U a,U b){return a>=b?a-b:b-a;}
/* a,b<n; n>0. */
static U addmod(U a,U b,U n){return a>=n-b?a-(n-b):a+b;}
static U mulmod(U a,U b,U n){U r=0;while(b){if(b&1)r=addmod(r,a,n);b>>=1;if(b)a=addmod(a,a,n);}return r;}
static U powmod(U a,U e,U n){U r=1;while(e){if(e&1)r=mulmod(r,a,n);e>>=1;if(e)a=mulmod(a,a,n);}return r;}
int portable_prime(U n){static const U small[]={2,3,5,7,11,13,17,19,23,29,31,37}, bases[]={2,325,9375,28178,450775,9780504,1795265022};if(n<2)return 0;for(unsigned i=0;i<12;++i){if(n==small[i])return 1;if(n%small[i]==0)return 0;}U d=n-1;unsigned s=0;while(!(d&1)){d>>=1;++s;}for(unsigned i=0;i<7;++i){U a=bases[i]%n;if(!a)continue;U x=powmod(a,d,n);if(x==1||x==n-1)continue;unsigned j=1;for(;j<s;++j){x=mulmod(x,x,n);if(x==n-1)break;}if(j==s)return 0;}return 1;}
static U sqrt64(U n){U r=0,b=UINT64_C(1)<<62;while(b>n)b>>=2;while(b){if(n>=r+b){n-=r+b;r=(r>>1)+b;}else r>>=1;b>>=2;}return r;}
static unsigned finish(U M,U p){if(p<2||p>=M||M%p)return 4;U q=M/p;if(p>q){U t=p;p=q;q=t;}if(!portable_prime(p)||!portable_prime(q))return 3;P=p;Q=q;return 1;}
static int step(U *v,U c,U M,U cap){if(evals>=cap)return 0;*v=addmod(mulmod(*v,*v,M),c%M,M);++evals;return 1;}
/* Status 0 also denotes an out-of-range no-list API cap (>200000). */
unsigned portable_solve(U M,unsigned cap){P=Q=steps=evals=0;if(M<4||cap>200000)return 0;if(portable_prime(M))return 2;if(!(M&1))return finish(M,2);if(M%3==0)return finish(M,3);
 U m=sqrt64(M);if(m*m<M)++m;
 /* During 64 initial steps, 0 <= m^2-M < 2^64 even if m^2 wraps.
  * This follows from m <= ceil(sqrt(M))+63 <= 2^32+63. */
 for(unsigned k=0;k<64;++k,++m){++steps;U delta=m*m-M,d=sqrt64(delta);if(d*d==delta&&m>d+1&&M%(m-d)==0&&M/(m-d)==m+d)return finish(M,m-d);}
 for(U c=1;c<=16&&evals<cap;++c){U y=(2+c)%M,x=y,g=1,r=1,ys=y,block=0;while(g==1&&evals<cap){x=y;U a=0;for(;a<r;++a)if(!step(&y,c,M,cap))break;if(a!=r)break;U k=0;while(k<r&&g==1&&evals<cap){ys=y;U q=1;block=r-k<64?r-k:64;U done=0;for(;done<block;++done){if(!step(&y,c,M,cap))break;q=mulmod(q,diff64(x,y),M);}if(!done)break;block=done;g=gcd64(q,M);k+=done;}if(g==1)r*=2;}if(g==M){g=1;for(U i=0;i<block&&g==1;++i){if(!step(&ys,c,M,cap))break;g=gcd64(diff64(x,ys),M);}}if(g>1&&g<M)return finish(M,g);}
 return 4;}
