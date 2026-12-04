// ملف من غير use strict عن قصد: جسم الـclass strict بنفسه
function kind(t) {
  return t === undefined ? 'undefined' : t === globalThis ? 'global' : 'obj';
}
class K { who() { return kind(this); } }
function F() {}
F.prototype.who = function () { return kind(this); };
const k = new K(), f = new F();
const wMethod = k.who, wFn = f.who;
console.log(wMethod(), wFn());
console.log(k.who(), f.who());
class Z { v() { undeclared = 5; } }
try { new Z().v(); } catch (e) { console.log(e.constructor.name); }
F.prototype.v = function () { undeclaredTwo = 5; };
f.v();
console.log(typeof undeclaredTwo);
