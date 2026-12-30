"""Additional status coverage, separate from the frozen Opt12 holdout."""
import csv,io,pathlib,subprocess,sys,tempfile
cases=[(0,0,0,0,0),(1,0,0,0,0),(2,0,0,0,0),(3,0,0,0,0),(97,2,5,0,0),(18446744073709551557,2,5,0,0),(45,3,5,0,0),(27,3,5,0,0),(1001,3,5,0,0),(4,1,5,2,2),(15,1,1,3,5),(49,1,1,7,7),(22,1,5,2,11)]
with tempfile.TemporaryDirectory() as d:
    L=pathlib.Path(d)/'list.txt'; L.write_text('3\n5\n7\n11\n13\n')
    for binary in sys.argv[1:]:
        count=0
        for args,col in [([],1),(['--list',str(L)],2)]:
            p=subprocess.run([binary,*args],input=''.join(f'{r[0]}\n' for r in cases),text=True,capture_output=True,check=True,timeout=60)
            rows=list(csv.DictReader(io.StringIO(p.stdout)));assert len(rows)==len(cases)
            for row,x in zip(rows,cases):
                s=x[col]; factors=(x[3],x[4]) if s==1 else (0,0)
                assert tuple(int(row[k]) for k in ('M','status','p','q'))==(x[0],s,*factors),(row,x)
                count+=1
        print(pathlib.Path(binary).name,'PASS',count,'list/no-list edge cases')
