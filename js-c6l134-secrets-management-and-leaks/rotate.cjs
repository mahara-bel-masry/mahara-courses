const fs=require('fs');
module.exports=()=>{const k=JSON.parse(fs.readFileSync(__dirname+'/rotate.json','utf8')).keys;
return {rotated:k.filter(x=>x.state==='rotated').length,pending:k.filter(x=>x.state!=='rotated').length};};
