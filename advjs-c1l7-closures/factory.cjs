function makeCounterFrom(start) {
  let count = start;
  return () => ++count;
}
const a = makeCounterFrom(10);
const b = makeCounterFrom(100);
console.log(a(), a(), b(), a(), b());
function makeGreeter(text) {
  return () => text;
}
const hello = makeGreeter('hello');
const bye = makeGreeter('bye');
console.log(hello(), bye());
const makers = [makeCounterFrom(1), makeCounterFrom(5)];
console.log(makers.map((f) => f()));
const addSuffix = (suffix) => (text) => text + suffix;
const addBang = addSuffix('!');
console.log(addBang('done'), addBang('again'));
