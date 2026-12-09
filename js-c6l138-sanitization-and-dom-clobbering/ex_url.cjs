const fs=require('fs');
const sanitize=require('./sanitize.cjs');
const C=JSON.parse(fs.readFileSync(__dirname+'/cases.json','utf8')).cases;
let blocked=0;
for(const c of C) blocked+=sanitize(c.html).blocked;
console.log('blocked_urls='+blocked);
