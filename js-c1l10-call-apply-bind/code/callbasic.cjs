'use strict';
// call: تحدد this بنفسك وتبعت الباقي واحد واحد
function intro(city, job) {
  return this.name + ' من ' + city + ' بيشتغل ' + job;
}
const a = { name: 'أحمد' };
const b = { name: 'منى' };
console.log(intro.call(a, 'القاهرة', 'مهندس'));
console.log(intro.call(b, 'الفيوم', 'مدرسة'));
console.log(typeof intro.call);
console.log(intro.call.length);
