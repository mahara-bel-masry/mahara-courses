const fs=require('fs');
const A=JSON.parse(fs.readFileSync(__dirname+'/allowlist.json','utf8'));
function hits(html){
  const found=[];
  const re=/(?:id|name)\s*=\s*["']?([A-Za-z0-9_-]+)/g;
  let m;
  while((m=re.exec(html))!==null){
    if(A.protected.indexOf(m[1].toLowerCase())>=0) found.push(m[1].toLowerCase());
  }
  return found;
}
module.exports=hits;
