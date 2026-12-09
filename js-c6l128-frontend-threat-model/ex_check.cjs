const {load}=require('./model.cjs');
const t=load('threats.json').threats,a=load('assets.json').assets,s=load('surfaces.json').surfaces;
const aids=new Set(a.map(x=>x.id)),sids=new Set(s.map(x=>x.id));
let missing=0;
for(const x of t){ if(!aids.has(x.asset)||!sids.has(x.surface)||!x.owner) missing++; }
console.log('evidence='+(missing===0?1:0));
console.log('missing='+missing);
