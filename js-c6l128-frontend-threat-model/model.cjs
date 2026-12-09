const fs=require('fs');
const load=n=>JSON.parse(fs.readFileSync(__dirname+'/'+n,'utf8'));
const score=t=>t.likelihood*t.impact;
const level=t=>score(t)>=6?'high':(score(t)>=3?'medium':'low');
module.exports={load,score,level};
