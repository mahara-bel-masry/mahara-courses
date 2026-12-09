const fs=require('fs');
const hits=require('./clobber.cjs');
const sanitize=require('./sanitize.cjs');
const C=JSON.parse(fs.readFileSync(__dirname+'/cases.json','utf8')).cases;
let raw=0,safe=0;
for(const c of C){ raw+=hits(c.html).length; safe+=hits(sanitize(c.html).html).length; }
console.log('clobber_raw='+raw+' clobber_sanitized='+safe);
