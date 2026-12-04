const handlers = [];
function on(fn) {
  handlers.push(fn);
}
for (let i = 0; i < 3; i++) on(() => i);
console.log(handlers.map((h) => h()));
function debounce(fn, ms) {
  let timer = null;
  return (...args) => {
    if (timer) clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}
let calls = 0;
const d = debounce(() => { calls += 1; console.log('debounced', calls); }, 10);
d(); d(); d();
setTimeout(() => console.log('total', calls), 60);
let ticks = 0;
const timer = setInterval(() => {
  ticks += 1;
  if (ticks === 3) {
    clearInterval(timer);
    console.log('ticks', ticks);
  }
}, 5);
