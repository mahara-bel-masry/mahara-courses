'use strict';
// مع new الـthis المربوطة بتتجاهل
function Point(x, y) {
  this.x = x;
  this.y = y;
}
const Bound = Point.bind({ x: 99 }, 1);
const p = new Bound(2);
console.log(p.x, p.y);
console.log(p instanceof Point);
console.log(p instanceof Bound);
console.log(Bound.prototype);
