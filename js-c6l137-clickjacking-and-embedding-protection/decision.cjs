const fs=require('fs');
const P=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
const S=require('./sandbox.cjs')();
module.exports=()=>{
  let reasons=[];
  if(P.xfo==='DENY' && !P.ancestors.includes("'none'")) reasons.push('xfo_stricter');
  if(S.allow_scripts && S.allow_same_origin) reasons.push('sandbox_escape');
  if(P.ancestors.includes('*')) reasons.push('wildcard');
  return {pick:'csp',reasons:reasons.length,verdict:reasons.length?'REVIEW':'ALLOW'};
};
