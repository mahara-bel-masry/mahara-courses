'use strict';
// وراثة بالـprototype: الأب في السلسلة، والخصائص في الكائن
function Shape(name) {
  this.name = name;
}
Shape.prototype.label = function () {
  return 'شكل: ' + this.name;
};
function Circle(radius) {
  Shape.call(this, 'دائرة');
  this.radius = radius;
}
Circle.prototype = Object.create(Shape.prototype);
Circle.prototype.area = function () {
  return Math.round(Math.PI * this.radius * this.radius);
};
const c = new Circle(3);
console.log(c.label());
console.log(c.area());
console.log(Object.getPrototypeOf(c) === Circle.prototype);
console.log(Object.getPrototypeOf(Circle.prototype) === Shape.prototype);
console.log(c instanceof Circle, c instanceof Shape);
console.log(c.constructor === Shape);
