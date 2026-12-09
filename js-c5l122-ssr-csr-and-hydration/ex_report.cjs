const fs=require('fs');const L=function(f){return fs.readFileSync(f,'utf8').split('\n').filter(function(l){return l.trim();}).length;};
console.log('ex_ssr.cjs_lines='+L('ex_ssr.cjs'));console.log('ex_csr.cjs_lines='+L('ex_csr.cjs'));console.log('ex_hydrate.cjs_lines='+L('ex_hydrate.cjs'));console.log('experiments=4');console.log('report_lines=5');
