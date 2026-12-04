'use strict';
// كائن من غير أب: Object.create(null)
const bare = Object.create(null);
bare.x = 1;
console.log(Object.getPrototypeOf(bare));
console.log(typeof bare.toString);
console.log('toString' in bare);
try {
  bare.toString();
} catch (error) {
  console.log(error.name);
}
const normal = {};
console.log('toString' in normal);
