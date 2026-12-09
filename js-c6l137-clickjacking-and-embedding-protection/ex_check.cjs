const r=require('./check.cjs')();
console.log('cases='+r.cases+' allowed='+r.allowed+' denied='+r.denied);
for(const x of r.rows) console.log('case '+x.id+' allow='+x.allow);
