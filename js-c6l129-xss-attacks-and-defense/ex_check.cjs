const {load}=require('./defense.cjs');
const ctx=load('contexts.json').contexts,cs=load('cases.json').cases;
const cids=new Set(cs.map(c=>c.context));
let missing=0;
for(const c of ctx){ if(!cids.has(c.id)) missing++; }
console.log('evidence='+(missing===0?1:0));
console.log('missing='+missing);
