const {load,policy}=require('./csp.cjs');
const d=load('policy.json').directives,p=policy();
let sources=0; for(const k in p) sources+=p[k].length;
console.log('directives='+d.length);
console.log('sources='+sources);
