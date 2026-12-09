const fs=require('fs');
const P=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
module.exports=()=>{
  let reasons=[];
  if(P.allowlist.includes('*')) reasons.push('wildcard');
  if(P.credentials && P.allowlist.includes('*')) reasons.push('wildcard_credentials');
  if(P.expose.length>1) reasons.push('expose_wide');
  if(P.methods.length===0) reasons.push('no_methods');
  return {pick:'allowlist',reasons:reasons.length,verdict:reasons.length?'REVIEW':'ALLOW'};
};
