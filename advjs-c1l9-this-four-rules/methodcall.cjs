'use strict';
// الكائن اللي قبل النقطة الأخيرة هو اللي بيتحسب
const user = {
  name: 'منى',
  greet() {
    return this.name;
  },
};
console.log(user.greet());

const outer = {
  name: 'بره',
  inner: {
    name: 'جوه',
    greet() {
      return this.name;
    },
  },
};
console.log(outer.inner.greet());

const moved = { name: 'تاني', greet: user.greet };
console.log(moved.greet());
console.log(user.greet === moved.greet);
