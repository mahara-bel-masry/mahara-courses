const {load}=require('./defense.cjs');
console.log('contexts='+load('contexts.json').contexts.length);
console.log('cases='+load('cases.json').cases.length);
console.log('payloads='+load('payloads.json').payloads.length);
