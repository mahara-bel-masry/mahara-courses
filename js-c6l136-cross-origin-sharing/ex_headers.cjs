const h=require('./headers.cjs')();
const k=Object.keys(h);
console.log('headers='+k.length+' vary='+(h['Vary']==='Origin'?1:0)+' max_age='+h['Access-Control-Max-Age']);
for(const n of k) console.log(n+': '+h[n]);
