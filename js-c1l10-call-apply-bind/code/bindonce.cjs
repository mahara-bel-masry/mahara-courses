'use strict';
// bind مرة واحدة بس: أول ربط هو اللي يكسب
function who() {
  return this.id;
}
const first = who.bind({ id: 1 });
const second = first.bind({ id: 2 });
console.log(first());
console.log(second());
console.log(first.call({ id: 3 }));
console.log(second.apply({ id: 4 }));
