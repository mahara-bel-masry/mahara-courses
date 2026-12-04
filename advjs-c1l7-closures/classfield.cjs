class Counter {
  #count = 0;
  inc() { this.#count += 1; return this.#count; }
  read() { return this.#count; }
  maker() {
    return () => this.#count;
  }
}
const c = new Counter();
const peek = c.maker();
console.log(c.inc(), c.inc(), c.read(), peek());
const d = new Counter();
console.log(d.read(), d.inc());
console.log(Object.keys(c).length, c.count, c.count === undefined);
function makeFactoryCounter() {
  let n = 0;
  return { inc() { n += 1; return n; }, read() { return n; } };
}
const f = makeFactoryCounter();
console.log(f.inc(), f.read(), f.inc());
