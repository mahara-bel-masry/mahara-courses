'use strict';
// arrow مش constructor
const Arrow = (x) => {
  this.x = x;
};
function Normal(x) {
  this.x = x;
}
console.log(Normal.prototype === undefined, Arrow.prototype);
console.log(new Normal(5).x);
try {
  new Arrow(5);
} catch (e) {
  console.log(e.constructor.name + ': ' + e.message);
}
console.log('prototype' in Arrow, 'prototype' in Normal);
