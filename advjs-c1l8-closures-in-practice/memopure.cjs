// الكاش بيصلح للدوال النقية بس، والدالة اللي بتعتمد على حالة خارجية بتكسر
function memoize(fn) {
  const cache = new Map();
  return (...args) => {
    const key = JSON.stringify(args);
    if (cache.has(key)) return cache.get(key);
    const value = fn(...args);
    cache.set(key, value);
    return value;
  };
}

let factor = 2;
const scaleImpure = memoize((n) => n * factor);
const scalePure = memoize((n, f) => n * f);

console.log(scaleImpure(5));
factor = 10;
console.log(scaleImpure(5));
console.log(scalePure(5, 2));
console.log(scalePure(5, 10));
