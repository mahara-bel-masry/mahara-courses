const fs=require('fs');
const lines=f=>fs.readFileSync(__dirname+'/final_runs/'+f,'utf8').trim().split('\n').length;
const files=['ex_contexts.out','ex_escape.out','ex_attack.out','ex_check.out'];
const report=files.map(f=>f+': '+lines(f));
for(const f of files) console.log(f.replace('.out','.cjs_lines='+lines(f)));
console.log('experiments='+files.length);
console.log('report_lines='+report.length);
