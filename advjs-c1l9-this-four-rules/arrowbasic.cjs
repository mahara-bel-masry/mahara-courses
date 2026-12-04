'use strict';
// الـarrow بياخد القيمة من النطاق
const counter = {
  count: 3,
  normal() {
    return this.count;
  },
  arrow: () => (typeof this === 'undefined' ? 'undefined' : this.count),
};
console.log(counter.normal());
console.log(counter.arrow());

function Ctor() {
  this.value = 7;
  this.read = () => this.value;
}
const c = new Ctor();
console.log(c.read());
const detachedRead = c.read;
console.log(detachedRead());

function outer() {
  const arrow = () => typeof arguments;
  return arrow();
}
console.log(outer(1, 2));
