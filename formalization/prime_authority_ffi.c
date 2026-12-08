/* Trusted foreign adapter. No PRMC parsing. */
#include <lean/lean.h>
#include <openssl/sha.h>
#include <zstd.h>
#include <stdint.h>
#include <string.h>
LEAN_EXPORT lean_object *prmc_sha256(b_lean_obj_arg b) {
  lean_object *out = lean_alloc_sarray(1,32,32);
  SHA256(lean_sarray_cptr(b),lean_sarray_size(b),lean_sarray_cptr(out));
  return out;
}
LEAN_EXPORT lean_object *prmc_expand(b_lean_obj_arg lim,b_lean_obj_arg b) {
  if (!lean_is_scalar(lim)) return lean_box(0);
  size_t limit=lean_unbox(lim), n=lean_sarray_size(b);
  const unsigned char *src=lean_sarray_cptr(b);
  if(n<4 || memcmp(src,"\x28\xb5\x2f\xfd",4)!=0) return lean_box(0);
  unsigned long long size=ZSTD_getFrameContentSize(src,n);
  if(size>limit) return lean_box(0);
  size_t frame=ZSTD_findFrameCompressedSize(src,n);
  if(ZSTD_isError(frame)||frame!=n) return lean_box(0);
  lean_object *out=lean_alloc_sarray(1,(size_t)size,(size_t)size);
  size_t ret=ZSTD_decompress(lean_sarray_cptr(out),(size_t)size,src,n);
  if(ZSTD_isError(ret)||ret!=size){lean_dec(out);return lean_box(0);}
  lean_object *some=lean_alloc_ctor(1,1,0);lean_ctor_set(some,0,out);return some;
}

/* Lean interpreter lookup uses the Lean declaration's boxed entry point,
   not the external C symbol. Boxed entry consumes its owned arguments. */
__attribute__((weak,visibility("default"))) lean_object *l_foreignHash___boxed(lean_obj_arg b) {
  lean_object *r=prmc_sha256(b);lean_dec(b);return r;
}
__attribute__((weak,visibility("default"))) lean_object *l_foreignExpand___boxed(lean_obj_arg lim,lean_obj_arg b) {
  lean_object *r=prmc_expand(lim,b);lean_dec(lim);lean_dec(b);return r;
}
