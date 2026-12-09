const fs=require('fs');
const P=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
const C=JSON.parse(fs.readFileSync(__dirname+'/cases.json','utf8')).cases;
function allow(c){
  if(!P.allowlist.includes(c.origin)) return false;
  if(!P.methods.includes(c.method)) return false;
  return true;
}
module.exports=()=>{
  const rows=C.map(c=>({id:c.id,allow:allow(c)}));
  const ok=rows.filter(r=>r.allow).length;
  return {cases:C.length,allowed:ok,denied:C.length-ok,rows:rows};
};
