const fs=require('fs');
const sanitize=require('./sanitize.cjs');
const C=JSON.parse(fs.readFileSync(__dirname+'/cases.json','utf8')).cases;
const strip=s=>s.replace(/<[^>]*>/g,'').replace(/\s+/g,' ').trim();
let ok=1;
for(const c of C){
  const a=strip(c.html), b=strip(sanitize(c.html).html);
  if(a!==b && c.id!=='c2' && c.id!=='c3') ok=0;
}
console.log('text_preserved='+ok);
