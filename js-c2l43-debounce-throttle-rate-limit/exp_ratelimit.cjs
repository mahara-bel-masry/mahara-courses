const times = [0, 10, 20, 30, 100];
const limit = 2;
const span = 200;
const fired = [];
let blocked = 0;
for (const t of times) {
  const live = fired.filter((x) => x > t - span);
  if (live.length < limit) { fired.push(t); } else { blocked += 1; }
}
console.log('ratelimit', fired.length);
console.log('blocked', blocked);
