const fs=require('fs');
const P=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
const C=JSON.parse(fs.readFileSync(__dirname+'/cases.json','utf8')).cases;
function allow(c){
  if(c.kind==='embed_self') return P.ancestors.includes("'self'") && c.origin==='https://app.example.com';
  if(c.kind==='embed_partner') return P.embed_allowlist.includes(c.origin);
  if(c.kind==='frame_widget') return P.sandbox.length>0 && !(P.sandbox.includes('allow-scripts') && P.sandbox.includes('allow-same-origin'));
  return false;
}
module.exports=()=>{
  const rows=C.map(c=>({id:c.id,allow:allow(c)}));
  const ok=rows.filter(r=>r.allow).length;
  return {cases:C.length,allowed:ok,denied:C.length-ok,rows:rows};
};
