const fs=require('fs'),assert=require('assert'),path=require('path');
const base=path.join(__dirname,'..'); const {solveInput,prepareList}=require(path.join(base,'browser_core.js'));
(async()=>{const w=(await WebAssembly.instantiate(fs.readFileSync(path.join(base,'portable.wasm')))).instance.exports;
const L=prepareList(w,'3 5 7 11 13'); const cases=[[0n,0,0],[1n,0,0],[2n,0,0],[3n,0,0],[97n,2,5],[18446744073709551557n,2,5],[45n,3,5],[27n,3,5],[1001n,3,5],[4n,1,5],[15n,1,1],[49n,1,1],[22n,1,5]];
for(const [m,s,t] of cases){assert.equal(solveInput(w,m)[0],s);assert.equal(solveInput(w,m,L)[0],t);}
assert.deepEqual(solveInput(w,15n,null,200001),[0,0n,0n,0n,0n]);
console.log('PASS',cases.length*2+1,'portable list/no-list and cap cases');})().catch(e=>{console.error(e);process.exit(1)});
