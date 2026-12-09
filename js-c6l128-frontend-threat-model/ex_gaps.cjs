const {load,score}=require('./model.cjs');
const t=load('threats.json').threats;
const open=t.filter(x=>!x.mitigation);
console.log('mitigated='+(t.length-open.length));
console.log('unmitigated='+open.length);
console.log('worst='+open.sort((a,b)=>score(b)-score(a))[0].id);
