const fs=require('fs');
const load=n=>JSON.parse(fs.readFileSync(__dirname+'/'+n,'utf8'));
const policy=()=>{const d=load('policy.json').directives;const o={};for(const x of d)o[x.name]=x.sources;return o;};
const allowed=(kind)=>{
  const p=policy();
  if(kind==='script-self'||kind==='script-cdn') return true;
  if(kind==='img-data') return (p['img-src']||[]).includes('data:');
  if(kind==='style-self') return true;
  return false;
};
const decision=c=>allowed(c.kind)?'allowed':'blocked';
module.exports={load,policy,allowed,decision};
