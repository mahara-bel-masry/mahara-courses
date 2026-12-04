'use strict';
// ترتيب القواعد: new ثم bind ثم النقطة ثم النداء المباشر
function tag() {
  return this.label;
}
const a = { label: 'كائن' };
a.tag = tag;
console.log(a.tag());

const boundTag = tag.bind({ label: 'مربوط' });
console.log(boundTag.call(a));

function Ctor() {
  this.label = 'جديد';
}
const BoundCtor = Ctor.bind({ label: 'مربوط' });
console.log(new BoundCtor().label);
