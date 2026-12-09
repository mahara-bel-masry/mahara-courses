const {load,score,level}=require('./model.cjs');
const t=load('threats.json').threats;
const c={high:0,medium:0,low:0};
for(const x of t) c[level(x)]++;
console.log('threats='+t.length);
console.log('high='+c.high);
console.log('medium='+c.medium);
console.log('low='+c.low);
