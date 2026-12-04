'use strict';
// JSON بيضيع Date وundefined والدوال وMap وNaN
const src = { d: new Date(0), u: undefined, f() {}, m: new Map([[1, 2]]), n: NaN, ok: 1 };
const c = JSON.parse(JSON.stringify(src));
console.log(Object.keys(c));
console.log(typeof c.d, c.m, c.n, c.ok);
console.log(JSON.stringify([undefined, () => 1, Symbol('s')]));
