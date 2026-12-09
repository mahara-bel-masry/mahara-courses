const {load,apply}=require('./defense.cjs');
const cs=load('cases.json').cases;
let passed=0,failed=0;
for(const c of cs){ const out=apply(c.context,c.input); if(out.includes(c.expect_no)) failed++; else passed++; }
console.log('passed='+passed);
console.log('failed='+failed);
