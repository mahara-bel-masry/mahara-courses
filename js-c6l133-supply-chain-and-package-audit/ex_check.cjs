const r=require('./check.cjs')();
for(const k of Object.keys(r).sort()) console.log(k+'='+r[k]);
