'use strict';
// static private ملك الـclass نفسه، والابن مش بيورثه
class Base {
  static #n = 10;
  static read() { return this.#n; }
}
class Sub extends Base {}
console.log(Base.read());
try { console.log(Sub.read()); } catch (e) { console.log(e.constructor.name); }
console.log(Object.getOwnPropertyNames(Base));
console.log(Object.getOwnPropertyNames(Sub));
