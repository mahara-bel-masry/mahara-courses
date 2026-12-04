'use strict';
// get وset بتتحط على الـprototype مش على الكائن
class Temp {
  #c = 0;
  get f() { return this.#c * 9 / 5 + 32; }
  set f(v) { this.#c = (v - 32) * 5 / 9; }
}
const t = new Temp();
t.f = 212;
console.log(t.f);
console.log(Object.keys(t));
const d = Object.getOwnPropertyDescriptor(Temp.prototype, 'f');
console.log(typeof d.get, typeof d.set, d.enumerable);
