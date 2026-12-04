'use strict';
// الكلاس شكل جديد لنفس الفكرة
class Animal {
  constructor(name) {
    this.name = name;
  }
  speak() {
    return this.name + ' بيتكلم';
  }
  static create(name) {
    return new Animal(name);
  }
}
const cat = new Animal('قط');
console.log(typeof Animal);
console.log(Object.hasOwn(Animal.prototype, 'speak'));
console.log(Object.hasOwn(cat, 'speak'));
console.log(Object.hasOwn(cat, 'name'));
console.log(cat.speak());
console.log(Object.getPrototypeOf(cat) === Animal.prototype);
console.log(Object.getPrototypeOf(Animal.prototype) === Object.prototype);
console.log(Animal.create('تاني').name);
