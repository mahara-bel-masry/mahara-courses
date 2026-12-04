'use strict';
// سلسلة الـarrow: this بتتورث من أقرب دالة عادية
const outer = {
  tag: 'خارج',
  run() {
    const a = () => {
      const b = () => this.tag;
      return b();
    };
    return a();
  },
  runLost() {
    const f = function () {
      return (() => typeof this)();
    };
    return f();
  },
};
console.log(outer.run());
console.log(outer.runLost());
