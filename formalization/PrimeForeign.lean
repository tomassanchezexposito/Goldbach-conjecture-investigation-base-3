import Init

@[extern "prmc_sha256"] opaque foreignHash (b : @& ByteArray) : ByteArray
@[extern "prmc_expand"] opaque foreignExpand (limit : @& Nat) (b : @& ByteArray) : Option ByteArray

