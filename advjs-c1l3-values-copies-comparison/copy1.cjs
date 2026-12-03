const a = { name: 'Ali', city: 'Fayoum' };
const b = a;
b.city = 'Cairo';
console.log(a.city, b.city);
console.log(a === b);
