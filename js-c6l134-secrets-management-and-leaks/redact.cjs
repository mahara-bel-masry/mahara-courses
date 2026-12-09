const scan=require('./scan.cjs');
module.exports=()=>{const r=scan();const auto=r.hits.filter(h=>h.severity!=='high').length;
return {redacted:auto,manual:r.hits.length-auto};};
