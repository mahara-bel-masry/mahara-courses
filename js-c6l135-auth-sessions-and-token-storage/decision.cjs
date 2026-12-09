const s=require('./score.cjs');
module.exports=()=>{const r=s();let reasons=[];
if(r.fail>0) reasons.push('gaps');
if(r.winner!=='session') reasons.push('winner');
return {reasons:reasons.length,verdict:r.fail>0?'REVIEW':'ALLOW',pick:r.winner};};
