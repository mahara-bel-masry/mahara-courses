'use strict';
// new.target بيقول مين اللي اتنده بـnew
class Shape {
  constructor() {
    if (new.target === Shape) throw new TypeError('Shape مجرد');
    this.kind = new.target.name;
  }
}
class Circle extends Shape {}
class Square extends Shape {}
try { new Shape(); } catch (e) { console.log(e.message); }
console.log(new Circle().kind, new Square().kind);
function f() { return new.target === undefined; }
console.log(f(), typeof new f());
