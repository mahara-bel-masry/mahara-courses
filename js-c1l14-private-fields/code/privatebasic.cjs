'use strict';
// الحقل الخاص بعلامة # جوه الـclass بس
class Counter {
  #count = 0;
  inc() { this.#count += 1; return this.#count; }
  get value() { return this.#count; }
}
const c = new Counter();
c.inc(); c.inc();
console.log(c.value);
console.log(c.count, c['#count']);
console.log(Object.keys(c));
try { eval('c.#count'); } catch (e) { console.log(e.constructor.name); }
