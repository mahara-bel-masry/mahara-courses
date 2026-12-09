const fs=require('fs');
const P=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
module.exports=()=>{
  const h={};
  h['Access-Control-Allow-Origin']=P.allowlist[0];
  h['Access-Control-Allow-Credentials']=String(P.credentials);
  h['Access-Control-Allow-Methods']=P.methods.join(', ');
  h['Vary']='Origin';
  h['Access-Control-Max-Age']=String(P.max_age);
  return h;
};
