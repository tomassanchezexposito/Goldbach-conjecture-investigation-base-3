/* Darwin empirical address-space limit probe, bounded allocation sizes.
   Does not claim an aggregate memory guarantee even on successful denial. */
#include <sys/resource.h>
#include <sys/mman.h>
#include <stdio.h>
#include <stdlib.h>
#include <errno.h>
#include <unistd.h>
#include <string.h>
int main(int argc,char **argv){
 if(argc!=3)return 2;
 unsigned long long m=strtoull(argv[1],NULL,10),a=strtoull(argv[2],NULL,10);
 if(m<128||m>8192||a>512||a<1)return 2;
 struct rlimit old,requested={(rlim_t)(m*1048576ULL),(rlim_t)(m*1048576ULL)},actual;
 if(getrlimit(RLIMIT_AS,&old))return 2;
 errno=0;int rc=setrlimit(RLIMIT_AS,&requested);int e=errno;
 if(getrlimit(RLIMIT_AS,&actual))return 2;
 errno=0;size_t n=(size_t)(a*1048576ULL);void *p=mmap(NULL,n,PROT_READ|PROT_WRITE,MAP_PRIVATE|MAP_ANON,-1,0);int me=errno;
 if(p!=MAP_FAILED){volatile unsigned char *b=p;for(size_t i=0;i<n;i+=4096)b[i]=1;munmap(p,n);}
 printf("{\"limit_mib\":%llu,\"allocation_mib\":%llu,\"set_rc\":%d,\"set_errno\":%d,\"old_soft\":%llu,\"actual_soft\":%llu,\"mmap_ok\":%s,\"mmap_errno\":%d}\n",m,a,rc,e,(unsigned long long)old.rlim_cur,(unsigned long long)actual.rlim_cur,p==MAP_FAILED?"false":"true",me);
 return 0;
}
