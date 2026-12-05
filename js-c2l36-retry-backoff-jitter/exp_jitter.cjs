const base = 100;
let delay = base;
for (let i = 1; i <= 4; i += 1) {
  const half = delay / 2;
  console.log('attempt', i, 'window', half, 'to', delay);
  delay = delay * 2;
}
