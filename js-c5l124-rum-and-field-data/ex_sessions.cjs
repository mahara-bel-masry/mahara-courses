const { sessions } = require('./rum.cjs');
const s = sessions();
const biggest = s.reduce((a, b) => (b[1] > a[1] ? b : a));
console.log('sessions=' + s.length);
console.log('biggest=' + biggest[0]);
console.log('biggest_samples=' + biggest[1]);
