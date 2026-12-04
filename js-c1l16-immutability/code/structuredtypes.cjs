'use strict';
// structuredClone بيحافظ على Date وMap وSet وRegExp والـtyped arrays
const src = { d: new Date(0), m: new Map([['a', 1]]), s: new Set([1, 2]) };
src.r = /ab+/gi;
src.t = new Uint8Array([1, 2]);
const c = structuredClone(src);
console.log(c.d instanceof Date, c.d.getTime(), c.d === src.d);
console.log(c.m.get('a'), c.s.has(2), c.r.source, c.r.flags);
console.log(c.t, c.t === src.t);
