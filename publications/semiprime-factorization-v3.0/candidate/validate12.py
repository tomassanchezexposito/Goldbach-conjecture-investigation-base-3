"""Holdout oracle, complete per-case outputs, timing separate from verification."""
import csv,hashlib,io,pathlib,random,subprocess,sys,time,statistics,collections
R=pathlib.Path('results'); D=R/'fixtures'; smoke='--smoke' in sys.argv; rng=random.Random(301212); rounds=2 if smoke else 15

def fixtures(p):return [tuple(int(r[k]) for k in ('M','status','p','q')) for r in csv.DictReader(p.open())]
def run(bin,fs,args,tag,allow_limit=True):
    data=''.join(f'{r[0]}\n' for r in fs);t=time.perf_counter_ns();p=subprocess.run([str(pathlib.Path('build')/bin),*args],input=data,text=True,capture_output=True,timeout=240);elapsed=time.perf_counter_ns()-t
    if p.returncode:raise RuntimeError(f'{tag}: {p.returncode}: {p.stderr[-3000:]}')
    rows=list(csv.DictReader(io.StringIO(p.stdout)));assert len(rows)==len(fs),tag
    out=[]
    for r,f in zip(rows,fs):
        m,s,a,b=f; v=tuple(int(r[k]) for k in ('status','p','q'));assert int(r['M'])==m and (v==(s,a,b) or (allow_limit and s in (1,3,5) and v==(4,0,0))), (tag,f,r)
        mid,work,rho=(int(r[k]) for k in ('midpoints','list_work','rho_evaluations')); assert 0<=rho<=200000 and 0<=mid<=20000 and 0<=work<=20000,(tag,r)
        out.append((m,*v,mid,work,rho))
    search=int(p.stderr.strip().split('search_ns=')[-1]);return out,elapsed,search

def semantic(out):return [x[:4] for x in out]
def write_rows(path,rows):
    with path.open('w',newline='') as f:
        w=csv.writer(f);w.writerow(['M','status','p','q','midpoints','list_work','rho_evaluations']);w.writerows(rows)
R.joinpath('outputs').mkdir(); total=0
with (R/'timings.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['group','variant','round','wall_ns','search_ns','found','limit','digest'])
    for group in ['near','balanced','unequal','tiny','square','upper64','even','composite','list_compact','list_sparse','list_high64']:
        fs=fixtures(D/(group+'.csv')); L=group.startswith('list_'); variants=['auto','brent','hybrid','w4','w8','w16','w20'] if not L else ['list'];base={}
        for i in range(rounds):
            order=variants[:];rng.shuffle(order)
            for v in order:
                args=['--list',str(D/(group+'.txt'))] if L else ['--workers',v[1:]] if v.startswith('w') else ['--mode',v]
                out,ns,search=run('native_app',fs,args,group+'/'+v);total+=len(out)
                if v not in base:base[v]=out;write_rows(R/'outputs'/f'{group}_{v}.csv',out)
                else:assert out==base[v],(group,v,'repeat mismatch')
                d=hashlib.sha256(repr(semantic(out)).encode()).hexdigest();w.writerow([group,v,i,ns,search,sum(x[1]==1 for x in out),sum(x[1]==4 for x in out),d]);f.flush()
            if i%5==0 or i==rounds-1:print(group,i+1,'/',rounds,flush=True)
        if not L:
            for v in variants:
                if v.startswith('w'):assert base[v]==base['auto'],(group,v,'thread mismatch')
        for compiler in ['native_gcc','native_san']:
            args=['--list',str(D/(group+'.txt'))] if L else ['--workers','4'];out,_,_=run(compiler,fs,args,group+'/'+compiler);assert out==base['list' if L else 'auto'];total+=len(out)
for group in ['small','prime','boundary']:
    fs=fixtures(D/(group+'.csv'))
    for mode in ['auto','brent','hybrid']:
        ref=None
        for bin in ['native_app','native_gcc','native_san']:
            out,_,_=run(bin,fs,['--mode',mode],group+'/'+bin+'/'+mode,group=='boundary');total+=len(out)
            if ref is None:ref=out;write_rows(R/'outputs'/f'{group}_{mode}.csv',out)
            else:assert out==ref
# Fail-closed malformed input and list tests in every build.
for bin in ['native_app','native_gcc','native_san']:
    for data in ['-1','1x','18446744073709551616','0x11']:
        p=subprocess.run([f'build/{bin}'],input=data,text=True,capture_output=True,timeout=30);assert p.returncode==2 and not p.stdout
    for data in ['3 3','5 3','3 9','1','-1','18446744073709551616','1x']:
        pth=R/'invalid_list.txt';pth.write_text(data);p=subprocess.run([f'build/{bin}','--list',str(pth)],input='15\n',text=True,capture_output=True,timeout=30);assert p.returncode==2 and not p.stdout
print('native verified calls',total,flush=True)
# Preserve both clocks for any new campaign. Archived Opt12 results remain separate.
from summarize_dual_clock import summarize
summarize(R/'timings.csv', R/'summary_dual_clock.csv')
