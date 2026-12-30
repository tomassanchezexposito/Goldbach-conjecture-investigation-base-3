/* Exercise every supported wheel with both filter and adapt flags; inject allocation failures. */
#include <assert.h>
#include <inttypes.h>
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
static unsigned fail_at, malloc_calls;
static void *test_malloc(size_t n) {
    ++malloc_calls;
    if(fail_at && malloc_calls==fail_at) return NULL;
    return malloc(n);
}
#define malloc test_malloc
#include "../engine.c"
#undef malloc
static int trial_prime(U n){if(n<2)return 0;for(U d=2;d<=n/d;d++)if(n%d==0)return 0;return 1;}
static Result expected_small(U m){Result x={0};if(m<4)return x;for(U p=2;p<=m/p;++p)if(m%p==0){if(trial_prime(p)&&trial_prime(m/p)){x.status=1;x.p=p;x.q=m/p;}else x.status=3;return x;}x.status=2;return x;}
static void semantic_eq(Result a,Result b){assert(a.status==b.status&&a.p==b.p&&a.q==b.q);}
static void internal_eq(Result a,Result b){semantic_eq(a,b);assert(a.wheel==b.wheel&&a.tested==b.tested&&a.roots==b.roots);}
int main(void){
    const unsigned wheels[]={4,60,420,4620,60060};
    unsigned n=0, faults=0;
    for(U m=0;m<1024;++m){Result x=expected_small(m);
        for(unsigned w=0;w<5;++w)for(int e=0;e<2;++e)for(int a=0;a<2;++a){
            fail_at=0;malloc_calls=0;
            Result r=solve64(m,wheels[w],20000,e,a),b=baseline_solve64(m,wheels[w],20000,e,a);
            semantic_eq(r,x);internal_eq(r,b);assert(r.roots<=r.tested&&r.tested<=20000);++n;
        }
    }
    const U examples[]={15,25,49,77,121,143,221,1009ULL*1013ULL,4294967291ULL*4294967279ULL};
    for(unsigned i=0;i<sizeof(examples)/sizeof(*examples);++i){U m=examples[i];
        for(int e=0;e<2;++e){
            fail_at=0;Result b=baseline_solve64(m,60060,20000,e,0);
            for(unsigned f=1;f<=2;++f){fail_at=f;malloc_calls=0;Result r=solve64(m,60060,20000,e,0);assert(malloc_calls==f);internal_eq(r,b);++faults;}
        }
    }
    printf("PASS wheel/flag=%u forced_allocation_failures=%u vector=%s\n",n,faults,
#ifdef VECTOR
    "enabled"
#else
    "disabled"
#endif
    );
    return 0;
}
