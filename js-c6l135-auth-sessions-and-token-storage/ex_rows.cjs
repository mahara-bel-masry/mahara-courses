const r=require('./score.cjs')();
for(const x of r.rows) console.log(x.id+': ok='+x.ok+' fail='+x.fail);
