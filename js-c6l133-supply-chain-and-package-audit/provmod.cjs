const fs=require('fs');
module.exports=()=>{const p=JSON.parse(fs.readFileSync(__dirname+'/provenance.json','utf8')).packages;
return {packages:p.length,signed:p.filter(x=>x.signed).length,unsigned:p.filter(x=>!x.signed).length};};
