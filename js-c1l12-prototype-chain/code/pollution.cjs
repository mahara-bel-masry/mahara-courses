'use strict';
// تعديل Object.prototype بيوصل لكل كائن في البرنامج
const before = 'extra' in {};
Object.prototype.extra = 'متسرب';
console.log(before, 'extra' in {});
console.log(Object.hasOwn({}, 'extra'));
const clean = {};
console.log(clean.extra);
const seen = [];
for (const key in { a: 1 }) seen.push(key);
console.log(seen.join(','));
delete Object.prototype.extra;
console.log('extra' in {});
console.log(Object.hasOwn({}, 'extra'));
