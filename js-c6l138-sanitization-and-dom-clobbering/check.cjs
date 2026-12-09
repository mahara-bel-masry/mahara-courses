const fs=require('fs');
const sanitize=require('./sanitize.cjs');
const hits=require('./clobber.cjs');
const C=JSON.parse(fs.readFileSync(__dirname+'/cases.json','utf8')).cases;
module.exports=()=>{
  const rows=C.map(c=>{
    const r=sanitize(c.html);
    return {id:c.id,kept:r.kept,dropped:r.dropped,blocked:r.blocked,clobber:hits(r.html).length,out:r.html};
  });
  return {cases:C.length,kept:rows.reduce((a,b)=>a+b.kept,0),dropped:rows.reduce((a,b)=>a+b.dropped,0),rows:rows};
};
