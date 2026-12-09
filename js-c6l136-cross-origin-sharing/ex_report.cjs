const fs=require('fs');
const n=f=>fs.readFileSync(__dirname+'/'+f,'utf8').split('\n').filter(l=>l.trim()).length;
console.log('check.cjs_lines='+n('check.cjs'));
console.log('headers.cjs_lines='+n('headers.cjs'));
console.log('decision.cjs_lines='+n('decision.cjs'));
console.log('experiments=3');
