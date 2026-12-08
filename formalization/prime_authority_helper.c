/* Trusted file-to-file external primitives, no PRMC parsing. */
#include <openssl/sha.h>
#include <zstd.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <errno.h>
int main(int argc,char **argv){
  if(argc!=5)return 2;
  char *end=NULL;errno=0;unsigned long long limit=strtoull(argv[2],&end,10);
  if(errno||!end||*end||limit>1073741824ULL)return 2;
  FILE *in=fopen(argv[3],"rb");if(!in)return 2;
  if(fseek(in,0,SEEK_END)){fclose(in);return 2;}
  long len=ftell(in);if(len<0||len>1073741824L||fseek(in,0,SEEK_SET)){fclose(in);return 2;}
  size_t n=(size_t)len;unsigned char *src=malloc(n?n:1);
  if(!src){fclose(in);return 2;}
  if(fread(src,1,n,in)!=n){free(src);fclose(in);return 2;}fclose(in);
  unsigned char digest[32],*out=NULL;size_t outlen=0;int allocated=0;
  if(!strcmp(argv[1],"sha")){
    if(limit!=32||!SHA256(src,n,digest)){free(src);return 2;}
    out=digest;outlen=32;
  }else if(!strcmp(argv[1],"zstd")){
    if(n<4||memcmp(src,"\x28\xb5\x2f\xfd",4)!=0){free(src);return 2;}
    unsigned long long size=ZSTD_getFrameContentSize(src,n);
    size_t frame=ZSTD_findFrameCompressedSize(src,n);
    if(size>limit||ZSTD_isError(frame)||frame!=n){free(src);return 2;}
    outlen=(size_t)size;out=malloc(outlen?outlen:1);allocated=1;
    if(!out){free(src);return 2;}
    size_t got=ZSTD_decompress(out,outlen,src,n);
    if(ZSTD_isError(got)||got!=outlen){free(out);free(src);return 2;}
  }else{free(src);return 2;}
  FILE *f=fopen(argv[4],"wb");int ok=0;
  if(f){ok=fwrite(out,1,outlen,f)==outlen;if(fclose(f))ok=0;}
  if(allocated)free(out);free(src);return ok?0:2;
}
