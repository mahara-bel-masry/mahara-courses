'use strict';
// الدالة على الأب: نسخة واحدة لكل الكائنات
function Counter(start) {
  this.count = start;
}
Counter.prototype.bump = function () {
  this.count++;
  return this.count;
};
const a = new Counter(0);
const b = new Counter(10);
console.log(a.bump(), b.bump());
console.log(a.bump === b.bump);
console.log(Object.hasOwn(a, 'bump'), Object.hasOwn(b, 'bump'));
console.log(Object.keys(a));
