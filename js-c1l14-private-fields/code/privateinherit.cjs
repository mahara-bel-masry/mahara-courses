'use strict';
// الابن مش بيشوف private بتاعة الأب
class Parent {
  #x = 1;
  readX() { return this.#x; }
}
class Child extends Parent {
  #x = 2;
  readChild() { return this.#x; }
}
const k = new Child();
console.log(k.readX(), k.readChild());
console.log(Object.keys(k));
console.log(k instanceof Parent);
