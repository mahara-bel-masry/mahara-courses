'use strict';
// أدوات الكشف: الاختبار بيخلي القيمة ظاهرة
const box = { name: 'الصندوق' };
function readName() {
  return this === undefined ? 'undefined' : this.name;
}

function capture(fn, ctx) {
  return fn.call(ctx);
}
console.log(capture(readName, box));
console.log(capture(readName, undefined));
console.log(readName.name, readName.length);

const bound = readName.bind(box);
console.log(bound.name, bound.length);
console.log(Object.hasOwn(bound, 'length'));
