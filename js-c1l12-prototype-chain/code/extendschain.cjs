'use strict';
// extends: السلسلة بتطول مستوى لكل كلاس
class Base {
  constructor(name) {
    this.name = name;
  }
  describe() {
    return 'أساس: ' + this.name;
  }
}
class Middle extends Base {
  constructor(name, level) {
    super(name);
    this.level = level;
  }
  describe() {
    return super.describe() + ' / مستوى ' + this.level;
  }
}
class Leaf extends Middle {
  constructor(name) {
    super(name, 3);
  }
}
const leaf = new Leaf('ورقة');
console.log(leaf.describe());
console.log(Object.getPrototypeOf(Leaf.prototype) === Middle.prototype);
console.log(Object.getPrototypeOf(Middle.prototype) === Base.prototype);
console.log(Object.getPrototypeOf(Leaf) === Middle);
console.log(leaf instanceof Leaf, leaf instanceof Middle, leaf instanceof Base);
console.log(Object.hasOwn(leaf, 'describe'));
