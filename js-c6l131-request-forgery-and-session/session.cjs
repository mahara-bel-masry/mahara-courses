const fs=require('fs');
const load=n=>JSON.parse(fs.readFileSync(__dirname+'/'+n,'utf8'));
const cookies=()=>{const m={};for(const c of load('config.json').cookies)m[c.name]=c;return m;};
const strict=c=>c.sameSite==='Strict';
const decision=(r)=>{
  const m=cookies();
  if(r.kind==='token-ok') return 'allowed';
  if(r.kind==='token-missing'||r.kind==='token-wrong') return 'blocked';
  if(r.kind==='same-site-post') return strict(m.sid)?'blocked':'allowed';
  if(r.kind==='cross-site-post'||r.kind==='subdomain-post'||r.kind==='json-post') return 'blocked';
  if(r.kind==='top-level-get') return 'allowed';
  if(r.kind==='cross-site-get') return 'blocked';
  return 'blocked';
};
module.exports={load,cookies,strict,decision};
