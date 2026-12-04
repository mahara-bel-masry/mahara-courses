// الكاش اللي بيكبر من غير حد بيتحول لتسريب، والحل حد أقصى
function boundedMemo(fn, limit) {
  const cache = new Map();
  let computes = 0;
  function wrapped(n) {
    if (cache.has(n)) return cache.get(n);
    computes += 1;
    const value = fn(n);
    cache.set(n, value);
    if (cache.size > limit) cache.delete(cache.keys().next().value);
    return value;
  }
  wrapped.computes = () => computes;
  return wrapped;
}

const square = boundedMemo((n) => n * n, 3);
console.log([1, 2, 3, 4, 5].map(square));
console.log(square.computes());
console.log([1, 2, 3, 4, 5].map(square));
console.log(square.computes());
