'use strict';
// مينفعش value مع get في وصف واحد، والتحويل بين النوعين بيحتاج configurable
const o = {};
try { Object.defineProperty(o, 'x', { value: 1, get() { return 2; } }); }
catch (e) { console.log(e.constructor.name); }
Object.defineProperty(o, 'y', { value: 1, configurable: true });
Object.defineProperty(o, 'y', { get() { return 9; }, configurable: true });
console.log(o.y, Object.keys(Object.getOwnPropertyDescriptor(o, 'y')));
Object.defineProperty(o, 'z', { value: 1 });
try { Object.defineProperty(o, 'z', { get() { return 9; } }); }
catch (e) { console.log(e.constructor.name); }
