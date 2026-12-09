const {load,policy}=require('./csp.cjs');
const p=policy(),cs=load('cases.json').cases;
const need=new Set(cs.map(c=>c.directive));
let missing=0; for(const n of need) if(!p[n]) missing++;
console.log('evidence='+(missing===0?1:0));
console.log('missing='+missing);
