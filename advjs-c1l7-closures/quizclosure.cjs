function makeCounter() {
  let count = 0;
  return () => ++count;
}
const a = makeCounter();
const b = makeCounter();
console.log(a(), a(), b());
const fns = [];
for (var i = 0; i < 3; i++) fns.push(() => i);
console.log(fns.map((f) => f()));
const lets = [];
for (let j = 0; j < 3; j++) lets.push(() => j);
console.log(lets.map((f) => f()));
let value = 'before';
const read = () => value;
value = 'after';
console.log(read());
