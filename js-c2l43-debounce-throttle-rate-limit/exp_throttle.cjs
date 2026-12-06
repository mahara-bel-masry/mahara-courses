const times = [0, 10, 20, 30, 100];
const wait = 30;
let last = null;
let fired = 0;
let first = null;
for (const t of times) {
  if (last === null || t - last >= wait) {
    if (first === null) first = t;
    last = t;
    fired += 1;
  }
}
console.log('throttle', fired);
console.log('first', first);
