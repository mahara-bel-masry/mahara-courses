'use strict';
// arguments مش موجودة في الـarrow: استخدم rest
function reg() {
  return arguments.length;
}
const arr = () => typeof arguments;
console.log(reg(1, 2, 3));
console.log(arr(1, 2, 3));
const rest = (...xs) => xs.length;
console.log(rest(1, 2, 3));
function outer() {
  const inner = () => arguments[0];
  return inner('داخلي');
}
console.log(outer('خارجي'));
