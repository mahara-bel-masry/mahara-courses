const fs=require('fs');
const scan=require('./scan.cjs'),red=require('./redact.cjs'),rot=require('./rotate.cjs');
const pol=JSON.parse(fs.readFileSync(__dirname+'/policy.json','utf8'));
module.exports=()=>{const s=scan(),r=red(),t=rot();let reasons=[];
if(s.high>pol.max_high) reasons.push('high');
if(r.manual>pol.max_manual) reasons.push('manual');
if(t.pending>0) reasons.push('pending');
return {reasons:reasons.length,verdict:reasons.length?'BLOCK':'ALLOW'};};
