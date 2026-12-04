'use strict';
// defineProperties بتعرف أكثر من خاصية مرة واحدة بأوصافها
const o = Object.defineProperties({}, {
  id: { value: 1, enumerable: true },
  secret: { value: 's' },
  label: { get() { return 'L' + this.id; }, enumerable: true },
});
console.log(Object.keys(o));
console.log(o.label, o.secret);
const c = Object.create({}, { tag: { value: 'T', enumerable: true } });
console.log(c.tag, Object.keys(c), Object.getPrototypeOf(c) === Object.prototype);
