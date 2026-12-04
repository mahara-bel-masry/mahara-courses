'use strict';
// call مع null وprimitive في strict mode
function show() {
  return typeof this + ' ' + String(this);
}
console.log(show.call(null));
console.log(show.call(undefined));
console.log(show.call(5));
console.log(show.call('hi'));
console.log(show.call(true));
function loose() {
  return typeof this;
}
console.log(loose.call(7));
