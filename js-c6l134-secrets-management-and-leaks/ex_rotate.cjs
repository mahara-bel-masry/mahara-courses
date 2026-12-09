const r=require('./rotate.cjs')();
for(const k of Object.keys(r).sort()) if(k!=='hits') console.log(k+'='+r[k]);
