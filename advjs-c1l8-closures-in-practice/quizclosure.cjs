// حالات الكويز الخمس في ملف واحد
function makeCounter() {
  let count = 0;
  return () => (count += 1);
}
const c1 = makeCounter();
const c2 = makeCounter();
c1(); c1();
console.log(c1(), c2());

const memo = (() => {
  const cache = new Map();
  return (n) => (cache.has(n) ? cache.get(n) : (cache.set(n, n * 3), cache.get(n)));
})();
console.log(memo(4), memo(4));

const addCurried = (a) => (b) => a + b;
console.log(addCurried(5)(6));

const partial = (fn, first) => (rest) => fn(first, rest);
console.log(partial((a, b) => a + b, 7)(8));

const lib = (() => {
  let hidden = 0;
  return { bump: () => ++hidden, peek: () => hidden };
})();
lib.bump(); lib.bump();
console.log(lib.peek(), lib.hidden);
