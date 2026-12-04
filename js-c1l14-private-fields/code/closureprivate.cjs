'use strict';
// closure بتخبي الحالة، بس بتعمل نسخة من الدوال لكل كائن
function makeCounter() {
  let n = 0;
  return { inc() { return ++n; } };
}
class C { #n = 0; inc() { return ++this.#n; } }
const a = makeCounter(), b = makeCounter();
console.log(a.inc(), a.inc(), b.inc());
console.log(a.inc === b.inc);
const x = new C(), y = new C();
console.log(x.inc === y.inc);
