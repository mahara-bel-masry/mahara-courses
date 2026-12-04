'use strict';
// إصلاح constructor بعد استبدال الأب
function Shape(name) {
  this.name = name;
}
function Circle(radius) {
  this.radius = radius;
}
Circle.prototype = Object.create(Shape.prototype);
Circle.prototype.constructor = Circle;
const c = new Circle(4);
console.log(c.constructor === Circle);
console.log(Object.getPrototypeOf(c).constructor.name);
console.log(c.constructor === Shape);
console.log(Object.hasOwn(Circle.prototype, 'constructor'));
