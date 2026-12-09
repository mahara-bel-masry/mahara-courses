const h=require('./headers.cjs')();
const k=Object.keys(h);
console.log('headers='+k.length);
for(const n of k) console.log(n+': '+h[n]);
