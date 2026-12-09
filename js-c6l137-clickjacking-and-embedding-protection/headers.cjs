const fs=require('fs');
const P=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
module.exports=()=>{
  const h={};
  h['Content-Security-Policy']="frame-ancestors "+P.ancestors.join(' ');
  h['X-Frame-Options']=P.xfo;
  return h;
};
