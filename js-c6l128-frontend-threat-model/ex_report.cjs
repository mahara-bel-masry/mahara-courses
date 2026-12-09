const fs=require('fs');
const lines=f=>fs.readFileSync(__dirname+'/final_runs/'+f,'utf8').trim().split('\n').length;
const files=['ex_assets.out','ex_score.out','ex_gaps.out','ex_check.out'];
const parts=files.map(f=>f.replace('.out','.cjs_lines='+lines(f)));
const report=files.map(f=>f+': '+lines(f));
for(const p of parts) console.log(p);
console.log('experiments='+files.length);
console.log('report_lines='+report.length);
