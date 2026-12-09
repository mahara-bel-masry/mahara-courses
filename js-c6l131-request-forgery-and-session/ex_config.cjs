const {load}=require('./session.cjs');
const cs=load('config.json').cookies;
let attrs=0; for(const c of cs) attrs+=[c.secure,c.httpOnly,c.sameSite].filter(Boolean).length;
console.log('cookies='+cs.length);
console.log('attributes='+attrs);
