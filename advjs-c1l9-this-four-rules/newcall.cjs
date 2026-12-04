'use strict';
// القاعدة التالتة: new بتبني الكائن
function Person(name) {
  this.name = name;
}
const p = new Person('سارة');
console.log(p.name, p instanceof Person);

function Replaced() {
  this.name = 'الأصلي';
  return { name: 'البديل' };
}
console.log(new Replaced().name);

const Bound = Person.bind({ name: 'مربوط' });
console.log(new Bound('جديد').name);
