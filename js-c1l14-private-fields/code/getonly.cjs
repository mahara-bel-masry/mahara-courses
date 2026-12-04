'use strict';
// getter من غير setter بيرمي في الوضع الصارم
class Circle {
  #r;
  constructor(r) { this.#r = r; }
  get area() { return Math.round(Math.PI * this.#r ** 2); }
}
const c = new Circle(2);
console.log(c.area);
try { c.area = 1; } catch (e) { console.log(e.constructor.name); }
console.log(c.area);
console.log('area' in c, Object.hasOwn(c, 'area'));
