'use strict';
// setter بيتحقق من القيمة قبل ما يخزنها
class Age {
  #v = 0;
  get v() { return this.#v; }
  set v(x) {
    if (!Number.isInteger(x) || x < 0) throw new RangeError('bad');
    this.#v = x;
  }
}
const a = new Age();
a.v = 30;
try { a.v = -1; } catch (e) { console.log(e.name, e.message); }
console.log(a.v);
