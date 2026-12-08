#!/usr/bin/env python3
"""Independent exact sieve replay, optionally compare real Lean CLI text files.
This does not certify Lean; without --lean-output-dir it checks Python only.
"""
import argparse, hashlib, itertools, json, math, sys, time
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'src/prmc'))
import prmc

def sieve(n):
    flags = bytearray(b'\x01')*(n+1)
    flags[:2] = b'\x00\x00'
    for p in range(2,math.isqrt(n)+1):
        if flags[p]:
            flags[p*p:n+1:p] = bytes((n-p*p)//p+1)
    return flags

def expected(flags, N):
    if N is None:
        return itertools.islice((p for p in range(11,len(flags),2) if flags[p]), 2_000_000)
    return (p for p in range(3,N//2,2) if flags[p] and flags[N-p])

def check(row,flags,lean_dir):
    blob=(ROOT/'tests/prmc/fixtures'/row['file']).read_bytes()
    assert hashlib.sha256(blob).hexdigest()==row['sha256']
    ar=prmc.Archive(blob,0); assert ar.verify() and ar.N==row['N']
    assert (ar.W,ar.B)==(row['W'],row['B'])
    out=None
    if lean_dir is not None:
        out=(lean_dir/(row['file']+'.txt')).open('rt',encoding='ascii',newline='')
        header='set' if ar.N is None else f'pair {ar.N}'
        assert out.readline()==header+'\n'
    digest=hashlib.sha256(); count=0; sentinel=object()
    try:
        for p,q in itertools.zip_longest(expected(flags,ar.N),ar.values(),fillvalue=sentinel):
            assert p is not sentinel and q is not sentinel and p==q,(count,p,q)
            line=f'{p}\n'
            if out is not None: assert out.readline()==line,(count,p)
            digest.update(line.encode('ascii')); count+=1
        if out is not None: assert out.read(1)==''
    finally:
        if out is not None: out.close()
    assert count==row['count'] and digest.hexdigest()==row['sequence_sha256_decimal_lf']
    print(json.dumps({'file':row['file'],'count':count,'N':ar.N,'sha256':row['sha256'],'sequence_sha256_decimal_lf':digest.hexdigest(),'independent_sieve_python_exact':'PASS','lean_output_exact':'PASS' if lean_dir is not None else 'NOT_RUN'},sort_keys=True),flush=True)

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--lean-output-dir',type=Path);args=p.parse_args()
    rows=json.loads((ROOT/'tests/prmc/fixtures/expected_python_observation.json').read_text())
    flags=sieve(35_000_000)
    for row in rows: check(row,flags,args.lean_output_dir)
if __name__=='__main__': main()
