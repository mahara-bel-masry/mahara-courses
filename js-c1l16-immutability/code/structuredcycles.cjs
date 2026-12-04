'use strict';
// structuredClone بيتعامل مع الدورات ومع المراجع المتكررة
const a = { name: 'a' };
a.self = a;
const c = structuredClone(a);
console.log(c.self === c, c !== a);
const shared = { x: 1 };
const src = { p: shared, q: shared };
const again = structuredClone(src);
console.log(again.p === again.q, again.p === shared);
