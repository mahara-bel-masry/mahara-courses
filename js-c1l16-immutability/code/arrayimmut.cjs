'use strict';
// toSorted وtoReversed وwith بترجع نسخة، وsort وreverse بيغيروا الأصل
const a = [3, 1, 2];
const s = a.toSorted();
console.log(a, s);
console.log(a.toReversed(), a.with(0, 9), a.toSpliced(1, 1), a);
const b = [3, 1, 2];
const r = b.sort();
console.log(b, r === b);
