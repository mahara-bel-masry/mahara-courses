const fs=require('fs');
const P=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
module.exports=()=>({tokens:P.sandbox.length,allow_scripts:P.sandbox.includes('allow-scripts')?1:0,allow_same_origin:P.sandbox.includes('allow-same-origin')?1:0});
