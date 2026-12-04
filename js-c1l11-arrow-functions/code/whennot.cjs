'use strict';
// إمتى this الديناميكية مطلوبة: arrow مش مناسبة
const el = { id: 'btn' };
function handlerRegular() {
  return this.id;
}
const handlerArrow = () => typeof this;
console.log(handlerRegular.call(el));
console.log(handlerArrow.call(el));
const proto = {
  describe() {
    return 'نوع ' + this.kind;
  },
};
const dog = Object.create(proto);
dog.kind = 'كلب';
console.log(dog.describe());
const pick = (o) => o.kind;
console.log(pick(dog));
