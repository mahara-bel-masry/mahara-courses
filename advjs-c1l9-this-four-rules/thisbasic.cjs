'use strict';
// this في النداء المباشر: مفيش كائن قبل القوس
function show() {
  console.log(this);
}
show();

const obj = { show };
obj.show();

const held = [show];
const first = held[0];
first();
