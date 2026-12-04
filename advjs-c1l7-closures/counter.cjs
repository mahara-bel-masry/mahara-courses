function makeCounter() {
  let count = 0;
  return function () { return ++count; };
}
const next = makeCounter();
console.log(next());
console.log(next());
console.log(next());
