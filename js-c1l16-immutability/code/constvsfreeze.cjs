'use strict';
// const بيقفل المتغير، وfreeze بيقفل الكائن
const a = { n: 1 };
a.n = 2;
try { a = {}; } catch (e) { console.log(e.constructor.name); }
console.log(a.n);
const b = Object.freeze({ n: 1 });
try { b.n = 2; } catch (e) { console.log(e.constructor.name); }
console.log(b.n);
let c = Object.freeze({ n: 1 });
c = { n: 5 };
console.log(c.n);
