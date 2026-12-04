function sumFrom(start) {
  return (...values) => values.reduce((total, v) => total + v, start);
}
const addTo10 = sumFrom(10);
console.log(addTo10(1, 2, 3));
function outer(...args) {
  return () => args.join(',');
}
console.log(outer('a', 'b', 'c')());
const collect = (...values) => values;
console.log(Array.isArray(collect(1, 2)));
