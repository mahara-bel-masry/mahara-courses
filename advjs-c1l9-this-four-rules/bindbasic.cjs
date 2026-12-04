'use strict';
// bind بترجع دالة جديدة مربوطة
const user = { name: 'هدى' };
function greet(greeting) {
  return greeting + ' ' + this.name;
}
const bound = greet.bind(user, 'صباح الخير');
console.log(bound());
console.log(bound.length);

const twice = bound.bind({ name: 'تاني' });
console.log(twice());
console.log(greet.bind(null) === greet, greet.length);
