function makeCounter() {
  let count = 0;
  const step = 2;
  return function inner() {
    count += step;
    return count;
  };
}
const next = makeCounter();
console.dir(next, { depth: 1 });
console.log(next(), next());
function fail() {
  const local = 'inside';
  throw new Error('boom ' + local);
}
try {
  fail();
} catch (e) {
  console.log(e.message);
  console.log(e.stack.split('\n')[1].trim());
}
