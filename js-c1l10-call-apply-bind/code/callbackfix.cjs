'use strict';
// callback بيفقد this: ٣ إصلاحات
const counter = {
  label: 'عداد',
  hits: 0,
  bump() {
    this.hits += 1;
  },
};
try {
  [1, 2].forEach(counter.bump);
} catch (e) {
  console.log(e.constructor.name);
}
[1, 2].forEach(counter.bump, counter);
console.log(counter.hits);
[1, 2].forEach(counter.bump.bind(counter));
console.log(counter.hits);
[1, 2].forEach(function () {
  counter.bump();
});
console.log(counter.hits);
