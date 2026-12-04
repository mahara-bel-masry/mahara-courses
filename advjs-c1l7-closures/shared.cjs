function makeCounter() {
  let count = 0;
  return {
    inc() { count += 1; return count; },
    read() { return count; },
    reset() { count = 0; }
  };
}
const c = makeCounter();
console.log(c.inc(), c.inc(), c.read());
c.reset();
console.log(c.read());
function makeList() {
  const items = [];
  return {
    add(x) { items.push(x); return items.length; },
    size() { return items.length; }
  };
}
const l1 = makeList();
const l2 = makeList();
console.log(l1.add('a'), l1.add('b'), l1.size(), l2.size());
