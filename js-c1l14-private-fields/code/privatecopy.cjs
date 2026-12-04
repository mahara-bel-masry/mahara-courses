'use strict';
// النسخ والتحويل بيضيعوا الحقول الخاصة
class P { #s = 'سر'; pub = 1; reveal() { return this.#s; } }
const p = new P();
console.log(JSON.stringify(p));
console.log({ ...p });
const c = structuredClone(p);
console.log(c instanceof P, Object.keys(c));
try { Object.assign(Object.create(P.prototype), p).reveal(); }
catch (e) { console.log(e.constructor.name); }
