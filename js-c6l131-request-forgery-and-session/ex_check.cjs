const {load,cookies}=require('./session.cjs');
const m=cookies(),cs=load('cases.json').cases;
const need=new Set(cs.map(c=>c.needs));
let missing=0; for(const n of need) if(!m[n]) missing++;
console.log('evidence='+(missing===0?1:0));
console.log('missing='+missing);
