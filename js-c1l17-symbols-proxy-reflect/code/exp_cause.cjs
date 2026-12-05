'use strict';
const { DOORS, DOOR_NAMES, ownDoorClosed, otherDoorClosed, withoutSymbol } = require('./cause.cjs');
const { TESTS } = require('./check.cjs');
const { words } = require('./words.cjs');
console.log('سطر الادعاء: كل اختبار بيفشل لما بابه يتقفل، وخمسة بيعدوا والرمز غايب');
for (let i = 0; i < DOORS.length; i++) {
  console.log('الاختبار ' + DOORS[i].test + ': بابه ' + DOORS[i].door + '، ولما يتقفل: ' + (ownDoorClosed(i) ? 'عدى' : 'فشل'));
}
let own = 0;
let other = 0;
for (let i = 0; i < DOORS.length; i++) {
  if (!ownDoorClosed(i)) own++;
  if (otherDoorClosed(i)) other++;
}
const gone = withoutSymbol();
console.log('عدد الاختبارات اللي فشلت لما اتقفل بابها: ' + words(own));
console.log('عدد الاختبارات اللي عدت لما اتقفل باب تاني: ' + words(other));
console.log('عدد الاختبارات اللي عدت والرمز غايب من الكائن: ' + words(gone.filter((x) => x).length));
console.log('الاختبار الوحيد اللي بيمسك غياب الرمز: ' + TESTS[gone.indexOf(false)].name);
console.log('عدد الأبواب في الحزمة: ' + words(DOOR_NAMES.length));
console.log('عدد الاختبارات في الحزمة: ' + words(TESTS.length));
