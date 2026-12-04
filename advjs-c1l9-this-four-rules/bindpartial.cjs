'use strict';
// التطبيق الجزئي بالربط
function multiply(a, b) {
  return a * b;
}
const double = multiply.bind(null, 2);
console.log(double(5), double.length);

function makeGreeter(greeting) {
  return function (name) {
    return greeting + ' ' + name;
  };
}
console.log(makeGreeter('أهلاً')('سارة'));

function greet(greeting) {
  return greeting + ' ' + this.name;
}
const siblingA = greet.bind({ name: 'أ' }, 'هاي');
const siblingB = greet.bind({ name: 'ب' }, 'هاي');
console.log(siblingA(), siblingB());
