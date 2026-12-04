'use strict';
// الـclass دالة، وتحتها prototype
class Point {
  constructor(x, y) { this.x = x; this.y = y; }
  sum() { return this.x + this.y; }
}
const p = new Point(2, 3);
console.log(typeof Point);
console.log(Point.prototype.constructor === Point);
console.log(Object.getPrototypeOf(p) === Point.prototype);
console.log(Object.getOwnPropertyNames(Point.prototype));
console.log(p.sum === Point.prototype.sum);
console.log(Object.keys(p));
console.log(Point.name, Point.length);
