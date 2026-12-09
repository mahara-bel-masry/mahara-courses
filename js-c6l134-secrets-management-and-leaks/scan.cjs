const fs=require('fs'),path=require('path');
const dir=__dirname+'/fixtures';
const pats=JSON.parse(fs.readFileSync(__dirname+'/patterns.json','utf8')).patterns;
module.exports=()=>{
const files=fs.readdirSync(dir);
const envKeys=fs.readFileSync(dir+'/.env','utf8').split('\n').filter(l=>l.includes('=')).length;
let hits=[];
for(const f of files){
  const body=fs.readFileSync(path.join(dir,f),'utf8');
  for(const p of pats){
    const m=body.match(new RegExp(p.re,'g'))||[];
    if(m.length) hits.push({file:f,pattern:p.name,severity:p.severity,count:m.length});
  }
}
const c=s=>hits.filter(h=>h.severity===s).length;
return {files_scanned:files.length,findings:hits.length,high:c('high'),medium:c('medium'),low:c('low'),env_keys:envKeys,hits:hits};};
