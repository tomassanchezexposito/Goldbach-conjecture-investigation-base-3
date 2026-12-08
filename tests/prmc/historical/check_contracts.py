"""Finite contract probes, not a proof of Python or foreign libraries."""
import hashlib, random, json
import prmc, wire_oracle

def main():
    g=random.Random(61062026)
    cases=0; rejected=0
    for n in [0,1,2,127,128,255,256,1024,8192,131072]:
        for raw in [bytes(n),g.randbytes(n),bytes((i%251 for i in range(n)))]:
            for level in [1,3,9,19]:
                b=prmc.compress(raw,level)
                assert prmc.decompress(b,n)==raw==wire_oracle.expand(b,n)
                cases+=1
                for malformed,limit in [(b+b,n),(b[:-1],n)]+([(b,n-1)] if n else []):
                    for decode in (prmc.decompress,wire_oracle.expand):
                        try:decode(malformed,limit)
                        except ValueError:rejected+=1
                        else:raise AssertionError('malformed frame accepted')
    vectors=[(b'', 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'),(b'abc','ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad'),(b'a'*1000000,'cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0')]
    for msg,expected in vectors: assert hashlib.sha256(msg).hexdigest()==expected
    incremental=0
    for _ in range(1000):
        chunks=[g.randbytes(g.randrange(100)) for _ in range(g.randrange(30))];h=hashlib.sha256()
        for c in chunks:h.update(c)
        assert h.digest()==hashlib.sha256(b''.join(chunks)).digest();incremental+=1
    # Public digests are not authentication: two independently generated valid archives
    # with different sets and the same invariant N both pass their own hashes.
    a=prmc.encode([3,5],W=1,N=20);b=prmc.encode([3,7],W=1,N=20)
    for blob,expected in [(a,[3,5]),(b,[3,7])]:
        ar=prmc.Archive(blob);assert ar.verify() and list(ar.values())==expected
        assert wire_oracle.decode(blob)==(expected,20)
    assert a!=b
    print(json.dumps(dict(zstd_version=prmc.zstd_version(),valid_expansions=cases,rejection_checks=rejected,sha_known_answers=len(vectors),incremental_cases=incremental,different_self_signed_archives_accepted=2,status='PASS'),sort_keys=True))
if __name__=='__main__':main()
