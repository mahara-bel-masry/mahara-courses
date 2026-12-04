'use strict';
// بعد الربط: الـarrow وthis من برا
const obj = {
  name: 'ثابت',
  regular() {
    return this && this.name;
  },
  arrow: () => typeof this,
};
console.log(obj.regular());
console.log(obj.arrow());
console.log(obj.regular.call({ name: 'تاني' }));
console.log(obj.arrow.call({ name: 'تاني' }));
