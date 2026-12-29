#include <stdint.h>
#include <stddef.h>
#include <math.h>
#include <string.h>
typedef uint64_t U; typedef __uint128_t W;
/* Status: 0 invalid, 1 found, 2 prime, 3 not-semi, 4 limit.
 * Root-mode only; no lists, traces, or cancellation yet. */
typedef struct {U p,q,tested,roots; unsigned status,wheel;} Result;
static U modpow(U a,U e,U n){U x=1;for(a%=n;e;e>>=1,a=(W)a*a%n)if(e&1)x=(W)x*a%n;return x;}
int prime64(U n){static const U small[]={2,3,5,7,11,13,17,19,23,29,31,37}, bases[]={2,325,9375,28178,450775,9780504,1795265022};if(n<2)return 0;for(size_t i=0;i<12;i++){if(n==small[i])return 1;if(n%small[i]==0)return 0;}U d=n-1;unsigned s=0;while(!(d&1)){d>>=1;s++;}for(size_t i=0;i<7;i++){U a=bases[i]%n;if(!a)continue;U x=modpow(a,d,n);if(x==1||x==n-1)continue;unsigned j=1;for(;j<s;j++){x=(W)x*x%n;if(x==n-1)break;}if(j==s)return 0;}return 1;}
/* Caller radicand <= (UINT64_MAX/6+2)^2; seed fits uint64_t. */
static U root(W n){U a=(U)sqrtl((long double)n);while((W)a*a>n)--a;while((W)(a+1)*(a+1)<=n)++a;return a;}
U root128(U hi,U lo){W n=((W)hi<<64)|lo; /* full range, avoid out-of-range conversion */ if(n>=(W)UINT64_MAX*UINT64_MAX)return UINT64_MAX; long double f=sqrtl((long double)n); U a=f>=(long double)UINT64_MAX?UINT64_MAX:(U)f;while((W)a*a>n)--a;while(a<UINT64_MAX&&(W)(a+1)*(a+1)<=n)++a;return a;}
Result solve64(U M,unsigned wheel,U limit,int extra,int adapt){Result r={0};unsigned ws[]={4,60,420,4620,60060};int wi=0;while(wi<5&&ws[wi]!=wheel)wi++;if(M<4||wi==5)return r;r.wheel=wheel;if(!(M&1)){r.status=prime64(M/2)?1:3;if(r.status==1){r.p=2;r.q=M/2;}return r;}if(prime64(M)){r.status=2;return r;}U m=root(M);if((W)m*m<M)m++;unsigned par=M%4==1;if((m&1)!=par)m++;U upper=(U)(((W)M+9)/6);if(m>upper){r.status=3;return r;}if(adapt)while(wi>0&&ws[wi]>upper-m)wi--;wheel=ws[wi];r.wheel=wheel;
/* Bounded local tables; no mutable shared state. */
unsigned char sq[60060]={0}; unsigned short rs[30030];unsigned count=0;for(unsigned d=1-par;d<wheel;d+=2)sq[(U)d*d%wheel]=1;unsigned rem=M%wheel;for(unsigned a=par;a<wheel;a+=2)if(sq[((U)a*a%wheel+wheel-rem)%wheel])rs[count++]=a;if(!count){r.status=3;return r;}unsigned idx=0,res=m%wheel;while(idx<count&&rs[idx]<res)idx++;if(idx==count){idx=0;m+=wheel-res+rs[0];}else m+=rs[idx]-res;
unsigned mods[]={9,16,13};unsigned char ok[3][16]={{0}};if(extra)for(unsigned j=0;j<3;j++){unsigned w=mods[j];unsigned char s[16]={0};for(unsigned d=0;d<w;d++)s[d*d%w]=1;for(unsigned a=0;a<w;a++)ok[j][a]=s[(a*a%w+w-M%w)%w];}
W delta=(W)m*m-M;while(m<=upper){if(r.tested>=limit){r.status=4;return r;}r.tested++;if(!extra||(ok[0][m%9]&&ok[1][m%16]&&ok[2][m%13])){r.roots++;U d=root(delta);if((W)d*d==delta&&d<m&&((m-d)&1)){U p=m-d,q=m+d;if(p>=3&&(W)p*q==M){r.status=prime64(p)&&prime64(q)?1:3;if(r.status==1){r.p=p;r.q=q;}return r;}}}unsigned next=idx+1==count?0:idx+1;U h=next?(unsigned)(rs[next]-rs[idx]):wheel+rs[0]-rs[idx];delta+=(W)h*(2*(W)m+h);m+=h;idx=next;}r.status=3;return r;}