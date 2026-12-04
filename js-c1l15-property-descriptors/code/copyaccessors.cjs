'use strict';
// assign بينسخ القيمة، وdefineProperties مع descriptors بينسخ الـaccessor
const src = { n: 1, get double() { return this.n * 2; } };
const a = Object.assign({}, src);
const b = Object.defineProperties({}, Object.getOwnPropertyDescriptors(src));
src.n = 5;
console.log(a.double, b.double);
console.log(Object.getOwnPropertyDescriptor(a, 'double').get);
console.log(typeof Object.getOwnPropertyDescriptor(b, 'double').get);
b.n = 10;
console.log(b.double, src.double);
