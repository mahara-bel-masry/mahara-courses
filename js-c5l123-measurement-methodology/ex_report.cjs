const fs=require('fs');const L=function(f){return fs.readFileSync(f,'utf8').split('\n').filter(function(l){return l.trim();}).length;};
console.log('ex_noisy.cjs_lines='+L('ex_noisy.cjs'));console.log('ex_warmup.cjs_lines='+L('ex_warmup.cjs'));console.log('ex_median.cjs_lines='+L('ex_median.cjs'));console.log('experiments=4');console.log('report_lines=5');
