'use strict';
// class بيتجمد في الـconstructor، وwithX بترجع نسخة جديدة
class Point {
  constructor(x, y) { this.x = x; this.y = y; Object.freeze(this); }
  withX(x) { return new Point(x, this.y); }
  equals(o) { return this.x === o.x && this.y === o.y; }
}
const p = new Point(1, 2);
const q = p.withX(5);
console.log(p, q, p === q);
try { p.x = 9; } catch (e) { console.log(e.constructor.name); }
console.log(p.equals(new Point(1, 2)), p === new Point(1, 2));
