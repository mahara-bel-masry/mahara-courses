'use strict';
const D = require('./data.cjs');
const s = D.scanAll();
console.log('scan steps=' + s.steps + ' found=' + s.found + ' queries=' + D.UNIQ.length);
for (const name of D.STRUCTS) {
  const st = D.adapter(name);
  st.touches = 0;
  D.fill(st);
  const hits = D.lookups(st);
  console.log('struct=' + name + ' touches=' + st.touches + ' hits=' + hits + ' size=' + st.size() + ' iterable=' + (st.iterable() ? 'yes' : 'no'));
}
