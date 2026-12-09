const {load,clean}=require('./guard.cjs');
const d=load('defaults.json').defaults;
const out=clean({theme:'dark',__proto__:{polluted:true},nested:{ok:1}});
let missing=0;
if(!('theme' in out)) missing++;
if('polluted' in {}) missing++;
console.log('evidence='+(missing===0?1:0));
console.log('missing='+missing);
