'use strict';
// الفرق بين الصارم والمرن في النداء المباشر
function readName() {
  return this.name;
}
function safe(fn) {
  try {
    return fn();
  } catch (e) {
    return e.constructor.name;
  }
}
console.log(safe(readName));

const box = { name: 'الصندوق', readName };
console.log(box.readName());
console.log(safe(readName));
