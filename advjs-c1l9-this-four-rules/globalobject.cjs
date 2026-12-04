'use strict';
// الكائن العام: globalThis في كل بيئة
const shared = {};
globalThis.shared = shared;
console.log(globalThis.shared === shared);
console.log(typeof globalThis.window);
console.log(typeof globalThis.process);
const before = Object.keys(globalThis).length;
globalThis.extra = 1;
console.log(Object.keys(globalThis).length - before);
delete globalThis.extra;
delete globalThis.shared;
console.log(globalThis.shared === undefined);
