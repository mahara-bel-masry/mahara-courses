const fs=require('fs');
const A=JSON.parse(fs.readFileSync(__dirname+'/allowlist.json','utf8'));
function clean(href){
  const v=href.replace(/^["']|["']$/g,'').trim().toLowerCase();
  for(const s of A.schemes) if(v.startsWith(s+':')) return true;
  return false;
}
function sanitize(html){
  let out='',kept=0,dropped=0,blocked=0,i=0;
  while(i<html.length){
    const c=html[i];
    if(c!=='<'){ out+=c; i++; continue; }
    const j=html.indexOf('>',i);
    if(j<0){ out+=html.slice(i); break; }
    let inner=html.slice(i+1,j).trim();
    const closing=inner.charAt(0)==='/';
    if(closing) inner=inner.slice(1).trim();
    const parts=inner.split(/\s+/).filter(Boolean);
    const name=(parts.shift()||'').toLowerCase();
    if(A.tags.indexOf(name)<0){ dropped++; i=j+1; continue; }
    const keep=[];
    for(const p of parts){
      const eq=p.indexOf('=');
      const k=(eq<0?p:p.slice(0,eq)).toLowerCase();
      const v=eq<0?'':p.slice(eq+1);
      if(A.attrs.indexOf(k)<0) continue;
      if(k==='href'&&!clean(v)){ blocked++; continue; }
      keep.push(k+'='+v);
    }
    if(!closing&&A.protected.indexOf(name)>=0) dropped++;
    kept++;
    out+='<'+name+(keep.length?' '+keep.join(' '):'')+'>';
    i=j+1;
  }
  return {html:out,kept:kept,dropped:dropped,blocked:blocked};
}
module.exports=sanitize;
