const {load,decision}=require('./session.cjs');
const as=load('attacks.json').attacks;
let blocked=0,leaked=0;
for(const a of as){ if(decision(a)==='blocked') blocked++; else leaked++; }
console.log('attacks='+as.length);
console.log('blocked='+blocked);
console.log('leaked='+leaked);
