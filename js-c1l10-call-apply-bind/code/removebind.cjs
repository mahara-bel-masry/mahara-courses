'use strict';
// كل bind بيعمل دالة جديدة: المقارنة والإزالة بتفشل
const box = {
  n: 0,
  inc() {
    this.n += 1;
  },
};
const listeners = new Set();
listeners.add(box.inc.bind(box));
console.log(listeners.has(box.inc.bind(box)));
console.log(box.inc.bind(box) === box.inc.bind(box));
const saved = box.inc.bind(box);
listeners.add(saved);
console.log(listeners.has(saved));
listeners.delete(saved);
console.log(listeners.size);
