'use strict';
// preventExtensions وseal وfreeze، تلات درجات من القفل
const a = { x: 1 }, b = { x: 1 }, c = { x: 1 };
Object.preventExtensions(a);
Object.seal(b);
Object.freeze(c);
const t = (f) => { try { f(); return 'ok'; } catch (e) { return e.constructor.name; } };
console.log(t(() => { a.y = 1; }), t(() => { a.x = 2; }), t(() => { delete a.x; }));
console.log(t(() => { b.y = 1; }), t(() => { b.x = 2; }), t(() => { delete b.x; }));
console.log(t(() => { c.y = 1; }), t(() => { c.x = 2; }), t(() => { delete c.x; }));
console.log(Object.isFrozen(c), Object.isSealed(b), Object.isExtensible(a));
