const fs=require('fs');
const M=JSON.parse(fs.readFileSync(__dirname+'/models.json','utf8')).models;
const C=JSON.parse(fs.readFileSync(__dirname+'/criteria.json','utf8')).criteria;
const T=JSON.parse(fs.readFileSync(__dirname+'/matrix.json','utf8'));
module.exports=()=>{
const cells=M.length*C.length;
let pass=0,rows=[];
for(const m of M){const ok=C.filter(c=>T[m.id][c.id]).length;pass+=ok;rows.push({id:m.id,ok:ok,fail:C.length-ok});}
const fail=cells-pass;
const best=rows.slice().sort((a,b)=>b.ok-a.ok)[0];
return {models:M.length,criteria:C.length,cells:cells,pass:pass,fail:fail,winner:best.id,rows:rows};};
