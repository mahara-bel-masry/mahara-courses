let last = Date.now();
const t0 = last;
let n = 0;
function step() {
  const now = Date.now();
  console.log('gap', now - last);
  last = now;
  n += 1;
  if (n < 5) setTimeout(step, 10);
  else console.log('total', now - t0);
}
setTimeout(step, 10);
