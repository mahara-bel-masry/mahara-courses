'use strict';
// apply: نفس call بس الباقي بيجي في مصفوفة
function intro(city, job) {
  return this.name + ' من ' + city + ' بيشتغل ' + job;
}
const a = { name: 'أحمد' };
const args = ['الإسكندرية', 'محاسب'];
console.log(intro.apply(a, args));
console.log(Math.max.apply(null, [4, 9, 2]));
console.log(Math.max.apply(null, []));
console.log(intro.apply(a, ['طنطا']));
