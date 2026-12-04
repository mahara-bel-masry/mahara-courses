'use strict';
// فقدان الـthis لما الدالة بتتشال من الكائن
const user = { name: 'هالة' };
user.say = function () {
  return this.name;
};

const fn = user.say;
try {
  console.log(fn());
} catch (e) {
  console.log(e.constructor.name);
}
console.log((() => user.say())());
console.log(user.say.bind(user)());
console.log((function () { return user.say(); })());
