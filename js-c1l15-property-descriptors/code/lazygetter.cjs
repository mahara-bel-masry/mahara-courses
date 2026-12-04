'use strict';
// getter بيحسب مرة واحدة وبعدين يستبدل نفسه بقيمة
let runs = 0;
const o = {
  get big() {
    runs += 1;
    const v = [1, 2, 3].map((x) => x * 10);
    Object.defineProperty(this, 'big', { value: v });
    return v;
  },
};
console.log(o.big, o.big === o.big, runs);
console.log(Object.getOwnPropertyDescriptor(o, 'big').writable);
console.log(Object.getOwnPropertyDescriptor(o, 'big').enumerable);
