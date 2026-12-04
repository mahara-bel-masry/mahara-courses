'use strict';
// class: method عادية بتفقد this وfield بـarrow بتثبتها
class Counter {
  n = 0;
  incMethod() {
    this.n += 1;
    return this.n;
  }
  incArrow = () => {
    this.n += 1;
    return this.n;
  };
}
const c = new Counter();
const m = c.incMethod;
const a = c.incArrow;
try {
  m();
} catch (e) {
  console.log(e.constructor.name);
}
console.log(a(), a(), c.n);
