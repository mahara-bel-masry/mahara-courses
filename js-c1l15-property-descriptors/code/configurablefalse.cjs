'use strict';
// configurable false قفل ما بيتفتحش تاني
const o = {};
Object.defineProperty(o, 'k', { value: 1, writable: true, configurable: false });
try { delete o.k; } catch (e) { console.log(e.constructor.name); }
console.log(Reflect.defineProperty(o, 'k', { enumerable: true }));
console.log(Reflect.defineProperty(o, 'k', { get() { return 5; } }));
o.k = 2;
console.log(Reflect.defineProperty(o, 'k', { writable: false }));
console.log(Reflect.defineProperty(o, 'k', { writable: true }));
console.log(o.k);
