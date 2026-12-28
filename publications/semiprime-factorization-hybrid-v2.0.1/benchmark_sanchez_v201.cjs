'use strict';
const fs=require('node:fs'),path=require('node:path'),vm=require('node:vm'),crypto=require('node:crypto'),os=require('node:os');
const {spawnSync}=require('node:child_process');
const dir=__dirname, app='Factorizacion_Simetrica_Sanchez_v2_0_1.html';
const hash=x=>crypto.createHash('sha256').update(x).digest('hex');
const source=f=>fs.readFileSync(path.join(dir,f),'utf8').match(/<script id="engine">([\s\S]*?)<\/script>/)[1];
const engine=source(app),methods=['additive','root','hybrid','additive-wheel'];
function isPrimeTrial(n){if(n<2n)return false;if(n%2n===0n)return n===2n;for(let d=3n;d*d<=n;d+=2n)if(n%d===0n)return false;return true;}
function primeSieve(n){const composite=new Uint8Array(n+1);for(let p=2;p*p<=n;p++)if(!composite[p])for(let q=p*p;q<=n;q+=p)composite[q]=1;return Array.from({length:n-1},(_,i)=>i+2).filter(i=>!composite[i]).map(BigInt);}
const historical={small:[],balanced:[],uneven:[]};
for(const line of fs.readFileSync(path.join(dir,'Pruebas_Sanchez_v2.csv'),'utf8').trim().split(/\r?\n/).slice(1)){
 const [g,m,M,p,q]=line.split(',');if(m==='additive'){if(BigInt(M)!==BigInt(p)*BigInt(q))throw Error('Fixture product');historical[g].push([p,q]);}}
const near64=[['3900000007','3900001013'],['3930000013','3930051031'],['3960000017','3960101059'],['3990000031','3990151091'],['4020000071','4020201083'],['4050000001','4050251011'],['4080000007','4080301013'],['4110000001','4110351061']];
const far64=[['1000000007','1002000029'],['1200000041','1203400073'],['1400000023','1404800039'],['1600000009','1606200019'],['1800000011','1807600037'],['2000000011','2009000023'],['2200000009','2210400011'],['2400000011','2411800049']];
const groups={small:{pairs:historical.small,repeat:1},balanced:{pairs:historical.balanced,repeat:20},uneven:{pairs:historical.uneven,repeat:1},near64:{pairs:near64,repeat:20},far64:{pairs:far64,repeat:1},list_short:{pairs:historical.uneven,repeat:1,list:'short'},list_large:{pairs:historical.uneven,repeat:1,list:'large'},limit:{pairs:[['3','10000019']],repeat:1,limit:1000,expected:'limit'}};
const median=a=>a.slice().sort((x,y)=>x-y)[Math.floor(a.length/2)];
if(process.argv[2]==='--worker'){
 const key=process.argv[3],method=process.argv[4],g=groups[key],pairs=g.pairs.map(row=>row.map(BigInt));
 let list=null;if(g.list==='short')list=new Set([...pairs.flat(),...primeSieve(50)]);if(g.list==='large')list=new Set(primeSieve(100000));
 if(list&&!pairs.flat().every(p=>list.has(p)))throw Error('Incomplete fixture list');
 const ctx=vm.createContext({});vm.runInContext(engine,ctx);const run=ctx.runSync,opt=vm.runInContext('MODES',ctx)[method];
 const records=[];function workload(record){for(const [p,q] of pairs){const M=p*q,r=run(M,opt.w,g.limit||500000,opt.root,list);if(r.status!==(g.expected||'found')||r.status==='found'&&(r.p!==p||r.q!==q))throw Error(`${key} ${method} ${M} ${r.status}`);if(record)records.push({M:String(M),p:String(p),q:String(q),status:r.status,checks:r.tested,baseline:String(r.baseline),residues:r.residues});}}
 if(global.gc)global.gc();const pre=process.memoryUsage(),prePeak=process.resourceUsage().maxRSS;
 workload(true);
 const samples=[];for(let i=0;i<5;i++){if(global.gc)global.gc();const c=process.cpuUsage(),t=process.hrtime.bigint();for(let j=0;j<g.repeat;j++)workload(false);const elapsed=Number(process.hrtime.bigint()-t)/1e6/g.repeat,usage=process.cpuUsage(c);samples.push({wall_ms:elapsed,cpu_ms:(usage.user+usage.system)/1000/g.repeat,heap_after_bytes:process.memoryUsage().heapUsed});}
 if(global.gc)global.gc();const post=process.memoryUsage();
 console.log(JSON.stringify({group:key,method,count:pairs.length,list_size:list?.size||0,limit:g.limit||500000,repeat:g.repeat,samples,wall_median_ms:median(samples.map(x=>x.wall_ms)),cpu_median_ms:median(samples.map(x=>x.cpu_ms)),wall_min_ms:Math.min(...samples.map(x=>x.wall_ms)),wall_max_ms:Math.max(...samples.map(x=>x.wall_ms)),checks:records.reduce((a,x)=>a+x.checks,0),found:records.filter(x=>x.status==='found').length,peak_rss_kib:process.resourceUsage().maxRSS,pre_peak_rss_kib:prePeak,heap_pre_bytes:pre.heapUsed,heap_post_gc_bytes:post.heapUsed,records}));
}else{
 const unique=[...new Set(Object.values(groups).flatMap(g=>g.pairs.flat()))];for(const p of unique)if(!isPrimeTrial(BigInt(p)))throw Error(`Nonprime fixture ${p}`);
 for(const g of Object.values(groups))for(const [p,q] of g.pairs)if(BigInt(p)*BigInt(q)>=(1n<<64n))throw Error('Fixture exceeds domain');
 const old=source('Factorizacion_Simetrica_Sanchez_v2.html');
 const report={version:'2.0.1',app_sha256:hash(fs.readFileSync(path.join(dir,app))),engine_sha256:hash(engine),engine_identical_to_v2:engine===old,node:process.version,v8:process.versions.v8,cpu:os.cpus()[0].model,logical_cpus:os.cpus().length,platform:os.platform()+' '+os.arch(),total_memory_bytes:os.totalmem(),fixture_unique_primes:unique.length,independent_primality:'Exact trial division',method_order:methods,groups:{},measurement:'Five sequential batches per worker, median normalized to one complete group traversal. Warmup and forced GC before each batch, outside timed region. Peak RSS is whole isolated Node worker including VM and JIT, measured via resourceUsage; not algorithm-only RAM. Engine runSync, including wheel/list residue construction, not file parsing or browser rendering.',runs:[]};
 for(const [key,g] of Object.entries(groups)){report.groups[key]={count:g.pairs.length,repeat:g.repeat,list:g.list||null,limit:g.limit||500000};for(const method of methods){const r=spawnSync(process.execPath,['--expose-gc',__filename,'--worker',key,method],{encoding:'utf8',maxBuffer:20*1024*1024,timeout:120000});if(r.status!==0)throw Error(r.stderr||String(r.error));const x=JSON.parse(r.stdout);report.runs.push(x);console.error(`${key.padEnd(12)} ${method.padEnd(15)} ${x.wall_median_ms.toFixed(3)} ms ${x.checks} checks peak ${x.peak_rss_kib} KiB`);}}
 fs.writeFileSync(path.join(dir,'Mediciones_Sanchez_v201.json'),JSON.stringify(report,null,2)+'\n');
 const cols=['group','method','count','found','list_size','limit','repeat','checks','wall_median_ms','cpu_median_ms','wall_min_ms','wall_max_ms','peak_rss_kib','pre_peak_rss_kib','heap_pre_bytes','heap_post_gc_bytes'];fs.writeFileSync(path.join(dir,'Comparativa_Sanchez_v201.csv'),cols.join(',')+'\n'+report.runs.map(r=>cols.map(c=>r[c]).join(',')).join('\n')+'\n');
}
