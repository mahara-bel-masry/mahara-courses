const r=require('./scan.cjs')();
for(const k of Object.keys(r).sort()) if(k!=='hits') console.log(k+'='+r[k]);
