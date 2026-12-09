const fs=require('fs');
const files=['ex_check.cjs','ex_audit.cjs','ex_prov.cjs','ex_decide.cjs'];
let n=0;
for(const f of files){const l=fs.readFileSync(__dirname+'/'+f,'utf8').split('\n').filter(x=>x.trim()).length;console.log(f+'_lines='+l);n++;}
console.log('experiments='+n);
