const counter = function count(n) {
  return n <= 1 ? 1 : n * count(n - 1);
};
console.log(counter(4));
try {
  console.log(typeof count);
} catch (e) {
  console.log(e.name, e.message);
}
