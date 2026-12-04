function sumFrom(start) {
  return function () {
    let total = start;
    for (let i = 0; i < arguments.length; i++) total += arguments[i];
    return total;
  };
}
const addTo10 = sumFrom(10);
console.log(addTo10(1, 2, 3));
function outer() {
  const args = arguments;
  return () => Array.prototype.slice.call(args).join(',');
}
console.log(outer('a', 'b', 'c')());
function withDefault(a, b = 10) {
  return () => a + b;
}
console.log(withDefault(5)());
console.log(withDefault(5, 1)());
