const fs=require('fs');
const load=n=>JSON.parse(fs.readFileSync(__dirname+'/'+n,'utf8'));
const DANGER=['__proto__','constructor','prototype'];
const safeKey=k=>!DANGER.includes(String(k));
const clean=o=>{ if(o===null||typeof o!=='object') return o; const out={}; for(const k of Object.keys(o)){ if(!safeKey(k)) continue; out[k]=clean(o[k]); } return out; };
const SAFE=['own-key','nested-safe','fresh-object'];
const decision=c=>SAFE.includes(c.kind)?'allowed':'blocked';
module.exports={load,DANGER,safeKey,clean,decision};
