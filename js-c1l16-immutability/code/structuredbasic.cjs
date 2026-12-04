'use strict';
// structuredClone بيعمل نسخة عميقة مستقلة
const src = { n: 1, inner: { x: 1 }, list: [1, [2, 3]] };
const c = structuredClone(src);
c.inner.x = 99;
c.list[1].push(4);
console.log(src.inner.x, src.list);
console.log(c.inner.x, c.list);
console.log(c === src, c.inner === src.inner, c.list[1] === src.list[1]);
