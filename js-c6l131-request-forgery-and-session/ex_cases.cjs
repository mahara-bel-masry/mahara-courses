const {load,decision}=require('./session.cjs');
const cs=load('cases.json').cases;
let ok=0,bad=0;
for(const c of cs){ if(decision(c)===c.expect) ok++; else bad++; }
console.log('cases='+cs.length);
console.log('matched='+ok);
console.log('mismatched='+bad);
