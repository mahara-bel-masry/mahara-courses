'use strict';
// كود مكسور في class: handler بيفقد this
class Button {
  constructor(label) {
    this.label = label;
    this.clicks = 0;
  }
  onClick() {
    this.clicks += 1;
    return this.label + ' ' + this.clicks;
  }
}
function fire(handler) {
  return handler();
}
const b = new Button('حفظ');
try {
  fire(b.onClick);
} catch (e) {
  console.log(e.message);
}
console.log(fire(() => b.onClick()));
console.log(fire(b.onClick.bind(b)));
console.log(b.clicks);
