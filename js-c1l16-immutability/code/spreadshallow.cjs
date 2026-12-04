'use strict';
// spread بينسخ المستوى الأول بس، والداخلي بيتشارك
const a = { n: 1, inner: { x: 1 } };
const b = { ...a };
b.n = 2;
b.inner.x = 99;
console.log(a.n, b.n);
console.log(a.inner.x, a.inner === b.inner);
const arr = [{ v: 1 }, { v: 2 }];
const arrCopy = [...arr];
arrCopy[0].v = 100;
console.log(arr[0].v, arr[0] === arrCopy[0]);
