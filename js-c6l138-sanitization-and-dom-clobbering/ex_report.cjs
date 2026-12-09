const fs=require('fs');
const n=f=>fs.readFileSync(__dirname+'/'+f,'utf8').split('\n').filter(l=>l.trim()).length;
console.log('sanitize.cjs_lines='+n('sanitize.cjs'));
console.log('clobber.cjs_lines='+n('clobber.cjs'));
console.log('check.cjs_lines='+n('check.cjs'));
console.log('experiments=5');
