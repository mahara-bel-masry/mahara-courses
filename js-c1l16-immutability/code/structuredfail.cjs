'use strict';
// structuredClone بيرمي DataCloneError للدوال والـsymbol
const t = (v) => { try { structuredClone(v); return 'ok'; } catch (e) { return e.name; } };
console.log(t({ f() {} }));
console.log(t(Symbol('s')));
console.log(t({ s: Symbol('s') }));
console.log(t(() => 1));
console.log(t({ ok: 1, list: [1, 2] }));
