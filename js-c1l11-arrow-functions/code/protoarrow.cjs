'use strict';
// arrow على الـprototype: this غلط والمشاركة بتضيع
function Person(name) {
  this.name = name;
}
Person.prototype.hi = function () {
  return 'hi ' + this.name;
};
Person.prototype.hiArrow = () => typeof this;
const p = new Person('منى');
console.log(p.hi());
console.log(p.hiArrow());
console.log(Object.hasOwn(Person.prototype, 'hi'));
class Q {
  own = () => 1;
  shared() {}
}
console.log(Object.hasOwn(new Q(), 'own'), Object.hasOwn(Q.prototype, 'shared'));
