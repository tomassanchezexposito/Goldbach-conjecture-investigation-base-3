"""Post-hoc descriptive paired analysis. Never overwrite archived Opt12 results."""
import csv, collections, hashlib, random, statistics, sys, pathlib

def summarize(source, dest):
    groups=collections.defaultdict(dict)
    with open(source,newline='') as f:
        for r in csv.DictReader(f):
            key=(r['group'],r['variant']); i=int(r['round'])
            assert i not in groups[key],(key,i,'duplicate round')
            assert 0 < int(r['search_ns']) <= int(r['wall_ns']),r
            assert int(r['found'])>=0 and int(r['limit'])>=0,r
            assert len(r['digest'])==64,r
            groups[key][i]=r
    assert groups
    cols=['group','variant','rounds','found','limit','median_wall_ns','median_search_ns','overhead_share_of_medians','comparison_status','paired_wall_ratio','wall_ci95_low','wall_ci95_high','paired_search_ratio','search_ci95_low','search_ci95_high']
    rows=[]
    for (g,v),rs in sorted(groups.items()):
        indices=sorted(rs); assert indices==list(range(len(rs))),(g,v,indices)
        assert len({(r['digest'],r['found'],r['limit']) for r in rs.values()})==1,(g,v,'non-deterministic output')
        first=rs[indices[0]]
        med=[statistics.median(int(r[k]) for r in rs.values()) for k in ('wall_ns','search_ns')]
        b=groups.get((g,'auto')); reason='equivalent'; vals=['']*6
        if b is None: reason='no_auto_baseline'
        elif set(b)!=set(rs): raise ValueError(f'Unpaired rounds: {g}/{v}')
        elif any(b[i]['digest']!=rs[i]['digest'] for i in indices): reason='different_semantic_digest'
        else:
            pairs=[[int(b[i][k])/int(rs[i][k]) for i in indices] for k in ('wall_ns','search_ns')]
            # Same bootstrap draws for both clocks; deterministic seed per cell.
            rng=random.Random(int.from_bytes(hashlib.sha256(f'2026123015:{g}:{v}'.encode()).digest()[:8],'big'))
            boots=[[],[]]
            if len(indices)>=3:
                for _ in range(4000):
                    draw=rng.choices(range(len(indices)),k=len(indices))
                    for j in (0,1):boots[j].append(statistics.median(pairs[j][i] for i in draw))
            vals=[]
            for j in (0,1):
                boot=sorted(boots[j]); vals.extend([statistics.median(pairs[j]),boot[100] if boot else '',boot[3899] if boot else ''])
        rows.append([g,v,len(rs),first['found'],first['limit'],*med,1-med[1]/med[0],reason,*vals])
    with open(dest,'x',newline='') as f:
        w=csv.writer(f);w.writerow(cols);w.writerows(rows)
    print('rows',len(rows),'timed_batches',sum(len(x) for x in groups.values()),'comparison_status',dict(collections.Counter(r[8] for r in rows)))

if __name__=='__main__':
    if len(sys.argv)!=3:raise SystemExit('usage: summarize_dual_clock.py timings.csv new_summary.csv')
    summarize(sys.argv[1],sys.argv[2])
