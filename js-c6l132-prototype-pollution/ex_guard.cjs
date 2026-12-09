const {load,DANGER}=require('./guard.cjs');
const d=load('defaults.json').defaults;
console.log('defaults='+Object.keys(d).length);
console.log('guard_keys='+DANGER.length);
