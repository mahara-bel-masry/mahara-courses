'use strict';
// الرجوع بكائن: الأقواس بتفرق
const bad = () => {};
const wrong = () => { name: 'سلمى' };
const good = () => ({ name: 'سلمى' });
console.log(bad());
console.log(wrong());
console.log(good());
const mk = (id) => ({ id, tag: 'x' + id });
console.log([1, 2].map(mk));
console.log([1, 2].map((id) => { id }));
