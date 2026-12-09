const {load,apply}=require('./defense.cjs');
const ps=load('payloads.json').payloads;
let blocked=0,leaked=0;
for(const p of ps){ const out=apply('C1',p.body); if(/<|javascript:/i.test(out)) leaked++; else blocked++; }
console.log('blocked='+blocked);
console.log('leaked='+leaked);
