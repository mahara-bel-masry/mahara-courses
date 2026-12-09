const fs=require('fs');
const read=f=>fs.readFileSync(__dirname+'/'+f,'utf8').split('\n').filter(l=>l.trim());
const bullets=f=>read(f).filter(l=>l.trim().startsWith('- ')).length;
console.log('owners='+bullets('owners.md'));
console.log('conventions='+bullets('conventions.md'));
console.log('folders='+bullets('folders.md'));
console.log('review_rules='+bullets('review-rules.md'));
console.log('exceptions='+bullets('exceptions.md'));
