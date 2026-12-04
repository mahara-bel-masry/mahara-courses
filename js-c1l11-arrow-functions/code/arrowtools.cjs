'use strict';
// call وapply وbind مش بتغير this في الـarrow
const make = () => typeof this;
const ctx = { id: 1 };
console.log(make());
console.log(make.call(ctx));
console.log(make.apply(ctx, []));
console.log(make.bind(ctx)());
function regular() {
  return this.id;
}
console.log(regular.call(ctx));
const inner = function () {
  return (() => this.id)();
};
console.log(inner.call(ctx));
