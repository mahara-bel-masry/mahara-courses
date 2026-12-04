'use strict';
// نفس القواعد جوه الكلاس
class Counter {
  constructor() {
    this.ticks = 0;
  }
  bump() {
    return ++this.ticks;
  }
  bumpArrow = () => ++this.ticks;
  static who() {
    return this.name;
  }
}
const c = new Counter();
console.log(c.bump());
const plain = c.bump;
try {
  console.log(plain());
} catch (e) {
  console.log(e.constructor.name);
}
const arrow = c.bumpArrow;
console.log(arrow());
console.log(Counter.who());
console.log(Object.keys(c).length);
