const fs=require('fs');
module.exports=()=>{const a=JSON.parse(fs.readFileSync(__dirname+'/audit.json','utf8')).advisories;
const c=s=>a.filter(x=>x.severity===s).length;
return {advisories:a.length,high:c('high'),moderate:c('moderate'),low:c('low')};};
