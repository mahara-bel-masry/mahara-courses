const r=require('./check.cjs')();
console.log('cases='+r.cases+' kept='+r.kept+' dropped='+r.dropped);
for(const x of r.rows) console.log('case '+x.id+' kept='+x.kept+' dropped='+x.dropped+' clobber='+x.clobber);
