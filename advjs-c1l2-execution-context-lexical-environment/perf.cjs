const N = 5_000_000;
const g = 1;
function local() {
  const a = 1;
  let s = 0;
  for (let i = 0; i < N; i++) s += a;
  return s;
}
function oneUp() {
  let s = 0;
  for (let i = 0; i < N; i++) s += g;
  return s;
}
function time(fn) {
  const t = process.hrtime.bigint();
  fn();
  return Number(process.hrtime.bigint() - t) / 1e6;
}
console.log("local var:", time(local).toFixed(1), "ms");
console.log("global var:", time(oneUp).toFixed(1), "ms");
