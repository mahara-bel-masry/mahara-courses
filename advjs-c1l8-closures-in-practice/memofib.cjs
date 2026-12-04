// memoization: نفس المدخل بيرجع من الكاش، والنداء المتكرر مش بيحسب تاني
let calls = 0;
const cache = new Map();

function fib(n) {
  calls += 1;
  if (n < 2) return n;
  return memoFib(n - 1) + memoFib(n - 2);
}
function memoFib(n) {
  if (cache.has(n)) return cache.get(n);
  const value = fib(n);
  cache.set(n, value);
  return value;
}

console.log(memoFib(20));
console.log(calls);
console.log(memoFib(20));
console.log(calls);
