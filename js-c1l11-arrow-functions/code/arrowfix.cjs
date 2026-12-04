'use strict';
// إصلاح بالـarrow: فصل الدالة بدل الربط
const store = {
  items: ['a', 'b'],
  prefix: '#',
  tagAll() {
    return this.items.map(function (i) {
      return this.prefix + i;
    }, this);
  },
  tagArrow() {
    return this.items.map((i) => this.prefix + i);
  },
};
console.log(store.tagAll());
console.log(store.tagArrow());
const t = store.tagArrow;
try { t(); } catch (e) { console.log(e.constructor.name); }
console.log(t.call(store));
