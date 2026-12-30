/* Independent fixtures from prepare12.py; no factor inputs to WASM. */
const fs=require('fs'), assert=require('assert');
const {parse64,prepareList,solveInput}=require('./browser_core.js');
const smoke=process.argv.includes('--smoke'), path=process.env.WASM_FILE||'portable.wasm', tag=process.env.WASM_TAG||'bundled';
function cases(group){return fs.readFileSync('results/fixtures/'+group+'.csv','utf8').trim().split(/\r?\n/).slice(1).map(l=>l.split(',').map(BigInt));}
(async()=>{const w=(await WebAssembly.instantiate(fs.readFileSync(path))).instance.exports;let count=0;
const fp=fs.openSync('results/wasm_'+tag+'.csv','w');fs.writeSync(fp,'group,M,status,p,q,steps,evals\n');
for(const group of ['small','prime','boundary','near','balanced','unequal','tiny','square','upper64','even','composite','list_compact','list_sparse','list_high64']){
 const raw=cases(group);let v=null;const list=group.startsWith('list_');if(list)v=prepareList(w,fs.readFileSync('results/fixtures/'+group+'.txt','utf8'));
 const stride=group==='small'?(smoke?1:5):(group==='prime'||group==='boundary')?1:Math.max(1,Math.floor(raw.length/(smoke?8:32)));
 let found=0,limit=0;for(let i=0;i<raw.length;i+=stride){const [M,s,a,b]=raw[i];const [st,p,q,k,e]=solveInput(w,M,v);assert((BigInt(st)===s&&p===a&&q===b)||((s===1n||s===3n||s===5n)&&st===4&&p===0n&&q===0n),[group,M,s,st,p,q].map(String).join(','));assert(e<=200000n&&k<=(list?20000n:64n));if(group==='small'||group==='prime')assert(st!==4);found+=st===1;limit+=st===4;count++;fs.writeSync(fp,[group,M,st,p,q,k,e].join(',')+'\n');}
 console.log('WASM',tag,group,'found',found,'limit',limit);}
for(const x of ['-1','1x','18446744073709551616','0x11'])assert.throws(()=>parse64(x));
for(const x of ['3 3','5 3','3 9','1','-1','18446744073709551616','1x'])assert.throws(()=>prepareList(w,x));fs.closeSync(fp);console.log('wasm_checks='+count);})().catch(e=>{console.error(e);process.exit(2)});
